#!/usr/bin/env python3
"""Bangun situs dari tulisan/*.md ke docs/. Pakai: python3 bangun.py   (alamat situs diganti di SITUS)"""
import html, json, pathlib, re, datetime
SITUS = 'https://zulkaizi.github.io'; NAMA = 'Fariz Zulkaizi'
AKUN = [('LinkedIn', 'https://www.linkedin.com/in/zulkaizi/'), ('Threads', 'https://www.threads.com/@zulkaizi'), ('YouTube', 'https://www.youtube.com/@zulkaizi'), ('Facebook', 'https://www.facebook.com/122095864755605010')]
KENAL = 'Fariz Zulkaizi membangun sistem bisnis dan marketing, memimpin cabang properti, dan menulis soal uang, disiplin, dan kerja.'
import subprocess, sys; subprocess.run([sys.executable, str(pathlib.Path(__file__).parent / 'gambar.py')], check=True)  # gambar bagikan untuk tulisan yang belum punya
D = pathlib.Path(__file__).parent; O = D / 'docs'
BULAN = 'Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember'.split()
def tgl(s): d = datetime.date.fromisoformat(s); return f'{d.day} {BULAN[d.month - 1]} {d.year}'
def dalam(s): s = html.escape(s, quote=False); s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s); s = re.sub(r'\*(.+?)\*', r'<em>\1</em>', s); return re.sub(r'\[(.+?)\]\(((?:https?://|/)[^)\s"]+)\)', r'<a href="\2">\1</a>', s)
def md(t):
    out = []
    for b in re.split(r'\n\s*\n', t.strip()):
        g = b.split('\n')
        if b.strip() == '---': out.append('<hr>')
        elif b.startswith('## '): out.append(f'<h2>{dalam(b[3:])}</h2>')
        elif b.startswith('- '): out.append('<ul>' + ''.join(f'<li>{dalam(x[2:])}</li>' for x in g) + '</ul>')
        elif re.match(r'\d+\. ', b): out.append('<ol>' + ''.join(f"<li>{dalam(x.split('. ', 1)[1])}</li>" for x in g) + '</ol>')
        elif b.startswith('|'):
            r = [[dalam(c.strip()) for c in x.strip().strip('|').split('|')] for x in (g[0], *g[2:])]; r[0] = r[0] if len(r[0]) == len(r[-1]) else [''] + r[0]
            out.append('<div class="tabel" tabindex="0" role="region" aria-label="Tabel"><table><thead><tr>' + ''.join(f'<th scope="col">{c}</th>' for c in r[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in x) + '</tr>' for x in r[1:]) + '</tbody></table></div>')
        else: out.append(f'<p>{dalam(" ".join(g))}</p>')
    return '\n'.join(out)
def baca(p):
    k, isi = p.read_text().split('\n---\n', 1); d = dict(x.split(': ', 1) for x in k.strip().split('\n')); return d | {'slug': p.stem, 'isi': md(isi), 'menit': max(1, round(len(isi.split()) / 200))}
ORANG = {'@type': 'Person', '@id': SITUS + '/#fariz', 'name': NAMA, 'alternateName': ['Zulkaizi', 'zulkaizi'], 'url': SITUS + '/', 'description': KENAL, 'image': SITUS + '/gambar/bagikan.jpg', 'jobTitle': 'Kepala Cabang Jawa Timur', 'worksFor': {'@type': 'Organization', 'name': 'PT Propertindo Jaya Bersama'}, 'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'Universitas Padjadjaran'}, 'nationality': 'Indonesia', 'knowsAbout': ['Sistem bisnis', 'Marketing', 'Kepemimpinan tim', 'Keuangan pribadi'], 'sameAs': [u for _, u in AKUN]}
def remah(nama, jalur): return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': NAMA, 'item': SITUS + '/'}, {'@type': 'ListItem', 'position': 2, 'name': nama, 'item': SITUS + jalur}]}
def halaman(jalur, judul, ringkas, isi, data, jenis='website', kelas='', gambar='bagikan', tambahan='', berkas=None):
    u = SITUS + jalur; e = html.escape; ld = json.dumps({'@context': 'https://schema.org', '@graph': data}, ensure_ascii=False).replace('<', '\\u003c')
    h = f'''<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(judul)}</title><meta name="description" content="{e(ringkas)}"><meta name="author" content="{NAMA}"><link rel="canonical" href="{u}">
<meta property="og:type" content="{jenis}"><meta property="og:title" content="{e(judul)}"><meta property="og:description" content="{e(ringkas)}"><meta property="og:url" content="{u}"><meta property="og:image" content="{SITUS}/gambar/{gambar}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(judul)}">{tambahan}<meta property="og:site_name" content="{NAMA}"><meta property="og:locale" content="id_ID"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#07080c"><link rel="icon" href="/ikon.svg" type="image/svg+xml"><link rel="alternate" type="application/rss+xml" title="{NAMA}" href="/feed.xml"><link rel="stylesheet" href="/gaya.css">
<script type="application/ld+json">{ld}</script></head>
<body class="{kelas}"><a class="lompat" href="#isi">Langsung ke isi</a>
<header class="atas"><a class="nama" href="/">zulkaizi</a><nav aria-label="Utama"><a href="/#tulisan">Tulisan</a><a href="/tentang/">Tentang</a></nav></header>
<main id="isi">{isi}</main>
<footer><p>{KENAL}</p><p class="akun">{''.join(f'<a rel="me noopener" href="{x}">{n}</a>' for n, x in AKUN)}<a href="/feed.xml">RSS</a></p></footer></body></html>'''
    p = O / berkas if berkas else O / jalur.strip('/') / 'index.html'; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(h)
S = sorted((baca(p) for p in (D / 'tulisan').glob('*.md')), key=lambda d: (d.get('tanggal', ''), d['slug']), reverse=True); T = next(d for d in S if d['slug'] == 'tentang'); S = [d for d in S if d is not T]
for d in S: d['gambar'] = d['slug'] if (O / 'gambar' / f"{d['slug']}.jpg").exists() else 'bagikan'; d['diubah'] = d.get('diubah', d['tanggal'])
for i, d in enumerate(S):
    lain = [x for x in S if x is not d and x['topik'] == d['topik']] + [x for x in S if x is not d and x['topik'] != d['topik']]
    isi = f'''<article><p class="tanda">{d['topik']} · {d['menit']} menit baca</p><h1>{html.escape(d['judul'])}</h1><p class="oleh">Oleh <a rel="author" href="/tentang/">{NAMA}</a>, <time datetime="{d['tanggal']}">{tgl(d['tanggal'])}</time></p>
<div class="naskah">{d['isi']}</div></article><aside class="lanjut" aria-labelledby="l"><h2 id="l">Baca juga</h2>{''.join(f'<a href="/{x["slug"]}/"><span>{x["topik"]}</span>{html.escape(x["judul"])}</a>' for x in lain[:3])}</aside>'''
    u = f'{SITUS}/{d["slug"]}/'; halaman(f'/{d["slug"]}/', f"{d['judul']} | {NAMA}", d['ringkas'], isi, [ORANG, {'@type': 'BlogPosting', 'headline': d['judul'], 'description': d['ringkas'], 'datePublished': d['tanggal'], 'dateModified': d['diubah'], 'articleSection': d['topik'], 'inLanguage': 'id', 'mainEntityOfPage': u, 'image': f"{SITUS}/gambar/{d['gambar']}.jpg", 'author': {'@id': ORANG['@id']}, 'publisher': {'@id': ORANG['@id']}}, remah(d['judul'], f'/{d["slug"]}/')], 'article', gambar=d['gambar'], tambahan=f'<meta property="article:published_time" content="{d["tanggal"]}"><meta property="article:modified_time" content="{d["diubah"]}"><meta property="article:author" content="{SITUS}/tentang/">')
halaman('/tentang/', f"{T['judul']} (zulkaizi)", T['ringkas'], f'<article><p class="tanda">Tentang</p><h1>{NAMA}</h1><div class="naskah">{T["isi"]}</div></article>', [ORANG, {'@type': 'ProfilePage', 'url': SITUS + '/tentang/', 'mainEntity': {'@id': ORANG['@id']}}, remah('Tentang', '/tentang/')], 'profile')
daftar = ''.join(f'<li><a href="/{d["slug"]}/"><span class="tanda">{d["topik"]}</span><strong>{html.escape(d["judul"])}</strong><span class="ringkas">{html.escape(d["ringkas"])}</span></a></li>' for d in S)
halaman('/', f'{NAMA} (zulkaizi): sistem, uang, dan memimpin', KENAL, f'''<section class="muka"><img src="/gambar/gunung.jpg" alt="Gunung yang mulai tertutup kabut saat matahari terbit" width="1080" height="1350" fetchpriority="high"><h1><span class="kecil">gue</span> <span class="besar">Fariz</span> <span class="besar">Zulkaizi.</span></h1><p>Gue bangun sistem, memimpin orang, dan nulis soal uang tanpa jalan pintas.</p></section>
<section id="tulisan" aria-labelledby="t"><h2 id="t">Tulisan</h2><ol class="daftar">{daftar}</ol></section>''', [ORANG, {'@type': 'WebSite', 'name': NAMA, 'alternateName': 'zulkaizi', 'url': SITUS + '/', 'inLanguage': 'id', 'publisher': {'@id': ORANG['@id']}}], kelas='depan')
halaman('/404.html', f'Halaman nggak ketemu | {NAMA}', 'Halaman ini nggak ada atau sudah pindah.', f'<article><p class="tanda">404</p><h1>Jalannya ketutup kabut.</h1><p class="oleh">Halaman ini nggak ada atau udah pindah. Coba mulai dari sini.</p></article><aside class="lanjut">{"".join(f"""<a href="/{x["slug"]}/"><span>{x["topik"]}</span>{html.escape(x["judul"])}</a>""" for x in S[:4])}</aside>', [ORANG], tambahan='<meta name="robots" content="noindex">', berkas='404.html')
baru = max(d['diubah'] for d in S); semua = [('/', baru), ('/tentang/', T.get('diubah', baru))] + [(f'/{d["slug"]}/', d['diubah']) for d in S]
(O / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{SITUS}{x}</loc><lastmod>{t}</lastmod></url>' for x, t in semua) + '</urlset>'); (O / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITUS}/sitemap.xml\n'); (O / '.nojekyll').write_text('')
rfc = lambda s: datetime.datetime.fromisoformat(s).strftime('%a, %d %b %Y 08:00:00 +0700')
(O / 'feed.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{NAMA}</title><link>{SITUS}/</link><description>{KENAL}</description><language>id</language>' + ''.join(f'<item><title>{html.escape(d["judul"])}</title><link>{SITUS}/{d["slug"]}/</link><guid>{SITUS}/{d["slug"]}/</guid><pubDate>{rfc(d["tanggal"])}</pubDate><description>{html.escape(d["ringkas"])}</description></item>' for d in S) + '</channel></rss>')
print(len(S), 'tulisan,', len(semua), 'halaman')
