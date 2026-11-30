"""Publish an additive shard for editorially reviewed, previously hidden games."""
import argparse
import importlib
import json
from os import link
from pathlib import Path
import re
from tempfile import NamedTemporaryFile

from build_question_packs_v05 import snapshot
from question_authoring import validate
from youge import v04, v05


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_restoration(packs, sources, existing):
    people = {persona['id'] for persona in v04.config()['personas']}
    validate(packs, sources, people | set(existing['behavior_copy']))
    formal_ids = {game['id'] for game in v04.catalog()['games']}
    existing_ids = {game_id for pack in existing['packs'] for game_id in pack['game_ids']}
    existing_pack_ids = {pack['id'] for pack in existing['packs']}
    existing_questions = {q['id'] for pack in existing['packs']
                          for slot in pack['slots'] for q in slot['variants']}
    known_sources = {source['id'] for source in existing['sources']}
    require(not known_sources.intersection(source['id'] for source in sources), '玩法资料编号与现用题库重复。')

    for pack in packs:
        identifier = pack['id']
        require(re.fullmatch(r'[a-z0-9]+(?:[.-][a-z0-9]+)*', identifier), f'题包编号格式有误：{identifier}')
        require(identifier not in existing_pack_ids, f'题包编号已使用：{identifier}')
        require(len(pack['game_ids']) == 1, f'每个恢复题包应对应一款正式游戏：{identifier}')
        game_id = pack['game_ids'][0]
        require(game_id in formal_ids - existing_ids, f'游戏未下架或不在当时的正式名单：{game_id}')
        require(pack['status'] == 'released_exploratory' and pack['modes'], f'题包尚未通过编辑复核：{identifier}')

        for slot in pack['slots']:
            for mode in pack['modes']:
                eligible = [q for q in slot['variants'] if not q['modes'] or mode['id'] in q['modes']]
                prompts = {q['text'].strip() for q in eligible}
                require(len(prompts) >= 3 and len(prompts) == len(eligible), f'同一玩法至少需三个不同情境：{slot["id"]}')
                first = mode['initial_variants'].get(slot['id'], eligible[0]['id'])
                require(first in {q['id'] for q in eligible}, f'找不到玩法对应的首题：{slot["id"]}')
            require(not existing_questions.intersection(q['id'] for q in slot['variants']), f'题号已使用：{slot["id"]}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('batch', help='batch number for an immutable publication shard')
    parser.add_argument('modules', nargs='+')
    args = parser.parse_args()
    if not re.fullmatch(r'[1-9]\d{1,5}', args.batch) or any(
        not re.fullmatch(r'question_batch\d{2,}_[a-z0-9]+', name) for name in args.modules
    ):
        parser.error('请提供数字批次编号和有效的题包模块名称。')

    path = v05.RESTORATION_DIR / f'batch{args.batch}.json'
    require(not path.exists(), '此发布批次已存在，请使用新编号。')
    modules = [importlib.import_module(name) for name in args.modules]
    packs = [pack for module in modules for pack in module.PACKS]
    sources = [source for module in modules for source in module.SOURCES]
    require(packs, '本批没有可发布的题包。')
    validate_restoration(packs, sources, v05.bank())
    history = []
    published = [snapshot(pack, history) for pack in packs]
    shard = {'packs': published, 'sources': sources, 'pack_history': history, 'modules': args.modules}
    path.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(shard, ensure_ascii=False, indent=2) + '\n'
    with NamedTemporaryFile(mode='w', encoding='utf-8', newline='\n', dir=path.parent,
                            suffix='.tmp', delete=False) as pending:
        pending.write(data)
    try:
        link(pending.name, path)
    finally:
        Path(pending.name).unlink(missing_ok=True)
    print(json.dumps({'batch': path.name, 'games': [p['game_ids'][0] for p in published]}, ensure_ascii=False))


if __name__ == '__main__':
    main()
