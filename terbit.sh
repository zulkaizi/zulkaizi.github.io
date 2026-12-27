#!/bin/bash
# Bangun, periksa, terbitkan, lalu beri tahu mesin pencari. Pakai: ./terbit.sh "pesan commit"
# IndexNow memberi tahu Bing, Yandex, dan lainnya. Google tidak ikut IndexNow: ia membaca sitemap.xml dari Search Console.
set -euo pipefail; cd "$(dirname "$0")"; S=https://zulkaizi.github.io
python3 gambar.py; python3 bangun.py; python3 periksa.py
git add -A; git diff --cached --quiet && { echo "Tidak ada yang berubah."; exit 0; }
UBAH=$(git diff --cached --name-only | grep '^docs/.*index\.html$' | sed "s|^docs/|$S/|; s|index\.html$||" || true)
git commit -q -m "${1:-feat: tulisan baru}"; git push -q; SHA=$(git rev-parse HEAD)
for _ in $(seq 40); do [ "$(gh api repos/zulkaizi/zulkaizi.github.io/pages/builds/latest --jq '.commit+" "+.status' 2>/dev/null)" = "$SHA built" ] && break; sleep 5; done
[ -n "$UBAH" ] || { echo "Tayang (tidak ada halaman yang berubah)."; exit 0; }
GAGAL=0; for u in $UBAH; do c=$(curl -s -o /dev/null -w '%{http_code}' "$u?v=$SHA"); [ "$c" = 200 ] || { echo "BELUM TERBUKA $c $u"; GAGAL=1; }; done
[ $GAGAL = 0 ] || exit 1; echo "Tayang: $(echo "$UBAH" | grep -c .) halaman"
K=$(basename "$(ls docs/*.txt | grep -E '/[0-9a-f]{32}\.txt$')" .txt)
python3 - "$K" $UBAH <<'P' | curl -s -o /dev/null -w 'IndexNow: %{http_code} (200/202 = diterima)\n' -H 'Content-Type: application/json; charset=utf-8' --data-binary @- https://api.indexnow.org/indexnow
import json, sys
h = 'zulkaizi.github.io'; print(json.dumps({'host': h, 'key': sys.argv[1], 'keyLocation': f'https://{h}/{sys.argv[1]}.txt', 'urlList': sys.argv[2:]}))
P
