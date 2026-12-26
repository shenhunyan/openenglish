# -*- coding: utf-8 -*-
"""英语知识库 · 构建脚本：把 数据源/*.py 合成单文件 index.html
运行：python 构建.py
"""
import io, os, json, sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '数据源')
sys.path.insert(0, SRC)

import 语音, 词法, 语法, 课标, 词汇, 词类, 句子, 句式题库, 短语, 搭配, 句型转换, 小品词, 级别, 竞赛考级, 词义, 动词结构, 介词语义, 连接词, 词根, 语义场, 国际分级, 写作表达, 低龄图片词, 写作进阶, 口语俚语, 写作进阶

_fam_nodes = []


def _walk(_ns):
    for _n in _ns:
        _fam_nodes.append(_n[0])
        _walk(_n[4])


for _f in 词根.FAMILIES:
    _walk(_f[4])

_cefr = json.load(io.open(os.path.join(SRC, 'CEFR词表.json'), encoding='utf-8'))
_cefr_rows = sum(len(v) for v in _cefr['words'].values())
_pa = json.load(io.open(os.path.join(SRC, '音素音频.json'), encoding='utf-8'))

payload = {
    'meta': {'ver': 'v1.17', 'built': date.today().isoformat()},
    'letters': 语音.LETTERS,
    'phonemes': 语音.PHONEMES,
    'phoneme_audio': _pa['audio'],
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
    'clauses': 句子.CLAUSES,
    'modals': 语法.MODALS,
    'patterns': 句子.PATTERNS,
    'preps': 语法.PREPS,
    'conj': 语法.CONJ,
    'confuse': 语法.CONFUSE,
    'prep_colloc': 语法.PREP_COLLOC,
    'basic_verbs': 词法.BASIC_VERBS,
    'agreement': 语法.AGREEMENT,
    'words': 词汇.WORDS,
    'phrases': 短语.PHRASES,
    'levels': 课标.LEVELS,
    'vocab_notes': 课标.VOCAB_NOTES,
    'syllabus': 课标.GRAMMAR_SYLLABUS,
    'zhongkao': 课标.ZHONGKAO,
    'gaokao': 课标.GAOKAO,
    'editions': 课标.EDITION,
    # v0.2 新增
    'pronouns': 词类.PRONOUNS,
    'pronoun_notes': 词类.PRONOUN_NOTES,
    'articles': 词类.ARTICLES,
    'comparison': 词类.COMPARISON,
    'numerals': 词类.NUMERALS,
    'noun_notes': 词类.NOUN_NOTES,
    'sent_parts': 句子.SENT_PARTS,
    'basic_patterns': 句子.BASIC_PATTERNS,
    'sent_struct': 句子.SENT_STRUCT,
    'sent_func': 句子.SENT_FUNC,
    'inversion': 句子.INVERSION,
    'subjunctive': 句子.SUBJUNCTIVE,
    'clause_q': 句式题库.CLAUSE_Q,
    'sent_q': 句式题库.SENT_Q,
    'func_q': 句式题库.FUNC_Q,
    'pattern_q': 句式题库.PATTERN_Q,
    'pattern_opts': 句式题库.PATTERN_OPTS,
    'phrase_notes': 短语.PHRASE_NOTES,
    # v0.3 新增
    'verb_colloc': 搭配.VERB_COLLOC,
    'adj_colloc': 搭配.ADJ_COLLOC,
    'noun_colloc': 搭配.NOUN_COLLOC,
    'clause_prep': 搭配.CLAUSE_PREP,
    'colloc_diff': 搭配.COLLOC_DIFF,
    'convert': 句型转换.CONVERT,
    'convert_types': 句型转换.CONVERT_TYPES,
    'particles': 小品词.PARTICLES,
    'particle_senses': 小品词.PARTICLE_SENSES,
    'particle_notes': 小品词.PARTICLE_NOTES,
    'sense_tags': 介词语义.TAGS,
    # v1.3 模块⑤
    'link_funcs': 连接词.FUNCS,
    'links': 连接词.LINKS,
    'link_diff': 连接词.LINK_DIFF,
    # v1.4 模块⑥
    'roots': 词根.ROOTS,
    'affixes': 词根.AFFIXES,
    'families': 词根.FAMILIES,
    # v1.5 模块⑦
    'fields': 语义场.FIELDS,
    'field_words': 语义场.FIELD_WORDS,
    'antonyms': 语义场.ANTONYMS,
    # v1.6 模块⑧
    'cefr_words': _cefr['words'],
    'cefr_counts': _cefr['meta'].get('level_words', {}),
    'cefr_levels': 国际分级.CEFR_LEVELS,
    'cefr_exams': 国际分级.CEFR_EXAMS,
    'cefr_stage': 国际分级.CEFR_STAGE,
    'cefr_grammar': 国际分级.CEFR_GRAMMAR,
    # v1.7 模块⑨
    'write_intents': 写作表达.INTENTS,
    'write_exprs': 写作表达.EXPRS,
    # v1.16 写作进阶：段落组织 / 写作题型 / 论证衔接
    'slang': 口语俚语.SLANG,
    'slang_note': 口语俚语.SLANG_NOTE,
    'slang_remind': 口语俚语.SLANG_REMIND,
    'para_funcs': 写作进阶.PARA_FUNCS,
    'para_func_note': 写作进阶.PARA_FUNC_NOTE,
    'write_tasks': 写作进阶.WRITE_TASKS,
    'write_specs': 写作进阶.WRITE_SPECS,
    'arg_funcs': 写作进阶.ARG_FUNCS,
    'essay_pat': 写作进阶.ESSAY_PAT,
    # v0.7 新增
    'exams': 竞赛考级.EXAMS,
    'exam_ladder': 竞赛考级.EXAM_LADDER,
    # v0.8 新增
    'word_senses': 词义.SENSES,
    'verb_patterns': 动词结构.VERB_PATTERNS,
    'verb_pattern_types': 动词结构.VERB_PATTERN_TYPES,
}

# v0.7：知识点级别标注（各表行末追加学段：小学 / 初中 / 高中 / 拓展）
_rep = 级别.apply(payload)
payload['meta']['leveled'] = _rep

# v1.2：给 135 条介词义项追加语义标签（第 6 列）
_sem = 介词语义.apply(payload)
payload['meta']['sense_tag_dist'] = _sem

# 分级词库（v0.5）：~1.8 万词，按学习阶段排序；单独序列化以免影响主 payload 的可读性
import json as _json
_sw = _json.load(io.open(os.path.join(SRC, '分级词库紧凑.json'), encoding='utf-8'))
_pu = _json.load(io.open(os.path.join(SRC, 'pep_units.json'), encoding='utf-8'))
payload['stage_meta'] = _sw['meta']
payload['stage_words'] = _sw['rows']
payload['pep_units'] = _pu
# v0.7：教材单元明细（册次 → 单元 → 词）
_tb = _json.load(io.open(os.path.join(SRC, '教材单元.json'), encoding='utf-8'))
payload['textbook'] = _tb['books']
# v1.14：低龄图片识词卡（学前 / 一二年级常见词 + 图标键）
_lp = 低龄图片词.pic_payload()['low_pics']
payload['low_pics'] = _lp
# v1.15：OpenMoji 彩色 SVG 素材（CC BY-SA 4.0，OpenMoji 项目）；只带用到的编码
_ep = json.load(io.open(os.path.join(SRC, 'emoji图片.json'), encoding='utf-8'))
payload['emoji_pics'] = _ep

data_json = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
tpl = io.open(os.path.join(HERE, '模板.html'), encoding='utf-8').read()
assert '/*__DATA__*/' in tpl
html = tpl.replace('/*__DATA__*/', 'const DATA = ' + data_json + ';')
out = os.path.join(HERE, 'index.html')
io.open(out, 'w', encoding='utf-8', newline='\n').write(html)
print('已生成 index.html，%d 字节' % os.path.getsize(out))

stats = {
    'words': len(词汇.WORDS), 'phrases': len(短语.PHRASES),
    'letters': len(语音.LETTERS), 'phonemes': len(语音.PHONEMES), 'phoneme_audio': len(_pa['audio']), 'combos': len(语音.COMBOS),
    'tenses': len(语法.TENSES), 'passive': len(语法.PASSIVE), 'nonfinite': len(语法.NONFINITE),
    'clauses': len(句子.CLAUSES), 'modals': len(语法.MODALS), 'patterns': len(句子.PATTERNS),
    'preps': len(语法.PREPS), 'conj': len(语法.CONJ), 'confuse': len(语法.CONFUSE),
    'pos': len(词法.POS), 'prefix': len(词法.PREFIX), 'suffix': len(词法.SUFFIX),
    'verbs': len(词法.IRREGULAR_VERBS), 'syllabus': len(课标.GRAMMAR_SYLLABUS),
    'sent_parts': len(句子.SENT_PARTS), 'basic_patterns': len(句子.BASIC_PATTERNS),
    'sent_struct': len(句子.SENT_STRUCT), 'sent_func': len(句子.SENT_FUNC),
    'inversion': len(句子.INVERSION), 'subjunctive': len(句子.SUBJUNCTIVE),
    'clause_q': len(句式题库.CLAUSE_Q), 'pattern_q': len(句式题库.PATTERN_Q),
    'phrase_notes': len(短语.PHRASE_NOTES),
    'verb_colloc': len(搭配.VERB_COLLOC), 'verb_coloc_n': sum(len(g[3]) for g in 搭配.VERB_COLLOC),
    'adj_colloc': len(搭配.ADJ_COLLOC), 'noun_colloc': len(搭配.NOUN_COLLOC),
    'clause_prep': len(搭配.CLAUSE_PREP), 'colloc_diff': len(搭配.COLLOC_DIFF),
    'particles': len(小品词.PARTICLES),
    'particle_senses': len(小品词.PARTICLE_SENSES),
    'particle_notes': len(小品词.PARTICLE_NOTES),
    'convert': len(句型转换.CONVERT),
    'stage_words': len(_sw['rows']), 'stage_keys': len(_sw['meta']['stage_keys']), 'pep_units': len(_pu), 'stage_ver': _sw['meta'].get('ver'),
    'textbook_books': len(payload['textbook']), 'exams': len(竞赛考级.EXAMS), 'exam_ladder': len(竞赛考级.EXAM_LADDER),
    'leveled_tables': len(_rep), 'leveled_rows': sum(_rep.values()),
    'sense_words': len(词义.SENSES), 'senses': sum(len(v) for v in 词义.SENSES.values()),
    'verb_patterns': len(动词结构.VERB_PATTERNS), 'verb_pattern_types': len(动词结构.VERB_PATTERN_TYPES),
    'ipa_filled': _sw['meta'].get('ipa_filled'),
    'sense_tags': len(介词语义.TAGS), 'sense_tag_dist': _sem,
    'link_words': len({r[0] for r in 连接词.LINKS}), 'links': len(连接词.LINKS), 'link_funcs': len(连接词.FUNCS), 'link_diff': len(连接词.LINK_DIFF),
    'write_intents': len(写作表达.INTENTS), 'write_exprs': len(写作表达.EXPRS), 'write_formal': {k: sum(1 for r in 写作表达.EXPRS if r[3] == k) for k in ('正式', '中性', '口语')},
    'slang': len(口语俚语.SLANG), 'slang_note': len(口语俚语.SLANG_NOTE),     'para_funcs': len(写作进阶.PARA_FUNCS), 'para_func_note': len(写作进阶.PARA_FUNC_NOTE), 'write_tasks': len(写作进阶.WRITE_TASKS), 'write_specs': len(写作进阶.WRITE_SPECS), 'arg_funcs': len(写作进阶.ARG_FUNCS), 'essay_pat': len(写作进阶.ESSAY_PAT),
    'cefr_words': len(_cefr['words']), 'cefr_entries': _cefr_rows, 'cefr_grammar': len(国际分级.CEFR_GRAMMAR), 'cefr_exams': len(国际分级.CEFR_EXAMS), 'cefr_level_words': _cefr['meta'].get('level_words', {}),
    'semantic_fields': len(语义场.FIELDS), 'field_words': len(语义场.FIELD_WORDS), 'antonym_pairs': len(语义场.ANTONYMS),
    'low_pics': sum(len(g[2]) for g in _lp), 'low_pic_groups': len(_lp), 'emoji_pics': len(_ep),
    'roots': len(词根.ROOTS), 'affixes': len(词根.AFFIXES), 'root_prefix': sum(1 for r in 词根.AFFIXES if r[0] == '前缀'), 'root_suffix': sum(1 for r in 词根.AFFIXES if r[0] == '后缀'), 'families': len(词根.FAMILIES), 'family_nodes': len(_fam_nodes),
}
print(json.dumps(stats, ensure_ascii=False))
