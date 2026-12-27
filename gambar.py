#!/usr/bin/env python3
"""Gambar bagikan 1200x630 per tulisan -> docs/gambar/<slug>.jpg. Pakai: python3 gambar.py [slug ...]   (tanpa slug = yang belum ada)"""
import html, pathlib, sys
from playwright.sync_api import sync_playwright
D = pathlib.Path(__file__).parent; G = D / 'docs' / 'gambar'
def kepala(p): return dict(x.split(': ', 1) for x in p.read_text().split('\n---\n', 1)[0].strip().split('\n'))
pilih = sys.argv[1:] or [p.stem for p in (D / 'tulisan').glob('*.md') if p.stem != 'tentang' and not (G / f'{p.stem}.jpg').exists()]
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); g = b.new_page(viewport={'width': 1200, 'height': 630})
    for s in pilih:
        k = kepala(D / 'tulisan' / f'{s}.md'); n = len(k['judul']); uk = 92 if n < 42 else 78 if n < 62 else 68
        a = D / '.kartu.html'; a.write_text(f'''<meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;background:#07080c url("docs/gambar/gunung.jpg") 50% 40%/cover;color:#f4f1ea;padding:64px 70px;display:flex;flex-direction:column;justify-content:space-between;position:relative}}body::before{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,8,12,.62),rgba(7,8,12,.9) 70%)}}p,h1{{position:relative}}.t{{font:400 34px/1 "Iowan Old Style",Palatino,serif}}h1{{font:italic 800 {uk}px/.98 "Helvetica Neue",Arial;letter-spacing:-.035em;text-wrap:balance}}.n{{font:italic 800 36px/1 "Helvetica Neue";letter-spacing:-.04em}}.n b{{color:#ff8426}}</style><p class="t">{html.escape(k['topik'])}</p><h1>{html.escape(k['judul'])}</h1><p class="n">Fariz <b>Zulkaizi</b></p>''')
        g.goto(a.as_uri()); g.wait_for_timeout(250); g.screenshot(path=G / f'{s}.jpg', type='jpeg', quality=84); a.unlink(); print(s)
    b.close()
