"""Potongan HTML alat interaktif. Dipakai di tulisan lewat baris [[alat:nama]]. Hitungannya di docs/alat.js; tanpa JavaScript alatnya tetap tersembunyi."""
ALAT = {
'target': '''<form class="alat" data-alat="target" hidden><h3>Hitung dengan angka sendiri</h3>
<p><label for="a-jual">Target penjualan setahun</label><input id="a-jual" name="jual" type="number" inputmode="numeric" min="1" max="1000000" value="120"></p>
<p><label for="a-beli">Dari 10 yang datang, yang membeli <output name="o-beli">2</output></label><input id="a-beli" name="beli" type="range" min="1" max="10" value="2"></p>
<p><label for="a-datang">Dari 10 yang mengobrol, yang datang <output name="o-datang">4</output></label><input id="a-datang" name="datang" type="range" min="1" max="10" value="4"></p>
<div class="hasil" role="status"><b name="minggu"></b><span>obrolan baru per minggu</span><small></small></div></form>''',
'nabung': '''<form class="alat" data-alat="nabung" hidden><h3>Lihat dengan angka sendiri</h3>
<p><label for="a-setor">Disisihkan tiap bulan <output name="o-setor"></output></label><input id="a-setor" name="setor" type="range" min="100000" max="5000000" step="100000" value="500000"></p>
<ul class="batang"></ul><p class="kecil">Hitungan sederhana tanpa bunga atau hasil investasi.</p></form>''',
'sop': '''<form class="alat" data-alat="sop" hidden><h3>Buat SOP sendiri di sini</h3>
<p><label for="a-nama">Nama pekerjaan</label><input id="a-nama" name="nama" placeholder="Membalas chat calon pembeli" autocomplete="off"></p>
<p><label for="a-kapan">Kapan dikerjakan</label><input id="a-kapan" name="kapan" placeholder="Tiap ada chat baru" autocomplete="off"></p>
<p><label for="a-langkah">Langkahnya, satu baris satu langkah</label><textarea id="a-langkah" name="langkah" rows="4" placeholder="Balas dalam 15 menit&#10;Jawab yang ditanyakan&#10;Catat di tabel prospek"></textarea></p>
<p><label for="a-selesai">Tanda selesai</label><input id="a-selesai" name="selesai" placeholder="Barisnya ada di tabel" autocomplete="off"></p>
<p><label for="a-macet">Kalau macet, tanya siapa</label><input id="a-macet" name="macet" placeholder="Penanggung jawab, di hari yang sama" autocomplete="off"></p>
<div class="hasil"><pre></pre></div><p class="aksi"><button type="submit">Salin SOP</button><span role="status"></span></p><p class="kecil">Yang diketik di sini tidak dikirim atau disimpan ke mana pun.</p></form>''',
}
