/* Performance marketing pages: each band reveals as it scrolls into view; the "On this page" bar
   underlines the section you are reading. */
import { $$, bootSection, magnetic, reducedMotion } from '../core.js?v=11';

const RM = reducedMotion();
$$('.pm').forEach((sec) => {
  bootSection(sec, { staticFlags: RM ? [] : ['is-fin'], threshold: 0.05 });
  magnetic(sec);
});

const links = $$('.pm-jump a');
if (links.length) {
  const targets = links.map((a) => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        links.forEach((a) => a.classList.toggle('is-cur', a.getAttribute('href') === '#' + en.target.id));
      });
    },
    { rootMargin: '-40% 0px -55% 0px' },
  );
  targets.forEach((t) => io.observe(t));
}

// headline highlights sweep in left to right as each headline comes into view, whichever way you scroll.
// A highlight never visibly disappears: it resets only once its headline is fully off screen,
// so it can sweep in again when the headline comes back.
const accents = $$('.pm-acc');
if (RM) accents.forEach((el) => el.classList.add('is-hl'));
else if (accents.length) {
  const show = new IntersectionObserver(
    (entries) => entries.forEach((en) => en.isIntersecting && en.target.classList.add('is-hl')),
    { rootMargin: '-12% 0px -12% 0px', threshold: 0.6 },
  );
  const reset = new IntersectionObserver((entries) =>
    entries.forEach((en) => {
      if (en.isIntersecting || !en.target.classList.contains('is-hl')) return;
      en.target.classList.add('no-tr');
      en.target.classList.remove('is-hl');
      void en.target.offsetWidth; // apply the reset with no transition before re-enabling it
      en.target.classList.remove('no-tr');
    }),
  );
  accents.forEach((el) => {
    show.observe(el);
    reset.observe(el);
  });
}

// 3D lead funnel in the hub hero, loaded only where it appears
const funnel = document.querySelector('.pm-fun');
if (funnel) import('./perf-funnel3d.js?v=11').then((m) => m.initFunnel3D(funnel));

// white-label page: rotate the hero word every few seconds
const rot = document.querySelector('.wl-rot');
if (rot && !RM) {
  const ws = [...rot.querySelectorAll('.wl-w')];
  let i = 0;
  setInterval(() => {
    if (document.hidden) return;
    const cur = ws[i];
    i = (i + 1) % ws.length;
    cur.classList.remove('is-on');
    cur.classList.add('is-out');
    ws[i].classList.remove('is-out');
    ws[i].classList.add('is-on');
    setTimeout(() => cur.classList.remove('is-out'), 750);
  }, 2600);
}
