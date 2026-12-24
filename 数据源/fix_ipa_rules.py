# -*- coding: utf-8 -*-
"""v0.9 数据治理：给分级词库中「缺音标」的纯字母词补音标

来源优先级：
1. 人工表 MANUAL（缩写、人名、合成词、常见外来词等，逐条核对）；
2. 屈折变化：ECDICT exchange 标明 base 与词形（复数 / 三单 / 过去式 / -ing），
   用基础词音标 + 英语屈折后缀读音规则拼出；
3. 合成词：拆成两部分，两部分都在词库且都有音标时拼接（后项去重音）；
4. 派生词：-ly / -ness / -ment / -able / -ful / -less，基础词音标 + 后缀读音。

注意：2–4 为**规则推导**（拼读音变规则明确，但个别词存在重音或弱读差异），
已在 README / SOURCES 注明；仍无人名、纯音译地名等无法可靠推导的保持空值。
运行：python 数据源/fix_ipa_rules.py
"""
import io, os, re, json, csv

HERE = os.path.dirname(os.path.abspath(__file__))
ECDICT = r'C:/Users/Administrator/AppData/Local/Temp/ecdict/ecdict.csv'

# 人工核对（英式 IPA）
MANUAL = {
    # 缩写 / 字母词
    'app': 'æp', 'cd': 'ˌsiːˈdiː', 'dvd': 'ˌdiːviːˈdiː', 'vcd': 'ˌviːsiːˈdiː',
    'vr': 'ˌviːˈɑː(r)', 'gps': 'ˌdʒiːpiːˈes', 'hiv': 'ˌeɪtʃaɪˈviː', 'phd': 'ˌpiːeɪtʃˈdiː',
    'vip': 'ˌviːaɪˈpiː', 'hsk': 'ˌeɪtʃesˈkeɪ', 'lb': 'paʊnd', 'kg': 'ˌkeɪˈdʒiː',
    'km': 'ˌkeɪˈem', 'cm': 'ˌsiːˈem', 'mm': 'ˌemˈem', 'etc': 'etˈsetrə',
    'prc': 'ˌpiːɑːˈsiː', 'ibm': 'ˌaɪbiːˈem', 'hrh': 'ˌeɪtʃɑːˈeɪtʃ',
    # 人名 / 地名 / 品牌
    'clark': 'klɑːk', 'linda': 'ˈlində', 'jason': 'ˈdʒeɪsn', 'julie': 'ˈdʒuːli',
    'luca': 'ˈluːkə', 'timo': 'ˈtiːməʊ', 'rio': 'ˈriːəʊ', 'kaito': 'ˈkaɪtəʊ',
    'sami': 'ˈsɑːmi', 'staten': 'ˈstætn', 'thatcher': 'ˈθætʃə(r)', 'microsoft': 'ˈmaɪkrəsɒft',
    'phuket': 'puːˈket', 'daewoo': 'ˈdeɪwuː', 'peugeot': 'pəˈʒəʊ', 'asimov': 'ˈæzimɒv',
    'lennox': 'ˈlenəks', 'kivu': 'ˈkiːvuː', 'dollywood': 'ˈdɒliwʊd', 'rapa': 'ˈrɑːpə',
    'kituro': 'kiˈtuːrəʊ', 'bunol': 'buːˈnjəʊl', 'badal': 'bəˈdɑːl', 'halla': 'ˈhɑːlə',
    'dickon': 'ˈdɪkən', 'chiwen': 'ˈtʃiːwən', 'hauptschule': 'ˈhaʊptʃuːlə',
    # 常见名词 / 合成词 / 外来词
    'blog': 'blɒɡ', 'blogger': 'ˈblɒɡə(r)', 'laptop': 'ˈlæptɒp', 'website': 'ˈwebsaɪt',
    'smartphone': 'ˈsmɑːtfəʊn', 'podcast': 'ˈpɒdkɑːst', 'hotdog': 'ˈhɒtdɒɡ',
    'mindset': 'ˈmaɪndset', 'phrasebook': 'ˈfreɪsbʊk', 'sunglasses': 'ˈsʌnɡlɑːsɪz',
    'headphones': 'ˈhedfəʊnz', 'stairs': 'steəz', 'graffiti': 'ɡrəˈfiːti',
    'bagpipes': 'ˈbæɡpaɪps', 'nachos': 'ˈnætʃəʊz', 'axe': 'æks', 'oats': 'əʊts',
    'precis': 'ˈpreɪsiː', 'polio': 'ˈpəʊliəʊ', 'wares': 'weəz', 'lines': 'laɪnz',
    'cyberspace': 'ˈsaɪbəspeɪs', 'cyberbully': 'ˈsaɪbəbʊli', 'organiser': 'ˈɔːɡənaɪzə(r)',
    'westerner': 'ˈwestənə(r)', 'barracks': 'ˈbærəks', 'premises': 'ˈpremɪsɪz',
    'credentials': 'krəˈdenʃlz', 'grassroots': 'ˌɡrɑːsˈruːts', 'uptodate': 'ˌʌptəˈdeɪt',
    'newlyweds': 'ˈnjuːliweds', 'townsfolk': 'ˈtaʊnzfəʊk', 'watercolor': 'ˈwɔːtəkʌlə(r)',
    'consultancy': 'kənˈsʌltənsi', 'waggon': 'ˈwæɡən', 'distil': 'dɪˈstɪl',
    'barometre': 'bəˈrɒmɪtə(r)', 'reservior': 'ˈrezəvwɑː(r)', 'statical': 'ˈstætɪkl',
    'unjustified': 'ˌʌnˈdʒʌstɪfaɪd', 'emphasise': 'ˈemfəsaɪz', 'epitomise': 'ɪˈpɪtəmaɪz',
    'homogenise': 'həˈmɒdʒənaɪz', 'idolise': 'ˈaɪdəlaɪz', 'itemise': 'ˈaɪtəmaɪz',
    'miscalculation': 'ˌmɪskælkjuˈleɪʃn', 'overpopulated': 'ˌəʊvəˈpɒpjuleɪtɪd',
    'telecommunications': 'ˌtelikəˌmjuːnɪˈkeɪʃnz', 'listeria': 'lɪˈstɪəriə',
    'suspensors': 'səˈspensəz', 'suspense': 'səˈspens', 'bifocals': 'ˌbaɪˈfəʊklz',
    'dungarees': 'ˌdʌŋɡəˈriːz', 'rounders': 'ˈraʊndəz', 'impermanency': 'ɪmˈpɜːmənənsi',
    'ostensibly': 'ɒˈstensəbli', 'hereabouts': 'ˌhɪərəˈbaʊts', 'perpetrator': 'ˈpɜːpətreɪtə(r)',
    'impersonator': 'ɪmˈpɜːsəneɪtə(r)', 'federalist': 'ˈfedərəlɪst', 'meteorological': 'ˌmiːtiərəˈlɒdʒɪkl',
    'electioneering': 'ɪˌlekʃəˈnɪərɪŋ', 'transcendentalism': 'ˌtrænsenˈdentəlɪzəm',
    'munitions': 'mjuːˈnɪʃnz', 'inflamed': 'ɪnˈfleɪmd', 'outraged': 'ˈaʊtreɪdʒd',
    'doomed': 'duːmd', 'muted': 'ˈmjuːtɪd', 'interns': 'ˈɪntɜːnz', 'amorousness': 'ˈæmərəsnəs',
    'homophones': 'ˈhɒməfəʊnz', 'securities': 'sɪˈkjʊərətiz', 'tatters': 'ˈtætəz',
    'dietician': 'ˌdaɪəˈtɪʃn', 'burgeoning': 'ˈbɜːdʒənɪŋ', 'suspenders': 'səˈspendəz',
    'hangings': 'ˈhæŋɪŋz', 'hindquarters': 'ˌhaɪndˈkwɔːtəz', 'socks': 'sɒks',
    'eyes': 'aɪz', 'shoes': 'ʃuːz', 'hands': 'hændz', 'bored': 'bɔːd',
    'eclat': 'eɪˈklɑː', 'throes': 'θrəʊz', 'naysayer': 'ˈneɪseɪə(r)',
    'herpetologist': 'ˌhɜːpəˈtɒlədʒɪst', 'avocational': 'ˌævəʊˈkeɪʃənl',
    'hyperactivity': 'ˌhaɪpərækˈtɪvəti', 'indispensability': 'ˌɪndɪˌspensəˈbɪləti',
    'cardiologist': 'ˌkɑːdiˈɒlədʒɪst', 'despoiler': 'dɪˈspɔɪlə(r)', 'flatulence': 'ˈflætjuləns',
    'asymmetrical': 'ˌeɪsɪˈmetrɪkl', 'cometary': 'ˈkɒmɪtəri', 'prototypical': 'ˌprəʊtəˈtɪpɪkl',
    'muniments': 'ˈmjuːnɪmənts', 'nippers': 'ˈnɪpəz', 'ohp': 'ˌəʊeɪtʃˈpiː',
    'ultrasonics': 'ˌʌltrəˈsɒnɪks', 'subduct': 'səbˈdʌkt', 'maculated': 'ˈmækjuleɪtɪd',
    'shiftiness': 'ˈʃɪftinəs', 'stinginess': 'ˈstɪndʒinəs', 'saltiness': 'ˈsɔːltinəs',
    'oafishness': 'ˈəʊfɪʃnəs', 'planetarium': 'ˌplænɪˈteəriəm', 'planetary': 'ˈplænɪtri',
    'carefully': 'ˈkeəfəli', 'cheaper': 'ˈtʃiːpə(r)', 'stronger': 'ˈstrɒŋɡə(r)',
    'scrutinise': 'ˈskruːtənaɪz', 'unregulated': 'ˌʌnˈreɡjuleɪtɪd', 'stylized': 'ˈstaɪlaɪzd',
    'inextricably': 'ˌɪnɪkˈstriːkəbli', 'mechanized': 'ˈmekənaɪzd', 'freelancer': 'ˈfriːlɑːnsə(r)',
    'filings': 'ˈfaɪlɪŋz', 'multistory': 'ˌmʌltiˈstɔːri', 'palings': 'ˈpeɪlɪŋz',
    'shavings': 'ˈʃeɪvɪŋz', 'tresses': 'ˈtresɪz',
}


def _core(ipa):
    return re.sub(r'\(r\)$', 'r', ipa.strip())


def plural(ipa):
    c = _core(ipa)
    if re.search(r'(s|z|ʃ|ʒ|tʃ|dʒ)$', c):
        return ipa + 'ɪz'
    if re.search(r'(p|t|k|f|θ)$', c):
        return ipa + 's'
    return ipa + 'z'


def past(ipa):
    c = _core(ipa)
    if re.search(r'(t|d)$', c):
        return ipa + 'ɪd'
    if re.search(r'(p|k|f|θ|s|ʃ|tʃ)$', c):
        return ipa + 't'
    return ipa + 'd'


def ing(ipa):
    return ipa + 'ɪŋ'


def parse_tags(ex):
    """从 ECDICT exchange 取 (base, tags)。"""
    if not ex or not ex.startswith('0:'):
        return None, ''
    parts = ex.split('/')
    base = parts[0][2:]
    tags = set()
    for p in parts[1:]:
        m = re.match(r'^1:([a-z]+)$', p)
        if m:
            tags.update(m.group(1))
    return base, tags


def load_exchange():
    out = {}
    if not os.path.exists(ECDICT):
        print('!! 找不到 ECDICT')
        return out
    rd = csv.reader(io.open(ECDICT, encoding='utf-8', errors='ignore'))
    h = next(rd)
    ix = {k: i for i, k in enumerate(h)}
    for row in rd:
        if len(row) < len(h):
            continue
        w = row[ix['word']].lower()
        if w not in out:
            out[w] = row[ix['exchange']]
    return out


def main():
    p = os.path.join(HERE, '分级词库紧凑.json')
    d = json.load(io.open(p, encoding='utf-8'))
    rows = d['rows']
    W = {r[0]: r for r in rows}
    ex = load_exchange()

    before = sum(1 for r in rows if r[0].isalpha() and not r[1])
    n_man = n_inf = n_cmp = n_suf = 0
    left = []
    for r in rows:
        w = r[0]
        if not w.isalpha() or r[1]:
            continue
        # 1 人工
        if w in MANUAL:
            r[1] = MANUAL[w]; n_man += 1; continue
        # 2 屈折
        base, tags = parse_tags(ex.get(w, ''))
        if base and base in W and W[base][1]:
            bi = W[base][1]
            if tags & {'s', '3'}:
                r[1] = plural(bi); n_inf += 1; continue
            if 'i' in tags:
                r[1] = ing(bi); n_inf += 1; continue
            if tags & {'d', 'p', 't'}:
                r[1] = past(bi); n_inf += 1; continue
        # 3 合成词
        done = False
        for i in range(2, len(w) - 1):
            a, b = w[:i], w[i:]
            if a in W and b in W and W[a][1] and W[b][1] and len(b) >= 2:
                r[1] = W[a][1] + re.sub(r'^[ˈˌ]+', '', W[b][1])
                n_cmp += 1; done = True; break
        if done:
            continue
        # 3b 规则：不依赖 exchange 的规则复数 / 过去式 / 比较级 / -iness / -ably
        def _pos_ok(base, need):
            if base not in W or not W[base][1]:
                return False
            ps = W[base][2] or ''
            return any(x in ps for x in need)
        if w.endswith('ies') and len(w) > 4:
            st = w[:-3] + 'y'
            if st in W and W[st][1] and _pos_ok(st, 'nv'):
                r[1] = plural(W[st][1]); n_inf += 1; continue
        if w.endswith('s') and not w.endswith('ss') and len(w) > 3:
            for st in (w[:-1], w[:-2]):
                if st in W and W[st][1] and _pos_ok(st, 'nv'):
                    r[1] = plural(W[st][1]); n_inf += 1; done = True; break
            if done:
                continue
        if w.endswith('ed') and len(w) > 4:
            for st in (w[:-2], w[:-1], w[:-3] + 'y'):
                if st != w and st in W and W[st][1] and _pos_ok(st, 'nv'):
                    r[1] = past(W[st][1]); n_inf += 1; done = True; break
            if done:
                continue
        if w.endswith('er') and len(w) > 4 and w[:-2] in W:
            if _pos_ok(w[:-2], 'adj'):
                r[1] = W[w[:-2]][1] + 'ə(r)'; n_suf += 1; continue
        if w.endswith('iness') and len(w) > 7:
            st = w[:-5] + 'y'
            if st in W and W[st][1]:
                r[1] = W[st][1] + 'inəs'; n_suf += 1; continue
        if (w.endswith('ably') or w.endswith('ibly')) and len(w) > 6:
            st = w[:-4] + ('able' if w.endswith('ably') else 'ible')
            if st in W and W[st][1]:
                r[1] = W[st][1] + 'i'; n_suf += 1; continue
        # 4 派生词
        for suf, tail in (('ly', 'li'), ('ness', 'nəs'), ('ment', 'mənt'), ('able', 'əbl'), ('ful', 'fəl'), ('less', 'ləs')):
            if w.endswith(suf) and len(w) > len(suf) + 2:
                st = w[:-len(suf)]
                if st in W and W[st][1]:
                    r[1] = W[st][1] + tail
                    n_suf += 1; done = True; break
        if not done:
            left.append(w)

    old = d['meta'].get('ipa_filled') or {}
    d['meta']['ipa_filled'] = {'manual': old.get('manual', 0) + n_man, 'inflection': old.get('inflection', 0) + n_inf,
                               'compound': old.get('compound', 0) + n_cmp, 'suffix': old.get('suffix', 0) + n_suf, 'left': len(left)}
    json.dump(d, io.open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

    after = sum(1 for r in rows if r[0].isalpha() and not r[1])
    print('缺音标 %d → %d ｜人工 %d / 屈折 %d / 合成 %d / 派生 %d ｜剩余 %d' % (before, after, n_man, n_inf, n_cmp, n_suf, len(left)))
    print('剩余样例：', left[:60])


if __name__ == '__main__':
    main()
