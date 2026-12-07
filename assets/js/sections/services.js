/* Services: six-channel accordion. Scroll switches channels; hover / click / arrow keys pick one.
   The open channel's mock UI plays its little story (SERP climb, likes, ad gauges, article typing). */
import { $, $$, win, onTick, onBreakpoint, bootSection, magnetic, clamp01, reducedMotion, finePointer, nearViewport, invalidate } from '../core.js?v=11';
import { playStory } from '../stories.js?v=11';

const sec = $('.rwsv');
const acc = $('.rwsv-acc', sec);
const panels = $$('.rwsv-p', acc);
const buttons = panels.map((p) => $('.rwsv-sp', p));
const contents = panels.map((p) => $('.rwsv-pc', p));
const segs = $$('.rwsv-seg i', sec);
const now = $('.rwsv-now', sec);
const N = panels.length;
const RM = reducedMotion();
const names = panels.map((p) => $('.rwsv-vt', p).textContent);

bootSection(sec);
magnetic(sec);

/* side-by-side panels need room: below this the open panel's mock UI gets squeezed and its text spills out,
   so laptops narrower than this get the stacked layout */
const WIDE = 1360;
let wide = true;
let active = panels.findIndex((p) => p.classList.contains('is-open'));
if (active < 0) active = 0;
let holdUntil = 0;
let keyboard = false;
let stopRun = () => {};

/* ------------------------------------------------------------- layout */
/* The open panel grows while the previous one shrinks by the same amount, so the accordion's total height
   never changes. Pinning that height (with CSS containment) keeps panel switches from re-laying out the whole
   page every frame — the single biggest cost on phones. */
function lockHeight() {
  acc.classList.remove('is-locked');
  acc.style.height = '';
  let h = acc.offsetHeight;
  if (!wide) {
    /* stacked: add the height up from its parts instead of reading it — read while a panel is still opening
       (fonts landing, a resize mid-animation) it came out short, the panels were squeezed to fit and the open
       one lost its bottom, button included */
    const gap = parseFloat(getComputedStyle(acc).rowGap) || 0;
    const oh = parseFloat(acc.style.getPropertyValue('--oh')) || 0;
    h = buttons.reduce((s, b) => s + b.offsetHeight, 0) + gap * (N - 1) + oh;
  }
  acc.style.height = `${h}px`;
  acc.classList.add('is-locked');
  invalidate();
}
function measure() {
  if (wide) {
    const cw = parseFloat(getComputedStyle(acc).getPropertyValue('--cw')) || 92;
    acc.style.setProperty('--ow', `${Math.max(320, acc.clientWidth - (N - 1) * (cw + 8) - cw)}px`);
  } else {
    let h = 0;
    $$('.rwsv-pin', acc).forEach((p) => (h = Math.max(h, p.scrollHeight, p.getBoundingClientRect().height)));
    if (h > 0) acc.style.setProperty('--oh', `${Math.ceil(h)}px`);
  }
  lockHeight();
}
/* safety net for late font swaps and engines that skip a resize notification: once a panel has opened, check
   that its content really fits the slot, and re-measure if it doesn't */
function verify() {
  if (wide) return;
  const pin = $('.rwsv-pin', contents[active]);
  if (pin && pin.getBoundingClientRect().height > contents[active].clientHeight + 1) measure();
}
contents.forEach((c) => c.addEventListener('transitionend', (e) => e.target === c && verify()));
win.addEventListener('load', measure);
document.fonts?.ready.then(measure);
const ro = new ResizeObserver(measure);
ro.observe(acc);
$$('.rwsv-pin', acc).forEach((p) => ro.observe(p));
onBreakpoint((v) => {
  wide = v.w >= WIDE;
  sec.classList.toggle('is-h', wide);
  sec.classList.toggle('is-v', !wide);
  measure();
});
win.addEventListener('resize', () => {
  const w = win.innerWidth >= WIDE;
  if (w !== wide) {
    wide = w;
    sec.classList.toggle('is-h', wide);
    sec.classList.toggle('is-v', !wide);
  }
  measure();
});

/* ------------------------------------------------------------- state */
function render() {
  panels.forEach((p, i) => {
    const open = i === active;
    p.classList.toggle('is-open', open);
    buttons[i].setAttribute('aria-expanded', String(open));
    contents[i].inert = !open;
  });
  segs.forEach((s, i) => (s.className = i === active ? 'is-on' : i < active ? 'is-past' : ''));
  if (now) now.innerHTML = `<b>${String(active + 1).padStart(2, '0')} / ${String(N).padStart(2, '0')}</b>${names[active]}`;
  play();
}
function select(i) {
  if (i === active || i < 0 || i >= N) return;
  active = i;
  render();
}
function pick(i, hold = 4000) {
  holdUntil = keyboard ? Infinity : performance.now() + hold;
  if (wide || i === active) return select(i);
  // stacked layout: the panel that closes collapses at once (CSS), so the tapped row would jump up the screen —
  // correct that with one scroll in the same frame, before anything is painted. (Following the row frame by
  // frame while two panels animated their heights forced a layout every frame and made phones stutter.)
  const row = buttons[i];
  const y0 = row.getBoundingClientRect().top;
  select(i);
  const d = row.getBoundingClientRect().top - y0;
  if (Math.abs(d) >= 1) {
    const l = win.__aiLenis;
    if (l) l.scrollTo(l.scroll + d, { immediate: true, force: true });
    else win.scrollTo({ top: win.scrollY + d, behavior: 'instant' });
  }
}

buttons.forEach((b, i) => {
  b.addEventListener('click', () => pick(i));
  b.addEventListener('focus', (e) => {
    if (e.target.matches(':focus-visible')) {
      keyboard = true;
      holdUntil = Infinity;
    }
  });
  b.addEventListener('keydown', (e) => {
    const k = e.key;
    let n = -1;
    if (k === 'ArrowRight' || k === 'ArrowDown') n = (i + 1) % N;
    else if (k === 'ArrowLeft' || k === 'ArrowUp') n = (i - 1 + N) % N;
    else if (k === 'Home') n = 0;
    else if (k === 'End') n = N - 1;
    if (n < 0) return;
    e.preventDefault();
    pick(n);
    buttons[n].focus();
  });
});

/* hover-to-open on wide desktop with a fine pointer */
if (finePointer()) {
  let hoverIdx = -1, timer = 0;
  panels.forEach((p, i) =>
    p.addEventListener('pointermove', (e) => {
      if (!wide || !(e.movementX || e.movementY)) return;
      keyboard = false;
      holdUntil = performance.now() + 4000;
      if (i === active) {
        hoverIdx = i;
        clearTimeout(timer);
      } else if (hoverIdx !== i) {
        hoverIdx = i;
        clearTimeout(timer);
        timer = setTimeout(() => hoverIdx === i && select(i), 140);
      }
    }),
  );
  acc.addEventListener('pointerleave', () => {
    clearTimeout(timer);
    hoverIdx = -1;
  });
}

/* scroll drives the active channel — side-by-side layout only. In the stacked (tablet / phone) layout every
   panel is about a screen tall, so switching on scroll would collapse and open screen-sized blocks under the
   reader's thumb (it reads as a fast blink); there the channels open on tap instead. */
if (!RM && N > 1) {
  const near = nearViewport(acc, '20% 0px 20% 0px');
  let top = 0, h = 1, vh = 1, ok = false, lastAp = -1, lastIdx = -1;
  onTick(
    () => {
      if (!ok || !wide) return;
      const ap = clamp01((vh * 0.72 - top) / (h + vh * 0.54));
      if (Math.abs(ap - lastAp) <= 0.002) return;
      lastAp = ap;
      const idx = Math.min(N - 1, Math.floor(ap * N));
      if (idx !== lastIdx) {
        lastIdx = idx;
        if (performance.now() > holdUntil) select(idx);
      }
    },
    () => {
      if (!near.on || !wide) {
        ok = false;
        lastIdx = -1;
        lastAp = -1;
        return;
      }
      const r = acc.getBoundingClientRect();
      top = r.top;
      h = r.height;
      vh = win.innerHeight || 1;
      ok = true;
    },
  );
}

const near = nearViewport(sec, '0px');
function play() {
  stopRun();
  stopRun = () => {};
  const run = sec.classList.contains('is-on') && !RM;
  stopRun = playStory($('.rwsv-ui', panels[active]), run ? 'run' : 'end');
}

/* initial: every non-active UI shows its end state; the active one plays once the section is on */
panels.forEach((p) => playStory($('.rwsv-ui', p), 'end'));
render();
sec.addEventListener('rw:on', play);
void near;
