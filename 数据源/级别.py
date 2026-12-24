# -*- coding: utf-8 -*-
"""知识点级别标注（v0.7）：为各知识表的每一行标出「属于哪个学段」（小学 / 初中 / 高中，个别标「拓展」）

口径：按《义务教育英语课程标准（2022）》与《普通高中英语课程标准（2017 年版 2020 年修订）》的
内容要求与常见教材安排，给出该项目**首次系统学习**的学段；跨学段复现的取首次出现学段（多数为初中）。
这是项目整理的参考分级，不是官方逐条分配；个别超纲/了解性内容标「拓展」。

用法：LEVELS[表名] 为与表行一一对应的学段列表（长度不等会报错）；
      嵌套表（搭配条目、短语等）见 ITEM_RULES：按组默认学段，个别条目覆盖。
"""

# 顶层表：payload 键 → 序号对齐的学段列表
LEVELS = {
    # ---- 语法（语法.py）----
    'passive': ['初中','初中','初中','初中','初中','初中','初中','初中','高中'],
    'nonfinite': ['初中','初中','初中','初中','初中','初中','初中','高中','高中','高中'],
    'modals': ['初中','初中','初中','初中','初中','初中','初中','初中','初中','高中'],
    'preps': ['初中'] * 13,
    'conj': ['初中'] * 12 + ['初中'],
    'agreement': ['高中','高中','高中','高中','初中','高中','初中','高中','初中','初中'],
    'confuse': ['初中','初中','初中','初中','初中','初中','初中','初中','初中','初中','初中',
                '初中','初中','初中','高中','高中','初中','初中','高中','初中','初中',
                '高中','初中','初中','高中','高中','初中','高中','高中','高中'],
    # ---- 句子（句子.py）----
    'sent_parts': ['初中'] * 8 + ['高中'],
    'basic_patterns': ['初中'] * 6,
    'sent_struct': ['初中'] * 4,
    'sent_func': ['初中'] * 8,
    'clauses': ['初中','高中','初中','高中','初中','初中','高中',
                '初中','初中','初中','初中','初中','初中','初中','高中','初中'],
    'patterns': ['初中','初中','高中','高中','高中','初中','初中','初中','初中','高中'],
    'inversion': ['高中','高中','初中','高中','高中','高中','高中','高中','高中','高中','初中','高中'],
    'subjunctive': ['高中'] * 14,
    # ---- 词法（词法.py）----
    'pos': ['初中'] * 10,
    'prefix': ['初中'] * 12,
    'suffix': ['初中'] * 17,
    'plural': ['初中'] * 9,
    'formation': ['初中'] * 4,
    # ---- 词类（词类.py）----
    'pronouns': ['小学'] * 8,
    'pronoun_notes': ['初中','初中','初中','初中','初中','初中','高中','初中','初中'],
    'articles': ['小学','小学','初中','初中','初中','初中','初中','初中','高中','初中'],
    'comparison': ['初中'] * 14,
    'numerals': ['小学','小学','初中','高中','小学','初中','初中','初中','初中','初中'],
    'noun_notes': ['初中'] * 10,
    # ---- 搭配（搭配.py）----
    'clause_prep': ['高中','高中','高中','高中','高中','高中','高中','初中','高中','高中','初中',
                    '初中','初中','初中','初中','初中','初中','高中','高中','初中','初中','初中','初中','高中','高中',
                    # v0.8 新增 18 条：介词 + which 定语从句、whatever 类、even if、only if 等
                    '高中','高中','高中','高中','高中','初中','高中','初中','高中','高中','初中','初中','高中','初中','高中','初中','初中','初中'],
    'colloc_diff': ['初中','初中','初中','初中','初中','初中','初中','初中','高中','高中','初中','初中','高中','高中',
                    # v0.8 新增 10 组易混搭配
                    '初中','初中','初中','初中','高中','初中','初中','高中','初中','初中'],
    # ---- 短语（短语.py）----
    'phrase_notes': ['初中','初中','初中','初中','初中','初中','初中','初中','高中','初中',
                     '初中','初中','初中','高中','初中','初中','初中','高中','初中','初中',
                     '初中','初中','初中','初中','高中','高中','初中','初中','高中','初中',
                     '高中','高中','高中','高中','高中','高中','初中','初中'],
    # ---- 小品词（小品词.py）----
    'particle_notes': ['初中'] * 12 + ['高中','高中','初中','高中','初中'],
    # ---- 句型转换（句型转换.py）----
    'convert_types_levels': ['初中','初中','初中','初中','初中','初中','初中','初中','初中','初中'],
}

# 小品词义项（135 条）：按词给逐条学段
PARTICLE_SENSE_LEVELS = {
    'in': ['初中','初中','初中','初中','初中','初中','初中','初中','高中'],
    'on': ['初中','初中','初中','初中','初中','高中','高中','初中'],
    'at': ['初中'] * 7,
    'to': ['初中','初中','初中','高中','高中','高中','初中','高中'],
    'for': ['初中','初中','初中','初中','高中','初中','高中'],
    'with': ['初中','初中','初中','高中','初中','高中','高中'],
    'from': ['初中','初中','初中','初中','初中','高中'],
    'by': ['初中','初中','初中','高中','初中','高中'],
    'as': ['初中','初中','初中','初中','高中','初中'],
    'of': ['初中','初中','初中','初中','高中','高中'],
    'about': ['初中','初中','高中','初中','初中'],
    'into': ['初中','初中','高中','初中'],
    'through': ['初中','初中','高中','初中','高中'],
    'after': ['初中','初中','初中','高中'],
    'around': ['初中','初中','初中','高中'],
    'up': ['初中','初中','初中','高中','高中','初中','初中'],
    'down': ['初中','初中','初中','初中','高中','初中'],
    'out': ['初中','高中','初中','高中','高中','高中'],
    'off': ['初中','初中','初中','高中','初中','高中'],
    'over': ['初中','初中','初中','初中','高中','高中'],
    'back': ['初中'] * 4,
    'away': ['初中'] * 4,
    'along': ['初中','初中'],
    'across': ['初中','初中'],
}

# 小学基础动词（词法.BASIC_VERBS）→ 其余不规则动词标初中
BASIC_VERB_LEVEL = '小学'
OTHER_VERB_LEVEL = '初中'

# 搭配条目（动词 / 形容词 / 名词组内条目）：默认继承所在组的学段；个别条目按中心词覆盖
ITEM_OVERRIDES = {
    # 动词搭配：少量偏高中词的条目单独标高中
    'look into': '高中', 'look on ... as': '高中', 'look to': '高中', 'look through': '高中',
    'take on': '高中', 'take over': '高中', 'take up': '高中', 'take in': '高中', 'take after': '初中',
    'put up with': '高中', 'put forward': '高中', 'put aside': '高中',
    'get over': '高中', 'get across': '高中', 'get through': '高中', 'get by': '高中',
    'give in': '初中', 'give off': '高中', 'give out': '初中', 'give away': '初中', 'give up': '初中',
    'turn out': '高中', 'turn to': '初中', 'turn up': '初中', 'turn down': '初中',
    'come across': '高中', 'come about': '高中', 'come up with': '高中', 'come up': '初中', 'come true': '初中',
    'go through': '高中', 'go over': '初中', 'go off': '高中', 'go ahead': '初中', 'go by': '高中',
    'make up for': '高中', 'make out': '高中', 'make it': '初中',
    'keep up with': '高中', 'keep on': '初中', 'keep off': '初中', 'keep out': '初中',
    'break out': '高中', 'break down': '高中', 'break in': '初中', 'break up': '高中',
    'bring up': '高中', 'bring about': '高中', 'bring in': '高中', 'bring out': '高中',
    'call off': '高中', 'call on': '初中', 'call in': '高中', 'call at': '初中',
    'carry out': '高中', 'carry on': '初中', 'carry away': '初中',
    'set up': '初中', 'set off': '高中', 'set out': '高中', 'set aside': '高中', 'set down': '高中',
    'run out of': '高中', 'run into': '高中', 'run out': '初中',
    'hold on': '初中', 'hold up': '高中', 'hold back': '高中', 'hold out': '高中',
    'stand for': '高中', 'stand out': '高中', 'stand up': '初中',
    'pick up': '初中', 'pick out': '高中',
    'pass on': '初中', 'pass away': '高中', 'pass by': '初中',
    'think of': '初中', 'think about': '初中', 'think over': '初中', 'think up': '高中',
    'work out': '高中', 'work on': '初中', 'work as': '初中',
    'see off': '高中', 'see through': '高中', 'see to': '高中',
    'hear of': '初中', 'hear from': '初中',
    'agree with': '初中', 'agree on': '初中', 'agree to': '初中',
    'pay for': '初中', 'pay off': '高中', 'pay back': '初中',
    'send for': '高中', 'send out': '初中', 'send up': '高中',
    'hand in': '初中', 'hand out': '初中', 'hand over': '高中',
    'fall behind': '高中', 'fall off': '初中', 'fall in love with': '初中', 'fall asleep': '初中',
    'cut down': '高中', 'cut off': '高中', 'cut in': '高中', 'cut out': '高中',
    'let down': '高中', 'let out': '高中', 'let in': '初中',
    'try on': '初中', 'try out': '高中', 'try for': '初中',
    'watch out': '高中', 'watch over': '高中',
    'throw away': '初中', 'throw at': '初中',
    'draw up': '高中', 'draw near': '高中',
    'drop in': '高中', 'drop out': '高中', 'drop off': '初中',
    'fill in': '初中', 'fill out': '初中', 'fill with': '初中',
}

def apply(payload):
    """把学段追加到各表每行末尾（已是最后一列则不动）；返回 dict 供校验。"""
    n_ok = 0
    from collections import Counter
    report = {}
    for key, lv in LEVELS.items():
        if key == 'convert_types_levels':
            continue
        rows = payload.get(key)
        if rows is None:
            raise KeyError('payload 缺表：%s' % key)
        if len(lv) != len(rows):
            raise ValueError('学段数量与表不符：%s 表 %d 行，级别 %d 个' % (key, len(rows), len(lv)))
        for r, l in zip(rows, lv):
            if r[-1] in ('小学', '初中', '高中', '拓展'):
                pass          # 已有学段列（如 tenses / phrases / prep_colloc）
            else:
                r.append(l)
            n_ok += 1
        report[key] = len(rows)
    # 小品词义项
    ps = payload['particle_senses']
    cnt = Counter(r[0] for r in ps)
    pos = Counter()
    for r in ps:
        w = r[0]
        i = pos[w]; pos[w] += 1
        r.append(PARTICLE_SENSE_LEVELS[w][i])
    for w, c in cnt.items():
        if c != len(PARTICLE_SENSE_LEVELS[w]):
            raise ValueError('小品词义项数不符：%s %d vs %d' % (w, c, len(PARTICLE_SENSE_LEVELS[w])))
    # 不规则动词
    basic = set(payload.get('basic_verbs') or [])
    for v in payload['verbs']:
        v.append(BASIC_VERB_LEVEL if v[0] in basic else OTHER_VERB_LEVEL)
    # 嵌套搭配条目：继承组学段 + 个别覆盖（组结构 [中心词, 中文, 学段, [[搭配, 含义, 例句], ...]]）
    for gkey in ('verb_colloc', 'adj_colloc', 'noun_colloc'):
        for g in payload[gkey]:
            glv = g[2]
            for item in g[3]:
                item.append(ITEM_OVERRIDES.get(item[0], glv))
    # 转换题按类型
    ctl = dict(zip(payload['convert_types'], LEVELS['convert_types_levels']))
    for r in payload['convert']:
        r.append(ctl.get(r[1], '初中'))
    return report

if __name__ == '__main__':
    import 语法, 句子, 词法, 词类, 搭配, 小品词, 短语, 句型转换
    payload = {
        'passive': 语法.PASSIVE, 'nonfinite': 语法.NONFINITE, 'modals': 语法.MODALS, 'preps': 语法.PREPS,
        'conj': 语法.CONJ, 'agreement': 语法.AGREEMENT, 'confuse': 语法.CONFUSE,
        'sent_parts': 句子.SENT_PARTS, 'basic_patterns': 句子.BASIC_PATTERNS, 'sent_struct': 句子.SENT_STRUCT,
        'sent_func': 句子.SENT_FUNC, 'clauses': 句子.CLAUSES, 'patterns': 句子.PATTERNS,
        'inversion': 句子.INVERSION, 'subjunctive': 句子.SUBJUNCTIVE,
        'pos': 词法.POS, 'prefix': 词法.PREFIX, 'suffix': 词法.SUFFIX, 'plural': 词法.NOUN_PLURAL,
        'formation': 词法.WORD_FORMATION, 'verbs': 词法.IRREGULAR_VERBS, 'basic_verbs': 词法.BASIC_VERBS,
        'pronouns': 词类.PRONOUNS, 'pronoun_notes': 词类.PRONOUN_NOTES, 'articles': 词类.ARTICLES,
        'comparison': 词类.COMPARISON, 'numerals': 词类.NUMERALS, 'noun_notes': 词类.NOUN_NOTES,
        'clause_prep': 搭配.CLAUSE_PREP, 'colloc_diff': 搭配.COLLOC_DIFF,
        'verb_colloc': 搭配.VERB_COLLOC, 'adj_colloc': 搭配.ADJ_COLLOC, 'noun_colloc': 搭配.NOUN_COLLOC,
        'phrase_notes': 短语.PHRASE_NOTES, 'particle_notes': 小品词.PARTICLE_NOTES,
        'particle_senses': 小品词.PARTICLE_SENSES,
        'convert': 句型转换.CONVERT, 'convert_types': 句型转换.CONVERT_TYPES,
    }
    rep = apply(payload)
    print('已标注表', len(rep), '总计', sum(rep.values()), '行')
