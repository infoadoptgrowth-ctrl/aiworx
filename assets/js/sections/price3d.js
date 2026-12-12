/* Pricing hero: highlights one plan layer and its callout at a time (Basic, Silver, Gold). */
const root = document.querySelector('.pst');
if (root) {
  const layers = [...root.querySelectorAll('.pst-l')];
  const notes = [...root.querySelectorAll('.pst-co li')];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let i = 1, timer = 0;
  const show = (n) => {
    i = n;
    layers.forEach((l, j) => l.classList.toggle('is-on', j === n));
    notes.forEach((l, j) => l.classList.toggle('is-on', j === n));
  };
  const loop = () => { clearInterval(timer); if (!reduce) timer = setInterval(() => show((i + 1) % 3), 2600); };
  notes.forEach((l, j) => l.addEventListener('pointerenter', () => { show(j); loop(); }));
  show(1);
  new IntersectionObserver(([e]) => (e.isIntersecting ? loop() : clearInterval(timer))).observe(root);
}
