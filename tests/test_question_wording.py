"""Reader-facing edits preserve selectable actions and historical forms."""
from copy import deepcopy
import unittest

from tests.test_v05 import finish
from youge import question_wording, v04, v05
from youge.engine import InputError


class QuestionWordingTests(unittest.TestCase):
    def test_wording_edits_match_their_source_and_only_change_reading_copy(self):
        wording = question_wording.for_version(question_wording.CURRENT_VERSION)
        bank = v05.bank()
        available = v04.public_game_ids()
        public_questions = {
            item['id']: item
            for pack in bank['packs'] if available.intersection(pack['game_ids'])
            for slot in pack['slots'] for item in slot['variants']
        }
        public_questions.update({item['id']: item for item in bank['shared_questions']})
        for qid, edit in wording['questions'].items():
            original = public_questions[qid]
            self.assertEqual(edit['source'], question_wording.source_signature(original), qid)
            rewritten = deepcopy(original)
            question_wording.apply(rewritten, wording)
            changed_labels = [option['label'] for option in rewritten['options']]
            self.assertEqual(len(changed_labels), len(set(changed_labels)), qid)
            self.assertTrue(all(label.strip() for label in changed_labels), qid)
            self.assertNotEqual(rewritten, original, qid)
            rewritten['text'] = original['text']
            for old, new in zip(original['options'], rewritten['options']):
                new['label'] = old['label']
            self.assertEqual(rewritten, original, qid)

    def test_old_answer_sheet_keeps_original_question_and_shared_text(self):
        fresh = v05.questions('steam-413150')
        raw = {**fresh['response']}
        raw.pop('wording_version')
        old = v05.questions(raw=raw)
        self.assertNotIn('wording_version', old['response'])
        self.assertEqual(fresh['response']['wording_version'], question_wording.CURRENT_VERSION)
        self.assertIn('快换季了。', fresh['questions'][2]['text'])
        self.assertIn('当前快换季了，', old['questions'][2]['text'])
        self.assertEqual([q['text'] for q in old['questions'][12:]],
                         [q['text'] for q in v05.bank()['shared_questions']])
        self.assertNotEqual(fresh['questions'][12]['text'], old['questions'][12]['text'])

    def test_saved_wording_survives_replacement_undo_and_resume(self):
        fresh = v05.questions('genshin-impact')
        original = fresh['questions'][0]
        changed = v05.replace_question(fresh['response'], original['id'])
        swapped = changed['questions'][0]
        self.assertNotEqual(original['id'], swapped['id'])
        self.assertIn('蒙德城外', swapped['text'])
        self.assertEqual(changed['response']['wording_version'], question_wording.CURRENT_VERSION)
        self.assertEqual(v05.questions(raw=changed['response'])['questions'], changed['questions'])
        restored = v05.replace_question(changed['response'], swapped['id'], undo=True)
        self.assertEqual(restored['questions'][0], original)

    def test_scoring_uses_same_actions_and_evidence_matches_visible_copy(self):
        for game_id, mode in (('genshin-impact', None), ('steam-413150', None),
                              ('league-of-legends', 'aram'), ('steam-730', 'gunplay'),
                              ('minecraft', 'creative'), ('steam-1245620', None)):
            with self.subTest(game=game_id, mode=mode):
                form = v05.questions(game_id, mode_id=mode)
                raw = form['response']
                raw['answers'] = {q['id']: q['options'][0]['id'] for q in form['questions']}
                legacy = {k: v for k, v in raw.items() if k != 'wording_version'}
                new, old = (finish(item)['report'] for item in (raw, legacy))
                self.assertEqual(new['audit'], old['audit'])
                self.assertEqual(new['persona'], old['persona'])
                for q in form['questions']:
                    evidence = new['evidence']['answer:' + q['id']]
                    self.assertEqual(evidence['question'], q['text'])
                    self.assertEqual(evidence['label'], q['options'][0]['label'])

    def test_explicitly_unknown_wording_version_is_rejected(self):
        raw = v05.questions('steam-413150')['response']
        raw['wording_version'] = '2099-01-01.1'
        with self.assertRaises(InputError):
            v05.questions(raw=raw)
