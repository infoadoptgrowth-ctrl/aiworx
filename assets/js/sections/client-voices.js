/* Homepage client reviews: shows 3 (2 / 1 on smaller screens), advances one card every 4s,
   loops without a visible jump, pauses on hover/focus/off-screen; arrows and swipe move it by hand. */
const sec = document.getElementById('client-voices');
if (sec) {
  const view = sec.querySelector('.cv-view');
  const track = sec.querySelector('.cv-track');
  const dotsEl = sec.querySelector('.cv-dots');
  const orig = Array.from(track.children);
  const N = orig.length;
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // clone the set on both sides so the loop never shows an empty gap
  orig.forEach((c) => {
    const a = c.cloneNode(true);
    a.setAttribute('aria-hidden', 'true');
    track.appendChild(a);
  });
  orig
    .slice()
    .reverse()
    .forEach((c) => {
      const b = c.cloneNode(true);
      b.setAttribute('aria-hidden', 'true');
      track.insertBefore(b, track.firstChild);
    });
  // Read more: only on cards whose text is clamped; works on clones too
  const syncMore = () =>
    Array.from(track.children).forEach((li) => {
      const p = li.querySelector('blockquote p');
      const b = li.querySelector('.cv-more');
      if (li.classList.contains('is-open')) return;
      b.hidden = p.scrollHeight <= p.clientHeight + 2;
    });
  track.addEventListener('click', (ev) => {
    const b = ev.target.closest('.cv-more');
    if (!b) return;
    const li = b.closest('.cv-card');
    const open = li.classList.toggle('is-open');
    b.textContent = open ? 'Show less' : 'Read more';
    b.setAttribute('aria-expanded', String(open));
    paused = open;
  });
  const dots = orig.map(() => dotsEl.appendChild(document.createElement('i')));
  let idx = N; // first real card
  let step = 0;
  let paused = false;
  let visible = false;
  let timer = 0;

  const measure = () => {
    const cards = track.children;
    step = cards[1].getBoundingClientRect().left - cards[0].getBoundingClientRect().left;
  };
  const place = (anim) => {
    track.classList.toggle('is-anim', anim && !RM);
    track.style.transform = `translate3d(${-idx * step}px,0,0)`;
    const r = (((idx - N) % N) + N) % N;
    dots.forEach((d, i) => d.classList.toggle('is-on', i === r));
  };
  const go = (d) => {
    idx += d;
    place(true);
  };
  track.addEventListener('transitionend', (ev) => {
    if (ev.target !== track) return;
    if (idx >= 2 * N || idx < N) {
      idx = ((((idx - N) % N) + N) % N) + N;
      place(false);
    }
  });
  const tick = () => {
    clearTimeout(timer);
    timer = setTimeout(() => {
      if (!paused && visible && !document.hidden) go(1);
      tick();
    }, 4000);
  };
  sec.querySelector('.cv-next').addEventListener('click', () => (go(1), tick()));
  sec.querySelector('.cv-prev').addEventListener('click', () => (go(-1), tick()));
  view.addEventListener('pointerenter', () => (paused = true));
  view.addEventListener('pointerleave', () => (paused = false));
  sec.addEventListener('focusin', () => (paused = true));
  sec.addEventListener('focusout', () => (paused = false));
  let sx = null;
  view.addEventListener('touchstart', (ev) => (sx = ev.touches[0].clientX), { passive: true });
  view.addEventListener('touchend', (ev) => {
    if (sx == null) return;
    const dx = ev.changedTouches[0].clientX - sx;
    sx = null;
    if (Math.abs(dx) > 40) (go(dx < 0 ? 1 : -1), tick());
  });
  new IntersectionObserver(([en]) => (visible = en.isIntersecting), { threshold: 0.2 }).observe(sec);
  new ResizeObserver(() => (measure(), place(false), syncMore())).observe(view);
  measure();
  place(false);
  syncMore();
  if (!RM) tick();
}
