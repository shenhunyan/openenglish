# -*- coding: utf-8 -*-
"""英语知识库 · 构建脚本：把 数据源/*.py 合成单文件 index.html
运行：python 构建.py
"""
import io, os, json, sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '数据源')
sys.path.insert(0, SRC)

import 语音, 词法, 语法, 课标, 词汇

payload = {
    'meta': {'ver': 'v0.1', 'built': date.today().isoformat()},
    'letters': 语音.LETTERS,
    'phonemes': 语音.PHONEMES,
    'combos': 语音.COMBOS,
    'voice_rules': 语音.VOICE_RULES,
    'contrast': 语音.CONTRAST,
    'stress': 语音.STRESS_TIPS,
    'pos': 词法.POS,
    'prefix': 词法.PREFIX,
    'suffix': 词法.SUFFIX,
    'plural': 词法.NOUN_PLURAL,
    'verbs': 词法.IRREGULAR_VERBS,
    'formation': 词法.WORD_FORMATION,
    'tenses': 语法.TENSES,
    'passive': 语法.PASSIVE,
    'nonfinite': 语法.NONFINITE,
    'clauses': 语法.CLAUSES,
    'modals': 语法.MODALS,
    'patterns': 语法.PATTERNS,
    'preps': 语法.PREPS,
    'conj': 语法.CONJ,
    'confuse': 语法.CONFUSE,
    'prep_colloc': 语法.PREP_COLLOC,
    'basic_verbs': 词法.BASIC_VERBS,
    'agreement': 语法.AGREEMENT,
    'words': 词汇.WORDS,
    'phrases': 词汇.PHRASES,
    'levels': 课标.LEVELS,
    'vocab_notes': 课标.VOCAB_NOTES,
    'syllabus': 课标.GRAMMAR_SYLLABUS,
    'zhongkao': 课标.ZHONGKAO,
    'gaokao': 课标.GAOKAO,
    'editions': 课标.EDITION,
}

data_json = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
tpl = io.open(os.path.join(HERE, '模板.html'), encoding='utf-8').read()
assert '/*__DATA__*/' in tpl
html = tpl.replace('/*__DATA__*/', 'const DATA = ' + data_json + ';')
out = os.path.join(HERE, 'index.html')
io.open(out, 'w', encoding='utf-8', newline='\n').write(html)
print('已生成 index.html，%d 字节' % os.path.getsize(out))

stats = {
    'words': len(词汇.WORDS), 'phrases': len(词汇.PHRASES),
    'letters': len(语音.LETTERS), 'phonemes': len(语音.PHONEMES), 'combos': len(语音.COMBOS),
    'tenses': len(语法.TENSES), 'passive': len(语法.PASSIVE), 'nonfinite': len(语法.NONFINITE),
    'clauses': len(语法.CLAUSES), 'modals': len(语法.MODALS), 'patterns': len(语法.PATTERNS),
    'preps': len(语法.PREPS), 'conj': len(语法.CONJ), 'confuse': len(语法.CONFUSE),
    'pos': len(词法.POS), 'prefix': len(词法.PREFIX), 'suffix': len(词法.SUFFIX),
    'verbs': len(词法.IRREGULAR_VERBS), 'syllabus': len(课标.GRAMMAR_SYLLABUS),
}
print(json.dumps(stats, ensure_ascii=False))
