# -*- coding: utf-8 -*-
"""从 OpenMoji 获取彩色 SVG 并生成 数据源/emoji图片.json（v1.15）

用法（需可访问 unpkg.com；开发机一次性运行，不参与页面构建）：
    python 数据源/fetch_openmoji.py
- 只保留低龄图片词中实际用到的编码（约 400 个）。
- 许可：CC BY-SA 4.0（见 数据源/emoji图片-LICENSE.txt）。
"""
import io, json, os, re, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import 低龄图片词 as low

BASE = 'https://unpkg.com/openmoji@15.1.0/color/svg/%s.svg'


def fetch(hc):
    data = urllib.request.urlopen(BASE % hc, timeout=30).read().decode('utf-8')
    body = re.search(r'<svg[^>]*>(.*)</svg>', data, re.S).group(1)
    body = re.sub(r'\s+', ' ', body)
    body = re.sub(r'\s(?:id|data-name)="[^"]*"', '', body)
    body = re.sub(r'<g[^>]*>|</g>', '', body)
    return body.strip()


def main():
    used = set()
    for g, gn, items in low.V2_GROUPS:
        for it in items:
            ic = it[3]
            if ic.startswith('OM:'):
                used.add(ic[3:])
    out = {}
    for hc in sorted(used):
        out[hc] = fetch(hc)
    io.open(os.path.join(HERE, 'emoji图片.json'), 'w', encoding='utf-8').write(
        json.dumps(out, ensure_ascii=False, separators=(',', ':')))
    print('emoji图片.json:', len(out), '个', sum(len(v) for v in out.values()), '字节')


if __name__ == '__main__':
    main()
