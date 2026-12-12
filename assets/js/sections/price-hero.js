/* Pricing hero: cycles the monthly retainer card through the three plans (prices from the pricing table). */
const card = document.querySelector('.prh');
if (card) {
  const PLANS = [
    { name: 'Basic', price: 249, sub: 'Launch your local presence and start ranking.',
      items: ['GBP listing management', 'Keyword research & on-page SEO', 'Technical SEO', 'Social media management'] },
    { name: 'Silver', price: 499, sub: 'Everything in Basic plus key growth essentials.',
      items: ['Everything in Basic', 'Business directory listings', 'Business card, QR code & flyer', 'YouTube brand video'] },
    { name: 'Gold', price: 699, sub: 'Full-scale dominance across every channel.',
      items: ['Everything in Silver', 'In-depth SEO & content strategy', 'Social media ads management', 'Advanced analytics dashboard'] },
  ];
  const DUR = 3600;
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const tabs = [...card.querySelectorAll('.prh-tabs span')];
  const pill = card.querySelector('.prh-tabs b');
  const num = card.querySelector('.prh-price b');
  const sub = card.querySelector('.prh-sub');
  const list = card.querySelector('.prh-list');
  const bar = card.querySelector('.prh-bar i');
  const tick = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
  let i = 0, shown = 249, timer = 0, raf = 0, visible = false;

  const count = (to) => {
    cancelAnimationFrame(raf);
    const from = shown, t0 = performance.now(), d = RM ? 0 : 700;
    const step = (t) => {
      const k = d ? Math.min(1, (t - t0) / d) : 1;
      shown = Math.round(from + (to - from) * (1 - Math.pow(1 - k, 3)));
      num.textContent = '$' + shown;
      if (k < 1) raf = requestAnimationFrame(step);
    };
    raf = requestAnimationFrame(step);
  };

  const show = (n) => {
    i = n;
    const p = PLANS[n];
    tabs.forEach((t, j) => t.classList.toggle('is-on', j === n));
    pill.style.setProperty('--p', n);
    count(p.price);
    list.classList.remove('is-in');
    sub.style.opacity = '0';
    setTimeout(() => {
      sub.textContent = p.sub;
      sub.style.opacity = '';
      list.innerHTML = p.items.map((t, j) => `<li style="--j: ${j}"><i aria-hidden="true">${tick}</i>${t.replace(/&/g, '&amp;')}</li>`).join('');
      requestAnimationFrame(() => requestAnimationFrame(() => list.classList.add('is-in')));
    }, RM ? 0 : 260);
    bar.classList.remove('is-run');
    void bar.offsetWidth;
    if (!RM) bar.classList.add('is-run');
  };

  const loop = () => {
    clearTimeout(timer);
    if (!visible || RM) return;
    timer = setTimeout(() => { show((i + 1) % PLANS.length); loop(); }, DUR);
  };

  card.style.setProperty('--dur', DUR + 'ms');
  tabs.forEach((t, j) => t.addEventListener('click', () => { show(j); loop(); }));
  show(0);
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) loop(); else clearTimeout(timer); }).observe(card);
}
