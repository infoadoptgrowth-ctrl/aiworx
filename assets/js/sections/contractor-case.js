/* Contractor demonstration case study: same reading rail as case-study.js (no before/after viewer, because demo
   projects report no numbers). The rail fills as you read and highlights the current section. */
import { $, $$, win, onTick, bootSection, magnetic, nearViewport, clamp01, reducedMotion } from '../core.js?v=11';

const RM = reducedMotion();
const sec = $('.rwcs');
const story = $('.rwcs-grid', sec);
const railItems = $$('.rwcs-rail ol li', sec);
const blocks = $$('.rwcs-blk', sec);

bootSection(sec);
magnetic(sec);

if (story) {
  if (RM) {
    story.style.setProperty('--rp', '1');
    railItems.forEach((li) => li.classList.add('is-on'));
  } else {
    story.style.setProperty('--rp', '0');
    const near = nearViewport(story, '10% 0px 10% 0px');
    let top = 0, h = 1, vh = 1, tops = [], rp = -1, cur = -1;
    onTick(
      () => {
        if (!near.on) return;
        const p = clamp01((vh * 0.55 - top) / Math.max(1, h - vh * 0.3));
        if (Math.abs(p - rp) > 0.001) {
          rp = p;
          story.style.setProperty('--rp', p.toFixed(4));
        }
        let a = 0;
        tops.forEach((t, i) => t < vh * 0.55 && (a = i));
        if (a !== cur) {
          cur = a;
          railItems.forEach((li, i) => li.classList.toggle('is-on', i <= a));
        }
      },
      () => {
        if (!near.on) return;
        const r = story.getBoundingClientRect();
        top = r.top;
        h = r.height;
        vh = win.innerHeight || 1;
        tops = blocks.map((b) => b.getBoundingClientRect().top);
      },
    );
  }
}
