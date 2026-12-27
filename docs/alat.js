// Alat interaktif di tulisan. Semua hitungan terjadi di browser pembaca.
const angka = new Intl.NumberFormat('id-ID', { maximumFractionDigits: 1 });
const rupiah = (n) => 'Rp' + angka.format(n);

const alat = {
  target(f) {
    const hitung = () => {
      const jual = Math.min(Math.max(Number(f.jual.value) || 0, 0), 1e6);
      const bulan = jual / 12, datang = bulan / (f.beli.value / 10), obrolan = datang / (f.datang.value / 10);
      f['o-beli'].value = f.beli.value; f['o-datang'].value = f.datang.value;
      f.querySelector('.hasil b').textContent = angka.format(Math.round(obrolan / 4));
      f.querySelector('.hasil small').textContent = `Dari ${angka.format(bulan)} penjualan, ${angka.format(datang)} kunjungan, dan ${angka.format(obrolan)} obrolan per bulan.`;
    };
    f.addEventListener('input', hitung); hitung();
  },
  nabung(f) {
    const bulan = [1, 3, 12, 36], daftar = f.querySelector('.batang');
    daftar.innerHTML = bulan.map((b) => `<li><span>${b} bulan</span><i style="--p:${b / 36}"></i><b></b></li>`).join('');
    const hitung = () => {
      f['o-setor'].value = rupiah(f.setor.value);
      daftar.querySelectorAll('b').forEach((el, i) => { el.textContent = rupiah(f.setor.value * bulan[i]); });
    };
    f.addEventListener('input', hitung); hitung();
  },
  sop(f) {
    const isi = (n) => f[n].value.trim() || f[n].placeholder;
    const susun = () => {
      const langkah = isi('langkah').split('\n').map((x) => x.trim()).filter(Boolean).map((x, i) => `${i + 1}. ${x}`).join('\n');
      return `SOP: ${isi('nama')}\n\nKapan: ${isi('kapan')}\n\nLangkah:\n${langkah}\n\nSelesai kalau: ${isi('selesai')}\nKalau macet: ${isi('macet')}`;
    };
    const tampil = () => { f.querySelector('pre').textContent = susun(); };
    f.addEventListener('input', tampil); tampil();
    f.addEventListener('submit', async () => {
      const kabar = f.querySelector('[role=status]');
      try { await navigator.clipboard.writeText(susun()); kabar.textContent = 'Tersalin. Tinggal tempel di grup.'; }
      catch { getSelection().selectAllChildren(f.querySelector('pre')); kabar.textContent = 'Belum bisa menyalin otomatis. Teksnya sudah ditandai, tinggal disalin.'; }
    });
  },
};
document.querySelectorAll('[data-alat]').forEach((f) => {
  f.addEventListener('submit', (e) => e.preventDefault());
  alat[f.dataset.alat]?.(f); f.hidden = false;
});
