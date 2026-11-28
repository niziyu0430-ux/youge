"""Readability edits are immutable and independent of the scored question bank."""
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re

from .engine import InputError


ROOT = Path(__file__).resolve().parents[1] / 'config' / 'question-wording'
CURRENT_VERSION = '2026-11-29.1'
VERSION_NAME = re.compile(r'\d{4}-\d{2}-\d{2}\.\d{1,4}', re.ASCII)


def source_signature(item):
    copy = [item['text'], [(option['id'], option['label'], option.get('signal'))
                          for option in item['options']]]
    encoded = json.dumps(copy, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    return hashlib.sha256(encoded).hexdigest()[:16]


@lru_cache(maxsize=None)
def _read(version):
    return json.loads((ROOT / f'{version}.json').read_text(encoding='utf-8'))


def for_version(version):
    if version is None:
        return None
    if not isinstance(version, str) or not VERSION_NAME.fullmatch(version):
        raise InputError('这份答卷使用的题目文字版本暂不支持。')
    try:
        return _read(version)
    except FileNotFoundError:
        raise InputError('这份答卷使用的题目文字版本暂不支持。') from None


def apply(item, wording):
    if wording is None:
        return
    edit = wording['questions'].get(item['id'])
    if edit is None or edit['source'] != source_signature(item):
        return
    item['text'] = edit.get('text', item['text'])
    labels = edit.get('labels', {})
    for option in item['options']:
        option['label'] = labels.get(option['id'], option['label'])
