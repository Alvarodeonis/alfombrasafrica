{
// collection filters
const fb = [...document.querySelectorAll('.filters button')];
fb.forEach(b => b.addEventListener('click', () => {
  const f = b.dataset.f;
  fb.forEach(o => o.setAttribute('aria-pressed', o === b));
  document.querySelectorAll('#coleccion .card').forEach(c => { c.hidden = !(f === 'all' || c.dataset.st === f); });
  const si = document.querySelector('form.search input'); if (si) si.value = '';
  const nr = document.querySelector('.noresults'); if (nr) nr.hidden = true;
}));

// search (header box filters the grid on the home page; elsewhere it goes home with ?q=)
const grid = document.querySelector('#coleccion .grid');
function applyQ(q) {
  q = (q || '').trim().toLowerCase(); let n = 0;
  document.querySelectorAll('#coleccion .card').forEach(c => { const m = !q || c.dataset.q.includes(q); c.hidden = !m; if (m) n++; });
  const nr = document.querySelector('.noresults'); if (nr) nr.hidden = n > 0;
}
document.querySelectorAll('form.search').forEach(f => {
  const i = f.elements.q;
  if (grid) {
    const q0 = new URLSearchParams(location.search).get('q'); if (q0) { i.value = q0; applyQ(q0); }
    i.addEventListener('input', () => { fb.forEach(o => o.setAttribute('aria-pressed', o.dataset.f === 'all')); applyQ(i.value); });
    f.addEventListener('submit', e => { e.preventDefault(); applyQ(i.value); document.getElementById('coleccion').scrollIntoView(); });
  }
});

// slider
const tr = document.querySelector('.slider .track');
if (tr) {
  const ss = [...tr.children], dots = document.querySelector('.slider .dots');
  dots.innerHTML = ss.map((_, k) => `<button aria-label="Diapositiva ${k + 1}"></button>`).join('');
  const db = [...dots.children];
  const cur = () => Math.round(tr.scrollLeft / tr.clientWidth);
  const go = k => tr.scrollTo({ left: ((k + ss.length) % ss.length) * tr.clientWidth, behavior: 'smooth' });
  const mark = () => db.forEach((d, k) => d.setAttribute('aria-current', k === cur()));
  tr.addEventListener('scroll', () => requestAnimationFrame(mark)); mark();
  db.forEach((d, k) => d.onclick = () => go(k));
  document.querySelector('.slider .prev').onclick = () => go(cur() - 1);
  document.querySelector('.slider .next').onclick = () => go(cur() + 1);
  let paused = false; tr.parentNode.addEventListener('mouseenter', () => paused = true); tr.parentNode.addEventListener('mouseleave', () => paused = false);
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) setInterval(() => { if (!paused && !document.hidden) go(cur() + 1); }, 5000);
}

// product gallery
const sl = [...document.querySelectorAll('.stage .sl')], th = [...document.querySelectorAll('.thumbs .th')];
function show(k) {
  sl.forEach(s => s.classList.toggle('on', s.dataset.k == k));
  th.forEach(t => t.setAttribute('aria-current', t.dataset.k == k));
}
if (sl.length) {
  show(0);
  th.forEach(t => t.addEventListener('click', () => show(t.dataset.k)));
  document.addEventListener('keydown', e => {
    if (e.target.closest('input,textarea,select')) return;
    const cur = sl.findIndex(s => s.classList.contains('on'));
    if (e.key === 'ArrowRight') show((cur + 1) % sl.length);
    if (e.key === 'ArrowLeft') show((cur - 1 + sl.length) % sl.length);
  });
}

// enquiry form: prepares an email to the shop
document.querySelectorAll('form.enq').forEach(f => f.addEventListener('submit', e => {
  e.preventDefault();
  const n = f.elements.n, c = f.elements.c;
  let ok = true;
  [n, c].forEach(i => { const bad = !i.value.trim(); i.classList.toggle('bad', bad); if (bad) ok = false; });
  if (!ok) { (n.value.trim() ? c : n).focus(); return; }
  const prod = f.elements.p.value || 'Asesoramiento';
  const body = `Nombre: ${n.value}\nContacto: ${c.value}\nAlfombra: ${prod}\n\n${f.elements.m.value}`;
  const mail = f.dataset.mail;
  const msg = f.querySelector('.ok');
  msg.hidden = false;
  msg.textContent = `Gracias, ${n.value.trim()}. Se abrirá tu correo con la consulta preparada para ${mail}. Si no se abre, escríbenos directamente o llámanos al +34 910 607 261.`;
  location.href = `mailto:${mail}?subject=${encodeURIComponent('Consulta web: ' + prod)}&body=${encodeURIComponent(body)}`;
}));
}
