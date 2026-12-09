/* Content: a wall of contractor ad creatives in columns that drift against each other with scroll and skew with scroll speed. */
import { $, win, onTick, onBreakpoint, bootSection, magnetic, scrollProgress, reducedMotion } from '../core.js?v=11';

/* Contractor ad creatives we design: Meta/Google ads, reels and before/after carousels for the 12 trades.
   Built in HTML/CSS so they stay sharp at any size; photos come from the contractor case studies. */
/* contractor-photos:start */
const PHOTOS = {
  "roofing": "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Roofing%20Contract-3sXhOcZljcjMA7MsinlOHkNjfWfIo3.jpg",
  "hvac": "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/HVAC%20Contractors-zlyi1SFSb401eeZTZHxX1EYriEiNzA.jpg",
  "home-remodeling": "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Home%20Remodeling-7Ry0r15PXpFEshcCR6nsMJv4e6MpeU.jpg",
  "landscaping": "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Landscaping%20Companies-wFB22g98CtSMbDWj3lB2nj0WMHRjUU.jpg",
  "plumbing": "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Plumbing%20Companies-UeiLWZtwt3T7XrnnOCfDxwsGTHCBzI.jpg",
  "concrete": "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Concrete%20Contractors-DBqAZI7rxpQHye41nzo6fHKlAHvCh6.jpg",
  "electrical": "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Electrical%20Contractors-eDI36dGZTa1Vo9Hvbi6F8flg8HyRvd.jpg",
  "garage-door": "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Garage%20Door%20Companies-FeLp5zf8qBjBjNsrdelvWmevIquiub.jpg",
  "painting": "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Painting%20Contractors-ZltO4h4oRoEMNdjpbTWj7NCMN2Ie3l.jpg",
  "water-damage-restoration": "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Water%20Damage%20Restoration-ntpXKBpxeO2PFDRCy93JMds0DFQR1i.jpg",
  "window-door": "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Window%20and%20Door%20Companies-lU3kNOpDuYghZvWSzwxyEe9BNKDIZN.jpg",
  "fencing": "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Fencing%20Contractors-dCTv0QmvbRzsrzEy6pp12DlxJzRLY1.jpg"
};
/* contractor-photos:end */
const CREATIVES = [
  { k: 'roofing', handle: '@your.roofing.co', kind: 'ad', theme: 'photo', eb: 'Storm season', h: 'Hail hit last night?', sub: 'Free roof inspection. Every shingle photographed for your claim.', cta: 'Book inspection' },
  { k: 'hvac', handle: '@your.hvac.co', kind: 'reel', theme: 'lime', eb: 'Same-day AC repair', h: 'AC down at 3 pm? We are there by 5.', sub: 'Licensed techs · upfront pricing', cta: 'Call now', len: '0:15' },
  { k: 'home-remodeling', handle: '@your.remodeling.co', kind: 'ba', eb: 'Kitchen remodel', h: 'Same footprint. Brand-new kitchen.', cta: 'See the project' },
  { k: 'plumbing', handle: '@your.plumbing.co', kind: 'ad', theme: 'ink', eb: '24/7 emergency', h: 'Burst pipe? A plumber in 60 minutes.', sub: 'Nights, weekends and holidays. No call-out surprise.', cta: 'Call now', icon: 'drop' },
  { k: 'electrical', handle: '@your.electric.co', kind: 'ad', theme: 'forest', eb: 'EV chargers', h: 'Charge at home by Friday.', sub: 'Panel check, permit and install by licensed electricians.', cta: 'Get a quote', icon: 'bolt' },
  { k: 'painting', handle: '@your.painting.co', kind: 'reel', theme: 'photo', eb: 'Exterior painting', h: 'Fresh paint. Zero mess.', sub: 'Prep, two coats, full clean-up', cta: 'Free estimate', len: '0:12' },
  { k: 'landscaping', handle: '@your.landscaping.co', kind: 'ba', eb: 'Spring clean-up', h: 'One visit. A yard you will want to sit in.', cta: 'Book a visit' },
  { k: 'concrete', handle: '@your.concrete.co', kind: 'ad', theme: 'cloud', eb: 'Driveways & patios', h: 'New driveway in 2 days.', sub: 'Demo, pour and finish. Ready to drive on in a week.', cta: 'Get a quote', icon: 'grid' },
  { k: 'garage-door', handle: '@your.garagedoor.co', kind: 'ad', theme: 'lime', eb: 'Same-day repair', h: 'Door stuck? Fixed today.', sub: 'Springs, openers and off-track doors.', cta: 'Call now', icon: 'door' },
  { k: 'water-damage-restoration', handle: '@your.restoration.co', kind: 'reel', theme: 'ink', eb: '24/7 water damage', h: 'Water in the basement? We start drying tonight.', sub: 'Extraction · drying · insurance photos', cta: 'Call 24/7', len: '0:18', icon: 'drop' },
  { k: 'window-door', handle: '@your.windows.co', kind: 'list', eb: 'Carousel', h: '3 signs your windows cost you money', items: ['Drafts near the frame', 'Fog between the panes', 'Windows that stick'], cta: 'Free consultation' },
  { k: 'fencing', handle: '@your.fence.co', kind: 'ad', theme: 'photo', eb: 'Privacy fences', h: 'Your backyard, finally private.', sub: 'Cedar, vinyl and aluminum. Built in a week.', cta: 'Get a quote' },
];
const FORMAT = { ad: 'Meta ad', reel: 'Reel', ba: 'Before / after', list: 'Carousel' };
const ICONS = {
  drop: '<path d="M12 3s6 6.4 6 11a6 6 0 0 1-12 0c0-4.6 6-11 6-11z"/>',
  bolt: '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
  grid: '<path d="M3 3h18v18H3zM3 9h18M3 15h18M9 3v18M15 3v18"/>',
  door: '<path d="M3 21V8l9-5 9 5v13M6 21V11h12v10M6 14h12M6 17h12"/>',
};
/* avatar tints drawn from the AiWorx palette */
const AVATARS = ['#D4F905', '#7CB203', '#E3F79A', '#B6E35A', '#A6D96A', '#C6EB5C'];
const SPEEDS = [1, 0.72, 1.12, 0.84, 0.96];
const RM = reducedMotion();

let dirtyWall = () => {}; // set once the scroll driver is running
const sec = $('.rwfd');
const wall = $('.rwfd-wall', sec);

bootSection(sec);
magnetic(sec);
if (RM) sec.classList.add('is-rm');

const avatar = (h) => {
  let t = 0;
  for (const c of h) t = (t * 31 + c.charCodeAt(0)) >>> 0;
  return AVATARS[t % AVATARS.length];
};
const ARR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const icon = (n) => (n ? `<svg class="rwfd-ic" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round">${ICONS[n]}</svg>` : '');
const photo = (c, cls = '') => (PHOTOS[c.k] ? `<img class="${cls}" src="${PHOTOS[c.k]}" alt="" loading="lazy" decoding="async" draggable="false">` : '');

function art(c) {
  const cta = `<span class="rwfd-cta f-m">${c.cta}${ARR}</span>`;
  if (c.kind === 'ba')
    return `<div class="rwfd-media rwfd-cr is-ba" style="aspect-ratio:4/5">${photo(c)}<div class="rwfd-ba-g">${photo(c)}</div><i class="rwfd-ba-l" aria-hidden="true"></i>
  <span class="rwfd-ba-t is-b f-m">Before</span><span class="rwfd-ba-t is-a f-m">After</span>
  <div class="rwfd-cr-in"><p class="rwfd-eb f-m">${c.eb}</p><p class="rwfd-h f-d">${c.h}</p>${cta}</div><span class="rwfd-dots" aria-hidden="true"><i class="is-a"></i><i></i><i></i></span></div>`;
  if (c.kind === 'list')
    return `<div class="rwfd-media rwfd-cr is-list t-cloud" style="aspect-ratio:4/5"><span class="rwfd-n f-m">1/4</span>
  <div class="rwfd-cr-in"><p class="rwfd-eb f-m">${c.eb}</p><p class="rwfd-h f-d">${c.h}</p><ol class="rwfd-li">${c.items.map((t, i) => `<li style="--i:${i}"><b class="f-m">0${i + 1}</b>${t}</li>`).join('')}</ol>${cta}</div>
  <span class="rwfd-dots" aria-hidden="true"><i class="is-a"></i><i></i><i></i><i></i></span></div>`;
  const reel = c.kind === 'reel';
  const top = reel
    ? `<span class="rwfd-reel f-m"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M8 5.5v13l10.5-6.5z"></path></svg>Reel · ${c.len}</span><i class="rwfd-bar" aria-hidden="true"><i></i></i>`
    : '';
  return `<div class="rwfd-media rwfd-cr is-${c.kind} t-${c.theme}" style="aspect-ratio:${reel ? '9/16' : '1/1'}">${c.theme === 'photo' ? photo(c) + '<i class="rwfd-shade" aria-hidden="true"></i>' : ''}${top}
  <div class="rwfd-cr-in">${icon(c.icon)}<p class="rwfd-eb f-m">${c.eb}</p><p class="rwfd-h f-d">${c.h}</p>${c.sub ? `<p class="rwfd-sb">${c.sub}</p>` : ''}${cta}</div></div>`;
}

function card(c, col, row) {
  const letter = c.handle.replace(/^@(your\.)?/, '').charAt(0).toUpperCase();
  return `<article class="rwfd-card is-${c.kind}" style="transition-delay:${col * 70 + row * 40}ms;--ad:${((col * 7 + row * 3) % 10) * -0.6}s">
  ${art(c)}
  <div class="rwfd-meta"><i class="rwfd-av f-d" aria-hidden="true" style="--av:${avatar(c.handle)}">${letter}</i><span class="rwfd-hd">${c.handle}</span>
  <span class="rwfd-fmt f-m"><i aria-hidden="true"></i>${FORMAT[c.kind]}</span></div>
</article>`;
}

function render(v) {
  const cols = v.ph ? 2 : v.tab ? 3 : 5;
  const rows = Math.max(Math.ceil(CREATIVES.length / cols), v.ph ? 6 : 4);
  let html = '';
  for (let c = 0; c < cols; c++) {
    html += `<div class="rwfd-col" data-dir="${c % 2 ? 1 : -1}" data-spd="${SPEEDS[c % SPEEDS.length]}" style="--dir:${c % 2 ? 1 : -1};--spd:${SPEEDS[c % SPEEDS.length]}">`;
    for (let r = 0; r < rows; r++) {
      const i = r * cols + c;
      html += card(CREATIVES[(i < CREATIVES.length ? i : i + 5) % CREATIVES.length], c, r);
    }
    html += '</div>';
  }
  wall.style.setProperty('--cols', cols);
  wall.innerHTML = html;
  dirtyWall();
}
onBreakpoint(render);

/* Columns drift against each other with scroll and skew with scroll speed. The transform is written
   straight onto each column (no inherited custom properties), so only the compositor does the work. */
if (!RM) {
  const T = 190; // px of drift at the ends of the scroll range
  let sp = 0.5, sk = 0, dirty = true;
  dirtyWall = () => (dirty = true);
  scrollProgress(sec, (s) => {
    sp = s;
    dirty = true;
  });
  const near = { on: true };
  new IntersectionObserver((e) => (near.on = e[0].isIntersecting), { rootMargin: '20% 0px 20% 0px' }).observe(wall);
  let y = 0, prev = -1, vel = 0;
  onTick(
    () => {
      if (prev < 0) {
        prev = y;
        return;
      }
      const d = y - prev;
      prev = y;
      if (!near.on) return;
      vel += (d - vel) * 0.25;
      const target = Math.max(-4, Math.min(4, vel * 0.16));
      const nsk = Math.abs(sk + (target - sk) * 0.14) < 0.01 ? 0 : sk + (target - sk) * 0.14;
      if (Math.abs(nsk - sk) >= 0.02 || (nsk === 0 && sk !== 0)) {
        sk = nsk;
        dirty = true;
      }
      if (!dirty) return;
      dirty = false;
      for (const col of wall.children) {
        const off = (sp - 0.5) * 2 * Number(col.dataset.dir) * Number(col.dataset.spd) * T;
        col.style.transform = `translate3d(0,calc(-50% + ${off.toFixed(1)}px),0) skewY(${sk.toFixed(2)}deg)`;
      }
    },
    () => (y = win.scrollY),
  );
}
