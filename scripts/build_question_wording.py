"""Build a release of reader-facing wording against the exact source question bank."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from youge.question_wording import VERSION_NAME, source_signature


BANK = ROOT / 'config/question-packs.v0.5.0.json'
SCOPE = ROOT / 'config/questionnaire-audience-1149.json'
MANUAL = ROOT / 'research/question-design-v0.5/wording'
SOURCE_BANK_SHA256 = '5334816e96e18b0bf53b31aed6926ff44ce73619a18d0dfddfdc350dcd6cec3a'

PROMPT_PHRASES = {
    '手头真有': '手头有',
    '手里确实有': '手里有',
    '手头已经有': '手头有',
    '手里已经有': '手里有',
    '你当前实际可用': '你能用',
    '你当前实际能': '你现在能',
    '你本人已经': '你已经',
    '你本人有': '你有',
    '你自己已经': '你已经',
    '你现在正在': '你正在',
    '你现在正': '你正',
    '你当前已经': '你已经',
    '你当前仍能': '你仍能',
    '你当前还能': '你还能',
    '你当前也能': '你也能',
    '回想一次自己确实': '回想一次你',
    '回想一次自己真正': '回想一次你',
    '回想一次你确实': '回想一次你',
    '回想一段自己确实': '回想一段你',
    '回看自己确实': '回想你',
}
ASK_ENDINGS = {
    '你会？': '你会怎么做？',
    '你先？': '你先做什么？',
    '现在先做什么？': '你先做什么？',
    '当前先做什么？': '你先做什么？',
    '先投入什么？': '你先做什么？',
    '先怎样投入？': '你先做什么？',
    '现在先投入哪件事？': '你先做什么？',
    '先给哪件？': '你先做哪件事？',
    '这段先给什么？': '这段时间你先做什么？',
    '先给什么时间？': '你先做什么？',
    '你把这一小段先给什么？': '这段时间你先做什么？',
    '先把这一小段给什么？': '这段时间你先做什么？',
    '这次先做什么？': '你先做什么？',
    '先投哪边？': '你先做哪件事？',
    '这轮先给什么？': '你先做什么？',
    '先把这一轮给谁？': '你先做什么？',
}
REFLECTION_ENDINGS = {
    '哪件真正做过的事最有分量？': '哪件做过的事你最在意？',
    '哪件已经做过的事最有分量？': '哪件做过的事你最在意？',
    '哪种实际投入最像你？': '哪件做过的事更像你？',
    '哪种真实投入最想保留？': '哪件做过的事你最想记住？',
    '哪项自己实际完成的投入最接近当时的重点？': '哪件事最像你当时的重心？',
}
LABEL_PHRASES = {
    '当前实际可用的': '能用的',
    '当时实际可用的': '当时能用的',
    '当前可以用的': '能用的',
    '当前可用的': '能用的',
    '当前能用的': '能用的',
    '手头已有的': '手头的',
    '用手边已有的': '用手边的',
    '自己手头已有的': '手头的',
    '自己手边已有的': '手边的',
    '实际完成这份具体准备': '做好这项准备',
    '把这份具体准备落地': '把这项准备做好',
    '亲手多次练': '反复练',
    '亲手反复练': '反复练',
    '亲手试一试': '试一试',
    '亲手走一遍': '自己走一遍',
    '并实际试': '并试',
    '再实际试': '再试',
    '并实际打出': '并打出',
    '再实际打出': '再打出',
    '并实际完成': '并完成',
    '再实际验证': '再验证',
    '并实际用过': '并用过',
    '自己仍有精力，主动': '还有精力，',
    '当时仍有精力，主动': '当时还有精力，',
    '留下一份可回看的记录': '留一份记录',
}
PEOPLE_PREFIX = re.compile(r'^若(?:当时)?(?:有|真有)(?:真)?愿回应的?(?:真人)?同好，')
SETUP_CURRENT = re.compile(r'(^|[，。；])当前(?=你|已|正|刚|在|眼前|手头|还|快|有|这)')
ACTION_CURRENT = re.compile(
    r'(用|按|沿|从|留在|看|记录|比较|核对|对照|调整|挑|选|检查|查看)当前(?=可用|可走|可达|可采|可取|可交|可做|已有|已经|能用|能买)'
)
CLARITY_PREFIX = re.compile(r'(^|[，。；]|再|并)亲手(?=接|走|打|练|试|摆|做|收|设|操|挪|切|用|调|跑)')
ACTION_HEDGE = re.compile(
    r'(^|[，。；]|然后|随后|先|再|并|就|我)实际(?=试|跑|走|练|采|打|接|做|用|听|摆|打开|调整|操作|完成|验证|交|投|拿|出发|比较|种)'
)
REFLECTION_PREFIX = re.compile(r'只回想本人(?:确实|真实|真)(?=曾|亲|已|用|把|到|做|完|读|看|玩|见|遇|带|拿|装备|给|进|接|打开|操作|改|选|掌握|参加|跟|和)')
TEXT_BOUNDARY = re.compile(r'[，。；：！？]')


def replace_phrases(text, phrases):
    for old, new in phrases.items():
        text = text.replace(old, new)
    return text


def readable_prompt(question):
    text = replace_phrases(question['text'], PROMPT_PHRASES)
    text = SETUP_CURRENT.sub(r'\1', text)
    kind = question.get('question_type')
    if kind == 'experience_reflection':
        text = REFLECTION_PREFIX.sub('回想你', text)
    endings = REFLECTION_ENDINGS if kind == 'experience_reflection' else ASK_ENDINGS
    for old, new in endings.items():
        if text.endswith(old):
            prefix = text[:-len(old)]
            if not prefix or TEXT_BOUNDARY.fullmatch(prefix[-1]):
                return prefix + new
    return text


def readable_label(label):
    label = replace_phrases(label, LABEL_PHRASES)
    label = PEOPLE_PREFIX.sub('如果有同好愿意聊，', label)
    label = SETUP_CURRENT.sub(r'\1', label)
    label = ACTION_CURRENT.sub(r'\1', label)
    label = ACTION_HEDGE.sub(r'\1', label)
    return CLARITY_PREFIX.sub(r'\1', label)


def manual_rows(version):
    rows = {}
    for line in (MANUAL / f'{version}.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        question_id, text, *labels = line.split('|')
        if question_id in rows:
            raise ValueError(f'手工修订重复：{question_id}')
        rows[question_id] = text, labels
    return rows


def compile_wording(version, bank, scope, manual):
    public_ids = set(scope['accepted_ids']) | {entry['game_id'] for entry in scope['selected']}
    questions, counters = {}, Counter()
    authored_ids = set()

    def add(question):
        question_id = question['id']
        if question_id in authored_ids:
            raise ValueError(f'题号重复：{question_id}')
        authored_ids.add(question_id)
        before = [choice['label'] for choice in question['options']]
        if question_id in manual:
            text, after = manual[question_id]
            counters['manual_edits'] += 1
        else:
            text = readable_prompt(question)
            after = [readable_label(label) for label in before]
            if len(set(after)) != len(after):
                after = before
        if not text.strip() or len(before) != len(after) or len(set(after)) != len(after):
            raise ValueError(f'题目或选项无法安全替换：{question_id}')
        if any(not label.strip() or label != label.strip() for label in after):
            raise ValueError(f'存在空白选项：{question_id}')
        edit = {'source': source_signature(question)}
        if text != question['text']:
            counters['prompts_edited'] += 1
            edit['text'] = text
        labels = {choice['id']: label for choice, label in zip(question['options'], after)
                  if choice['label'] != label}
        if labels:
            counters['labels_edited'] += len(labels)
            edit['labels'] = labels
        if len(edit) > 1:
            questions[question_id] = edit
        counters['prompt_chars_before'] += len(question['text'])
        counters['prompt_chars_after'] += len(text)
        counters['label_chars_before'] += sum(map(len, before))
        counters['label_chars_after'] += sum(map(len, after))

    for pack in bank['packs']:
        pack_game_ids = public_ids.intersection(pack['game_ids'])
        if not pack_game_ids:
            continue
        counters['games_scanned'] += len(pack_game_ids)
        initial_edits = len(questions)
        for slot in pack['slots']:
            for question in slot['variants']:
                counters['game_scenes_scanned'] += 1
                add(question)
        if len(questions) > initial_edits:
            counters['games_edited'] += len(pack_game_ids)
            counters['game_scenes_edited'] += len(questions) - initial_edits
    for question in bank['shared_questions']:
        add(question)
    unknown = set(manual) - authored_ids
    if unknown:
        raise ValueError(f'手工修订中的题号找不到：{sorted(unknown)}')
    return {
        'version': version,
        'supplements': [
            '想想你玩过的游戏。现在你最想接着做什么？',
            '如果还想再玩一会儿，你会去做哪件事？',
        ],
        'questions': questions,
    }, counters


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('version')
    parser.add_argument('--preview', action='store_true')
    args = parser.parse_args()
    if not VERSION_NAME.fullmatch(args.version):
        parser.error('版本应使用 YYYY-MM-DD.N')
    source = BANK.read_bytes()
    if hashlib.sha256(source).hexdigest() != SOURCE_BANK_SHA256:
        raise ValueError('这一轮修订的题库底稿有变化，请先核对后再生成')
    scope = json.loads(SCOPE.read_text(encoding='utf-8'))
    edition, summary = compile_wording(args.version, json.loads(source), scope, manual_rows(args.version))
    if not args.preview:
        out = ROOT / 'config/question-wording' / f'{args.version}.json'
        data = (json.dumps(edition, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
        if out.exists():
            if out.read_bytes() != data:
                raise ValueError('已生成的文案版本内容不可覆盖，请使用新版本')
        else:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(data)
    print(json.dumps(dict(summary), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
