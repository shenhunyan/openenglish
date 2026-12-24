# -*- coding: utf-8 -*-
"""v0.8 数据治理：给分级词库补音标 / 词性，修正明显的拼写错误，并清理教材单元中的未收录词。

只做「补空」和「改错」，不新增、不删除单词（教材表里删掉 1 个源页残缺的专名）。
运行：python 数据源/fix_stage_words.py
"""
import io, os, re, json, csv

HERE = os.path.dirname(os.path.abspath(__file__))
ECDICT = r'C:/Users/Administrator/AppData/Local/Temp/ecdict/ecdict.csv'

# 明显的拼写错误 → 正确写法（改后若与已有词重复则只保留先出现者）
TYPO_FIX = {
    'granddaughger': 'granddaughter',
    'oclock': "o'clock",
    'tabletennis': 'table tennis',
    'imited': 'limited',
}

# ECDICT 无词性可推时的兜底
MANUAL_POS = {
    'is': 'v.', 'are': 'v.', 'was': 'v.', 'were': 'v.', 'has': 'v.', 'am': 'v.',
    'mr': 'n.', 'mrs': 'n.', 'ms': 'n.', 'dr': 'n.', 'sir': 'n.', 'madam': 'n.',
    'tv': 'n.', 'cd': 'n.', 'dvd': 'n.', 'vcd': 'n.', 'usa': 'n.', 'prc': 'n.', 'pe': 'n.',
    'app': 'n.', 'ok': 'adj.', 'sorry': 'adj.', 'hello': 'interj.', 'hi': 'interj.',
    'bye': 'interj.', 'yes': 'adv.', 'no': 'adv.', 'o\'clock': 'adv.', 'p.m.': 'adv.',
    'a.m.': 'adv.', 'let\'s': 'v.', 'can\'t': 'v.', 'don\'t': 'v.',
}


def ipa_fix(p):
    p = (p or '').strip().strip('[]/ ')
    if not p:
        return ''
    p = p.replace('ә', 'ə').replace('ε', 'ɛ').replace('є', 'ɛ').replace(':', 'ː')
    p = p.replace('ɡ', 'g')
    p = re.sub(r'^[.,]+', '', p).replace("'", 'ˈ').replace('^', 'ˌ')
    return p


def pos_from_ecdict(tr, exchange):
    tr = (tr or '').lstrip()
    m = re.match(r'^([a-z]+)\.', tr)
    if m:
        t = m.group(1)
        mp = {'n': 'n.', 'pl': 'n.', 'v': 'v.', 'vt': 'vt.', 'vi': 'vi.', 'adj': 'adj.', 'adv': 'adv.',
              'prep': 'prep.', 'conj': 'conj.', 'pron': 'pron.', 'num': 'num.', 'art': 'art.',
              'interj': 'interj.', 'abbr': 'abbr.', 'aux': 'aux.', 'modal': 'aux.', 'int': 'interj.'}
        if t in mp:
            return mp[t]
    ex = exchange or ''
    if re.search(r'(^|/)1:s($|/)', ex):
        return 'n.'
    if re.search(r'1:(3|i|pd|p|d|t)(/|$)', ex) or '0:' in ex and re.search(r'1:', ex):
        return 'v.'
    return ''


def load_ecdict():
    out = {}
    if not os.path.exists(ECDICT):
        print('!! 找不到 ECDICT，跳过补音标/词性')
        return out
    rd = csv.reader(io.open(ECDICT, encoding='utf-8', errors='ignore'))
    h = next(rd)
    ix = {k: i for i, k in enumerate(h)}
    for row in rd:
        if len(row) < len(h):
            continue
        w = row[ix['word']].strip()
        low = w.lower()
        if low not in out or w == low:
            out[low] = (row[ix['phonetic']], row[ix['translation']], row[ix['exchange']])
    return out


def main():
    p = os.path.join(HERE, '分级词库紧凑.json')
    d = json.load(io.open(p, encoding='utf-8'))
    rows = d['rows']
    ec = load_ecdict()
    have = {r[0] for r in rows}

    # 1) 拼写修正
    fixed = 0
    for r in rows:
        w = r[0]
        if w in TYPO_FIX:
            nw = TYPO_FIX[w]
            if nw in have:
                r[0] = None          # 已存在同词，删掉错形
            else:
                r[0] = nw
                have.add(nw)
            fixed += 1
    rows = [r for r in rows if r[0]]
    have = {r[0] for r in rows}
    d['rows'] = rows

    # 2) 补音标 / 词性
    n_ipa = n_pos = 0
    for r in rows:
        w = r[0]
        if ' ' in w or not re.match(r'^[a-zA-Z\'\-]+$', w):
            continue
        e = ec.get(w.lower())
        if not e:
            continue
        ph, tr, ex = e
        if not r[1]:
            ip = ipa_fix(ph)
            if ip:
                r[1] = ip
                n_ipa += 1
        if not r[2]:
            ps = pos_from_ecdict(tr, ex) or MANUAL_POS.get(w.lower(), '')
            if ps:
                r[2] = ps
                n_pos += 1

    # 3) 教材单元：删掉未收录的专名（源页残缺）
    tp = os.path.join(HERE, '教材单元.json')
    tb = json.load(io.open(tp, encoding='utf-8'))
    drop = 'saint basil\'s cathedral'
    n_drop = 0
    for b in tb['books']:
        for u in b['units']:
            if drop in u[1]:
                u[1] = [x for x in u[1] if x != drop]
                n_drop += 1
    json.dump(tb, io.open(tp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

    d['meta']['ver'] = 'v0.8'
    d['meta']['source'] = d['meta'].get('source', '') + '；v0.8 补音标/词性、修拼写'
    json.dump(d, io.open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

    alpha = [r for r in rows if r[0].isalpha()]
    print('拼写修正', fixed, '｜补音标', n_ipa, '｜补词性', n_pos, '｜教材删词', n_drop)
    print('剩余：纯字母词', len(alpha), '缺音标', sum(1 for r in alpha if not r[1]), '缺词性', sum(1 for r in alpha if not r[2]))
    left = [(r[0], r[2], r[3][:16]) for r in alpha if not r[1] and not r[2]]
    print('仍缺音标和词性：', len(left), left[:30])
    print('总词条', len(rows))


if __name__ == '__main__':
    main()
