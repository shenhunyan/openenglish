# -*- coding: utf-8 -*-
"""分级词库构建脚本（离线一次性）：合并三份开放数据 → 数据源/分级词库.json

数据源（均非官方词表，只作为「考试/学段参考范围」使用）：
1. ECDICT（github.com/skywind3000/ECDICT，MIT）：音标、词性/释义、词频 frq、柯林斯星级、考试标签
   → 取 8 个考试标签（zk/gk/cet4/cet6/ky/toefl/ielts/gre）共 14,942 词，并取全表 40 万词补全 KyleBing 独有词
2. KyleBing/english-vocabulary（BSD-3-Clause，词表源自 kajweb/dict）：初中/高中/四级/考研/专四/专八 6 份词表的词条成员资格
3. billyjr/pep-english-vocabulary（MIT）：PEP 小学 1–6 年级 901 行（含年级/册次/单元），去重 795 词
   → 小学 1–6 年级划分 + 单元；同时作为「学前 / 小学一上…六下」的依据

输出 `数据源/分级词库.json`：
  { "stages": [["pre","学前"],["p1","小学一年级"],…,["tem8","专八"]],
    "order":  ["zk","gk","cet4","cet6","ky","toefl","ielts","gre"],   // 位掩码顺序（ECDICT 标签）
    "rows": [ [word, ipa, pos, zh, stageMask, frq, collins, pepMask], ... ] }
  - stageMask: 位掩码（bit0..7 对应 order；bit8..10 = KyleBing 独有：cet4/kylist 等不重复）
  - pepMask:  位掩码（bit0..5 = 1–6 年级；bit6..17 = 三上..六下 册次；需配合 pep.json）
  - 小学单元明细在 `数据源/pep_units.json`（word → [grade, term, unitName, 中文]）
阶段（firstStage）规则（rule-based，均标注「非官方年级分配」）：
  pre  学前        PEP 1 年级 term1（53 词）
  p1   p6          按 PEP grade 2..6 / 1 年级 term2
  prep 小升初预备  } 取 zk 词按词频排序后：最常用 1/5
  j1/j2/j3 初一二三 } 后续 1/5、1/5、剩 2/5（按 frq 升序分档）
  bridge 初高衔接  gk 词最常用 1/5
  h1/h2/h3 高中    } 后续 1/5、1/5、剩 2/5
  cet4 / cet6 / ky / tem4 / tem8   按标签且不属于更早阶段
  ext  拓展        toefl / ielts / gre 且不属于更早阶段

运行：python 数据源/build_stage_words.py（在仓库根目录）
"""
import csv, json, re, os, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
T = os.environ.get('STAGE_SRC', '')  # 可选：源文件目录，默认同 temp 目录；仓库内不放 66MB 原表
T = T or os.path.join(os.path.dirname(HERE), '.stage_src')
T = r'C:/Users/Administrator/AppData/Local/Temp'

ECDICT = os.path.join(T, 'ecdict', 'ecdict.csv')
KB_DIR = T
PEP = os.path.join(T, 'pep', 'pep-english-vocabulary-main', 'public', 'data', 'pep_english_vocabulary_full.csv')

# 位序固定，改顺序需同步 模板.html 的 STAGE_BIT
ORDER = ['zk', 'gk', 'cet4', 'cet6', 'ky', 'toefl', 'ielts', 'gre']
KB_FILES = {'zk': 'kb_初中.jsonl', 'gk': 'kb_高中.jsonl', 'cet4': 'kb_四级.jsonl',
            'ky': 'kb_考研.jsonl', 'tem4': 'kb_专四.jsonl', 'tem8': 'kb_专八.jsonl'}
# KyleBing 独有的两个考试位（ECDICT 无此标签）
KB_EXTRA = ['tem4', 'tem8']
ALL_TAGS = ORDER + KB_EXTRA

# 阶段（有序）；firstStage 只能取这里的 id
STAGES = [
    ('pre', '学前'), ('p1', '小学一年级'), ('p2', '小学二年级'), ('p3', '小学三年级'),
    ('p4', '小学四年级'), ('p5', '小学五年级'), ('p6', '小学六年级'),
    ('prep', '小升初预备'), ('j1', '初一'), ('j2', '初二'), ('j3', '初三'),
    ('bridge', '初高衔接'), ('h1', '高一'), ('h2', '高二'), ('h3', '高三'),
    ('cet4', '大学四级'), ('cet6', '大学六级'), ('ky', '考研'),
    ('tem4', '专四'), ('tem8', '专八'), ('ext', '拓展（托福/雅思/GRE）'),
]


def ipa_fix(p):
    p = (p or '').strip().replace('ә', 'ə').replace('ε', 'ɛ').replace('є', 'ɛ').replace(':', 'ː')
    return re.sub(r'^[.,]+', '', p).replace("'", 'ˈ').replace('^', 'ˌ')


POSN = {'n': 'n.', 'v': 'v.', 'vt': 'v.', 'vi': 'v.', 'a': 'adj.', 'adj': 'adj.', 'ad': 'adv.', 'adv': 'adv.',
        'prep': 'prep.', 'conj': 'conj.', 'pron': 'pron.', 'num': 'num.', 'art': 'art.',
        'int': 'interj.', 'interj': 'interj.', 'aux': 'aux.'}


def parse_tr(t):
    """把 ECDICT 译文拆成 [(词性, 中文短义列表)]。
    每词性最多 4 个义项，单义项 ≤14 字；过滤 [计]/[经] 等领域行；
    若过滤后整条为空（如「汉堡包（等于hamburger）」「[医] 两足的」），回退取首行去前缀并截到 26 字。"""
    res = collections.OrderedDict()
    raw = (t or '').replace('\\r\\n', '\n').replace('\\n', '\n')
    lines = [x.strip() for x in raw.split('\n') if x.strip()]
    for l in lines:
        if l.startswith('[') or l.startswith('【'):
            continue
        m = re.match(r'^(n|vt|vi|v|a|adj|ad|adv|prep|conj|pron|num|art|int|interj|aux)\.\s*(.+)$', l)
        if m:
            pos = POSN[m.group(1)]
            res.setdefault(pos, [])
            for s in re.split(r'[,，;；]', m.group(2)):
                s = re.sub(r'^\[[^\]]{1,8}\]\s*', '', s.strip().strip('. '))
                s = re.sub(r'^【[^】]{1,8}】\s*', '', s)
                if s and len(s) <= 14 and s not in res[pos] and not s.startswith('['):
                    res[pos].append(s)
    res = collections.OrderedDict((k, v) for k, v in res.items() if v)
    if res:
        return res
    # 回退：取首个非领域行，去词性前缀后整句作释（可能超 14 字）
    for l in lines:
        raw = re.sub(r'^(n|vt|vi|v|a|adj|ad|adv|prep|conj|pron|num|art|int|interj|aux)\.\s*', '', l)
        raw = re.sub(r'^\[[^\]]{1,8}\]\s*', '', raw)
        raw = re.sub(r'^【[^】]{1,8}】\s*', '', raw).strip()
        if raw and not raw.startswith('['):
            parts = [x.strip().strip('. ') for x in re.split(r'[,，;；]', raw) if x.strip()][:2]
            if parts:
                res[''] = [p[:26] for p in parts]
                return res
    return res


def load_kb():
    sets = {}
    zhmap = {}
    for tag, f in KB_FILES.items():
        ws = set()
        for line in open(os.path.join(KB_DIR, f), encoding='utf-8'):
            line = line.strip()
            if not line:
                continue
            o = json.loads(line)
            w = o['word'].strip()
            if re.fullmatch(r"[A-Za-z][A-Za-z'\-]*", w):
                wl = w.lower()
                ws.add(wl)
                if wl not in zhmap:
                    trs = o.get('translations') or []
                    zh = '；'.join((t.get('translation') or '').strip() for t in trs if (t.get('translation') or '').strip())
                    ps = []
                    for t in trs:
                        tp = (t.get('type') or '').strip()
                        if tp and tp not in ps: ps.append(tp)
                    if zh:
                        zhmap[wl] = ('/'.join(ps), zh[:40])
        sets[tag] = ws
        print('KB', tag, len(ws))
    return sets, zhmap


def stage_of(row):
    """按行（w, ipa, pos, zh, mask, frq, col, pepMask）算 firstStage。"""
    w, ipa, pos, zh, mask, frq, col, pm = row[:8]

    def has(tag):
        i = ALL_TAGS.index(tag)
        return bool(mask & (1 << i))

    # 1) PEP 年级优先（学前=1 年级 term1；p1=1 年级 term2；p2..p6）
    if pm:
        tags = [t for t in ['pre', 'p1', 'p2', 'p3', 'p4', 'p5', 'p6']]
        bit = 0
        for i in range(12):            # 0=1上 1=1下 2=2上 ... 11=6下
            if pm & (1 << i):
                bit = i
                break
        if bit < 2:                     # 1 年级：上=pre, 下=p1
            return 'pre' if bit == 0 else 'p1'
        g = bit // 2 + 1                # 2..6
        return 'p%d' % g
    # 2) 考试标签
    if has('zk'):
        return 'prep'        # 占位，稍后 split_by_frq 按词频细分到 prep/j1/j2/j3
    if has('gk'): return 'bridge'
    if has('cet4'): return 'cet4'
    if has('cet6'): return 'cet6'
    if has('ky'): return 'ky'
    if has('tem4'): return 'tem4'
    if has('tem8'): return 'tem8'
    return 'ext'


def split_by_frq(rows, ids):
    """把一组行按 frq（小的在前=更常用）分成 len(ids) 档：前 k-1 份各占 1/5，最后一份占剩余 2/5。"""
    order = sorted(range(len(rows)), key=lambda i: (rows[i][5] or 10 ** 9, rows[i][0]))
    n = len(rows)
    out = []
    cut = [int(n * 1 / 5), int(n * 2 / 5), int(n * 3 / 5)]
    for i in order:
        if len(ids) == 4:
            k = 0 if i < cut[0] else (1 if i < cut[1] else (2 if i < cut[2] else 3))
        else:
            k = 0 if i < cut[0] else (1 if i < cut[1] else 2)
        out.append(ids[k])
    return out


def load_pep():
    rows = list(csv.DictReader(open(PEP, encoding='utf-8-sig')))
    units = {}
    masks = {}
    for r in rows:
        w = (r['english'] or '').strip()
        if not re.fullmatch(r"[A-Za-z][A-Za-z'\- ]*", w):
            continue
        wl = w.lower()
        if ' ' in wl:            # 短语（如 how old / the matter）：不进主词库，归入短语候选
            continue
        g = int(r['grade']); term = int(r['term'])
        bit = (g - 1) * 2 + (term - 1)      # 三上=0 .. 六下=11（PEP 从三年级起；1-2 年级为 PEP 新起点补充）
        m = masks.get(wl, 0) | (1 << bit) | (1 << (12 + g - 1))
        masks[wl] = m
        units.setdefault(wl, []).append([g, term, (r['unit name'] or '').strip(), w, (r['chinese'] or '').strip()])
    print('PEP words', len(masks))
    return masks, units


def pep_cn(units):
    out = {}
    for w, arr in units.items():
        cs = []
        for _, _, _, _, c in arr:
            c = (c or '').strip()
            if c and c not in cs:
                cs.append(c)
        if cs:
            out[w] = '；'.join(cs[:2])
    return out


def main():
    kb, kb_zh = load_kb()
    pep_mask, pep_units = load_pep()
    pepcn = pep_cn(pep_units)

    # 1) ECDICT 带标签词 + 全表（用于补 KyleBing 独有词）
    ec_tag = {}
    ec_all = {}
    for r in csv.DictReader(open(ECDICT, encoding='utf-8')):
        w = r['word']
        if not re.fullmatch(r"[A-Za-z][A-Za-z'\-]*", w):
            continue
        wl = w.lower()
        if wl not in ec_all:
            ec_all[wl] = r
        if (r['tag'] or '').strip() and wl not in ec_tag:
            ec_tag[wl] = r

    # 2) 并集
    words = set(ec_tag) | set().union(*kb.values()) | set(pep_mask)
    # 只为小学 1-2 年级（PEP 旧版从 3 年级起，1-2 年级 PEP 新起点另有 1-2 册）——先按 pep 数据自身；不额外造词
    rows = []
    noinfo = 0
    for w in sorted(words):
        r = ec_tag.get(w) or ec_all.get(w)
        mask = 0
        tags = []
        if r is not None:
            ts = (r['tag'] or '').split()
            for i, t in enumerate(ORDER):
                if t in ts:
                    mask |= (1 << i); tags.append(t)
        for j, t in enumerate(KB_EXTRA):
            if w in kb[t]:
                mask |= (1 << (len(ORDER) + j)); tags.append(t)
        # KyleBing 成员资格（无 ECDICT 标签时补上）
        for i, t in enumerate(ORDER):
            if t in kb and w in kb[t] and not (mask & (1 << i)):
                mask |= (1 << i)
        if mask == 0 and w in pep_mask:
            mask = 0  # 仅 PEP 小学词：无考试标签，仍保留（由 pepMask 标年级）
        if r is None:
            noinfo += 1
            ipa = ''; frq = 0; col = 0
            pos, zh = kb_zh.get(w, ('', ''))
            zh = pepcn.get(w, '') or zh
        else:
            d = parse_tr(r['translation'])
            pos = '/'.join(k for k in d if k)
            zh = '；'.join('；'.join(v[:4]) for v in d.values())
            # 小学词优先用 PEP 教材释义（更贴近学生认知，且去掉了 ECDICT 的冷僻义）
            if w in pepcn and pep_mask.get(w) and (r['frq'] in ('0', '', None) or int(r['frq']) > 3000 or len(zh) > 40):
                zh = pepcn[w]
            if not zh and w in pepcn:
                zh = pepcn[w]
            if not zh and w in kb_zh:
                pos = pos or kb_zh[w][0]
                zh = kb_zh[w][1]
            ipa = ipa_fix(r['phonetic'])
            frq = int(r['frq'] or 0)
            col = int(r['collins'] or 0)
        rows.append([w, ipa, pos, zh, mask, frq, col, pep_mask.get(w, 0), ''])

    # 阶段：先按规则，再对 zk/gk 组按 frq 分档
    zk_rows = []; gk_rows = []
    for r in rows:
        r[8] = stage_of(r)
        if r[8] == 'prep': zk_rows.append(r)
        elif r[8] == 'bridge': gk_rows.append(r)
    for r, st in zip([x for x in rows if x[8] == 'prep'], split_by_frq(zk_rows, ['prep', 'j1', 'j2', 'j3'])):
        r[8] = st
    for r, st in zip([x for x in rows if x[8] == 'bridge'], split_by_frq(gk_rows, ['bridge', 'h1', 'h2', 'h3'])):
        r[8] = st

    meta = {
        'stages': [[k, n] for k, n in STAGES],
        'order': ORDER, 'kb_extra': KB_EXTRA, 'ts': [k for k in ALL_TAGS],
    }
    json.dump(pep_units, open(os.path.join(HERE, 'pep_units.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

    print('total words', len(rows), 'noinfo', noinfo)
    print('units bytes', os.path.getsize(os.path.join(HERE, 'pep_units.json')))
    cnt = collections.Counter()
    for row in rows:
        m = row[4]
        for i, t in enumerate(ALL_TAGS):
            if m & (1 << i):
                cnt[t] += 1
        if row[7]:
            cnt['pep'] += 1
    print(dict(cnt))
    # 紧凑导出（给页面注入用）：[w, ipa, pos, zh(≤30字), stageIdx, frq]
    sidx = {k: i for i, (k, _) in enumerate(STAGES)}
    def trim(z):
        z = re.sub(r'^\s*', '', z or '')
        return z if len(z) <= 30 else z[:30] + '…'
    compact = [[r[0], r[1], r[2], trim(r[3]), sidx[r[8]], r[5]] for r in rows]
    meta['stage_keys'] = [k for k, _ in STAGES]
    meta['stage_names'] = [n for _, n in STAGES]
    # 极少数无释义词（如 overriding）：用词形还原后的词干释义兜底
    miss = [c for c in compact if not c[3]]
    if miss:
        by = {c[0]: c for c in compact}
        for c in miss:
            w = c[0]
            for suf, add in (('ing', 'e'), ('ing', ''), ('ed', ''), ('ed', 'e'), ('s', ''), ('es', ''), ('ies', 'y')):
                if w.endswith(suf):
                    stem = w[:len(w)-len(suf)] + add
                    if stem in by and by[stem][3]:
                        c[3] = '（' + stem + ' 的变形）' + by[stem][3][:24]
                        break
        print('patched no-zh', len(miss), [c[0] for c in miss if not c[3]])
    json.dump({'meta': meta, 'rows': compact}, open(os.path.join(HERE, '分级词库紧凑.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, separators=(',', ':'))
    print('compact bytes', os.path.getsize(os.path.join(HERE, '分级词库紧凑.json')))
    print('sample', rows[:3])


if __name__ == '__main__':
    main()
