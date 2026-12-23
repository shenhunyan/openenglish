# -*- coding: utf-8 -*-
"""英语知识库 · 数据校验 + 产物检查
运行：python 检查.py   （须先 python 构建.py）
"""
import io, os, re, sys, json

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
for v in ['home','words','phrases','phon','grammar','lexis','wordform','confuse','exam','quiz','paper']:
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
chk(len(D['pos']) == 10 and all(len(p) == 4 for p in D['pos']), '十类词 10 行 × 4 列')
chk(len(D['prefix']) == 12 and len(D['suffix']) == 17, '前缀 12 / 后缀 17')
chk(len(D['plural']) == 9 and all(len(p) == 3 for p in D['plural']), '名词复数规则 9 条')
chk(len(D['verbs']) == 95, '不规则动词 95（实际 %d）' % len(D['verbs']))
chk(len({v[0] for v in D['verbs']}) == len(D['verbs']), '不规则动词原形不重复')
chk(all(len(v) == 4 and all(str(x).strip() for x in v) for v in D['verbs']), '动词 4 列齐全')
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
chk(len(D['confuse']) == 30 and all(len(c) == 5 for c in D['confuse']), '易混词 30 组 × 5 列')
chk(len({c[0] for c in D['confuse']}) == 30, '易混词组名不重复')

print('=== 4b. 句子 / 词类 / 短语（v0.2 新增）===')
chk(len(D['sent_parts']) == 9 and all(len(r) == 4 for r in D['sent_parts']), '句子成分 9 项 × 4 列')
chk(len(D['basic_patterns']) == 6 and all(len(r) == 5 for r in D['basic_patterns']), '基本句型 6 行（SV/SVO/SVP/SVOO/SVOC/there be）× 5 列')
chk(len(D['sent_struct']) == 4 and len(D['sent_func']) == 8, '句子结构 4 类 / 句子用途 8 类')
chk(len(D['inversion']) == 12 and all(len(r) == 4 for r in D['inversion']), '倒装 12 条 × 4 列')
chk(len(D['subjunctive']) == 14 and all(len(r) == 4 for r in D['subjunctive']), '虚拟语气 14 类 × 4 列')
chk(all(len(c) == 4 for c in D['clauses']) and len({c[0] for c in D['clauses']}) == 16, '从句 16 类 × 4 列、类别不重')
chk(len(D['pronouns']) == 8 and all(len(r) == 6 for r in D['pronouns']), '人称代词 8 行 × 6 列')
chk(len(D['pronoun_notes']) == 9 and len(D['articles']) == 10 and len(D['comparison']) == 14, '代词用法 9 / 冠词 10 / 比较级 14')
chk(len(D['numerals']) == 10 and len(D['noun_notes']) == 10, '数词 10 / 名词要点 10')
chk(len(D['phrase_notes']) == 38 and all(len(r) == 3 for r in D['phrase_notes']), '短语易混用法 38 组 × 3 列')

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
for tid in ['meaning','cnmatch','spell','ipa','verb','phrase','confuse','tense','prep','pos','clausetype','senttype','functype','pattype','phrasematch']:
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
chk(len(re.findall(r'\bTODO\b', html)) == 0, 'html 无 TODO 标记')

print('=== 9. 文档与工程 ===')
import os
for f in ['README.md','CHANGELOG.md','SOURCES.md','CONTRIBUTING.md','LICENSE','LICENSE-DATA','.gitignore','.github/workflows/check.yml']:
    chk(os.path.exists(os.path.join(HERE, f)), '文件存在：%s' % f)
chk('OE.version' in html or 'version: DATA.meta.ver' in html, 'OE.version 暴露')
chk(os.path.exists(os.path.join(HERE, '试用手册', '教师试用手册.pdf')), '试用手册 PDF 存在')

print('\n' + ('全部通过' if not fails else '有 %d 项未通过' % len(fails)))
sys.exit(1 if fails else 0)
