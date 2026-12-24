# -*- coding: utf-8 -*-
"""v0.7 分级词库构建：以**人教版教材**为主线划分阶段；并入人教新起点；每词加考试级别位掩码；导出教材单元明细

v0.7 相对 v0.6：
  ① 小学 1–6 年级 = 人教 PEP（2024 版，一年级起点）+ 人教新起点（2012 版，一年级起点）两套合并（低年级词数补齐）
  ② 每词第 7 列 examMask：10 位考试级别掩码（zk 中考 / gk 高考 / cet4 / cet6 / ky 考研 / toefl / ielts / gre / tem4 专四 / tem8 专八）
     来源：ECDICT tag（8 位）+ KyleBing 词表集合（外部词表/kylebing_sets.json，补专四专八）
  ③ 另出 教材单元.json：册次 → 单元 → 词（含 PEP / 新起点 / 新目标 / 人教 2019 高中 / 新概念 各册）
  行结构：[词, 音标, 词性, 释义(≤30字), stageIdx, 词频, examMask]

数据源（均为公开可查的教材词汇表整理，仅作学习参考范围，不是官方电子词表）：
1. 人教 PEP 小学英语 12 册（1–6 年级上下）+ 人教新目标初中 6 册（7 上–9 下）+ 人教高中 2019 7 册
   （必修一二三 + 选择性必修一二三四）→ 数据源/教材词表/{小学_pep,初中_新目标,高中_2019}.json
2. 学前：剑桥少儿英语预备级（Pre-Starters 阶段通行词表）134 词 → 教材词表/学前_剑桥预备.json
3. 小升初预备：人教版小升初英语必记词汇（查字典小学网整理）→ 教材词表/小升初_必记.json
4. 初高衔接：新概念英语 1/2 册（NCE1、NCE2）词表 → 教材词表/新概念.json
   （NCE3 补高三；NCE4 仅少量入拓展，不并入前段）
5. ECDICT（MIT）全表：为无音标的教材词补英式音标、词性、中文释义；课标 zk/gk 词补漏
6. 后段（大学四级、六级、考研、专四、专八、拓展）沿用 v0.5 的 ECDICT 标签 + KyleBing 词表结果

阶段规则（21 个 stage key 保持不变，仅重排词源）：
  pre  学前        剑桥少儿预备级 134 词
  p1..p6 小学1-6   PEP 各年级上下册（一年级上下/…/六年级上下）
  prep 小升初预备  小升初必记（去掉已在小学的词）
  j1/j2/j3 初一二三 新目标：七上下 / 八上下 / 九上下
  bridge 初高衔接  新概念 1+2 册（去掉已在小学/初中的词）
  h1/h2/h3 高中    必修一二 / 必修三+选必一 / 选必二三 + 新概念3
  cet4 / cet6 / ky / tem4 / tem8 / ext  同 v0.5

去重规则：按 stage 顺序，词第一次出现即归属该阶段（更早阶段优先）。
字段：[词, 音标, 词性, 释义(≤30字), stageIdx, 词频]
另出 units 明细：数据源/pep_units.json 继续用（PEP 小单元），新增 教材单元明细 教材词表/单元明细.json（可选）。

运行：python 数据源/build_stage_words_v2.py
"""
import csv, json, os, re, collections

HERE = os.path.dirname(os.path.abspath(__file__))
TB = os.path.join(HERE, '教材词表')
TMP = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Temp', 'ecdict', 'ecdict.csv')
# 临时兜底：若 LOCALAPPDATA 不存在则用旧路径
if not os.path.exists(TMP):
    TMP = os.path.join(os.environ.get('TEMP', ''), 'ecdict', 'ecdict.csv')

STAGE_KEYS = ['pre', 'p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'prep', 'j1', 'j2', 'j3',
              'bridge', 'h1', 'h2', 'h3', 'cet4', 'cet6', 'ky', 'tem4', 'tem8', 'ext']
STAGE_NAMES = ['学前', '小学一年级', '小学二年级', '小学三年级', '小学四年级', '小学五年级', '小学六年级',
               '小升初预备', '初一', '初二', '初三', '初高衔接', '高一', '高二', '高三',
               '大学四级', '大学六级', '考研', '专四', '专八', '拓展（托福/雅思/GRE）']
SIDX = {k: i for i, k in enumerate(STAGE_KEYS)}

# 考试级别位（v0.7）：与页面 EXAM_BITS 一致
EXAM_KEYS = ['zk', 'gk', 'cet4', 'cet6', 'ky', 'toefl', 'ielts', 'gre', 'tem4', 'tem8']
EXAM_NAMES = ['中考', '高考', '四级', '六级', '考研', '托福', '雅思', 'GRE', '专四', '专八']
EXAM_BIT = {k: 1 << i for i, k in enumerate(EXAM_KEYS)}

KB_SETS = os.path.join(HERE, '外部词表', 'kylebing_sets.json')


def clean_txt(x):
    x = str(x or '').strip()
    x = x.replace('\u3000', ' ').replace('\xa0', ' ')
    x = re.sub(r'\s+', ' ', x)
    return x


def norm_word(w):
    w = clean_txt(w)
    w = w.replace('英 美 ', '').replace('英美', '')
    w = w.replace('（', '(').replace('）', ')')
    w = w.strip().lower()
    w = w.strip(' /;')
    # 规范多空格与连字符
    w = re.sub(r'\s*-\s*', '-', w) if ' - ' in w else w
    w = re.sub(r'\s+', ' ', w)
    return w


WORD_RE = re.compile(r"^[a-z][a-z'\-\./ ]{0,28}$")


def ok_word(w):
    if not w or not WORD_RE.match(w):
        return False
    if w.endswith('/') or '//' in w or '@' in w:
        return False
    # 排除纯标点/数字/超长
    if len(w) > 30:
        return False
    return True


def load_tb(name):
    return json.load(open(os.path.join(TB, name), encoding='utf-8'))


def ipa_fix(p):
    p = clean_txt(p).strip('[]/ ')
    # ECDICT 旧标注法 -> IPA
    p = p.replace('ә', 'ə').replace('ε', 'ɛ').replace('є', 'ɛ').replace(':', 'ː')
    p = re.sub(r'^[.,]+', '', p).replace("'", 'ˈ').replace('^', 'ˌ')
    return p.strip()


POS_MAP = {
    'n': 'n.', 'v': 'v.', 'vt': 'vt.', 'vi': 'vi.', 'a': 'adj.', 'adj': 'adj.', 'ad': 'adv.', 'adv': 'adv.',
    'prep': 'prep.', 'conj': 'conj.', 'pron': 'pron.', 'num': 'num.', 'art': 'art.',
    'int': 'interj.', 'interj': 'interj.', 'aux': 'aux.', 'modal': 'modal v.', 'phr': 'phr.',
    'abbr': 'abbr.', 'det': 'det.',
}


def split_pos_zh(zh):
    """把 'n. 灯笼；提灯 vt. 装上提灯' 拆成 (pos 前缀, 纯中文释义)"""
    zh = clean_txt(zh)
    pos = []
    rest = zh
    while True:
        m = re.match(r'^(n|vt|vi|v|a|adj|ad|adv|prep|conj|pron|num|art|int|interj|aux|modal|phr|abbr|det)\.\s*', rest)
        if not m:
            break
        pos.append(POS_MAP[m.group(1)])
        rest = rest[m.end():]
    return '/'.join(dict.fromkeys(pos)), clean_txt(rest)


def build():
    sm = load_tb('小学_pep.json')
    cz = load_tb('初中_新目标.json')
    hs = load_tb('高中_2019.json')
    qian = load_tb('学前_剑桥预备.json')
    xsc = load_tb('小升初_必记.json')
    nce = load_tb('新概念.json')
    xqd = load_tb('小学_新起点.json')          # v0.7：人教新起点（2012 版，一年级起点）12 册
    xqd_csv = os.path.join(TB, '小学_新起点_分年级.csv')

    # ---- 教材单元明细（v0.7）：册次 → 单元 → 词 ----
    tb_books = []
    def snap(book_id, name, stage_key, units):
        """units: [(unit, [word, ...])] → 计入 tb_books"""
        arr = []
        for unit, ws in units:
            ws2 = []
            for w in ws:
                ww = norm_word(w)
                if ok_word(ww) and ww not in ws2:
                    ws2.append(ww)
            if ws2:
                arr.append([unit, ws2])
        tb_books.append({'id': book_id, 'name': name, 'stage': stage_key, 'units': arr})

    # ---- ECDICT：音标/词性/释义/词频兜底，+ 课标 zk/gk 补漏 ----
    ec = {}
    ec_zk, ec_gk = set(), set()
    if os.path.exists(TMP):
        with open(TMP, encoding='utf-8') as f:
            for r in csv.DictReader(f):
                w = r['word']
                if not w or not WORD_RE.match(w.lower()):
                    continue
                wl = w.lower()
                if wl not in ec:
                    ec[wl] = r
                tags = (r.get('tag') or '').split()
                if 'zk' in tags:
                    ec_zk.add(wl)
                if 'gk' in tags:
                    ec_gk.add(wl)
    print('ECDICT rows', len(ec), 'zk', len(ec_zk), 'gk', len(ec_gk))

    # ---- 按阶段收集（word -> 信息） ----
    stage_of = {}      # word -> stageIdx
    info = {}          # word -> {ipa,pos,zh,frq,src}

    def put(word, stage_key, ipa='', pos='', zh='', frq=0, src=''):
        w = norm_word(word)
        if not ok_word(w) or w in stage_of:
            return
        stage_of[w] = SIDX[stage_key]
        info[w] = {'ipa': ipa_fix(ipa), 'pos': pos, 'zh': clean_txt(zh), 'frq': frq, 'src': src}

    # 学前：剑桥预备
    for w, z in qian.items():
        put(w, 'pre', pos='', zh=z, src='剑桥预备')

    # 小学：人教 PEP 12 册（2024 版）+ 人教新起点 12 册（2012 版）→ p1..p6
    CN_NUM = {'yi': '一', 'er': '二', 'san': '三', 'si': '四', 'wu': '五', 'liu': '六'}
    CN_ORD = {'yi': '一', 'er': '二', 'san': '三', 'si': '四', 'wu': '五', 'liu': '六'}
    for grade, gp in [('yi', 'p1'), ('er', 'p2'), ('san', 'p3'), ('si', 'p4'), ('wu', 'p5'), ('liu', 'p6')]:
        for suffix, half in [('shang', '上'), ('xia', '下')]:
            b = grade + suffix
            units = []
            for blk in sm.get(b, []):
                rows = blk.get('rows', [])
                for en, ph, zh in rows:
                    put(en, gp, ipa=ph or '', zh=zh, src='PEP小学')
                units.append([blk.get('unit', ''), [en for en, _, _ in rows]])
            snap('pep_' + b, '人教PEP·' + CN_NUM[grade] + '年级' + half + '册', gp, units)
    for grade, gp in [('一', 'p1'), ('二', 'p2'), ('三', 'p3'), ('四', 'p4'), ('五', 'p5'), ('六', 'p6')]:
        for half in ('上', '下'):
            b = grade + half
            units = []
            for blk in xqd.get(b, []):
                rows = blk.get('rows', [])
                for en, ph, zh in rows:
                    put(en, gp, ipa=ph or '', zh=zh, src='新起点')
                units.append([blk.get('unit', ''), [en for en, _, _ in rows]])
            snap('xqd_' + b, '人教新起点·' + grade + '年级' + half + '册', gp, units)
    # 新起点分年级 CSV（grade 1..6，含单元名）只补词，不进单元明细
    if os.path.exists(xqd_csv):
        with open(xqd_csv, encoding='utf-8-sig') as f:
            for r in csv.DictReader(f):
                g = int(r.get('grade') or 0)
                if not (1 <= g <= 6):
                    continue
                put(r.get('english') or '', 'p%d' % g, ipa=(r.get('phonetic') or '').strip().strip('/'),
                    zh=(r.get('chinese') or '').strip(), src='新起点CSV')

    # 小升初预备
    for w, z in xsc.items():
        put(w, 'prep', zh=z, src='小升初必记')

    # 初中新目标 6 册 → j1..j3（跳过 primary=True 的拓展块）
    CJ = {'qishang': ('七年级上册', 'j1'), 'qixia': ('七年级下册', 'j1'), 'bashang': ('八年级上册', 'j2'),
          'baxia': ('八年级下册', 'j2'), 'jiushang': ('九年级上册', 'j3'), 'jiuxia': ('九年级下册', 'j3')}
    for b in ['qishang', 'qixia', 'bashang', 'baxia', 'jiushang', 'jiuxia']:
        nm, stage = CJ[b]
        units = []
        for blk in cz.get(b, []):
            if blk.get('primary'):
                continue
            rows = blk.get('rows', [])
            for en, ph, zh in rows:
                put(en, stage, ipa=ph or '', zh=zh, src='新目标初中')
            units.append([blk.get('unit', ''), [en for en, _, _ in rows]])
        snap('cz_' + b, '人教新目标·' + nm, stage, units)

    # 初高衔接：新概念 1 + 2
    def nce_rows(book):
        out = []
        for k, rows in nce.items():
            if k.split('-')[0] != book:
                continue
            for w, ph, pos, zh in rows:
                out.append((w, ph, pos, zh))
        return out
    for book in ('1', '2'):
        for w, ph, pos, zh in nce_rows(book):
            p, z = split_pos_zh(zh) if not pos else (POS_MAP.get(pos.strip('.'), pos), clean_txt(zh))
            put(w, 'bridge', ipa=ph, pos=pos, zh=zh, src='新概念' + book)

    # 高中：必修一二 / 必修三+选必一 / 选必二三 + 新概念 3
    HS_STAGE = {'必修一': 'h1', '必修二': 'h1', '必修三': 'h2', '选必一': 'h2', '选必二': 'h3', '选必三': 'h3', '选必四': 'h3'}
    for b in ['必修一', '必修二', '必修三', '选必一', '选必二', '选必三', '选必四']:
        stage = HS_STAGE[b]
        units = []
        for unit, rows in hs.get(b, []):
            for en, ph, zh in rows:
                put(en, stage, ipa=ph or '', zh=zh, src='人教高中')
            units.append([unit, [en for en, _, _ in rows]])
        snap('hs_' + b, '人教2019高中·' + b, stage, units)
    for w, ph, pos, zh in nce_rows('3'):
        put(w, 'h3', ipa=ph, pos=pos, zh=zh, src='新概念3')

    # 新概念 1-3 册按 10 课一组作单元明细
    for book, bs in [('1', 'bridge'), ('2', 'bridge'), ('3', 'h3')]:
        rows = nce_rows(book)
        groups = {}
        for k in nce:
            if k.split('-')[0] != book:
                continue
            les = int(k.split('-')[1])
            gid = (les - 1) // 10 * 10 + 1
            groups.setdefault(gid, []).extend([w for w, ph, pos, zh in nce[k]])
        units = [['Lesson %d-%d' % (g, g + 9), groups[g]] for g in sorted(groups)]
        snap('nce_' + book, '新概念英语·第' + book + '册', bs, units)
    print('教材册次', len(tb_books), '单元数', sum(len(b['units']) for b in tb_books),
          '词条', sum(len(u[1]) for b in tb_books for u in b['units']))

    # 课标补漏（zk → j3 复习；gk → h3 复习）
    for w in sorted(ec_zk):
        if w not in stage_of:
            put(w, 'j3', src='课标zk补漏')
    for w in sorted(ec_gk):
        if w not in stage_of:
            put(w, 'h3', src='课标gk补漏')

    # 后段 15..20：沿用 v0.5 结果（从 数据源/分级词库紧凑.json 里取 stageIdx>=15 的词）
    old = json.load(open(os.path.join(HERE, '分级词库紧凑.json'), encoding='utf-8'))
    old_rows = old['rows']
    back_kept = 0
    for r in old_rows:
        if r[4] >= 15:
            w = norm_word(r[0])
            if w and w not in stage_of:
                stage_of[w] = r[4]
                info[w] = {'ipa': r[1], 'pos': r[2], 'zh': r[3], 'frq': r[5], 'src': 'v0.5后段'}
                back_kept += 1
    print('后段沿用', back_kept)

    # ---- 考试级别掩码（v0.7）：ECDICT tag ∪ KyleBing 词表 ----
    kb_sets = {}
    if os.path.exists(KB_SETS):
        kb_sets = json.load(open(KB_SETS, encoding='utf-8'))
    exam_mask = {}
    for t in ('zk', 'gk', 'cet4', 'cet6', 'ky'):
        for w in kb_sets.get(t, []):
            exam_mask[w.lower()] = exam_mask.get(w.lower(), 0) | EXAM_BIT[t]
    for t in ('tem4', 'tem8'):
        for w in kb_sets.get(t, []):
            exam_mask[w.lower()] = exam_mask.get(w.lower(), 0) | EXAM_BIT[t]
    # ECDICT tag 补充（toefl/ielts/gre 只来自 ECDICT；其余取并集）
    ec_exam = {}
    if os.path.exists(TMP):
        with open(TMP, encoding='utf-8') as f:
            for r in csv.DictReader(f):
                w = (r.get('word') or '').lower()
                ts = (r.get('tag') or '').split()
                if not ts:
                    continue
                m = 0
                for t in ts:
                    if t in EXAM_BIT:
                        m |= EXAM_BIT[t]
                if m:
                    ec_exam[w] = ec_exam.get(w, 0) | m
    # ---- 组装行：教材词补 ECDICT 音标/释义/词频 + 考试级别掩码 ----
    rows = []
    nozh = 0
    dropped = 0
    for w, si in stage_of.items():
        d = info[w]
        e = ec.get(w)
        ipa = d['ipa']
        zh = d['zh']
        pos = d['pos']
        frq = 0
        # 清洗残缺音标（源页偶有 ']/[' 之类残片）
        ipa = ipa.strip().strip('[]/ ')
        if ipa and not re.search(r'[a-zA-Zæɑɒɔɪʊɛəɜŋʃʒθðʌˈˌ]', ipa):
            ipa = ''
        if e is not None:
            frq = int(e.get('frq') or 0)
            if not ipa:
                ipa = ipa_fix(e.get('phonetic') or '')
            if not pos:
                # 从 ECDICT 译文各行的词性前缀汇总（n./v./adj. ...）
                tr0 = (e.get('translation') or '').replace('\\r\\n', '\n').replace('\\n', '\n')
                ps = []
                for ln in tr0.split('\n'):
                    m0 = re.match(r'^(n|vt|vi|v|a|adj|ad|adv|prep|conj|pron|num|art|int|interj|aux)\.\s', ln.strip())
                    if m0:
                        p0 = POS_MAP[m0.group(1)]
                        if p0 not in ps:
                            ps.append(p0)
                if ps:
                    pos = '/'.join(ps[:3])
            if not zh:
                tr = (e.get('translation') or '').replace('\\r\\n', '\n').replace('\\n', '\n')
                lines = [l.strip() for l in tr.split('\n') if l.strip() and not l.strip().startswith('[') and not l.strip().startswith('【')]
                tr1 = lines[0] if lines else ''
                p2, z2 = split_pos_zh(tr1)
                pos = pos or p2
                zh = z2
        # 仍无释义：尝试词形还原（-ing/-ed/-s 等）兜底；拿不到就丢弃（多为课标补漏残词如 cance/f）
        if not zh:
            for suf, add in (('ing', ''), ('ing', 'e'), ('ed', ''), ('ed', 'e'), ('s', ''), ('es', ''), ('ies', 'y'), ('er', ''), ('er', 'e'), ('ly', ''), ('ion', ''), ('ion', 'e')):
                if w.endswith(suf) and len(w) > len(suf) + 1:
                    stem = w[:-len(suf)] + add
                    if stem in stage_of and info[stem]['zh']:
                        zh = '（' + stem + ' 的变形）' + info[stem]['zh'][:22]
                        break
        if not zh:
            dropped += 1
            continue
        # 去掉释义里重复的词性前缀（如「n. 灯笼；提灯」「vt.& vi. 申请」）
        while True:
            m0 = re.match(r'^(n|vt|vi|v|a|adj|ad|adv|prep|conj|pron|num|art|int|interj|aux|modal|phr|abbr|det)\.(\s*&\s*(vt|vi|n|v|a|adj|adv|prep))?\s*', zh)
            if not m0:
                break
            zh = zh[m0.end():]
        if not zh:
            dropped += 1
            continue
        zh = zh.replace(';', '；').replace(', ', '，').strip(' ；;')
        if len(zh) > 30:
            zh = zh[:30]
        em = exam_mask.get(w, 0) | ec_exam.get(w, 0)
        rows.append([w, ipa, pos, zh, si, frq, em])
    print('丢弃无释义条目', dropped)

    rows.sort(key=lambda r: (r[4], r[5] if r[5] else 10 ** 7, r[0]))
    print('总词条', len(rows), '无释义', nozh)
    # 考试标签统计
    ctag = collections.Counter()
    for r in rows:
        for i, k in enumerate(EXAM_KEYS):
            if r[6] & (1 << i):
                ctag[EXAM_NAMES[i]] += 1
    print('考试级别覆盖', dict(ctag))
    print('无任何考试标签', sum(1 for r in rows if not r[6]))
    cnt = collections.Counter(r[4] for r in rows)
    for i, k in enumerate(STAGE_KEYS):
        print(f'{i:2d} {k:7s} {STAGE_NAMES[i]:10s} {cnt.get(i, 0):5d}')
    print('前段(0-14)', sum(cnt.get(i, 0) for i in range(15)))

    with open(os.path.join(HERE, '教材单元.json'), 'w', encoding='utf-8') as f:
        json.dump({'ver': 'v0.7', 'books': tb_books}, f, ensure_ascii=False, separators=(',', ':'))
    print('教材单元.json', os.path.getsize(os.path.join(HERE, '教材单元.json')), 'bytes')

    meta = {
        'stage_keys': STAGE_KEYS, 'stage_names': STAGE_NAMES,
        'ver': 'v0.7', 'source': '人教版教材为主线（PEP小学+人教新起点/新目标初中/人教2019高中）+ 剑桥预备/小升初必记/新概念1-3',
        'exam_keys': EXAM_KEYS, 'exam_names': EXAM_NAMES,
    }
    out = {'meta': meta, 'rows': rows}
    with open(os.path.join(HERE, '分级词库紧凑.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
    print('written', os.path.getsize(os.path.join(HERE, '分级词库紧凑.json')), 'bytes')
    # 简单自检
    for w in ['lantern', 'heritage', 'calligraphy', 'apple', 'friendship', 'the']:
        for r in rows:
            if r[0] == w:
                print(' ', w, r[1], r[2], r[3], STAGE_NAMES[r[4]], r[5], 'mask', r[6])
                break


if __name__ == '__main__':
    build()
