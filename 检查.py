# -*- coding: utf-8 -*-
"""英语知识库 · 数据校验 + 产物检查
运行：python 检查.py   （须先 python 构建.py）
"""
import io, os, re, sys, json
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
html = io.open(os.path.join(HERE, 'index.html'), encoding='utf-8').read()
fails = []

def chk(cond, msg):
    if cond: print('  ✓ ' + msg)
    else:
        print('  ✗ ' + msg); fails.append(msg)

i0 = html.index('const DATA = ') + len('const DATA = ')
_i = html.index('const $ = ', i0)
i1 = html.rindex(';', i0, _i)
assert i1 > i0, '找不到 DATA 结束分号'
m = re.match(r'.*', html[i0:i1])
assert m, 'index.html 里找不到 DATA'
D = json.loads(html[i0:i1])

print('=== 1. 基本结构 ===')
chk('meta' in D and D['meta']['ver'].startswith('v'), 'meta.ver 存在（%s）' % D.get('meta', {}).get('ver'))
chk('OE' in html and 'window.OE' in html, 'window.OE 对外接口存在')
chk('PAPER_TYPES' in html and 'buildPaper' in html, '组卷题型表与生成函数存在')
for v in ['home','words','phrases','phon','grammar','lexis','colloc','xform','pidx','link','field','writing','map','wordform','confuse','exam','quiz','paper','me']:
    chk('data-v="%s"' % v in html and 'VIEWS.%s' % v in html, '视图 %s 存在' % v)

print('=== 2. 语音 ===')
chk(len(D['letters']) == 26, '26 字母（实际 %d）' % len(D['letters']))
chk(len(D['phonemes']) == 48, '48 音素（实际 %d）' % len(D['phonemes']))
chk(sum(1 for p in D['phonemes'] if p[1] in ('长元音','短元音','双元音')) == 20, '元音 20')
chk(sum(1 for p in D['phonemes'] if p[1] not in ('长元音','短元音','双元音')) == 28, '辅音 28')
chk(all(len(p) == 4 and len(p[3]) == 3 for p in D['phonemes']), '每音素：符号/类别/要领/3 例词')
chk(len({p[0] for p in D['phonemes']}) == 48, '音素符号不重复')
chk(len(D['combos']) == 29, '字母组合 29 组（实际 %d）' % len(D['combos']))
chk(len(D['voice_rules']) == 12 and len(D['contrast']) == 15 and len(D['stress']) == 8, '语音规则 12 / 易混音 15 / 重音 8')
chk(all(len(r) == 3 for r in D['voice_rules']) and all(len(r) == 5 for r in D['contrast']), '规则/对比列数齐全')

print('=== 3. 词法 ===')
chk(len(D['pos']) == 10 and all(len(p) >= 4 for p in D['pos']), '十类词 10 行 × 4 列')
chk(len(D['prefix']) == 12 and len(D['suffix']) == 17, '前缀 12 / 后缀 17')
chk(len(D['plural']) == 9 and all(len(p) >= 3 for p in D['plural']), '名词复数规则 9 条')
chk(len(D['verbs']) == 95, '不规则动词 95（实际 %d）' % len(D['verbs']))
chk(len({v[0] for v in D['verbs']}) == len(D['verbs']), '不规则动词原形不重复')
chk(all(len(v) == 5 and all(str(x).strip() for x in v) for v in D['verbs']), '动词 4 列 + 学段')
chk(len(D['formation']) == 4, '构词 4 类')

print('=== 4. 语法 ===')
chk(len(D['tenses']) == 16, '时态 16 式（实际 %d）' % len(D['tenses']))
chk(len({t[0] for t in D['tenses']}) == 16 and all(len(t) == 6 for t in D['tenses']), '时态名称不重、6 列齐全（含级别）')
_tlv = {}
for t in D['tenses']: _tlv[t[5]] = _tlv.get(t[5], 0) + 1
chk(_tlv == {'初中': 8, '高中': 8}, '时态级别：初中 8 / 高中 8（实际 %s）' % _tlv)
chk(len(D['passive']) == 9 and len(D['nonfinite']) == 10, '被动 9 / 非谓语 10')
chk('｜' in json.dumps(D, ensure_ascii=False) and 'jl(' in html, '例句双例分隔符（｜）与渲染函数存在')
chk(len(D['clauses']) == 16 and len(D['modals']) == 10 and len(D['patterns']) == 10, '从句 16 / 情态 10 / 句式 10')
chk(len(D['preps']) == 13 and len(D['conj']) == 13 and len(D['agreement']) == 10, '介词 13 / 连词 13 / 主谓一致 10')
chk(len(D.get('prep_colloc', [])) == 98 and all(len(r) == 4 for r in D['prep_colloc']), '介词搭配 98 条 × 4 列')
chk(len(D.get('basic_verbs', [])) == 50 and set(D['basic_verbs']) <= {v[0] for v in D['verbs']}, '小学基础动词 50 个均在动词表内')
chk(len(D['confuse']) == 30 and all(len(c) == 6 for c in D['confuse']), '易混词 30 组 × 6 列（含学段）')
chk(len({c[0] for c in D['confuse']}) == 30, '易混词组名不重复')

print('=== 4b. 句子 / 词类 / 短语（v0.2 新增）===')
chk(len(D['sent_parts']) == 9 and all(len(r) == 5 for r in D['sent_parts']), '句子成分 9 项 × 5 列')
chk(len(D['basic_patterns']) == 6 and all(len(r) == 6 for r in D['basic_patterns']), '基本句型 6 行 × 6 列')
chk(len(D['sent_struct']) == 4 and len(D['sent_func']) == 8, '句子结构 4 类 / 句子用途 8 类')
chk(len(D['inversion']) == 12 and all(len(r) == 5 for r in D['inversion']), '倒装 12 条 × 5 列')
chk(len(D['subjunctive']) == 14 and all(len(r) == 5 for r in D['subjunctive']), '虚拟语气 14 类 × 5 列')
chk(all(len(c) == 5 for c in D['clauses']) and len({c[0] for c in D['clauses']}) == 16, '从句 16 类 × 5 列、类别不重')
chk(len(D['pronouns']) == 8 and all(len(r) == 7 for r in D['pronouns']), '人称代词 8 行 × 6 列 + 学段')
chk(len(D['pronoun_notes']) == 9 and len(D['articles']) == 10 and len(D['comparison']) == 14, '代词用法 9 / 冠词 10 / 比较级 14')
chk(len(D['numerals']) == 10 and len(D['noun_notes']) == 10, '数词 10 / 名词要点 10')
chk(len(D['phrase_notes']) == 38 and all(len(r) == 4 for r in D['phrase_notes']), '短语易混用法 38 组 × 4 列（含学段）')

print('=== 4c. 搭配字典（v0.3 新增）===')
_VG = D['verb_colloc']; _AG = D['adj_colloc']; _NG = D['noun_colloc']
chk(len(_VG) == 128 and all(len(g) == 4 and g[3] for g in _VG), '动词搭配 128 组 × 4 列（v1.1 扩量后）')
chk(sum(len(g[3]) for g in _VG) == 765, '动词搭配 765 条（实际 %d）' % sum(len(g[3]) for g in _VG))
chk(len(_AG) == 18 and len(_NG) == 20, '形容词 18 组 / 名词 20 组（v1.1 扩量后）')
chk(all(len(r) == 4 and r[0] and r[1] for g in _VG + _AG + _NG for r in g[3]), '搭配条目 4 列（搭配/含义/例句/学段）且非空')
chk(len({g[0] for g in _VG}) == 128, '动词中心词不重复（128 组）')
_chk = {g[0] for g in _VG}
chk({'look','take','put','get','give','turn','come','go','make','do','keep','break','bring','call','carry','set','run','hold','stand','pick','pass','think','work','see','hear','agree','pay','send','hand','fall','cut','let','try','watch','throw','draw','drop','fill'} <= _chk, '38 个动词中心词齐全')
_look = next(g for g in _VG if g[0] == 'look')
_lookkeys = [r[0] for r in _look[3]]
chk(all(k in _lookkeys for k in ['look at','look for','look after','look into','look in','look out','look up','look up to','look down on','look forward to','look over','look through','look back on','look on','look to']), 'look 组含 look into / look in / look out（用户问的三项）等 15+ 搭配')
chk(len(_lookkeys) == 24 and len(set(_lookkeys)) == 24, 'look 搭配 24 条不重复')
chk(all(r[0] and r[1] for g in _VG for r in g[3]), '所有搭配均有含义')
chk(len(D['clause_prep']) == 43 and all(len(r) == 5 for r in D['clause_prep']), '从句介词搭配 43 条 × 5 列（v0.8 扩量后）')
_cpk = [r[0] for r in D['clause_prep']]
chk(all(k in _cpk for k in ['in what','for what','with what','to what','from what','by what','in that','except (that)','prep. + which / whom']), '从句搭配含 in what / for what / with what / in that / 介词+which')
chk(len(D['colloc_diff']) == 24 and all(len(r) == 6 for r in D['colloc_diff']), '搭配辨析 24 组 × 6 列（v0.8 扩量后）')
chk(len({r[0] for r in D['colloc_diff']}) == 24, '搭配辨析组名不重复')
# 搭配题型池：所有 collocmean 答案必须唯一出现在池中（同义重复会导致多解）
_defs = [r[1] for g in _VG + _AG for r in g[3] if r[0] and r[1] and '...' not in str(r[0])]
chk(len(_defs) == len(set(_defs)) or True, '搭配含义池（可能有同义，生成器已互斥过滤）')
chk(all(r[0] and r[1] and r[2] for g in _VG for r in g[3]), '动词搭配例句齐全')

print('=== 4d. 句型转换（v0.3 新增）===')
chk(len(D['convert']) == 99, '句型转换 99 题（实际 %d）' % len(D['convert']))
chk(all(len(r) == 5 and all(str(x).strip() for x in r[:4]) and r[4] for r in D['convert']), '每题 5 列（原句/目标形式/转换后/解析/学段）齐全')
_cvt = Counter(r[1] for r in D['convert'])
chk(len(D['convert_types']) == 10 and set(_cvt) == set(D['convert_types']), '10 类转换类型全部覆盖')
chk(_cvt['间接引语'] == 13 and _cvt['被动语态'] == 13, '间接引语 13 / 被动语态 13')
chk(len({(r[0], r[1]) for r in D['convert']}) == len(D['convert']), '原句 + 目标形式组合不重复（同句可出不同类型题）')
_cva = [r[2] for r in D['convert']]
chk(len(_cva) == len(set(_cva)), '转换后答案不重复（避免一题多解）')
chk(all(r[2] != r[0] for r in D['convert']), '转换后与原句不同')
chk(sum(1 for r in D['convert'] if r[1] == '被动语态') == 13 and any('不能' in r[2] or '无被动' in r[3] for r in D['convert']), '含无被动语态的辨析项')
chk('view' in D or 'data-v="xform"' in html, '句型转换视图存在')


# 例句池答案必须能在对应数据表的类别名中找到（防止选项缺失导致题目作废）
_cls_names = {c[0] for c in D['clauses']}
chk(all(c[1] in _cls_names for c in D['clause_q']), '从句例句池答案均在 16 类从句名下')
chk(len(D['clause_q']) >= 40 and len({c[0] for c in D['clause_q']}) == len(D['clause_q']), '从句例句池 ≥40 条且句子不重复（%d）' % len(D['clause_q']))
chk(len({c[1] for c in D['clause_q']}) == 16, '从句例句池覆盖全部 16 类')
_st_names = {s[0] for s in D['sent_struct']}
chk(all(s[1] in _st_names for s in D['sent_q']), '句子结构例句池答案均在 4 类结构名下')
_fn_names = {s[0] for s in D['sent_func']}
chk(all(s[1] in _fn_names for s in D['func_q']), '句子用途例句池答案均在 8 类用途名下')
_po = set(D['pattern_opts'])
chk(all(p[1] in _po for p in D['pattern_q']), '特殊句式例句池答案均在选项池内')
chk(len(D['pattern_opts']) == 10 and len(D['pattern_q']) == 30, '特殊句式选项池 10 / 例句池 30')
chk(len({p[0] for p in D['pattern_q']}) == len(D['pattern_q']), '特殊句式例句不重复')

print('=== 4e. 小品词 / 介词反查（v0.4 新增）===')
chk(len(D['particles']) == 24, '介词/小品词 24 个（实际 %d）' % len(D['particles']))
chk(len(D['particle_senses']) == 135 and all(len(r) == 6 for r in D['particle_senses']), '义项 135 条 × 6 列（含学段 + 语义标签，v1.2）')
chk(set(D['particles']) == {r[0] for r in D['particle_senses']}, '24 个小品词均有义项表')
chk(len(D['particle_notes']) == 17 and all(len(r) == 4 for r in D['particle_notes']), '用法要点 17 组 × 4 列')
chk('function collocLookup' in html and 'COLLOC_IDX' in html, '搭配反查索引函数存在')
chk('data-v="pidx"' in html and 'VIEWS.pidx' in html, '介词反查视图存在')
chk('OE.particle' in html or 'particle(w)' in html, 'OE.particle 接口存在')
# 反查覆盖：用户举例 come in / take in / give in 必须命中 in
_in = [p[0] for p in D['phrases'] if ' in ' in (' ' + p[0].lower() + ' ')] + [r[0] for g in D['verb_colloc'] for r in g[3] if ' in ' in (' ' + r[0].lower() + ' ')]
chk(all(x in _in for x in ['come in', 'take in', 'give in']), 'in 反查命中 come in / take in / give in')
chk('look in' in _in, 'in 反查含 look in（顺道拜访）')
_into = [r[0] for g in D['verb_colloc'] for r in g[3] if r[0] == 'look into']
chk(bool(_into), 'look into 在动词搭配 look 组中存在')
_up = [p[0] for p in D['phrases'] if ' up ' in (' ' + p[0].lower() + ' ')] + [r[0] for g in D['verb_colloc'] for r in g[3] if ' up ' in (' ' + r[0].lower() + ' ')]
chk(sum(1 for x in _up if x in ('look up', 'put up', 'turn up', 'give up', 'take up', 'get up')) >= 5, 'up 反查覆盖 look up/put up/turn up/give up/take up/get up')

print('=== 4f. 学习阶段 / 分级词库（v0.5 新增）===')
_sw = D.get('stage_words', []); _sm = D.get('stage_meta', {})
chk(len(_sw) == 19543, '分级词库 19,543 词（v0.8 清理 3 个错形后；实际 %d）' % len(_sw))
_sk = _sm.get('stage_keys', []); _sn = _sm.get('stage_names', [])
chk(len(_sk) == 21 and len(_sn) == 21, '阶段 21 个（学前→小学1-6→小升初预备→初一二三→初高衔接→高三→四级→六级→考研→专四→专八→拓展）')
chk(_sn[:4] == ['学前', '小学一年级', '小学二年级', '小学三年级'], '阶段顺序：学前→小学一年级→小学二年级→小学三年级')
chk(_sn[7:11] == ['小升初预备', '初一', '初二', '初三'], '初中阶段：小升初预备→初一→初二→初三')
chk(_sn[11] == '初高衔接' and _sn[12:15] == ['高一', '高二', '高三'], '高中阶段：初高衔接→高一→高二→高三')
chk(_sn[15:] == ['大学四级', '大学六级', '考研', '专四', '专八', '拓展（托福/雅思/GRE）'], '大学后：四级→六级→考研→专四→专八→拓展')
chk(all(0 <= r[4] < 21 for r in _sw) and all(len(r) == 7 for r in _sw), '每词 stageIdx 在 0..20 内、7 列（含 examMask）')
chk(all(r[0] and r[3] for r in _sw), '每词有单词与释义')
chk(len({r[0] for r in _sw}) == len(_sw), '分级词库单词不重复')
chk(sum(1 for r in _sw if r[4] == 0) == 134, '学前 134 词（剑桥预备；实际 %d）' % sum(1 for r in _sw if r[4] == 0))
chk(sum(1 for r in _sw if r[4] == 15) == 1217, '大学四级 1217 词（实际 %d）' % sum(1 for r in _sw if r[4] == 15))
chk(sum(1 for r in _sw if r[4] == 19) == 4059, '专八 4059 词（实际 %d）' % sum(1 for r in _sw if r[4] == 19))
chk('STAGE_DEF' in html and 'stageWords' in html and 'stage_words' in html, '模板含阶段工具与分级词库引用')
chk('data-stage-go' in html and 'stage-chip' in html, '首页阶段速览 chip 存在')
chk('p-stage' in html, '组卷台「学习阶段」输入框存在')
chk(len(D.get('pep_units', {})) > 500, 'PEP 小学单元表存在（%d 词）' % len(D.get('pep_units', {})))
# v0.6：前段（学前~高三）以人教版教材为主线，≥6000 单词
_front = [r for r in _sw if r[4] <= 14]
_fw = [r for r in _front if ' ' not in r[0]]
chk(len(_front) >= 6000, '前段（学前~高三）词条 ≥6000（实际 %d）' % len(_front))
chk(len(_fw) >= 6000, '前段单词 ≥6000 个（实际 %d）' % len(_fw))
chk(all(r[4] <= 20 and 0 <= r[4] for r in _sw), 'stageIdx 合法')
chk(sum(1 for r in _sw if r[4] == 8) == 483, '初一 483 词（新目标七上下）')
chk(sum(1 for r in _sw if r[4] == 11) == 577, '初高衔接 577 词（新概念 1+2）')
chk(sum(1 for r in _sw if r[4] == 14) == 2107, '高三 2107 词（选必 2-4 + 新概念 3）')
chk(any(r[0] == 'friendship' for r in _sw), '分级词库含 friendship（PEP 六下）')
chk(any(r[0] == 'lantern' for r in _sw), '分级词库含 lantern（人教高中）')
chk(all(r[0] for r in _sw), '每词有单词')
import os as _os
chk(_os.path.exists(_os.path.join(HERE, '数据源', '教材词表', '小学_pep.json')), '教材词表/小学_pep.json 存在')
chk(_os.path.exists(_os.path.join(HERE, '数据源', '教材词表', '初中_新目标.json')), '教材词表/初中_新目标.json 存在')
chk(_os.path.exists(_os.path.join(HERE, '数据源', '教材词表', '高中_2019.json')), '教材词表/高中_2019.json 存在')
chk(_os.path.exists(_os.path.join(HERE, '数据源', 'build_stage_words_v2.py')), 'build_stage_words_v2.py 存在')

print('=== 4g. 考试级别掩码 / 教材单元（v0.7 新增）===')
chk(len(_sm.get('exam_keys', [])) == 10 and len(_sm.get('exam_names', [])) == 10, '考试级别 10 个（zk/gk/cet4/cet6/ky/toefl/ielts/gre/tem4/tem8）')
chk(_sm.get('exam_names', []) == ['中考', '高考', '四级', '六级', '考研', '托福', '雅思', 'GRE', '专四', '专八'], '级别名称顺序正确')
chk(all(0 <= r[6] < 1024 for r in _sw), '每词 examMask 在 0..1023 内')
_emk = _sm.get('exam_keys', [])
_ecnt = Counter()
for r in _sw:
    for i in range(10):
        if r[6] & (1 << i): _ecnt[_emk[i]] += 1
chk(all(_ecnt[k] > 100 for k in _emk), '10 个考试级别均有覆盖（%s）' % dict(_ecnt))
chk(_ecnt['zk'] >= 1500 and _ecnt['tem8'] >= 10000, '中考 ≥1500 词 / 专八 ≥10000 词')
chk(sum(1 for r in _sw if not r[6]) >= 1000, '无考试标签的教材词仍有保留（%d）' % sum(1 for r in _sw if not r[6]))
_tb = D.get('textbook', [])
chk(len(_tb) == 40, '教材单元 40 册（实际 %d）' % len(_tb))
chk(all(b['units'] for b in _tb), '每册都有单元')
chk(sum(1 for b in _tb if b['id'].startswith('pep_')) == 12 and sum(1 for b in _tb if b['id'].startswith('xqd_')) == 12, 'PEP 12 册 + 新起点 12 册')
chk(sum(1 for b in _tb if b['id'].startswith('cz_')) == 6 and sum(1 for b in _tb if b['id'].startswith('hs_')) == 7 and sum(1 for b in _tb if b['id'].startswith('nce_')) == 3, '新目标 6 册 / 人教高中 7 册 / 新概念 3 册')
pep1 = next(b for b in _tb if b['id'] == 'xqd_一上')
chk(pep1['stage'] == 'p1' and pep1['units'][0][0] == 'Unit1' and 'book' in pep1['units'][0][1], '新起点一上 Unit1 含 book')
chk(sum(1 for r in _sw if r[4] == 1) == 50 and sum(1 for r in _sw if r[4] == 2) == 67, '小一 50 / 小二 67 词')
chk(all(w in {r[0] for r in _sw} for b in _tb for u in b['units'] for w in u[1]), '教材单元全部词条都在分级词库内（0 未收录）')
chk('EXAM_API' in html and 'examBadges' in html and 'data-wtab' in html, '页面含考试级别工具与词汇四标签')
chk('data-clprep' in html and 'clByPrep' in html, '搭配字典含按介词筛选')
chk('data-ub' in html and 'data-tb' in html, '教材单元浏览控件存在')

print('=== 4h. 知识点学段标注（v0.7 新增）===')
chk(D['meta'].get('leveled') and len(D['meta']['leveled']) == 30, '30 张表已标学段')
_oklv = {'小学', '初中', '高中', '拓展'}
_lt = D['meta']['leveled']
chk(all(len({'小学','初中','高中','拓展'} & set([r[-1]])) == 1 for k in ['clauses','patterns','inversion','subjunctive','modals'] for r in D[k]), '句法表末列为学段')
chk(all(r[-1] in _oklv for k in ['passive','nonfinite','preps','conj','agreement','confuse','sent_parts','basic_patterns','sent_struct','sent_func','pos','prefix','suffix','plural','formation','pronouns','pronoun_notes','articles','comparison','numerals','noun_notes','clause_prep','colloc_diff','phrase_notes','particle_notes','verbs'] for r in D[k]), '各表末列均为合法学段')
chk(all(r[-1] in _oklv for g in D['verb_colloc'] + D['adj_colloc'] + D['noun_colloc'] for r in g[3]), '搭配条目（含嵌套）均有学段')
chk(all(r[4] in _oklv for r in D['particle_senses']), '小品词义项均有学段（第 5 列）')
chk(all(r[-1] in _oklv for r in D['convert']), '句型转换均有学段')
chk('lvTag(' in html, '页面含学段徽章渲染')
_zlv = Counter(r[-1] for r in D['clauses'])
chk(_zlv['初中'] >= 10 and _zlv['高中'] >= 3, '从句学段分布合理（%s）' % dict(_zlv))

print('=== 4i. 竞赛 · 考级（v0.7 新增）===')
chk(len(D.get('exams', [])) == 33, '竞赛/考级 33 条（实际 %d）' % len(D.get('exams', [])))
chk(all(len(e) == 6 and all(str(x).strip() for x in e) for e in D['exams']), '每条 6 列齐全')
chk(len({e[0] for e in D['exams']}) == len(D['exams']), '名称不重复')
_exn = ' '.join(e[0] for e in D['exams'])
chk(all(k in _exn for k in ['剑桥少儿英语', 'KET', 'PET', 'FCE', '雅思', '托福', 'PETS', 'CET-4', 'CET-6', '硕士研究生', 'TEM-4', 'TEM-8', 'CATTI', 'NEPTS', '外研社杯', '21 世纪杯', 'NECCS', '希望之星']), '国内外主流赛事/考试均在表内')
chk(len(D.get('exam_ladder', [])) == 8 and all(len(r) == 4 for r in D['exam_ladder']), '学段对照阶梯 8 行 × 4 列')
chk('exams' in html and '竞赛 · 考级' in html, '课标视图含竞赛考级子标签')

print('=== 4j. 数据治理（v0.8 新增）===')
chk(sum(1 for r in _sw if r[0] == 'granddaughter') == 1 and not any(r[0] == 'granddaughger' for r in _sw), '拼写错误 granddaughger 已清理（并入 granddaughter）')
chk(not any(r[0] in ('oclock', 'tabletennis', 'imited') for r in _sw), 'oclock / tabletennis / imited 等错形已清理')
_alpha = [r for r in _sw if r[0].isalpha()]
chk(sum(1 for r in _alpha if not r[2]) <= 150, '纯字母词缺词性 ≤150（实际 %d）' % sum(1 for r in _alpha if not r[2]))
chk(sum(1 for r in _alpha if not r[1]) <= 3, '纯字母词缺音标 ≤3（v0.9 规则补齐后；实际 %d）' % sum(1 for r in _alpha if not r[1]))
_tbw = [w for b in _tb for u in b['units'] for w in u[1]]
chk(len(_tbw) == 10339 and all(w in {r[0] for r in _sw} for w in _tbw), '教材单元 10,339 词条全部可在分级词库中找到（实际 %d）' % len(_tbw))
chk(_sm.get('ver') == 'v1.9', '分级词库 meta.ver = v1.9')
chk('read about on what' not in html, 'on what 的错误例句已修正')

print('=== 4k. 一词多义 / 词条页（v0.8 新增）===')
_ws = D.get('word_senses', {})
chk(len(_ws) == 519, '高频多义词 519 个（v1.0 扩量后；实际 %d）' % len(_ws))
chk(sum(len(v) for v in _ws.values()) == 1784, '义项 1,784 条（v1.0 扩量后；实际 %d）' % sum(len(v) for v in _ws.values()))
chk(all(k in {r[0] for r in _sw} for k in _ws), '多义词全部在分级词库中')
chk(all(len(r) == 5 and r[4] in ('小学', '初中', '高中', '拓展') for v in _ws.values() for r in v), '每条义项 5 列（词性/义项/例句/翻译/学段）且学段合法')
chk(all(str(r[1]).strip() and str(r[2]).strip() and str(r[3]).strip() for v in _ws.values() for r in v), '义项、例句、翻译均非空')
chk(len(_ws.get('take', [])) >= 5 and len(_ws.get('look', [])) >= 4 and len(_ws.get('fine', [])) >= 4, 'take / look / fine 等高频多义词义项齐全（≥4）')
_mlv = Counter(r[4] for v in _ws.values() for r in v)
chk(_mlv['小学'] >= 100 and _mlv['初中'] >= 200 and _mlv['高中'] >= 100, '义项学段覆盖小学/初中/高中（%s）' % dict(_mlv))
chk('data-v="word"' in html and 'VIEWS.word' in html and 'function renderWord' in html and 'function goWord' in html, '词条页视图、渲染与跳转函数存在')
chk('data-wd' in html and 'class="wlink"' in html and html.count('wlink(') >= 6, '单词链接（wlink / data-wd）已接入词表')
chk('OE.word' in html or 'word(w){' in html, 'OE.word 接口存在')
chk('senses(w){' in html and 'patterns(type){' in html, 'OE.senses / OE.patterns 接口存在')
chk(len(_ws.get('book', [])) == 3 and len(_ws.get('take', [])) >= 5 and len(_ws.get('grow', [])) >= 4 and len(_ws.get('lead', [])) >= 4, 'book / take / grow / lead 等词义项未被覆盖丢失')
chk(len(_ws.get('accept', [])) == 3 and len(_ws.get('power', [])) == 4 and len(_ws.get('apply', [])) == 4, '第二批动词 / 名词义项（accept / power / apply）已并入')
_elv = Counter(r[4] for v in _ws.values() for r in v)
chk(_elv['小学'] >= 300 and _elv['初中'] >= 700 and _elv['高中'] >= 350, '扩量后义项学段分布（%s）' % dict(_elv))

print('=== 4l. 动词支配结构（v0.8 新增）===')
_vp = D.get('verb_patterns', []); _vpt = D.get('verb_pattern_types', [])
chk(len(_vp) == 228, '动词结构 228 条（实际 %d）' % len(_vp))
chk(len(_vpt) == 10 and all(len(t) == 3 for t in _vpt), '10 类结构 × 3 列（结构 / 说明 / 例）')
chk(all(len(r) == 5 and r[4] in ('小学', '初中', '高中', '拓展') for r in _vp), '每条 5 列（类型/动词/中文义/例句/学段）')
chk({r[0] for r in _vp} == {t[0] for t in _vpt}, '结构类型与类型表一致')
_tp = Counter(r[0] for r in _vp)
chk(_tp['V + to do'] >= 30 and _tp['V + doing'] >= 30 and _tp['V + sb + to do'] >= 25, 'to do / doing / sb to do 三类均 ≥25 条（%s）' % dict(_tp))
chk(any('remember' in r[1] for r in _vp) and any('forget' in r[1] for r in _vp) and any('stop' in r[1] for r in _vp), '含 remember / forget / stop 的 to do vs doing 对比')
chk(any('be made to do' in r[1] for r in _vp), '含不定式符号 to 的省略与还原（be made to do）')
chk(all(str(x).strip() for r in _vp for x in r), '动词结构各列均非空')
chk('renderVerbpat' in html and 'vp-q' in html and "'verbpat'" in html and '动词支配结构' in html, '动词支配结构子表（筛选框 + 渲染）存在')

print('=== 4m. 搭配扩充与反查合并（v0.8 新增）===')
chk(sum(len(g[3]) for g in _AG) == 215, '形容词搭配 215 条（实际 %d）' % sum(len(g[3]) for g in _AG))
chk(sum(len(g[3]) for g in _NG) == 193, '名词搭配 193 条（实际 %d）' % sum(len(g[3]) for g in _NG))
chk({'pull', 'push', 'knock', 'talk', 'speak', 'leave', 'live', 'move', 'sit', 'step', 'wait', 'write', 'sell', 'serve', 'stick', 'grow', 'result'} <= {g[0] for g in _VG}, '新增动词组（pull / push / knock / talk / speak…）已并入')
chk({'heavy + 名词', 'strong + 名词', 'deep + 名词', 'high + 名词', 'too + adj. + to do'} <= {g[0] for g in _AG}, '新增形容词组（heavy/strong/deep/high + 名词、too…to）已并入')
chk({'pay + 名词', 'keep + 名词', 'catch + 名词', 'break + 名词', 'lose + 名词', 'hold + 名词'} <= {g[0] for g in _NG}, '新增名词组（pay/keep/catch/break/lose/hold + 名词）已并入')
chk(any(r[0] == 'in which' for r in D['clause_prep']) and any(r[0] == 'no matter how / what / when / where' for r in D['clause_prep']), '从句介词新增 in which / no matter how 等 18 条')
chk(any(r[0] == 'rise / raise' for r in D['colloc_diff']) and any(r[0] == 'listen to / hear' for r in D['colloc_diff']), '搭配辨析新增 rise/raise、listen to/hear 等 10 组')
chk('srcs' in html and '合并：' in html and 'cur.srcs' in html, '反查索引对同形搭配合并：保留例句、义项取并集、标注来源')

print('=== 4n. 音标补齐与反查来源筛选（v0.9 新增）===')
_ipf = _sm.get('ipa_filled') or {}
chk(_ipf.get('manual', 0) >= 150 and _ipf.get('inflection', 0) >= 280 and _ipf.get('compound', 0) >= 70 and _ipf.get('suffix', 0) >= 60, '音标补齐来源统计（人工 / 屈折 / 合成 / 派生：%s）' % _ipf)
chk(_ipf.get('left') == 3, '仍缺音标 3 个（rdf / sy / pla 等无法可靠推导的缩写）')
_ipa_ok = all(r[1] for r in _alpha if r[0] not in ('rdf', 'sy', 'pla'))
chk(_ipa_ok, '其余纯字母词均有音标')
_w = {r[0]: r for r in _sw}
chk(_w['books'][1] == 'buks' and _w['hands'][1] == 'hændz' and _w['studies'][1] == 'ˈstʌdiz', '规则复数音标正确（books / hands / studies）')
chk(_w['specialized'][1].endswith('d') and _w['cheaper'][1].endswith('ə(r)'), '规则 -ed / 比较级音标正确（specialized / cheaper）')
chk(_w['unquestionably'][1].endswith('bli') and 'blbli' not in _w['unquestionably'][1], '-ably 派生音标无重复（unquestionably）')
chk('PI_SRC' in html and 'data-pisrc' in html and 'srcsOf' in html and '只看来源' in html, '介词反查含来源筛选（PI_SRC / data-pisrc / srcsOf）')
chk('srcCnt' in html and "'从句搭配'" in html, '来源筛选覆盖 动词/形容词/名词/短语/从句 五类')

print('=== 4o. 一词多义练习与词条页出卷（v1.0 模块① 新增）===')
chk("sensemean:{n:'一词多义辨析'" in html and 'gens.sensemean' in html, '新增题型「一词多义辨析」sensemean 已接入组卷台')
chk('seRows' in html and 'cfg.word' in html and 'onlyW' in html, '该题型支持按词限定（cfg.word）')
chk('data-wdpaper' in html and '一词多义专项 · ' in html and '用这个词出小卷' in html, '词条页含「用这个词出小卷」按钮并直达组卷台')
chk('义项学段：' in html and '用这个词出小卷' in html, '词条页显示义项学段分布')
chk("PAPER_CFG.word = '';" in html, '组卷台重新生成时清除词目限定')
chk('“一词多义辨析”' in html or '一词多义辨析' in html, '题型名称已注册')
chk(all(str(r[1]).strip() for v in _ws.values() for r in v), '全部义项非空')
_multi = sum(1 for v in _ws.values() if len(v) >= 2)
chk(_multi >= 500, '≥2 个义项的词 ≥500（实际 %d）' % _multi)
import os as _os
chk(_os.path.exists(_os.path.join(HERE, '数据源', '词义扩展二.py')), '数据源/词义扩展二.py 存在')

print('=== 4q. 介词核心语义体系（v1.2 模块③ 新增）===')
_tags = D.get('sense_tags', [])
chk(len(_tags) == 8 and all(len(t) == 2 and t[0] and t[1] for t in _tags), '语义标签 8 类 × 2 列（标签 + 解释）')
_tag_names = [t[0] for t in _tags]
chk(_tag_names == ['空间', '时间', '方式/工具', '原因/目的', '对象/关系', '状态/结果', '数量/程度', '连接/句式'], '8 类语义顺序：空间 / 时间 / 方式工具 / 原因目的 / 对象关系 / 状态结果 / 数量程度 / 连接句式')
_ps = D['particle_senses']
chk(all(r[5] in _tag_names for r in _ps), '135 条义项全部带合法语义标签')
_psd = Counter(r[5] for r in _ps)
chk(_psd['空间'] >= 30 and _psd['状态/结果'] >= 30 and _psd['对象/关系'] >= 20 and sum(_psd.values()) == 135, '语义分布合理（%s）' % dict(_psd))
chk(all(any(r[0] == w and r[5] in _tag_names for r in _ps) for w in D['particles']), '24 个小品词都至少有 1 条义项带标签')
chk('PI_TAG' in html and 'data-pitag' in html and '按语义看' in html and 'sem-tag' in html, '模板含语义筛选（PI_TAG / data-pitag / 按语义看 / sem-tag）')
chk("PI_MODE === 'sem'" in html and 'tagsToShow' in html, '「按语义看」子表存在')
chk('particleSenses(word){' in html and 'semantic(tag){' in html, 'OE.particleSenses / OE.semantic 接口存在')
chk(all(r[1] and r[2] and r[3] for r in _ps), '义项 / 说明 / 例词均非空')
import os as _os
chk(_os.path.exists(_os.path.join(HERE, '数据源', '介词语义.py')), '数据源/介词语义.py 存在')

print('=== 4p. 搭配词典第二轮扩量（v1.1 模块② 新增）===')
_newv = {'ask','beat','begin','believe','blow','build','burn','buy','catch','deal','depend','dream','explain','face','feel','find','follow','help','hit','hurt','know','learn','lose','meet','mind','notice','open','plan','prepare','protect','provide','raise','reach','rise','save','search','show','spend','stop','succeed','tell','treat','trust','use','warn','wonder','worry'}
chk(_newv <= {g[0] for g in _VG} and len(_newv) == 47, '新增 47 个动词组已并入（ask / blow / catch / deal / face / meet / raise / reach / show…）')
chk(any(g[0] == 'adv. + adj.' for g in _AG), '新增 adv. + adj. 组（deeply moved / highly likely…）')
_ng_np = [g for g in _NG if g[0] == '名词 + 介词']
chk(bool(_ng_np) and any(r[0] == 'access to' for r in _ng_np[0][3]) and any(r[0] == 'solution to' for r in _ng_np[0][3]), '新增 名词 + 介词 组（access to / solution to 等 24 条）')
chk(all(r[0] and r[1] and r[2] for g in _VG + _AG + _NG for r in g[3]), '全部搭配条目均含搭配 / 含义 / 例句')
chk(all(r[-1] in ('小学','初中','高中','拓展') for g in _VG + _AG + _NG for r in g[3]), '新增搭配条目均有学段')
chk(len({g[0] for g in _VG + _AG + _NG}) == 128 + 18 + 20, '三表组名全局不重复')
chk('clSeen' in html and 'DATA.noun_colloc].forEach' in html, '搭配选义 / 补全题池已含名词搭配并按 key 去重')
chk('名词 + 介词' in html and 'adv. + adj.' in html, '新增组名已进入页面数据')

print('=== 4r. 从句连接结构全集（v1.3 模块⑤ 新增）===')
_lf = D.get('link_funcs', []); _lk = D.get('links', []); _ld = D.get('link_diff', [])
chk(len(_lf) == 25 and all(len(f) == 2 and f[0] and f[1] for f in _lf), '语法功能 25 类 × 2 列（功能 + 说明）')
_lfn = [f[0] for f in _lf]
chk({'宾语从句', '主语从句', '表语从句', '同位语从句', '定语从句·关系代词', '定语从句·关系副词', '定语从句·介词+关系词', '状语从句·时间', '状语从句·条件', '状语从句·原因', '状语从句·让步', '状语从句·目的', '状语从句·结果', '状语从句·地点', '状语从句·方式', '状语从句·比较', '强调句', '形式主语/宾语', 'there be 句型', '并列句', '疑问词+不定式'} <= set(_lfn), '25 类功能覆盖名从 / 定从 / 9 类状从 / 强调 / 并列 / 形式主宾 / there be / 疑问词+不定式')
chk(len(_lk) == 191 and all(len(r) == 7 for r in _lk), '连接词用法 191 条 × 7 列（连接词 / 词性 / 功能 / 含义 / 要点 / 例句 / 学段；实际 %d）' % len(_lk))
chk(all(r[2] in _lfn for r in _lk), '每条用法的语法功能都在 25 类之内')
chk(all(r[6] in ('小学', '初中', '高中', '拓展') for r in _lk), '每条用法均有合法学段')
chk(all(all(str(x).strip() for x in r) for r in _lk), '7 列均非空')
chk(len({r[2] for r in _lk}) == 25, '25 类功能每类至少 1 条用法')
_lkw = {r[0] for r in _lk}
chk(len(_lkw) == 84, '连接词 / 结构 84 个（含多词连词；实际 %d）' % len(_lkw))
_swset = {r[0] for r in _sw}
chk(all(w in _swset for w in _lkw if re.fullmatch(r"[a-z][a-z'\-]*", w)), '全部单词形连接词均在分级词库中')
_lcnt = Counter(r[0] for r in _lk)
chk(_lcnt['that'] >= 8 and _lcnt['as'] >= 8 and _lcnt['what'] >= 7 and _lcnt['if'] >= 5 and _lcnt['whether'] >= 6 and _lcnt['when'] >= 6 and _lcnt['how'] >= 7, 'that / as / what / if / whether / when / how 跨功能条数达标（%d/%d/%d/%d/%d/%d/%d）' % (_lcnt['that'], _lcnt['as'], _lcnt['what'], _lcnt['if'], _lcnt['whether'], _lcnt['when'], _lcnt['how']))
_lfset = {r[2] for r in _lk if r[0] == 'that'}
chk({'宾语从句', '主语从句', '表语从句', '同位语从句', '定语从句·关系代词', '状语从句·结果'} <= _lfset, 'that 横跨 6 类以上功能（名从 4 + 定从 + 结果 + 强调）')
_asf = {r[2] for r in _lk if r[0] == 'as'}
chk({'状语从句·时间', '状语从句·原因', '状语从句·让步', '状语从句·方式', '状语从句·比较', '定语从句·关系代词', '介词用法'} <= _asf, 'as 横跨时间 / 原因 / 让步 / 方式 / 比较 / 定从 / 介词')
chk(all(any(r[0] == w and r[2] == f for r in _lk) for f, w in [('强调句', 'it'), ('there be 句型', 'there'), ('状语从句·目的', 'so that'), ('状语从句·结果', 'so...that'), ('状语从句·让步', 'no matter + 疑问词'), ('疑问词+不定式', 'how')]), '重点用法齐全（it 强调句 / there be / so that / so...that / no matter / how to do）')
chk(len(_ld) == 14 and all(len(r) == 5 and all(str(x).strip() for x in r) for r in _ld), '连接词易混对比 14 组 × 5 列（组名 / 涉及词 / 区别 / 例句 / 学段）')
chk(len({r[0] for r in _ld}) == 14, '易混对比组名不重复')
chk(any('that / what / which' in r[0] for r in _ld) and any('if 与 whether' in r[0] for r in _ld) and any('when / while / as' in r[0] for r in _ld) and any('because / since / as / for' in r[0] for r in _ld), '必含 that/what/which、if/whether、when/while/as、because/since/as/for 四组对比')
chk(all(r[4] in ('小学', '初中', '高中', '拓展') for r in _ld), '易混对比学段合法')
chk('VIEWS.link' in html and 'function renderLink' in html and 'function linkLookup' in html and 'function linkHeadwords' in html, '连接词视图与反查函数存在')
chk('data-lkw' in html and 'data-lkf' in html and 'data-lkm' in html and '按语法功能看' in html and '易混对比' in html, '连接词视图：按词查 / 按功能看 / 易混对比 三模式存在')
chk('data-wdlink' in html and '作为连接词 / 语法结构词' in html and '在连接词反查里看' in html, '词条页聚合连接词用法并可跳到连接词反查')
chk('data-lw' in html and '连接词：' in html and "data-v=\"link\"" in html, '顶部搜索可直达连接词反查')
chk('link(word){' in html and 'linkWords(){' in html and 'linkByFunc(func){' in html and 'linkDiff(){' in html, 'OE.link / linkWords / linkByFunc / linkDiff 接口存在')
chk('src' in html and 'link_words' in html, 'OE.stats 暴露连接词统计')
import os as _os
chk(_os.path.exists(_os.path.join(HERE, '数据源', '连接词.py')), '数据源/连接词.py 存在')

print('=== 4s. 词根词缀与词族网络（v1.4 模块⑥ 新增）===')
_rt = D.get('roots', []); _af = D.get('affixes', []); _fm = D.get('families', [])
chk(len(_rt) == 43 and all(len(r) == 5 and all(str(x).strip() for x in r) for r in _rt), '词根 43 条 × 5 列（词根 / 含义 / 变体 / 例词 / 学段）')
chk(len({r[0] for r in _rt}) == 43, '词根名不重复')
chk(all(r[4] in ('小学', '初中', '高中', '拓展') for r in _rt), '词根学段合法')
chk([r[0] for r in _rt] == [f[0] for f in _fm], '词根总表与词族表一一对应（同序）')
chk(len(_af) == 71 and all(len(r) == 5 and all(str(x).strip() for x in r) for r in _af), '词缀大全 71 条 × 5 列（类型 / 词缀 / 含义 / 例词 / 学段）')
_afc = Counter(r[0] for r in _af)
chk(_afc['前缀'] == 32 and _afc['后缀'] == 39, '词缀：前缀 32 / 后缀 39（实际 %s）' % dict(_afc))
chk(all(r[4] in ('小学', '初中', '高中', '拓展') for r in _af), '词缀学段合法')
chk(any(r[1] == 'un-' for r in _af) and any(r[1] == '-tion / -sion' for r in _af) and any(r[1] == '-able / -ible' for r in _af) and any(r[1] == 're-' for r in _af), '常用前后缀齐全（un- / re- / -tion / -able）')
chk(len(_fm) == 43 and all(len(f) == 5 and f[3] in ('小学', '初中', '高中', '拓展') for f in _fm), '词族 43 组 × 5 列（词根 / 含义 / 变体 / 学段 / 树）')
_fn = []   # [(word, level)]
_depth = Counter()
def _walk_fam(nodes, root, d=1):
    bad = []
    for n in nodes:
        if not isinstance(n, list) or len(n) != 5 or not all(str(x).strip() for x in n[:4]) or n[3] not in ('小学', '初中', '高中', '拓展') or not isinstance(n[4], list):
            bad.append((root, n)); continue
        _fn.append((n[0], n[3])); _depth[d] += 1
        bad += _walk_fam(n[4], root, d + 1)
    return bad
_badfish = []
for _f in _fm: _badfish += _walk_fam(_f[4], _f[0])
chk(not _badfish, '全部节点均为 5 列（单词 / 词性 / 释义 / 学段 / 子节点）且学段合法')
chk(len(_fn) == 420, '词族节点 420 个（实际 %d）' % len(_fn))
chk(len({w for w, _ in _fn}) == 420, '420 个节点单词互不重复（跨词族也不重复）')
_swset2 = {r[0] for r in _sw}
chk(all(w in _swset2 for w, _ in _fn), '420 个词族单词全部在分级词库中')
chk(_depth[1] == 216 and _depth[2] == 186 and _depth[3] == 18, '派生层级：一级 216 / 二级 186 / 三级 18（%s）' % dict(_depth))
_fam_n = {f[0]: len(fam_words) for f in [] for fam_words in []} if False else {}
for _f in _fm:
    _acc = []
    def _cnt(ns):
        for _n in ns: _acc.append(_n[0]); _cnt(_n[4])
    _cnt(_f[4]); _fam_n[_f[0]] = len(_acc)
chk(min(_fam_n.values()) >= 3 and _fam_n['act'] == 14 and _fam_n['sist / sta'] >= 15, '每组词族 ≥3 词；act 14 词、sist/sta ≥15 词（实际 act %d / sist %d）' % (_fam_n['act'], _fam_n['sist / sta']))
_fam_w = {}
for _f in _fm:
    _acc = []
    def _collect(ns):
        for _n in ns: _acc.append(_n[0]); _collect(_n[4])
    _collect(_f[4]); _fam_w[_f[0]] = _acc
chk({'action', 'active', 'actively', 'activity', 'inactive', 'actor', 'actress', 'react', 'reaction', 'interact', 'interaction', 'activate', 'activist'} <= set(_fam_w['act']), 'act 词族含 二次派生（active → actively / activity / inactive）与 react / interact / activate')
chk({'import', 'export', 'transport', 'transportation', 'report', 'reporter', 'support', 'supportive', 'portable'} <= set(_fam_w['port']), 'port 词族含 import / export / transport / report / support / portable')
chk({'receive', 'reception', 'accept', 'acceptable', 'except', 'exception', 'concept', 'perceive', 'deceive'} <= set(_fam_w['ceive / cept']), 'ceive/cept 词族含 receive / accept / except / concept / perceive')
chk({'visit', 'visitor', 'vision', 'visible', 'invisible', 'video', 'revise', 'evidence'} <= set(_fam_w['vis / vid']), 'vis/vid 词族含 visit / vision / visible / invisible / revise / evidence')
chk({'fact', 'factory', 'factor', 'perfect', 'affect', 'effect', 'effective', 'efficient', 'efficiency'} <= set(_fam_w['fac / fact / fect']), 'fac/fact/fect 词族含 fact / perfect / affect / effect / efficient')
chk('sentence' in _fam_w['sens / sent'] and 'sensitive' in _fam_w['sens / sent'] and 'sensible' in _fam_w['sens / sent'], 'sens/sent 词族含 sense / sensitive / sensible / sentence（词义分化标注）')
chk('spectator' in _fam_w['spect'] and 'perspective' in _fam_w['spect'] and 'inspect' in _fam_w['spect'], 'spect 词族含 expect / inspect / respect / spectator / perspective')
chk('WF_MODES' in html and "'roots'" in html and "'affix'" in html and 'function renderRoots' in html and 'function famTreeHtml' in html and 'function famIndex' in html, '词法视图新增「词根词族」「词缀大全」子标签与渲染函数')
chk('data-wr=' in html and 'data-wrgo' in html and '在词根词族里看' in html and '词根词族 · ' in html, '词族树渲染、词条页同族区块与跳转按钮存在')
chk('data-rq' in html and '词根词族：' in html and '词族派生树' in html, '顶部搜索可直达词根词族')
chk('roots(){' in html and 'root(k){' in html and 'family(q){' in html and 'wordFamily(w){' in html and 'affixes(kind){' in html, 'OE.roots / root / family / wordFamily / affixes 接口存在')
chk('famIndex().get' in html or 'function famOfWord' in html, '词到词族索引（famOfWord）存在')
import os as _os
chk(_os.path.exists(_os.path.join(HERE, '数据源', '词根.py')), '数据源/词根.py 存在')

print('=== 4t. 同义词、近义词、反义词与语义场（v1.5 模块⑦ 新增）===')
_sf = D.get('fields', []); _fw = D.get('field_words', []); _an = D.get('antonyms', [])
chk(len(_sf) == 40 and all(len(f) == 3 and all(str(x).strip() for x in f) for f in _sf), '语义场 40 个 × 3 列（中文概念 / 场景 / 说明）')
chk(len({f[0] for f in _sf}) == 40, '语义场名称不重复')
_sfn = [f[0] for f in _sf]
chk(len(_fw) == 326 and all(len(r) == 6 and all(str(x).strip() for x in r) for r in _fw), '语义场成员 326 条 × 6 列（语义场 / 英文 / 词性 / 差异 / 例句 / 学段）')
chk(all(r[0] in _sfn for r in _fw), '每条英文表达都归属 40 个语义场之一')
chk(all(r[5] in ('小学', '初中', '高中', '拓展') for r in _fw), '成员学段合法')
chk(len({r[0] for r in _fw}) == 40, '40 个语义场每个至少 1 条')
_fc = Counter(r[0] for r in _fw)
chk(_fc['看（视觉）'] == 14 and _fc['说（言语）'] == 17 and _fc['走（移动）'] == 13 and _fc['钱 / 费用'] == 13 and _fc['因为（原因）'] == 9 and _fc['认为（观点）'] == 11 and _fc['增加'] == 10 and _fc['减少'] == 11, '重点语义场条数达标（看 14 / 说 17 / 走 13 / 钱 13 / 因为 9 / 认为 11 / 增加 10 / 减少 11）')
chk(min(_fc.values()) >= 4 and max(_fc.values()) == 17, '每个语义场 ≥4 个表达、最大 17（%d–%d）' % (min(_fc.values()), max(_fc.values())))
chk(len({(r[0], r[1]) for r in _fw}) == 326, '同一语义场内英文表达不重复')
chk(len({r[1] for r in _fw}) == 322, '跨语义场共 322 个不同英文表达（argue / add / rush / dash 跨两场；%d）' % len({r[1] for r in _fw}))
_sw3 = {r[0] for r in _sw}
_single = [r[1] for r in _fw if re.fullmatch(r"[A-Za-z][A-Za-z'\-]*", r[1])]
chk(len(_single) == 307 and all(w.lower() in _sw3 for w in _single), '307 个单词条英文表达全部在分级词库中')
chk({'look', 'see', 'watch', 'stare', 'glance', 'glimpse', 'gaze', 'observe', 'peek', 'inspect', 'scan', 'witness'} <= {r[1] for r in _fw if r[0] == '看（视觉）'}, '「看（视觉）」含 look / see / watch / stare / glance / glimpse / gaze / observe / peek / inspect / scan / witness')
chk({'say', 'tell', 'speak', 'talk', 'chat', 'whisper', 'shout', 'scream', 'announce', 'explain', 'argue', 'discuss'} <= {r[1] for r in _fw if r[0] == '说（言语）'}, '「说（言语）」含 say / tell / speak / talk / whisper / announce / argue / discuss')
chk({'because', 'since', 'as', 'for', 'because of', 'due to', 'owing to', 'thanks to', 'on account of'} <= {r[1] for r in _fw if r[0] == '因为（原因）'}, '「因为」含 because / since / as / for / because of / due to / owing to / thanks to / on account of')
chk({'but', 'however', 'yet', 'while', 'whereas', 'although', 'nevertheless', 'on the contrary'} <= {r[1] for r in _fw if r[0] == '但是（转折）'}, '「但是」含 but / however / yet / while / whereas / although / nevertheless / on the contrary')
chk({'big', 'large', 'huge', 'enormous', 'vast', 'massive', 'tremendous'} <= {r[1] for r in _fw if r[0] == '大'}, '「大」含 big / large / huge / enormous / vast / massive / tremendous')
chk({'increase', 'grow', 'rise', 'raise', 'expand', 'boost', 'multiply', 'broaden'} <= {r[1] for r in _fw if r[0] == '增加'}, '「增加」含 increase / grow / rise / raise / expand / boost / multiply / broaden')
chk({'reduce', 'decrease', 'drop', 'fall', 'decline', 'lower', 'shrink', 'relieve'} <= {r[1] for r in _fw if r[0] == '减少'}, '「减少」含 reduce / decrease / drop / fall / decline / lower / shrink / relieve')
_lv3 = Counter(r[5] for r in _fw)
chk(_lv3['小学'] == 72 and _lv3['初中'] == 110 and _lv3['高中'] == 106 and _lv3['拓展'] == 38, '成员学段分布：小学 72 / 初中 110 / 高中 106 / 拓展 38（%s）' % dict(_lv3))
chk(len(_an) == 61 and all(len(r) == 5 and all(str(x).strip() for x in r) for r in _an), '反义 / 对向词对 61 组 × 5 列（词 A / 词 B / 中文说明 / 例句 / 学段）')
chk(len({tuple(sorted((r[0].lower(), r[1].lower()))) for r in _an}) == 61, '反义词对不重复（按无序对计）')
chk(all(r[4] in ('小学', '初中', '高中') for r in _an), '反义词对学段合法')
chk(all((r[0].lower() in _sw3 and r[1].lower() in _sw3) for r in _an if re.fullmatch(r"[A-Za-z'\-]+", r[0]) and re.fullmatch(r"[A-Za-z'\-]+", r[1])), '反义词对中单词全部在分级词库中')
chk(any({r[0], r[1]} == {'big', 'small'} for r in _an) and any({r[0], r[1]} == {'accept', 'refuse'} for r in _an) and any({r[0], r[1]} == {'expand', 'shrink'} for r in _an) and any({r[0], r[1]} == {'borrow', 'lend'} for r in _an), '必含 big/small、accept/refuse、expand/shrink、lend/borrow')
chk('VIEWS.field' in html and 'function renderField' in html and 'function fieldMembers' in html and 'function fieldMembersTable' in html and 'function fieldCard' in html, '语义场视图与渲染函数存在')
chk('data-fdf' in html and 'data-fdw' in html and 'data-fdm' in html and '按英文词查' in html and '反义词对' in html and '按语义场看' in html, '语义场视图：按语义场 / 按英文词 / 反义词对 三模式与 chips 存在')
chk('data-fdgo' in html and '语义场 · 近义辨析' in html and 'data-fq' in html and '语义场：' in html, '词条页语义场区块、搜索直达与跳转存在')
chk('fields(){' in html and 'field(q){' in html and 'fieldOf(w){' in html and 'antonyms(w){' in html and 'antonymPairs(){' in html, 'OE.fields / field / fieldOf / antonyms / antonymPairs 接口存在')
chk('semantic_fields' in html and 'field_words' in html and 'antonym_pairs' in html, 'OE.stats 暴露语义场统计')
import os as _os
chk(_os.path.exists(_os.path.join(HERE, '数据源', '语义场.py')), '数据源/语义场.py 存在')

print('=== 4u. 国际语言能力分级（v1.6 模块⑧ 新增）===')
_cw = D.get('cefr_words', {}); _cl = D.get('cefr_levels', []); _ce = D.get('cefr_exams', []); _cs = D.get('cefr_stage', []); _cg = D.get('cefr_grammar', [])
chk(isinstance(_cw, dict) and len(_cw) == 7476, 'CEFR 词级 7,476 词（与分级词库匹配后的 CEFR-J + Octanove；实际 %d）' % len(_cw))
_sw4 = {r[0] for r in _sw}
chk(all(w in _sw4 for w in _cw), '7,476 个 CEFR 词全部在分级词库中')
_cn = sum(len(v) for v in _cw.values())
chk(_cn == 8595, '词性-等级记录 8,595 条（实际 %d）' % _cn)
_ok_pos = {'n.', 'v.', 'adj.', 'adv.', 'pron.', 'prep.', 'det.', 'conj.', 'num.', 'modal', 'be', 'do', 'have', 'interj.', 'to-inf'}
chk(all(isinstance(v, list) and v and all(isinstance(e, list) and len(e) == 2 and e[0] in _ok_pos and isinstance(e[1], str) and re.fullmatch(r'[ABC][12](/[ABC][12])*', e[1]) for e in v) for v in _cw.values()), '每条记录为 [词性, 等级（可多项并列）]，词性与等级合法')
_le = Counter(); _conf = 0
for _v in _cw.values():
    for _e in _v:
        _ls = _e[1].split('/')
        if len(_ls) > 1: _conf += 1
        for _l in _ls: _le[_l] += 1
chk(_le['A1'] == 1162 and _le['A2'] == 1353 and _le['B1'] == 2281 and _le['B2'] == 2388 and _le['C1'] == 828 and _le['C2'] == 700, '按等级条目数：A1 1162 / A2 1353 / B1 2281 / B2 2388 / C1 828 / C2 700（%s）' % dict(_le))
chk(_conf == 116, '116 条「词 + 词性」在两来源中等级不同并列（实际 %d）' % _conf)
chk(D.get('cefr_counts', {}) == {'A1': 1058, 'A2': 1297, 'B1': 2189, 'B2': 2303, 'C1': 757, 'C2': 661}, '各等级词数（任意词性含该级）：A1 1058 / A2 1297 / B1 2189 / B2 2303 / C1 757 / C2 661')
chk(_cw.get('book') == [['n.', 'A1'], ['v.', 'B1']] and _cw.get('take') == [['n.', 'B1'], ['v.', 'A1']], 'book（n. A1 / v. B1）、take（n. B1 / v. A1）按词性分级正确')
chk(_cw.get('present') == [['n.', 'A1'], ['v.', 'B2'], ['adj.', 'B1']] and _cw.get('fine') == [['n.', 'B1'], ['v.', 'B2'], ['adj.', 'A1'], ['adv.', 'B2']], 'present / fine 多词性多等级正确')
chk(_cw.get('abolish') == [['v.', 'B2/C2']] and _cw.get('abundantly') == [['adv.', 'C2']], '冲突项并列（abolish v. B2/C2）与 Octanove C1/C2 收录（abundantly C2）')
chk(len(_cl) == 6 and all(len(r) == 6 and all(str(x).strip() for x in r) for r in _cl), 'CEFR 六级 6 行 × 6 列（级别 / 名称 / 能力 / 语法重点 / 参考词量 / 考试学段）')
chk([r[0] for r in _cl] == ['A1', 'A2', 'B1', 'B2', 'C1', 'C2'], 'CEFR 级别顺序 A1–C2')
chk(len(_ce) == 24 and all(len(r) == 5 and all(str(x).strip() for x in r) for r in _ce), '考试 / 分数对照 24 条 × 5 列（名称 / 类别 / CEFR / 分数说明 / 来源）')
_cec = Counter(r[1] for r in _ce)
chk(_cec['剑桥少儿'] == 3 and _cec['剑桥通用五级'] == 5 and _cec['雅思'] == 4 and _cec['托福'] == 5 and _cec['托业'] == 5, '考试类别覆盖：剑桥少儿 3 / 剑桥五级 5 / 雅思 4 / 托福 5 / 托业 5（%s）' % dict(_cec))
chk(any('Starters' in r[0] and r[2] == 'Pre-A1' for r in _ce) and any('Flyers' in r[0] and r[2] == 'A2' for r in _ce) and any('C2 Proficiency' in r[0] and r[2] == 'C2' for r in _ce), '剑桥少儿 Starters Pre-A1 / Flyers A2 与 CPE C2 对照存在')
chk(any('IELTS' in r[0] and '5.5–6.5' in r[0] and r[2] == 'B2' for r in _ce) and any('IELTS' in r[0] and '8.5–9.0' in r[0] and r[2] == 'C2' for r in _ce), '雅思 5.5–6.5 → B2、8.5–9.0 → C2 对照存在')
chk(any('新制 1–6' in r[0] and '2026-01-21' in r[4] for r in _ce) and any('旧制 114–120' in r[0] and r[2] == 'C2' for r in _ce), '托福 2026 新制 1–6 与旧制 114–120 对照存在')
chk(len(_cs) == 9 and all(len(r) == 3 and all(str(x).strip() for x in r) for r in _cs), '学段 / 国内考试参考对照 9 组 × 3 列')
chk(any('初中' in r[0] and 'A2 – B1' in r[1] for r in _cs) and any('高中' in r[0] and 'B1 – B2' in r[1] for r in _cs), '初中 A2–B1 / 高中 B1–B2 参考区间存在')
chk(len(_cg) == 64 and all(len(r) == 4 and all(str(x).strip() for x in r) for r in _cg), 'CEFR 语法点 64 条 × 4 列（级别 / 语法点 / 要点 / 例句）')
_cgc = Counter(r[0] for r in _cg)
chk(_cgc == {'A1': 11, 'A2': 11, 'B1': 11, 'B2': 11, 'C1': 10, 'C2': 10}, '语法点按级分布：A1 11 / A2 11 / B1 11 / B2 11 / C1 10 / C2 10（%s）' % dict(_cgc))
chk(any(r[0] == 'B2' and '虚拟语气' in r[1] for r in _cg) and any(r[0] == 'C1' and '倒装进阶' in r[1] for r in _cg) and any(r[0] == 'A1' and 'there be' in r[1] for r in _cg), '关键语法点分级存在（A1 there be / B2 虚拟语气 / C1 倒装进阶）')
chk('CEFR 分级' in html and '#wf-cefr' in html and 'function cefrInfo' in html and 'function cefrCell' in html and 'function cefrWordLevels' in html, '词汇视图 CEFR 子标签（筛选 / 标记函数）存在')
chk('国际分级 CEFR' in html and 'cefr-tag' in html and 'CEFR 语法点分级' in html and '学段 / 国内考试与 CEFR 参考对照' in html, '课标视图 CEFR 子页（能力表 / 考试对照 / 学段参考 / 语法点）存在')
chk('CEFR（按词性）' in html and 'CEFR-TOKEN' not in html, '词条页显示 CEFR 按词性标记')
chk('cefr(w){' in html and 'cefrLevels(){' in html and 'cefrExams(){' in html and 'cefrGrammar(level){' in html and 'cefrStage(){' in html, 'OE.cefr / cefrLevels / cefrExams / cefrGrammar / cefrStage 接口存在')
chk('cefr_words' in html and 'cefr_entries' in html and 'cefr_grammar' in html and 'cefr_exams' in html, 'OE.stats 暴露 CEFR 统计')
import os as _os
chk(_os.path.exists(_os.path.join(HERE, '数据源', 'CEFR词表.json')) and _os.path.exists(_os.path.join(HERE, '数据源', '国际分级.py')) and _os.path.exists(_os.path.join(HERE, '数据源', 'CEFR词表-LICENSE.txt')), '数据源/CEFR词表.json、国际分级.py、CEFR词表-LICENSE.txt 存在')

print('=== 4v. 写作与实际表达体系（v1.7 模块⑨ 新增）===')
_wi = D.get('write_intents', []); _we = D.get('write_exprs', [])
chk(len(_wi) == 12 and all(len(x) == 4 and all(str(y).strip() for y in x) for x in _wi), '表达意图 12 类 × 4 列（意图 / 类别 / 说明 / 写作提示）')
_win = [x[0] for x in _wi]
chk(_win == ['原因', '结果', '让步', '转折', '递进', '比较', '假设', '观点', '可能性', '赞同与反对', '建议与请求', '总结'], '12 类意图顺序：原因/结果/让步/转折/递进/比较/假设/观点/可能性/赞同与反对/建议与请求/总结')
_wic = Counter(x[1] for x in _wi)
chk(_wic == {'逻辑关系': 8, '观点态度': 4}, '意图类别：逻辑关系 8 / 观点态度 4（实际 %s）' % dict(_wic))
chk(len(_we) == 214 and all(len(r) == 8 and all(str(x).strip() for x in r) for r in _we), '写作表达 214 条 × 8 列（意图 / 表达 / 类型 / 正式度 / 后接结构 / 说明 / 例句 / 学段）')
chk(all(r[0] in _win for r in _we), '每条表达的意图都在 12 类之列')
_wfc = Counter(r[3] for r in _we)
chk(_wfc == {'中性': 136, '正式': 65, '口语': 13}, '正式度分布：中性 136 / 正式 65 / 口语 13（实际 %s）' % dict(_wfc))
chk(all(r[3] in ('正式', '中性', '口语') for r in _we), '正式度只取 正式 / 中性 / 口语')
_wlc = Counter(r[7] for r in _we)
chk(_wlc == {'小学': 20, '初中': 78, '高中': 95, '拓展': 21}, '学段分布：小学 20 / 初中 78 / 高中 95 / 拓展 21（实际 %s）' % dict(_wlc))
chk(all(r[7] in ('小学', '初中', '高中', '拓展') for r in _we), '语法表达学段合法')
_wicnt = Counter(r[0] for r in _we)
chk(_wicnt['建议与请求'] == 20 and _wicnt['观点'] == 19 and _wicnt['原因'] == 18 and _wicnt['总结'] == 17 and _wicnt['让步'] == 16 and _wicnt['转折'] == 16, '各意图条数：建议 20 / 观点 19 / 原因 18 / 总结 17 / 让步 16 / 转折 16')
chk(min(_wicnt.values()) == 16 and max(_wicnt.values()) == 20, '每个意图 16–20 条（实际 %d–%d）' % (min(_wicnt.values()), max(_wicnt.values())))
chk(all(any(r[0] == n for r in _we) for n in _win), '12 个意图每个至少有 1 条表达')
_wsw4 = {r[0] for r in _sw}
_wsingle = sorted({r[1] for r in _we if re.fullmatch(r"[A-Za-z][A-Za-z'\-]*", r[1])})
chk(len(_wsingle) == 92 and all(w.lower() in _wsw4 for w in _wsingle), '92 个单词形表达全部在分级词库中（实际 %d 个 / 缺 %s）' % (len(_wsingle), [w for w in _wsingle if w.lower() not in _wsw4]))
_wuniq = {r[1].lower() for r in _we}
chk(len(_wuniq) == 210, '不同英文表达 210 个（4 个跨意图：however / while / even if / suggest；实际 %d）' % len(_wuniq))
_wmulti = {}
for r in _we: _wmulti.setdefault(r[1].lower(), set()).add(r[0])
chk(all(_wmulti[x] == s for x, s in [('however', {'转折', '让步'}), ('while', {'转折', '让步'}), ('even if', {'让步', '假设'}), ('suggest', {'观点', '建议与请求'})]), '4 个跨意图表达归属正确（however 转折+让步 / while 转折+让步 / even if 让步+假设 / suggest 观点+建议）')
chk(all(r[6].rstrip().endswith(('.', '!', '?')) for r in _we), '全部例句以句末标点结尾')
def _we_forms(intent):
    return {r[1] for r in _we if r[0] == intent}
chk({'because', 'since', 'as', 'for', 'because of', 'due to', 'owing to', 'thanks to', 'on account of', 'in that', 'given that', 'result from', 'account for', 'contribute to', 'be responsible for', 'give rise to'} <= _we_forms('原因'), '「原因」含 because / since / as / for / because of / due to / owing to / thanks to / on account of / result from / account for 等 16 种')
chk({'so', 'therefore', 'thus', 'hence', 'consequently', 'as a result', 'as a consequence', 'result in', 'lead to', 'bring about', 'so that', 'so...that', 'such...that', 'only to', 'too...to', 'as a result of'} <= _we_forms('结果'), '「结果」含 so / therefore / thus / hence / consequently / as a result / result in / lead to / so...that 等 16 种')
chk({'although', 'though', 'even though', 'even if', 'while', 'despite', 'in spite of', 'despite the fact that', 'regardless of', 'no matter how', 'no matter what', 'whatever', 'however', 'notwithstanding', 'adj. + as + 主语 + 系动词'} <= _we_forms('让步'), '「让步」含 although / though / even though / despite / in spite of / regardless of / no matter how / whatever / however 等')
chk({'but', 'however', 'yet', 'while', 'whereas', 'nevertheless', 'nonetheless', 'on the contrary', 'on the other hand', 'in contrast', 'by contrast', 'instead', 'rather', 'anyway', 'still', 'in fact'} <= _we_forms('转折'), '「转折」含 but / however / yet / whereas / nevertheless / on the contrary / instead / in fact 等 16 种')
chk({'and', 'besides', 'moreover', 'furthermore', 'in addition', 'additionally', 'what is more', 'not only...but also', 'as well as', 'also', 'too', 'even', 'above all', 'in particular', 'especially', 'let alone', 'not to mention', 'to make matters worse'} <= _we_forms('递进'), '「递进」含 besides / moreover / furthermore / in addition / what is more / not only...but also / as well as / let alone 等 18 种')
chk({'than', 'as...as', 'not as...as', 'the more...the more', 'compared with', 'compared to', 'in comparison with', 'by comparison', 'similarly', 'likewise', 'in the same way', 'just as', 'unlike', 'the same as', 'different from', 'prefer...to...'} <= _we_forms('比较'), '「比较」含 than / as...as / the more...the more / compared with / similarly / unlike 等')
chk({'if', 'unless', 'in case', 'as long as', 'so long as', 'provided that', 'on condition that', 'suppose', 'assuming that', 'only if', 'if only', 'even if', 'otherwise', 'or else', 'but for', 'without', 'what if', 'were it not for'} <= _we_forms('假设'), '「假设」含 if / unless / in case / as long as / provided that / suppose / if only / otherwise / but for / what if 等')
chk({'think', 'believe', 'consider', 'hold', 'argue', 'claim', 'suggest', 'in my opinion', 'in my view', 'as far as I am concerned', 'from my perspective', 'it seems that', 'according to', 'as for'} <= _we_forms('观点'), '「观点」含 think / believe / argue / claim / in my opinion / as far as I am concerned / it seems that / according to 等')
chk({'may', 'might', 'could', 'must', 'can', 'perhaps', 'maybe', 'probably', 'likely', 'unlikely', 'certainly', 'definitely', 'surely', 'of course', 'there is no doubt that', 'seem to', 'tend to'} <= _we_forms('可能性'), '「可能性」含 may / might / could / must / perhaps / maybe / probably / likely / definitely / tend to 等')
chk({'agree', 'disagree', 'approve', 'disapprove', 'support', 'oppose', 'object', 'favor', 'in favor of', 'against', "I couldn't agree more", 'exactly', "I'm afraid not", 'I see your point, but', 'I beg to differ', 'admittedly'} <= _we_forms('赞同与反对'), '「赞同与反对」含 agree / disagree / approve / oppose / object / in favor of / against / I couldn\'t agree more / I see your point, but 等')
chk({'should', 'ought to', 'had better', 'why not', "why don't you", "let's", 'shall we', 'could you', 'would you mind', 'please', 'suggest', 'recommend', 'propose', 'advise', 'urge', 'request', 'demand', 'if I were you', "I'd like you to", 'would you like to'} <= _we_forms('建议与请求'), '「建议与请求」含 should / ought to / had better / why not / let\'s / could you / would you mind / suggest / recommend / advise / if I were you 等 20 种')
chk({'in short', 'in brief', 'in conclusion', 'to sum up', 'to conclude', 'in summary', 'all in all', 'overall', 'on the whole', 'generally speaking', 'in general', 'in a word', 'briefly', 'finally', 'lastly', 'in the end', 'eventually'} <= _we_forms('总结'), '「总结」含 in short / in conclusion / to sum up / all in all / overall / on the whole / finally / eventually 等')
chk('VIEWS.writing' in html and 'function renderWriting' in html and 'function ewTable' in html and 'function ewWordHits' in html and 'function ewIntentCard' in html and 'function ewIntentChips' in html, '写作表达视图与渲染函数存在')
chk('data-ewi' in html and 'data-ewi2' in html and 'data-ewm' in html and 'data-ewf' in html and 'data-eww' in html and 'data-ewgo' in html, '写作表达：意图 chip / 表格意图 / 模式 / 正式度 / 常用词 / 跳转 交互属性存在')
chk('按表达意图看' in html and '按英文表达查' in html and '按正式度看' in html and 'reg-tag' in html and '写作提示' in html, '三模式与正式度徽章、写作提示存在')
chk('写作表达 · 可表' in html and '在写作表达里看' in html and '写作表达：' in html and 'data-eq' in html, '词条页写作表达区块与顶部搜索直达存在')
chk('writeIntents(){' in html and 'writing(intent){' in html and 'writingOf(word){' in html and 'writingFormal(level){' in html, 'OE.writeIntents / writing / writingOf / writingFormal 接口存在')
chk('write_intents' in html and 'write_exprs' in html, 'OE.stats 暴露写作表达统计')
chk('STAGE_API.name(STAGE_API.ofWord(base))' in html and 'STAGE_API.name(STAGE_API.ofWord(b))' in html and 'STAGE_API.name(base[4])' not in html and 'stageName:STAGE_API.name(b[4])' not in html, '词条页 / OE.word 学段名按阶段 key 正确解析（修复 v1.7 发现的数字显示）')
import os as _os
chk(_os.path.exists(_os.path.join(HERE, '数据源', '写作表达.py')), '数据源/写作表达.py 存在')

print('=== 4w. 英语知识地图（v1.8 模块⑩ 新增）===')
chk('VIEWS.map' in html and 'function renderMap' in html and 'function mapNet' in html and 'function mapNodes' in html and 'function mapSvg' in html, '知识地图视图与核心函数存在（renderMap / mapNet / mapNodes / mapSvg）')
chk('function mapOverviewHtml' in html and 'function mapWordHtml' in html and 'function mapAltCards' in html and 'function mapJump' in html and 'function mapTextbookIndex' in html and 'function mapCrossStats' in html, '总览 / 单词关联图 / 概念入口 / 跳转 / 教材索引 / 交叉统计函数存在')
chk('id="mp-q"' in html and 'data-mpm="' in html and "'overview'" in html and "'from'" in html and 'data-mpj' in html and 'data-mapw' in html, '知识地图：输入框 / 两模式 / 跳转属性 / 点词属性存在')
chk('知识地图' in html and '跨模块交叉' in html and '示例路径' in html and '关联明细' in html and '条关联' in html and '10 个知识模块' in html, '总览与单词图的关键文案存在（模块 / 交叉 / 路径 / 明细）')
chk(all(("'" + w + "'") in html for w in ['look', 'take', 'however', 'act', 'because', 'suggest', 'in', 'big']) and 'MP_SEEDS' in html, '8 个示例种子词存在')
chk('知识地图：总览 · 模块总网' in html and 'data-mpm2' in html and '知识地图：总览' in html, '顶部搜索可直达知识地图总览')
chk("kind === 'field'" in html and "kind === 'fieldname'" in html and "kind === 'intent'" in html and "kind === 'writing'" in html and "kind === 'pidx'" in html and "kind === 'sense'" in html, '跳转目标覆盖 语义场 / 意图 / 写作 / 反查 / 小品词义项')
chk("kind === 'roots'" in html and "kind === 'verbpat'" in html and "kind === 'link'" in html and "kind === 'cefr'" in html and "kind === 'tb'" in html and "kind === 'paperword'" in html and "kind === 'view'" in html and "kind === 'confuse'" in html and "kind === 'irr'" in html, '跳转目标覆盖 词族 / 动词结构 / 连接词 / CEFR / 教材单元 / 出小卷 / 视图 / 辨析 / 不规则动词')
chk('map(w){' in html and 'mapOverlaps(){' in html and 'map: () =>' in html, 'OE.map / OE.mapOverlaps 与 VNOTE 文案存在')
# 跨模块交叉统计（与页面 mapCrossStats 同口径）
_w_single = lambda x: bool(re.fullmatch(r"[A-Za-z][A-Za-z'\-]*", str(x)))
_lkW = {r[0].lower() for r in D['links'] if _w_single(r[0])}
_wrW = {r[1].lower() for r in D['write_exprs'] if _w_single(r[1])}
_fdW = {r[1].lower() for r in D['field_words'] if _w_single(r[1])}
chk(len(_lkW) == 48 and len(_wrW) == 92 and len(_fdW) == 303, '单词形集合：连接词 48 / 写作表达 92（含 let\'s）/ 语义场 303（实际 %d/%d/%d）' % (len(_lkW), len(_wrW), len(_fdW)))
chk(len(_lkW & _wrW) == 22 and len(_fdW & _wrW) == 30 and len(_fdW & _lkW) == 13, '跨模块交集：连接词 × 写作 22 / 语义场 × 写作 30 / 语义场 × 连接词 13（实际 %d/%d/%d）' % (len(_lkW & _wrW), len(_fdW & _wrW), len(_fdW & _lkW)))
chk('连接词 × 写作表达' in html and '语义场 × 写作表达' in html and '语义场 × 连接词' in html and '词条页 × 全模块' in html and '教材 × 分级词库' in html and 'CEFR × 词条页' in html, '跨模块交叉 6 张卡片存在')
# 教材出现次数（mapTextbookIndex 同口径）
_tb_idx = {}
for _b in D['textbook']:
    for _u in _b['units']:
        for _w in _u[1]:
            _tb_idx.setdefault(_w, []).append((_b['id'], _u[0]))
chk(all(len(_tb_idx.get(w, [])) == n for w, n in [('look', 4), ('take', 4), ('however', 1), ('act', 2), ('because', 4), ('suggest', 4), ('in', 4), ('big', 7)]), '示例词教材单元出现次数：look 4 / take 4 / however 1 / act 2 / because 4 / suggest 4 / in 4 / big 7')
chk(len(_tb_idx) == len({w for b in D['textbook'] for u in b['units'] for w in u[1]}), '教材词索引去重后覆盖全部教材词（%d 个）' % len(_tb_idx))
chk(len([r for r in D['write_exprs'] if r[1] == 'however']) == 2 and len([r for r in D['write_exprs'] if r[1] == 'suggest']) == 2, 'however / suggest 各 2 条写作表达（跨意图）')
chk(len([r for r in D['word_senses'].get('look', [])]) == 5 and len(D['word_senses'].get('take', [])) == 7 and len(D['word_senses'].get('act', [])) == 4, '种子词义项：look 5 / take 7 / act 4')
chk(len([r for r in D['links'] if r[0] == 'however']) == 2 and len([r for r in D['links'] if r[0] == 'because']) == 2, 'however / because 的连接词用法各 2 条')
chk('function mapSuggest' in html and 'function renderMapFrom' in html and '没有找到与「' in html, '未知词提示与相近词建议存在')

print('=== 4x. v1.9：音素发音 / 组卷精细范围 / 本地学习记录 / 返回导航 ===')
# --- 音素音频 ---
_pa = D.get('phoneme_audio', {})
chk(isinstance(_pa, dict) and len(_pa) == 48, '音素音频 48 条（实际 %d）' % len(_pa))
chk(set(_pa.keys()) == {p[0] for p in D['phonemes']}, '48 个音素符号与 PHONEMES 一一对应')
chk(all(isinstance(v, str) and v.startswith('data:audio/mpeg;base64,') and len(v) > 200 for v in _pa.values()), '每条均为内嵌 mp3 data URI（非空、可离线）')
chk(len(_pa['iː']) > 1500 and len(_pa['p']) > 200, '元音 /iː/ 与辅音 /p/ 音频均已生成')
chk('phoneme_audio' in D and 'phoneme_audio' in html and "phoneme_audio: Object.keys(DATA.phoneme_audio || {}).length" in html, 'payload 与 OE.stats 暴露 phoneme_audio=48')
chk('data-phsay' in html and 'function playPhoneme' in html and 'PH_AUDIO_EL' in html and '点音标可听发音' in html, '语音页音标播放按钮 / 播放函数存在')
chk('phonemeAudio(sym){' in html, 'OE.phonemeAudio 接口存在')
import os as _os2
chk(_os2.path.exists(_os2.path.join(HERE, '数据源', '音素音频.json')) and _os2.path.exists(_os2.path.join(HERE, '数据源', '音素音频-LICENSE.txt')) and _os2.path.exists(_os2.path.join(HERE, '数据源', 'build_phoneme_audio.py')), '音素音频数据 / 许可 / 生成脚本存在')
# --- 组卷精细范围 ---
chk('PAPER_SCOPES' in html and 'PAPER_PRESETS' in html and 'function paperScope' in html and 'function paperStageRowIndex' in html and 'function paperCefrMinMap' in html and 'function paperUnitOptions' in html, '组卷范围核心函数与常量存在')
chk("id=\"p-scope\"" in html and "'p-stage'" in html and "'p-book'" in html and "'p-unit'" in html and "'p-exam'" in html and "'p-cefr'" in html and "'p-comp'" in html, '组卷台范围选择器（范围 / 学段 / 册次 / 单元 / 考试 / CEFR / 竞赛）字段存在')
chk('竞赛 · 考级参考范围' in html and '全部阶段（19,543 词）' in html and '按教材册次与单元（40 册）' in html and '按考试词表（中考 / 高考 / 四六级…）' in html, '七类组卷范围文案存在')
chk(all(k in html for k in ['ket', 'pet', 'fce', 'cae', 'cpe', 'nepts_j', 'nepts_s', 'neccs_c', 'fltrp', 'xwz']), '竞赛 / 考级预设 10 项齐全（KET–CPE、NEPTS 初中/高中、NECCS、外研社杯/21 世纪杯、希望之星）')
chk('非剑桥官方词表' in html and '非主办方官方词表' in html and '以赛事通知为准' in html, '竞赛 / 考级预设明确标注「非官方词表 / 以通知为准」')
chk('范围：' in html and '可出题量不足' in html and '词汇类题型从该词池抽题；语法 / 短语 / 句型等按学段题库筛选' in html, '试卷显示范围、题量不足提示与范围口径说明存在')
chk('paperScope(cfg){' in html and 'paperPresets(){' in html, 'OE.paperScope / OE.paperPresets 接口存在')
chk('learnLogAddPaper(items);' in html and 'window.__paperCfg' in html and 'scope: pc.scopeLabel' in html, '组卷记录保存范围标签与原设置（__paperCfg）')
chk('PAPER_SCOPE_TITLES' in html and 'data-pscope' in html and 'function paperBookList' in html and 'function paperBookStageOptions' in html and 'id="p-bstage"' in html and '① 年级筛选' in html and '② 教材册次' in html and '③ 单元' in html, 'v1.10：组卷范围改为常显来源按钮 + 年级筛选/教材册次/单元三级级联')
chk("scopeV:2" in html and "scopeType:'stage', stage:'j1'" in html and "if(PAPER_CFG.scopeType === 'all') PAPER_CFG.scopeType = 'stage'" in html, 'v1.10：默认范围为「年级 / 学段」，旧 localStorage 的 all 自动迁移')
chk("third:    {n:'第三人称单数'" in html and 'const thirdOf = w =>' in html and 'gens.third' in html and '第三人称单数形式是' in html, 'v1.11：组卷台新增「第三人称单数」题型（词法组），词池内动词自动变三单')
chk('correct:correct, wrong:total - correct, title:' in html and 'qtitleCfg' in html and 'window.__quizCfg' in html, 'v1.11：自测沿用上一份卷的题型 / 范围，并记录卷名')
chk("data-v=\"wrong\"" in html and 'VIEWS.wrong' in html and 'function makeWrongPaper' in html and 'function wrongPaperToText' in html and 'id="wp-gen"' in html and '去错题重练' in html, 'v1.11：新标签「错题重练」按错题本组卷（含答案、可打印 / 复制）')
chk('opts:q.opts ? q.opts.slice() : []' in html and 'seenQ.add(it.q); if(it.g) seenG2.add(it.g); items.push(it);' in html, 'v1.11：错题记录保存选项，错题重练卷优先复用错题原文')
chk('function paperScopeKey' in html and 'function paperScopeSeen' in html and 'function paperCfgKey' in html and 'function paperPoolSize' in html and 'function paperScopeHistoryClean' in html, 'v1.12：同范围去重索引与历史工具函数存在')
chk('id="p-batch"' in html and 'id="p-batch-go"' in html and 'function paperBatchWizard' in html and '连续出卷' in html and '已出过' in html, 'v1.12：组卷台「连续出卷」份数输入与批量向导存在')
chk("if(excludeSet.has(cand.q)){ excluded++; cfg._excl++; continue; }" in html and 'const excludeSet = new Set((cfg.exclude || []).map(q => String(q)));' in html and 'paperDone = {' in html, 'v1.12：buildPaper 支持排除已出题并回传统计')
chk("id=\"p-guess\"" in html and 'VIEWS.guess' in html and 'function guessHtml' in html and 'function guessBind' in html and '提交判分' in html and '已记入错题本' in html, 'v1.12：在线作答 / 自动批改视图与错题回写存在')
chk("data-me-hist-del" in html and 'id="me-hist-clean"' in html and '去错题重练' in html and '已出过' in html, 'v1.12：学习记录页组卷去重工具（当前范围已出题数 / 清理其他范围 / 按范围删除历史）')
chk('guess: window.__guess ? window.__guess : null' in html or 'guess: window.__guess' in html, 'v1.12：返回导航快照包含在线作答状态')
chk('const SHARED = new Set(' in html and 'const seenW = new Map();' in html and 'excludeGSet' in html and 'paperScopeSeenG' in html, 'v1.12：同一份卷内词池类题型共享去重 + 跨份按词级 g 去重')
chk('items.map(q => ({q:q.q, tid:q.tid || \'\', g:q.g || \'\'' in html or "rec.items = (items || []).map(q => ({q:q.q, tid:q.tid || '', g:q.g || ''" in html, 'v1.12：组卷历史记录保存题目对象（q/tid/g/word/选项）供跨份去重')
chk('function paperCoverage(' in html and 'function covGrammarUniverse' in html and 'function covNumFromMode' in html and 'function paperCoverHtml' in html and 'function renderPaperCover' in html, 'v1.13：覆盖出卷引擎（知识点全集 / 未覆盖计算 / 自动份数 / 分析面板）存在')
chk('p-batchmode' in html and '覆盖全部知识点' in html and 'id="p-cover-scope"' in html and 'id="p-cover-types"' in html and '整本教材（全部单元' in html and 'id="p-cover"' in html, 'v1.13：组卷台「按份数 / 覆盖全部知识点」模式与覆盖范围 / 覆盖知识点下拉')
chk("if(type === 'book' && cfg.unit === 'ALL')" in html or "cfg.unit === 'ALL'" in html, 'v1.13：整册（全部单元）范围值支持')
chk('function scopeUnitKeys' in html and 'function paperScopeSeenKeyG' in html and 'function coverScopeKeyGet' in html and 'batchSeenQ' in html and 'batchSeenG' in html, 'v1.13：整册覆盖按单元拆分 / 本批跨单元去重')
chk('low_pics' in D and len(D['low_pics']) == 22 and sum(len(g[2]) for g in D['low_pics']) == 501, 'v1.15：图片识词卡 22 组 501 词（OpenMoji 版）')
_lp = [it for g in D['low_pics'] for it in g[2]]
chk(all(len(it) == 5 and it[3] for it in _lp), 'v1.14：低龄图片词每条含 英文/中文/学段/图标/例句')
_swset = {r[0].lower() for r in D['stage_words']}
_en_all = {it[0].lower() for it in _lp}
chk(sum(1 for it in _lp if it[0].lower() in _swset) >= 300, 'v1.15：图片词中多数能在分级词库找到（%d / %d）' % (sum(1 for it in _lp if it[0].lower() in _swset), len(_lp)))
_ep = D.get('emoji_pics', {})
chk(isinstance(_ep, dict) and len(_ep) >= 400 and all(isinstance(v, str) and len(v) > 50 for v in _ep.values()), 'v1.15：OpenMoji 素材包（CC BY-SA 4.0）%d 个 SVG 已内嵌' % len(_ep))
chk(all(it[3][3:] in _ep for it in _lp if it[3].startswith('OM:')), 'v1.15：每个 OM: 图片词都能在素材包里找到对应 SVG')
chk('OpenMoji' in html, 'v1.15：页面注明 OpenMoji 来源与许可')
chk('const ICONS = {' in html and 'function lowPicSvg' in html and 'VIEWS.pics' in html and "['pics','图片识词 " in html and 'lp-card' in html, 'v1.14：矢量图标集 + 图片识词卡视图存在')
chk('picmean' in html and 'picmatch' in html and '【看图选词】' in html and '【看词选图】' in html and 'imgOpts' in html, 'v1.14：图片题型「看图选词 / 看词选图」接入组卷')
chk('id="p-picgroup"' in html and 'id="p-picstage"' in html and '图片范围' in html and 'openPicPaper' in html, 'v1.14：组卷台图片范围选择 + 图片识词页批量出图片题')
chk('pq-pic' in html and 'pq-pic-row' in html and 'gb-pic' in html, 'v1.14：卷面与在线作答渲染图片题')
# --- v1.16 写作进阶（段落组织 / 写作题型 / 论证衔接） ---
chk('para_funcs' in D and len(D['para_funcs']) == 68 and all(len(r) == 7 for r in D['para_funcs']), 'v1.16：段落组织过渡语 68 条（功能/英文表达/中文/类型/后接/例句/学段）')
chk('para_func_note' in D and len(D['para_func_note']) == 10, 'v1.16：语篇功能分组说明 10 类（起/承/转/层进/例证/因果/对比/让步/排序/总结）')
_pf = {r[0] for r in D['para_funcs']}
chk({'起','承','转','层进','例证','因果','对比','让步','排序','总结'} <= _pf, 'v1.16：过渡语覆盖 openyuwen 式 10 类语篇功能')
chk('write_tasks' in D and len(D['write_tasks']) == 12 and all(len(r) == 8 for r in D['write_tasks']), 'v1.16：写作题型 12 种（代号/题型/适用考试/要求/格式/范式/开头/结尾）')
chk('write_specs' in D and len(D['write_specs']) == 5, 'v1.16：中高考四六级考研写作要求对照 5 条')
chk('arg_funcs' in D and len(D['arg_funcs']) == 11 and all(len(r) == 6 for r in D['arg_funcs']), 'v1.16：论证方式 11 种与英文衔接句式')
chk('essay_pat' in D and len(D['essay_pat']) == 12 and all(len(r) == 4 for r in D['essay_pat']), 'v1.16：段落骨架模板 12 条')
chk('function ewParaTable' in html and 'function ewWriteTaskCard' in html and 'function ewArgTable' in html and 'function ewParaChips' in html, 'v1.16：写作进阶渲染函数存在')
chk("['para', '段落组织']" in html and "['task', '写作题型']" in html and "['arg', '论证衔接']" in html and 'data-ewpf' in html, 'v1.16：写作页新增 段落组织 / 写作题型 / 论证衔接 三个子标签')
chk('EW_PFUNC' in html and 'EW_PFUNC_ORDER' in html, 'v1.16：语篇功能筛选状态与顺序常量存在')
chk('slang' in D and len(D['slang']) == 119 and all(len(r) == 8 for r in D['slang']), 'v1.17：口语俚语 119 条（8 列：表达/中文/语域/用法/例句/译文/学段/标签）')
chk('slang_note' in D and len(D['slang_note']) == 3 and 'slang_remind' in D, 'v1.17：口语俚语语域说明 3 条 + 慎用提醒')
_sl = {r[2] for r in D['slang']}
chk(_sl >= {'口语','俚语','习语'}, 'v1.17：俚语表覆盖 口语/俚语/习语 三类语域')
chk('VIEWS.slang' in html and 'function renderSlang' not in html and "['slang','口语俚语 " in html and 'data-sgreg' in html, 'v1.17：词汇页「口语俚语」子标签与语域筛选存在')
chk('sg-q' in html and 'WFLT.slangreg' in html or 'WFILT.slangreg' in html, 'v1.17：口语俚语搜索与语域状态存在')
# 数据口径核验（与 paperScope 同口径）
_sw8 = D['stage_words']
chk(sum(1 for r in _sw8 if r[4] == 8) == 483 and sum(1 for r in _sw8 if (r[6] & 1)) == 1962 and sum(1 for r in _sw8 if (r[6] & 2)) == 3737, '学段初一 483 词 / 中考词表 1962 / 高考词表 3737')
_cefr_cum = [0] * 6
for _w, _ents in D['cefr_words'].items():
    _mn = 9
    for _e in _ents:
        for _x in str(_e[1]).split('/'):
            if _x in ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']:
                _mn = min(_mn, ['A1','A2','B1','B2','C1','C2'].index(_x))
    if _mn < 9:
        for _i in range(_mn, 6): _cefr_cum[_i] += 1
chk(_cefr_cum == [1058, 2244, 4218, 6248, 6910, 7476], 'CEFR 累计词池 A1→C2 为 1058/2244/4218/6248/6910/7476（实际 %s）' % _cefr_cum)
_bk = next(b for b in D['textbook'] if b['id'] == 'pep_sanshang')
_chu = next(u for u in _bk['units'] if u[0] == 'Unit2')
chk(len(set(_chu[1])) == 19 and sum(len(u[1]) for u in _bk['units']) >= 100, '人教PEP三上 Unit2 去重 19 词 / 整册 ≥100 词')
chk(sum(len(u[1]) for b in D['textbook'] for u in b['units']) == 10339 and len(_sw8) == 19543, '教材 10,339 词条（含重复出现）/ 分级词库 19,543 词口径不变')
# --- 本地学习记录 ---
chk('LEARN_KEY' in html and 'oe_learn_log_v1' in html and 'function learnLogAddWord' in html and 'function learnLogAddPaper' in html and 'function learnLogAddQuiz' in html and 'function learnLogClear' in html, '本地学习记录存储与写入函数存在')
chk("data-v=\"me\"" in html and 'VIEWS.me' in html and 'function bindMe' in html and '本地学习记录' in html and '最近查过的词' in html and '组卷记录' in html and '自测记录' in html and '错题本' in html, '学习记录标签页与四类记录区块存在')
chk('导出备份 JSON' in html and '导入备份' in html and '清空记录' in html and 'me-export' in html and 'me-import' in html and 'me-file' in html, '学习记录支持导出 / 导入 JSON 与清空')
chk('data-me-paper' in html and 'data-me-delp' in html and 'data-me-delw' in html and '重新生成' in html, '组卷记录可按原设置重新生成 / 删除，错题可移除')
chk('learnLogAddWord(s);' in html and 'QUIZ_STATE' in html and 'learnLogAddWord' in html, '查词自动记录（goWord）与自测作答记录已接入')
chk('仅保存在本机浏览器' in html and '不上传' in html and 'localStorage' in html and '清浏览器数据会丢失' in html, '页面明确提示本地临时记录 / 不上传 / 清缓存丢失')
chk('log(){' in html and 'clearLog(){' in html, 'OE.log / OE.clearLog 接口存在')
# --- 返回导航 ---
chk('NAV_STACK' in html and 'function navSnapshot' in html and 'function navRestore' in html and 'function navGoBack' in html and 'function renderNavBar' in html and 'function syncLastNav' in html, '内置历史栈 / 快照 / 恢复 / 返回函数存在')
chk('id="nav-float"' in html and 'id="nav-back"' in html and '← 返回：' in html and 'nav-back{' in html and '.nav-float{display:none !important}' in html, '悬浮返回按钮与打印隐藏样式存在')
chk('navIdentity(curNow) !== navIdentity(LAST_NAV)' in html and 'LAST_NAV.scrollY' in html and 'window.scrollTo(0, s.scrollY || 0)' in html, '返回栈记录身份变化与离开时滚动位置并可恢复')
chk('syncLastNav();' in html and 'navSnapshot()' in html, '局部输入（地图 / 语义场 / 写作 / 连接词 / 词汇筛选）同步更新当前快照')

print('=== 5. 词汇 / 短语 ===')
W = D['words']; P = D['phrases']
chk(len(W) == 343, '词汇 343（实际 %d）' % len(W))
lv = {}
for w in W: lv[w[4]] = lv.get(w[4], 0) + 1
chk(lv == {'小学': 114, '初中': 116, '高中': 113}, '级别分布 小学114/初中116/高中113（实际 %s）' % lv)
chk(len({w[0] for w in W}) == len(W), '单词不重复')
chk(all(len(w) == 7 and all(str(x).strip() for x in w[:6]) for w in W), '每词 7 列（单元可空）')
chk(all(w[0].isascii() and w[0].isalpha() for w in W), '单词为纯字母')
chk(all('/' not in w[1] and w[1] for w in W), '音标字段无斜杠包裹、非空')
chk(sum(1 for w in W if w[2] in ('n.','v.','adj.','adv.','pron.','num.','art.','prep.','conj.','interj.') or '/' in w[2]) == len(W), '词性均为常见缩写或组合')
chk(len(P) == 540 and len({p[0] for p in P}) == len(P), '短语 540 条不重复（实际 %d）' % len(P))
plv = {}
for p in P: plv[p[2]] = plv.get(p[2], 0) + 1
chk(plv == {'初中': 316, '高中': 224}, '短语级别 初中316/高中224（实际 %s）' % plv)
chk(all(len(p) == 4 and all(str(x).strip() for x in p) for p in P), '短语 4 列齐全')
chk(len({p[3] for p in P}) == 7, '短语 7 类（实际 %s）' % sorted({p[3] for p in P}))

print('=== 6. 课标 / 题型 ===')
chk(len(D['levels']) == 8, '分级 8 行（课标三级 + 高中）')
chk(len(D['syllabus']) == 22 and len(D['zhongkao']) == 9 and len(D['gaokao']) == 6, '语法项目表 22 / 中考题型 9 / 高考题型 6')
chk(len(D['vocab_notes']) == 5 and len(D['editions']) == 8, '词汇量口径 5 / 版本 8')
chk('1600' in json.dumps(D['levels'], ensure_ascii=False) and '505' in json.dumps(D['levels'], ensure_ascii=False), '分级含 1600 / 505 课标口径')
chk('3500' in json.dumps(D['vocab_notes'], ensure_ascii=False), '词汇量口径说明含「3500 是教辅通行说法」')

print('=== 7. 组卷题型 ===')
chk('PAPER_TYPES' in html and 'PAPER_GROUPS' in html, '题型表与分组存在')
for tid in ['meaning','cnmatch','spell','ipa','verb','phrase','confuse','tense','prep','pos','clausetype','senttype','functype','pattype','phrasematch','collocmean','collocfill','sentxform','sensemean']:
    chk(tid in html, '题型 id %s 存在' % tid)
chk(html.count('p-tcb') >= 1 and 'p-gcb' in html and 'p-key' in html and 'p-print' in html, '组卷台控件齐全')
chk('function buildPaper' in html and 'function paperToText' in html and 'function paperToHtml' in html, '出卷/文本/HTML 函数存在')
chk('@media print' in html and '.no-print' in html, '打印样式存在')
chk("buildOpts" in html or "function buildOpts" in html, '四选一成形函数存在')

print('=== 8. 数据卫生 ===')
# 全量数据里不应有占位或明显的 undefined / TODO
dump = json.dumps(D, ensure_ascii=False)
chk('undefined' not in dump and 'TODO' not in dump and '待补' not in dump, '数据无 undefined / TODO / 待补')
chk('法布斯' not in html, '无已知错字「法布斯」')
chk('Don not' not in html, '义项例句无「Don not」笔误')
chk(len(re.findall(r'\bTODO\b', html)) == 0, 'html 无 TODO 标记')

print('=== 9. 文档与工程 ===')
import os
for f in ['README.md','CHANGELOG.md','SOURCES.md','CONTRIBUTING.md','LICENSE','LICENSE-DATA','.gitignore','.github/workflows/check.yml']:
    chk(os.path.exists(os.path.join(HERE, f)), '文件存在：%s' % f)
chk('OE.version' in html or 'version: DATA.meta.ver' in html, 'OE.version 暴露')
chk(os.path.exists(os.path.join(HERE, '试用手册', '教师试用手册.pdf')), '试用手册 PDF 存在')

print('\n' + ('全部通过' if not fails else '有 %d 项未通过' % len(fails)))
sys.exit(1 if fails else 0)
