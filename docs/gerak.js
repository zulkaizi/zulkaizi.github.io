// Beranda: panel di kanan mengikuti tulisan yang ditunjuk, difokuskan, atau sedang di tengah layar.
const panel = [...document.querySelectorAll('.intip .panel')], baris = [...document.querySelectorAll('.daftar a')];
if (panel.length && panel.length === baris.length) {
  let kini = 0, ditunjuk = false;
  const pilih = (i) => {
    if (i === kini) return;
    panel[kini].classList.remove('aktif'); baris[kini].classList.remove('aktif');
    panel[i].classList.add('aktif'); baris[i].classList.add('aktif'); kini = i;
  };
  baris[0].classList.add('aktif');
  baris.forEach((a, i) => {
    a.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') { ditunjuk = true; pilih(i); } });
    a.addEventListener('pointerleave', () => { ditunjuk = false; });
    a.addEventListener('focus', () => pilih(i));
    a.addEventListener('click', () => pilih(i));
  });
  const pantau = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting && !ditunjuk && !baris.some((a) => a.matches(':focus-visible'))) pilih(baris.indexOf(e.target)); }), { rootMargin: '-45% 0px -54% 0px' });
  baris.forEach((a) => pantau.observe(a));
}
