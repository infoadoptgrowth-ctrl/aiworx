/* Pricing: three cards stacked as a deck that fan out as you scroll; monthly / quarterly toggle rolls the prices. */
import { $, $$, bootSection, magnetic, scrollProgress, onBreakpoint, clamp01, reducedMotion, rollTo } from '../core.js?v=8';

const PLANS = [
  // quarterly = three months less 10%, shown as the amount billed each quarter
  { monthly: '249', quarterly: '672.30' },
  { monthly: '499', quarterly: '1347.30' },
  { monthly: '699', quarterly: '1887.30' },
];
const RM = reducedMotion();

const sec = $('.rwpr');
const rowEl = $('.rwpr-row', sec);
const cards = $$('.rwpr-card', sec); // original order: Starter, Growth (featured), Scale
const toggles = $$('.rwpr-tb', sec);
const knob = $('.rwpr-tk', sec);

bootSection(sec, { staticFlags: [] });
magnetic(sec);

const easeIO = (v) => {
  const t = clamp01(v);
  return t < 0.5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2;
};

/* ---------------------------------------------------------- layout per breakpoint */
let phone = false;
onBreakpoint((v) => {
  phone = v.ph;
  sec.classList.toggle('is-set', phone || RM);
  const order = phone ? [cards[1], cards[0], cards[2]] : cards;
  order.forEach((c, n) => {
    rowEl.appendChild(c);
    const d = phone ? 0 : n - (order.length - 1) / 2;
    const feat = c.classList.contains('is-feat');
    c.style.setProperty('--d', d);
    c.style.setProperty('--z', feat ? 5 : 3 - Math.abs(Math.round(d)));
    $('.rwpr-no', c).textContent = String(n + 1).padStart(2, '0');
    c.classList.toggle('rv', phone);
    c.style.setProperty('--rvd', `${120 + n * 90}ms`);
    c.style.setProperty('--rvy', '30px');
  });
});

/* ---------------------------------------------------------- scroll fan-out */
if (!RM)
  {
    /* --f / --k go only on the elements that read them (glow + cards), not on the whole section */
    const targets = [$('.rwpr-glow', sec), ...cards];
    scrollProgress(sec, (sp) => {
      if (phone) {
        for (const t of targets) t.style.removeProperty('--f'), t.style.removeProperty('--k');
        return;
      }
      const f = easeIO((sp - 0.08) / 0.3).toFixed(4);
      const k = clamp01((sp - 0.22) / 0.26).toFixed(4);
      for (const t of targets) {
        t.style.setProperty('--f', f);
        t.style.setProperty('--k', k);
      }
    });
  }

/* ---------------------------------------------------------- billing toggle */
const fmt = (s) => {
  const v = parseFloat(s);
  const d = Number.isInteger(v) ? 0 : 2;
  return v.toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
};
function setQuarterly(q) {
  toggles.forEach((b, i) => {
    const on = (i === 1) === q;
    b.classList.toggle('is-act', on);
    b.setAttribute('aria-pressed', String(on));
  });
  knob.style.translate = q ? '100% 0' : '0 0';
  sec.classList.toggle('is-q', q); // quarterly totals are longer (1,887.30): set smaller so they fit the card
  cards.forEach((c, i) => {
    rollTo($('.rwpr-roll', c), fmt(q ? PLANS[i].quarterly : PLANS[i].monthly), 'rwpr');
    const bill = $('.rwpr-bill', c);
    bill.firstElementChild.className = q ? 'is-q' : '';
    bill.lastChild.nodeValue = q ? 'Billed every 3 months · save 10%' : 'Billed monthly · cancel anytime';
    $('.rwpr-per', c).textContent = q ? '/qtr' : '/mo';
  });
}
toggles[0].addEventListener('click', () => setQuarterly(false));
toggles[1].addEventListener('click', () => setQuarterly(true));
