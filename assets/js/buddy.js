/* Worxy: a small lime guide that travels down the page as you scroll, says a few words on the way and
   thanks the visitor at the end with a confetti burst. One fixed element; no layout impact.
   Desktop: rides a winding lane on the left edge. Phone: a narrow lane on the right edge, above the call buttons.
   Hidden during the intro loader and when the page is too short to scroll. Reduced motion: no travel or confetti. */
const doc = document;
const root = doc.documentElement;
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const isTouch = () => matchMedia('(max-width: 809px)').matches;

const SAY = [
  [0.0, "Hi, I'm Worxy! Scroll with me"],
  [0.22, 'Good stuff ahead'],
  [0.5, 'Halfway there!'],
  [0.76, 'Almost at the end'],
];
const THANKS = 'Thank you for visiting!';

const el = doc.createElement('div');
el.className = 'wx-bud';
el.setAttribute('aria-hidden', 'true');
el.innerHTML =
  '<div class="wx-trail"><i></i><i></i><i></i><i></i></div>' +
  '<button class="wx-body" type="button" tabindex="-1" title="Back to top">' +
  '<span class="wx-ring"></span><span class="wx-face"><i class="wx-eye"></i><i class="wx-eye"></i><b class="wx-mouth"></b></span>' +
  '<span class="wx-cheek"></span><span class="wx-cheek wx-cheek2"></span></button>' +
  '<p class="wx-say f-m"><span></span></p><div class="wx-fx"></div>';
doc.body.appendChild(el);

const body = el.querySelector('.wx-body');
const say = el.querySelector('.wx-say span');
const bubble = el.querySelector('.wx-say');
const fx = el.querySelector('.wx-fx');
const trail = [...el.querySelectorAll('.wx-trail i')];

let x = 0, y = 0, tx = 0, ty = 0, rot = 0, lastP = 0, said = -1, ended = false, hideT = 0, shown = false;
const hist = [];

function talk(text, ms = 2600) {
  say.textContent = text;
  bubble.classList.add('is-on');
  clearTimeout(hideT);
  if (ms) hideT = setTimeout(() => bubble.classList.remove('is-on'), ms);
}

function confetti() {
  if (RM) return;
  const colors = ['#d4f905', '#7cb203', '#0d0e10', '#ffffff'];
  for (let i = 0; i < 28; i++) {
    const p = doc.createElement('i');
    const a = (Math.PI * 2 * i) / 28 + Math.random() * 0.4;
    const d = 60 + Math.random() * 90;
    p.style.cssText = `--dx:${Math.cos(a) * d}px;--dy:${Math.sin(a) * d - 40}px;--r:${Math.random() * 540 - 270}deg;` +
      `background:${colors[i % colors.length]};animation-delay:${Math.random() * 80}ms`;
    fx.appendChild(p);
    setTimeout(() => p.remove(), 1400);
  }
}

function progress() {
  const max = root.scrollHeight - innerHeight;
  return max > 0 ? Math.min(1, Math.max(0, scrollY / max)) : 0;
}

function target(p) {
  const ph = isTouch();
  const top = ph ? 96 : 110;
  const bottom = innerHeight - (ph ? 230 : 120);
  const lane = ph ? 8 : 20;
  const base = ph ? innerWidth - 52 : 10;
  const sway = Math.sin(p * Math.PI * 7) * lane;
  return [base + (ph ? -Math.abs(sway) : Math.abs(sway)), top + p * Math.max(0, bottom - top)];
}

function frame() {
  const p = progress();
  const canScroll = root.scrollHeight - innerHeight > innerHeight * 0.6;
  const loading = root.classList.contains('rwld-go');
  const vis = canScroll && !loading;
  if (vis !== shown) {
    shown = vis;
    el.classList.toggle('is-on', vis);
    if (vis && said < 0) {
      said = 0;
      setTimeout(() => talk(SAY[0][1], 3200), 600);
    }
  }
  [tx, ty] = target(p);
  if (!x && !y) [x, y] = [tx, ty];
  const k = RM ? 1 : 0.12;
  const vy = (ty - y) * k;
  x += (tx - x) * k;
  y += vy;
  rot += ((Math.max(-1, Math.min(1, vy / 14)) * 18) - rot) * 0.15;
  el.style.transform = `translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0)`;
  body.style.transform = `rotate(${rot.toFixed(1)}deg) scale(${1 + Math.min(0.12, Math.abs(vy) / 120)})`;
  el.classList.toggle('is-up', p < lastP - 0.0005);
  el.classList.toggle('is-move', Math.abs(vy) > 0.6);

  // trail: past positions, drawn relative to the buddy
  hist.unshift([x, y]);
  hist.length = Math.min(hist.length, 24);
  trail.forEach((t, i) => {
    const h = hist[Math.min(hist.length - 1, (i + 1) * 5)] || [x, y];
    t.style.transform = `translate(${(h[0] - x).toFixed(1)}px,${(h[1] - y).toFixed(1)}px)`;
  });

  // milestones
  if (shown && !ended) {
    for (let i = SAY.length - 1; i > 0; i--) {
      if (p >= SAY[i][0] && said < i && p > lastP) {
        said = i;
        talk(SAY[i][1]);
        break;
      }
    }
  }
  if (shown && p > 0.985 && !ended) {
    ended = true;
    el.classList.add('is-end');
    talk(THANKS, 0);
    confetti();
  } else if (ended && p < 0.9) {
    ended = false;
    el.classList.remove('is-end');
    bubble.classList.remove('is-on');
  }
  el.classList.toggle('is-left', isTouch());
  lastP = p;
  requestAnimationFrame(frame);
}

body.addEventListener('click', () => {
  talk('Wheee! Back to the top', 1800);
  if (window.__aiLenis && !RM) window.__aiLenis.scrollTo(0);
  else scrollTo({ top: 0, behavior: RM ? 'auto' : 'smooth' });
});

requestAnimationFrame(frame);
