/* Performance marketing hub: problem cards, "what it is" points, the six-step process and the comparison table.
   Each section reveals when it scrolls into view; the process line fills as you read down. */
import { $$, bootSection, magnetic, onTick, nearViewport, clamp01, reducedMotion } from '../core.js?v=11';

const RM = reducedMotion();
$$('.rwpf').forEach((sec) => {
  bootSection(sec, { staticFlags: RM ? [] : ['is-fin'] });
  magnetic(sec);
});

const steps = document.querySelector('.rwpf-steps');
if (steps && !RM) {
  const near = nearViewport(steps, '20% 0px 20% 0px');
  let top = 0, h = 1, vh = 1, f = -1;
  onTick(
    () => {
      if (!near.on) return;
      const p = clamp01((vh * 0.75 - top) / h);
      if (Math.abs(p - f) < 0.002) return;
      f = p;
      steps.style.setProperty('--f', p.toFixed(3));
    },
    () => {
      if (!near.on) return;
      const r = steps.getBoundingClientRect();
      top = r.top;
      h = Math.max(1, r.height);
      vh = window.innerHeight;
    },
  );
}
