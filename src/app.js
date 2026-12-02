{
// collection filters
const fb = [...document.querySelectorAll('.filters button')];
fb.forEach(b => b.addEventListener('click', () => {
  const f = b.dataset.f;
  fb.forEach(o => o.setAttribute('aria-pressed', o === b));
  document.querySelectorAll('#coleccion .card').forEach(c => { c.hidden = !(f === 'all' || c.dataset.st === f); });
}));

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
