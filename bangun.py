#!/usr/bin/env python3
"""Bangun situs dari tulisan/*.md ke docs/. Pakai: python3 bangun.py   (alamat situs diganti di SITUS)"""
import datetime, hashlib, html, json, pathlib, re
from urllib.parse import quote
from alat import ALAT
from gambar import kepala as isi_kartu
SITUS = 'https://zulkaizi.github.io'; NAMA = 'Fariz Zulkaizi'
AKUN = [('LinkedIn', 'https://www.linkedin.com/in/zulkaizi/'), ('Threads', 'https://www.threads.com/@zulkaizi'), ('YouTube', 'https://www.youtube.com/@zulkaizi'), ('Facebook', 'https://www.facebook.com/profile.php?id=61598150305369')]
KENAL = 'Fariz Zulkaizi, Kepala Cabang Jawa Timur di PT Propertindo Jaya Bersama. Menulis soal sistem bisnis, marketing, memimpin tim, dan mengatur uang.'
import subprocess, sys; subprocess.run([sys.executable, str(pathlib.Path(__file__).parent / 'gambar.py')], check=True)  # gambar bagikan untuk tulisan yang belum punya
D = pathlib.Path(__file__).parent; O = D / 'docs'
BULAN = 'Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember'.split()
def tgl(s): d = datetime.date.fromisoformat(s); return f'{d.day} {BULAN[d.month - 1]} {d.year}'
def dalam(s): s = html.escape(s, quote=False); s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s); s = re.sub(r'\*(.+?)\*', r'<em>\1</em>', s); return re.sub(r'\[(.+?)\]\(((?:https?://|/)[^)\s"]+)\)', r'<a href="\2">\1</a>', s)
def sandi(s): return re.sub(r'[^a-z0-9]+', '-', re.sub(r'^\d+\.\s*', '', s).lower()).strip('-')
def versi(f): return f'/{f}?v=' + hashlib.sha256((O / f).read_bytes()).hexdigest()[:8]
def panel(topik, kartu, kelas='', judul=''):
    b = [x.strip() for x in kartu.split(';') if x.strip()]; e = html.escape
    if all(' = ' in x for x in b): isi = '<dl>' + ''.join('<div><dt>{}</dt><dd>{}</dd></div>'.format(*map(e, x.split(' = ', 1))) for x in b) + '</dl>'
    else: isi = '<ol>' + ''.join(f'<li>{e(x)}</li>' for x in b) + '</ol>'
    return f'<div class="panel {sandi(topik) or "umum"} {kelas}">{f"<p>{e(judul)}</p>" if judul else ""}{isi}</div>'
FOTO = [  # nama berkas, keterangan, tegak (T) atau rebah (R). Urutan menjaga tiap baris penuh 4 kolom (T = 1, R = 2). Tiga pertama juga tampil di beranda.
    ('konsumen-notaris', 'Bareng konsumen, urus berkas rumah di notaris', 'R'), ('konsumen-casa', 'Sama konsumen di depan rumah', 'T'), ('konsumen-akad', 'Nemenin konsumen di Bank BSN', 'T'),
    ('konsumen-kpr', 'Nemenin konsumen urus berkas KPR', 'T'), ('konsumen-berkas', 'Serahin berkas ke konsumen', 'T'), ('konsumen-malam', 'Ketemu konsumen malam-malam', 'T'), ('konsumen-sore', 'Bareng konsumen, habis urus berkas', 'T'),
    ('konsumen-btn', 'Ketemu konsumen, bawa berkas BTN', 'T'), ('konsumen-serah-terima', 'Serah terima rumah', 'T'), ('kerja-nine', 'Main ke kantor Nine Property di Sidoarjo', 'R'),
    ('kerja-tumpeng', 'Potong tumpeng di lokasi proyek Krismaya Residence', 'T'), ('kerja-agency', 'Tanda tangan kerja sama dengan agency di lokasi proyek', 'T'), ('kerja-tenda', 'Di Marketing Point Krismaya Residence', 'R'),
    ('kerja-makan', 'Ngobrolin kerja sama sambil makan', 'R'), ('kerja-papan', 'Bertiga di depan papan proyek', 'T'), ('kerja-acara', 'Acara di lokasi proyek', 'T')]
def galeri(foto): return '<div class="galeri">' + ''.join(f'<figure class="{"tegak" if b == "T" else "rebah"}"><img src="/gambar/{n}.jpg" alt="Fariz Zulkaizi: {html.escape(k)}" width="{900 if b == "T" else 1200}" height="{1200 if b == "T" else 800}" loading="lazy"><figcaption>{html.escape(k)}</figcaption></figure>' for n, k, b in foto) + '</div>'
def md(t):
    out = []
    for b in re.split(r'\n\s*\n', t.strip()):
        g = b.split('\n')
        if b.strip() == '---': out.append('<hr>')
        elif b.startswith('## '): out.append(f'<h2 id="{sandi(b[3:])}">{dalam(b[3:])}</h2>')
        elif m := re.fullmatch(r'\[\[alat:(\w+)\]\]', b.strip()): out.append(ALAT[m[1]])
        elif b.startswith('- '): out.append('<ul>' + ''.join(f'<li>{dalam(x[2:])}</li>' for x in g) + '</ul>')
        elif re.match(r'\d+\. ', b): out.append('<ol>' + ''.join(f"<li>{dalam(x.split('. ', 1)[1])}</li>" for x in g) + '</ol>')
        elif b.startswith('|'):
            r = [[dalam(c.strip()) for c in x.strip().strip('|').split('|')] for x in (g[0], *g[2:])]; r[0] = r[0] if len(r[0]) == len(r[-1]) else [''] + r[0]
            out.append('<div class="tabel" tabindex="0" role="region" aria-label="Tabel"><table><thead><tr>' + ''.join(f'<th scope="col">{c}</th>' for c in r[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in x) + '</tr>' for x in r[1:]) + '</tbody></table></div>')
        else: out.append(f'<p>{dalam(" ".join(g))}</p>')
    return '\n'.join(out)
def baca(p):
    k, isi = p.read_text().split('\n---\n', 1); d = dict(x.split(': ', 1) for x in k.strip().split('\n')); return d | {'slug': p.stem, 'kartu': isi_kartu(p)['kartu'], 'sub': re.findall(r'^## (.+)$', isi, re.M), 'isi': md(isi), 'menit': max(1, round(len(isi.split()) / 200))}
ORANG = {'@type': 'Person', '@id': SITUS + '/#fariz', 'name': NAMA, 'alternateName': ['Zulkaizi', 'zulkaizi'], 'url': SITUS + '/', 'description': KENAL, 'image': {'@type': 'ImageObject', 'url': SITUS + '/gambar/fariz-kotak.jpg', 'width': 800, 'height': 800, 'caption': NAMA}, 'jobTitle': 'Kepala Cabang Jawa Timur', 'worksFor': {'@type': 'Organization', 'name': 'PT Propertindo Jaya Bersama'}, 'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'Universitas Padjadjaran'}, 'nationality': 'Indonesia', 'knowsAbout': ['Sistem bisnis', 'Marketing', 'Kepemimpinan tim', 'Keuangan pribadi'], 'sameAs': [u for _, u in AKUN]}
def remah(nama, jalur): return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': NAMA, 'item': SITUS + '/'}, {'@type': 'ListItem', 'position': 2, 'name': nama, 'item': SITUS + jalur}]}
def halaman(jalur, judul, ringkas, isi, data, jenis='website', kelas='', gambar='bagikan', tambahan='', berkas=None, js=''):
    u = SITUS + jalur; e = html.escape; ld = json.dumps({'@context': 'https://schema.org', '@graph': data}, ensure_ascii=False).replace('<', '\\u003c')
    skrip = f'<script type="module" src="{versi(js)}"></script>' if js else ''
    h = f'''<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(judul)}</title><meta name="description" content="{e(ringkas)}"><meta name="author" content="{NAMA}"><link rel="canonical" href="{u}">
<meta property="og:type" content="{jenis}"><meta property="og:title" content="{e(judul)}"><meta property="og:description" content="{e(ringkas)}"><meta property="og:url" content="{u}"><meta property="og:image" content="{SITUS}/gambar/{gambar}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(judul)}">{tambahan}<meta property="og:site_name" content="{NAMA}"><meta property="og:locale" content="id_ID"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff"><link rel="icon" href="/ikon.svg" type="image/svg+xml"><link rel="alternate" type="application/rss+xml" title="{NAMA}" href="/feed.xml"><link rel="preload" href="/huruf/jakarta.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{versi("gaya.css")}">{skrip}
<script type="application/ld+json">{ld}</script></head>
<body class="{kelas}"><a class="lompat" href="#isi">Langsung ke isi</a>
<header class="atas"><a class="nama" href="/">Fariz Zulkaizi</a><nav aria-label="Utama"><a href="/#tulisan">Tulisan</a><a href="/tentang/">Tentang</a></nav></header>
<main id="isi">{isi}</main>
<footer><p class="nama">{NAMA}</p><p>{KENAL}</p><p class="akun">{''.join(f'<a rel="me noopener" href="{x}">{n}</a>' for n, x in AKUN)}<a href="/feed.xml">RSS</a></p></footer></body></html>'''
    p = O / berkas if berkas else O / jalur.strip('/') / 'index.html'; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(h)
S = sorted((baca(p) for p in (D / 'tulisan').glob('*.md')), key=lambda d: (d.get('tanggal', ''), d['slug']), reverse=True); T = next(d for d in S if d['slug'] == 'tentang'); S = [d for d in S if d is not T]
for d in S: d['gambar'] = d['slug'] if (O / 'gambar' / f"{d['slug']}.jpg").exists() else 'bagikan'; d['diubah'] = d.get('diubah', d['tanggal'])
for i, d in enumerate(S):
    lain = [x for x in S if x is not d and x['topik'] == d['topik']] + [x for x in S if x is not d and x['topik'] != d['topik']]
    u = f'{SITUS}/{d["slug"]}/'; q = quote(u, safe=''); daftar_isi = ''.join(f'<li><a href="#{sandi(x)}">{html.escape(re.sub(r"^[0-9]+[.] *", "", x))}</a></li>' for x in d['sub'])
    isi = f'''<article><header class="kop"><div class="judul"><p class="tanda"><a href="/#{sandi(d['topik'])}">{d['topik']}</a></p><h1>{html.escape(d['judul'])}</h1><p class="oleh"><a rel="author" href="/tentang/">{NAMA}</a> · <time datetime="{d['tanggal']}">{tgl(d['tanggal'])}</time> · <span>{d['menit']} menit baca</span></p></div>{panel(d['topik'], d['kartu'])}</header>
<div class="tubuh"><nav class="isi" aria-label="Isi tulisan"><ol>{daftar_isi}</ol></nav><div class="naskah">{d['isi']}</div></div></article>
<section class="bagi" aria-label="Bagikan"><p>Kalau menurut lo berguna, kirim aja ke temen lo.</p><p><a class="tombol" rel="noopener" target="_blank" href="https://www.linkedin.com/sharing/share-offsite/?url={q}">Bagikan ke LinkedIn</a><a class="tombol garis" rel="noopener" target="_blank" href="https://wa.me/?text={quote(d['judul'] + ' ' + u, safe='')}">Kirim lewat WhatsApp</a></p></section>
<aside class="lanjut" aria-labelledby="l"><h2 id="l">Baca juga</h2><div>{''.join(f'<a href="/{x["slug"]}/"><span class="{sandi(x["topik"])}">{x["topik"]}</span><strong>{html.escape(x["judul"])}</strong></a>' for x in lain[:3])}</div></aside>'''
    halaman(f'/{d["slug"]}/', f"{d['judul']} | {NAMA}", d['ringkas'], isi, [ORANG, {'@type': 'BlogPosting', 'headline': d['judul'], 'description': d['ringkas'], 'datePublished': d['tanggal'], 'dateModified': d['diubah'], 'articleSection': d['topik'], 'inLanguage': 'id', 'mainEntityOfPage': u, 'image': f"{SITUS}/gambar/{d['gambar']}.jpg", 'author': {'@id': ORANG['@id']}, 'publisher': {'@id': ORANG['@id']}}, remah(d['judul'], f'/{d["slug"]}/')], 'article', gambar=d['gambar'], tambahan=f'<meta property="article:published_time" content="{d["tanggal"]}"><meta property="article:modified_time" content="{d["diubah"]}"><meta property="article:author" content="{SITUS}/tentang/">', js='alat.js' if 'data-alat' in d['isi'] else '')
halaman('/tentang/', f"{T['judul']} (zulkaizi)", T['ringkas'], f'<article><header class="kop"><div class="judul"><h1>{NAMA}</h1><p class="oleh">Kepala Cabang Jawa Timur, PT Propertindo Jaya Bersama</p></div><img class="potret" src="/gambar/fariz.jpg" alt="Fariz Zulkaizi di depan rumah Prime Panorama Village, Karawang" width="1080" height="1350" fetchpriority="high"></header><div class="tubuh"><nav class="isi" aria-label="Isi halaman"><ol>{"".join(f"<li><a href=#{sandi(x)}>{html.escape(x)}</a></li>" for x in T["sub"])}</ol></nav><div class="naskah">{T["isi"]}</div></div></article><section class="lapangan" aria-labelledby="f"><h2 id="f">Bareng konsumen, agency, dan tim</h2>{galeri(FOTO)}</section>', [ORANG, {'@type': 'ProfilePage', 'url': SITUS + '/tentang/', 'mainEntity': {'@id': ORANG['@id']}}, remah('Tentang', '/tentang/')], 'profile')
URUT = ['Sistem bisnis', 'Marketing', 'Memimpin', 'Uang']; URUT += sorted({d['topik'] for d in S} - set(URUT)); per = {k: [d for d in S if d['topik'] == k] for k in URUT}; per = {k: v for k, v in per.items() if v}
daftar = ''.join(f'<section class="topik" id="{sandi(k)}" aria-labelledby="t-{sandi(k)}"><h3 id="t-{sandi(k)}">{k}</h3><ul>' + ''.join(f'<li><a href="/{d["slug"]}/"><strong>{html.escape(d["judul"])}</strong><span class="ringkas">{html.escape(d["ringkas"])}</span></a></li>' for d in v) + '</ul></section>' for k, v in per.items())
intip = ''.join(panel(d['topik'], d['kartu'], 'aktif' if n == 0 else '', d.get('kartu_judul', d['judul'])) for n, d in enumerate(x for v in per.values() for x in v))
halaman('/', f'{NAMA} (zulkaizi): sistem, uang, dan memimpin', KENAL, f'''<section class="muka"><div class="sapa"><h1>Fariz Zulkaizi</h1><p>Gue kerja di properti, ngurus marketing dan tim. Di sini gue nulis soal kerjaan, jualan, dan ngatur uang.</p><p class="aksi"><a class="tombol" href="#tulisan">Baca tulisan</a><a class="tombol garis" rel="me noopener" href="{AKUN[0][1]}">LinkedIn</a></p></div>
<div class="gunung"><img src="/gambar/gunung.jpg" alt="Gunung yang mulai tertutup kabut saat matahari terbit" width="1080" height="1350" fetchpriority="high"><nav class="panel umum" aria-label="Topik tulisan"><dl>{''.join(f'<div><dt><a href="#{sandi(k)}">{k}</a></dt><dd>{len(v)}</dd></div>' for k, v in per.items())}</dl></nav></div></section>
<section id="tulisan" aria-labelledby="t"><h2 id="t">Tulisan gue</h2><div class="rak"><div class="daftar">{daftar}</div><div class="intip" aria-hidden="true"><div>{intip}</div></div></div></section>
<section class="pegangan"><div class="kata"><h2>Kerjaan gue sehari-hari</h2><p>Gue pegang cabang Jawa Timur di pengembang perumahan. Jadi banyak waktunya di proyek, ketemu konsumen dan agency, sama beresin sistem marketing bareng tim.</p><a class="tombol putih" href="/tentang/">Kenalan sama gue</a></div><img src="/gambar/fariz-proyek.jpg" alt="Fariz Zulkaizi tersenyum di perumahan Prime Panorama Village, Karawang" width="1080" height="1350" loading="lazy"></section>{galeri(FOTO[:3])}''', [ORANG, {'@type': 'WebSite', 'name': NAMA, 'alternateName': 'zulkaizi', 'url': SITUS + '/', 'inLanguage': 'id', 'publisher': {'@id': ORANG['@id']}}], kelas='depan', js='gerak.js')
halaman('/404.html', f'Halaman nggak ketemu | {NAMA}', 'Halaman ini nggak ada atau sudah pindah.', f'<article><header class="kop"><div class="judul"><h1>Halamannya nggak ketemu.</h1><p class="oleh">Mungkin alamatnya berubah atau salah ketik. Coba mulai dari salah satu tulisan ini.</p></div></header></article><aside class="lanjut"><div>{"".join(f'''<a href="/{x["slug"]}/"><span class="{sandi(x["topik"])}">{x["topik"]}</span><strong>{html.escape(x["judul"])}</strong></a>''' for x in S[:3])}</div></aside>', [ORANG], tambahan='<meta name="robots" content="noindex">', berkas='404.html')
baru = max(d['diubah'] for d in S); semua = [('/', baru), ('/tentang/', T.get('diubah', baru))] + [(f'/{d["slug"]}/', d['diubah']) for d in S]
(O / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{SITUS}{x}</loc><lastmod>{t}</lastmod></url>' for x, t in semua) + '</urlset>'); (O / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITUS}/sitemap.xml\n'); (O / '.nojekyll').write_text('')
rfc = lambda s: datetime.datetime.fromisoformat(s).strftime('%a, %d %b %Y 08:00:00 +0700')
(O / 'feed.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{NAMA}</title><link>{SITUS}/</link><description>{KENAL}</description><language>id</language>' + ''.join(f'<item><title>{html.escape(d["judul"])}</title><link>{SITUS}/{d["slug"]}/</link><guid>{SITUS}/{d["slug"]}/</guid><pubDate>{rfc(d["tanggal"])}</pubDate><description>{html.escape(d["ringkas"])}</description></item>' for d in S) + '</channel></rss>')
print(len(S), 'tulisan,', len(semua), 'halaman')
