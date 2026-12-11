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

// 3D US map on the hub page, loaded only where it appears
const us3d = document.querySelector('.pm-us3d');
if (us3d) import('./perf-us3d.js?v=11').then((m) => m.initUS3D(us3d));
