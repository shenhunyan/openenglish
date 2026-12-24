# -*- coding: utf-8 -*-
"""v0.6 分级词库构建：以**人教版教材**为主线划分阶段（替代 v0.5 的词频规则）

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

    # 小学 PEP 12 册（51jiaoxi 核心词）+ PEP 全册补充分级表（billyjr，含 1-2 年级）→ p1..p6
    for stage, books in [('p1', ['yishang', 'yixia']), ('p2', ['ershang', 'erxia']),
                         ('p3', ['sanshang', 'sanxia']), ('p4', ['sishang', 'sixia']),
                         ('p5', ['wushang', 'wuxia']), ('p6', ['liushang', 'liuxia'])]:
        for b in books:
            for blk in sm.get(b, []):
                for en, ph, zh in blk.get('rows', []):
                    put(en, stage, ipa=ph or '', zh=zh, src='PEP小学')
    # PEP 分年级补充（grade 1..6 → p1..p6）：一年级/二年级只有 51jiaoxi 的「核心词」，用这份补全
    pep_csv = os.path.join(TB, '小学_pep_补充.csv')
    if os.path.exists(pep_csv):
        with open(pep_csv, encoding='utf-8-sig') as f:
            for r in csv.DictReader(f):
                g = int(r.get('grade') or 0)
                if not (1 <= g <= 6):
                    continue
                en = r.get('english') or ''
                zh = (r.get('chinese') or '').strip()
                ph = (r.get('phonetic') or '').strip().strip('/')
                put(en, 'p%d' % g, ipa=ph, zh=zh, src='PEP补充')

    # 小升初预备
    for w, z in xsc.items():
        put(w, 'prep', zh=z, src='小升初必记')

    # 初中新目标 6 册 → j1..j3（跳过 primary=True 的拓展块）
    for stage, books in [('j1', ['qishang', 'qixia']), ('j2', ['bashang', 'baxia']),
                         ('j3', ['jiushang', 'jiuxia'])]:
        for b in books:
            for blk in cz.get(b, []):
                if blk.get('primary'):
                    continue
                for en, ph, zh in blk.get('rows', []):
                    put(en, stage, ipa=ph or '', zh=zh, src='新目标初中')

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
    for stage, books in [('h1', ['必修一', '必修二']), ('h2', ['必修三', '选必一']),
                         ('h3', ['选必二', '选必三', '选必四'])]:
        for b in books:
            for unit, rows in hs.get(b, []):
                for en, ph, zh in rows:
                    put(en, stage, ipa=ph or '', zh=zh, src='人教高中')
    for w, ph, pos, zh in nce_rows('3'):
        put(w, 'h3', ipa=ph, pos=pos, zh=zh, src='新概念3')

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

    # ---- 组装行：教材词补 ECDICT 音标/释义/词频 ----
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
        rows.append([w, ipa, pos, zh, si, frq])
    print('丢弃无释义条目', dropped)

    rows.sort(key=lambda r: (r[4], r[5] if r[5] else 10 ** 7, r[0]))
    print('总词条', len(rows), '无释义', nozh)
    cnt = collections.Counter(r[4] for r in rows)
    for i, k in enumerate(STAGE_KEYS):
        print(f'{i:2d} {k:7s} {STAGE_NAMES[i]:10s} {cnt.get(i, 0):5d}')
    print('前段(0-14)', sum(cnt.get(i, 0) for i in range(15)))

    meta = {
        'stage_keys': STAGE_KEYS, 'stage_names': STAGE_NAMES,
        'ver': 'v0.6', 'source': '人教版教材为主线（PEP小学/新目标初中/人教2019高中）+ 剑桥预备/小升初必记/新概念1-3',
    }
    out = {'meta': meta, 'rows': rows}
    with open(os.path.join(HERE, '分级词库紧凑.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
    print('written', os.path.getsize(os.path.join(HERE, '分级词库紧凑.json')), 'bytes')
    # 简单自检
    for w in ['lantern', 'heritage', 'calligraphy', 'apple', 'friendship', 'the']:
        for r in rows:
            if r[0] == w:
                print(' ', w, r[1], r[2], r[3], STAGE_NAMES[r[4]], r[5])
                break


if __name__ == '__main__':
    build()
