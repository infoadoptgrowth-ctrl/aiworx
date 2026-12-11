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

