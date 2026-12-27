#!/usr/bin/env python3
"""Periksa docs/ sebelum terbit: tautan dalam, data terstruktur, panjang judul/ringkasan, gambar bagikan. Keluar 1 bila ada yang salah."""
import json, pathlib, re, sys
D = pathlib.Path(__file__).parent / 'docs'; salah = []; catatan = []
for p in sorted(D.rglob('*.html')):
    if p.name.startswith('google'): continue
    s = p.read_text(); n = str(p.relative_to(D))
    for u in set(re.findall(r'(?:href|src)="(/[^"#?]*)', s)):
        t = D / u.strip('/'); t = t / 'index.html' if u.endswith('/') else t
        if not t.exists(): salah.append(f'{n}: tautan mati {u}')
    try: g = json.loads(re.search(r'ld\+json">(.+?)</script>', s, re.S)[1])['@graph']
    except Exception as e: salah.append(f'{n}: data terstruktur rusak ({e})'); continue
    og = re.search(r'og:image" content="https://[^/]+/([^"]+)', s)[1]
    if not (D / og).exists(): salah.append(f'{n}: gambar bagikan tidak ada {og}')
    if s.count('<h1') != 1: salah.append(f'{n}: h1 = {s.count("<h1")}')
    if '](' in re.sub(r'<script.*?</script>', '', s, flags=re.S): salah.append(f'{n}: markdown belum terubah')
    r = re.search(r'name="description" content="([^"]*)', s)[1]
    if len(r) > 165: catatan.append(f'{n}: ringkasan {len(r)} huruf (bisa terpotong di Google)')
print('\n'.join(salah + catatan) or 'bersih'); sys.exit(bool(salah))
