#!/usr/bin/env python3
"""Gambar bagikan 1200x630 -> docs/gambar/<slug>.jpg, plus bagikan.jpg (beranda dan Tentang).
Pakai: python3 gambar.py [slug ...] atau --semua   (tanpa apa-apa = yang belum ada)
Kepala tulisan: `kartu_judul:` judul pendek, `kartu:` 3-7 isi dipisah "; " ("kiri = kanan" untuk angka).
Tanpa `kartu:` dipakai subjudul tulisan. Gaya: Plus Jakarta Sans, biru #1562D8 dan #00398C, latar putih. JANGAN pasang logo atau nama Nedaya."""
import html, pathlib, re, sys
D = pathlib.Path(__file__).parent; G = D / 'docs' / 'gambar'; e = html.escape
PANEL = {'Memimpin': ('#00398c', '#fff', '#9cc3ff'), 'Uang': ('#eaf4fe', '#00398c', '#1562d8')}; BIRU = ('#1562d8', '#fff', '#cfe2ff')
UTAMA = {'judul': 'Fariz Zulkaizi', 'topik': '', 'sub': 'Membangun sistem bisnis, marketing, dan tim.', 'kartu': 'Sistem bisnis; Marketing; Memimpin; Uang'}
GAYA = '''@font-face{font-family:J;src:url(aset/PlusJakartaSans.ttf);font-weight:200 800}*{margin:0;padding:0;box-sizing:border-box}
body{width:1200px;height:630px;background:#fff;font-family:J;display:grid;grid-template-columns:650px 550px;color:#00398c}
.k{padding:60px 44px 56px 60px;display:flex;flex-direction:column;justify-content:space-between}
.t{font-weight:600;font-size:27px;color:#1562d8;min-height:34px}h1{font-weight:800;font-size:var(--u);line-height:1.1;letter-spacing:-.03em;word-spacing:.07em;text-wrap:balance}
.s{font-weight:500;font-size:34px;line-height:1.4;margin-top:24px;color:#33507f}.n{font-size:28px;font-weight:700}
.p{background:var(--b);color:var(--w);padding:0 48px;display:flex;flex-direction:column;justify-content:center}
.p div{display:flex;align-items:baseline;gap:22px;padding:var(--j) 0;font-size:32px;line-height:1.25;font-weight:600;border-top:1.5px solid color-mix(in srgb,var(--a) 45%,transparent)}
.p div:first-child{border:0}.p i{font-style:normal;font-weight:800;color:var(--a);min-width:26px}.p .d{justify-content:space-between;font-weight:500}.p b{font-weight:800;font-size:40px;letter-spacing:-.02em;word-spacing:.08em;white-space:nowrap}'''

def kepala(p):
    atas, isi = p.read_text().split('\n---\n', 1); k = dict(x.split(': ', 1) for x in atas.strip().split('\n'))
    sub = [re.sub(r'^\d+\.\s*', '', x) for x in re.findall(r'^## (.+)$', isi, re.M)]
    return {**k, 'kartu': k.get('kartu') or '; '.join(sub[:4])}

def kartu(k):
    judul = k.get('kartu_judul', k['judul']); isi = [x.strip() for x in k['kartu'].split(';') if x.strip()][:7]
    b, w, a = PANEL.get(k['topik'], BIRU); u = 84 if len(judul) < 20 else 68 if len(judul) < 48 else 58; angka = all(' = ' in x for x in isi)
    baris = ''.join(f'<div class="d"><span>{e(x.split(" = ")[0])}</span><b>{e(x.split(" = ")[1])}</b></div>' if angka else f'<div>{f"<i>{n}</i>" if k["topik"] else ""}<span>{e(x)}</span></div>' for n, x in enumerate(isi, 1))
    kaki = 'zulkaizi.github.io' if not k['topik'] else 'Fariz Zulkaizi'; sub = f'<p class="s">{e(k["sub"])}</p>' if k.get('sub') else ''
    return f'<!doctype html><html lang="id"><meta charset="utf-8"><style>{GAYA}</style><body style="--u:{u}px;--b:{b};--w:{w};--a:{a};--j:{15 if len(isi) > 5 else 22 if len(isi) > 4 else 28}px"><section class="k"><p class="t">{e(k["topik"])}</p><div><h1>{e(judul)}</h1>{sub}</div><p class="n">{kaki}</p></section><section class="p">{baris}</section></body></html>'

def utama():
    arg = sys.argv[1:]; semua = {p.stem: p for p in (D / 'tulisan').glob('*.md') if p.stem != 'tentang'}
    pilih = [*semua, 'bagikan'] if arg == ['--semua'] else arg or [s for s in semua if not (G / f'{s}.jpg').exists()]
    if not pilih: return
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome'); g = b.new_page(viewport={'width': 1200, 'height': 630}); a = D / '.kartu.html'
        for s in pilih:
            a.write_text(kartu(UTAMA if s == 'bagikan' else kepala(semua[s]))); g.goto(a.as_uri()); g.evaluate('document.fonts.ready')
            if g.evaluate('document.documentElement.scrollHeight>630||document.documentElement.scrollWidth>1200||[...document.querySelectorAll("section")].some(x=>x.scrollWidth>x.clientWidth)'): sys.exit(f'TIDAK MUAT: {s}, pendekkan kartu_judul atau kartu')
            g.screenshot(path=G / f'{s}.jpg', type='jpeg', quality=92); print(s)
        a.unlink(); b.close()

if __name__ == '__main__': utama()
