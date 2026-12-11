/* Performance marketing hero: a 3D B2B lead funnel drawn on a canvas.
   Leads (particles) enter the wide rim, spiral down through four stage rings (Attract, Convert,
   Qualify, Close), poor-fit leads are thrown out at the Qualify ring, and qualified ones turn lime
   and drop into the glowing pipeline core. An illustration, not live data. No library: a small
   perspective projection on a 2D canvas with additive glow. Pauses off screen; one still frame
   for reduced motion. */

const STAGES = [
  { y: 0.86, name: 'Attract' },
  { y: 0.34, name: 'Convert' },
  { y: -0.14, name: 'Qualify' },
  { y: -0.6, name: 'Close' },
];
const QUALIFY_Y = STAGES[2].y;
const BOTTOM = -0.98;
const LIME = [212, 249, 5];
const CLOUD = [238, 238, 232];

// funnel radius at height y (top 1 -> wide, bottom -1 -> narrow throat)
const radius = (y) => 0.16 + 0.84 * Math.pow((y + 1) / 2, 1.55);

export function initFunnel3D(root) {
  const canvas = root.querySelector('canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const labels = [...root.querySelectorAll('[data-stage]')];
  const coreLabel = root.querySelector('[data-core]');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let w = 0, h = 0, dpr = 1, raf = 0, running = false, last = 0;
  let yaw = 0, tilt = 0.42, tTilt = 0.42, yawBias = 0, tYawBias = 0;
  let pulse = 0, spawnAcc = 0;
  let K = 1.36, cxr = 0.42; // scale and horizontal centre, fitted to the width in size()
  const leads = [];

  function size() {
    const r = canvas.getBoundingClientRect();
    dpr = Math.min(2, window.devicePixelRatio || 1);
    w = r.width; h = r.height;
    canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    // keep the wide rim plus the widest stage label inside the frame on narrow screens
    const lw = Math.max(0, ...labels.map((el) => el.offsetWidth)) + 14;
    const pad = 8;
    const rim = 1.12; // the near side of the top rim sits a little closer to the camera
    K = 1.36;
    let R = ((Math.min(w, h * 1.05) * K) / 4.2) * rim;
    if (2 * R + lw + 2 * pad > w) {
      K *= (w - lw - 2 * pad) / (2 * R);
      R = ((Math.min(w, h * 1.05) * K) / 4.2) * rim;
    }
    cxr = Math.min(0.42, (w - pad - lw - R) / w);
  }

  // world (x, y up, z) -> [screen x, screen y, depth, scale]; withYaw=false keeps a fixed side for labels
  function proj(x, y, z, withYaw = true) {
    let x1 = x, z1 = z;
    if (withYaw) {
      const a = yaw + yawBias, c = Math.cos(a), s = Math.sin(a);
      x1 = x * c - z * s; z1 = x * s + z * c;
    }
    const cp = Math.cos(tilt), sp = Math.sin(tilt);
    const y2 = y * cp + z1 * sp;
    const z2 = -y * sp + z1 * cp;
    const D = 4.2;
    const f = (Math.min(w, h * 1.05) * K) / (D + z2);
    return [w * cxr + x1 * f, h * 0.44 - y2 * f, z2, f];
  }

  function spawn(atY) {
    const q = Math.random() < 0.55; // share that turns out to be a good fit
    leads.push({
      y: atY ?? 1.08 + Math.random() * 0.05,
      a: Math.random() * Math.PI * 2,
      v: 0.2 + Math.random() * 0.16,
      spin: (0.5 + Math.random() * 0.5) * (Math.random() < 0.5 ? 1 : -1),
      q, out: 0, ox: 0, oz: 0, oy: 0, trail: [],
      s: 0.8 + Math.random() * 1.1,
    });
  }

  const mix = (a, b, t) => a.map((v, i) => Math.round(v + (b[i] - v) * t));

  function ring(y, alpha, width, color) {
    const r = radius(y);
    // back half first (dimmer), then the front half
    for (const front of [false, true]) {
      ctx.beginPath();
      let started = false;
      for (let k = 0; k <= 64; k++) {
        const ang = (k / 64) * Math.PI * 2;
        const [sx, sy, d] = proj(Math.cos(ang) * r, y, Math.sin(ang) * r);
        const isFront = d < 0;
        if (isFront !== front) { started = false; continue; }
        if (!started) { ctx.moveTo(sx, sy); started = true; } else ctx.lineTo(sx, sy);
      }
      ctx.strokeStyle = `rgba(${color},${front ? alpha : alpha * 0.4})`;
      ctx.lineWidth = width;
      ctx.stroke();
    }
  }

  function draw(time) {
    const s = time / 1000;
    ctx.clearRect(0, 0, w, h);
    ctx.globalCompositeOperation = 'lighter';

    // funnel wall: ribs and fine rings
    const RIBS = 18;
    for (let i = 0; i < RIBS; i++) {
      const ang = (i / RIBS) * Math.PI * 2;
      ctx.beginPath();
      let depth = 0;
      for (let k = 0; k <= 24; k++) {
        const y = 1 - (k / 24) * (1 - BOTTOM);
        const r = radius(y);
        const [sx, sy, d] = proj(Math.cos(ang) * r, y, Math.sin(ang) * r);
        depth += d;
        k ? ctx.lineTo(sx, sy) : ctx.moveTo(sx, sy);
      }
      const front = depth < 0;
      ctx.strokeStyle = `rgba(238,238,232,${front ? 0.16 : 0.06})`;
      ctx.lineWidth = 1;
      ctx.stroke();
    }
    for (let k = 0; k <= 10; k++) ring(1 - (k / 10) * (1 - BOTTOM), 0.1, 1, '238,238,232');

    // stage rings glow lime, with a light that travels down them in turn
    STAGES.forEach((st, i) => {
      const glow = 0.45 + 0.4 * Math.max(0, Math.sin(s * 1.4 - i * 0.9));
      ring(st.y, glow, 2, '212,249,5');
    });

    // pipeline core
    const [cx, cy, , cf] = proj(0, -1.28, 0, false);
    const cr = cf * (0.17 + pulse * 0.025);
    const g = ctx.createRadialGradient(cx, cy, 0, cx, cy, cr * 3.2);
    g.addColorStop(0, `rgba(240,255,150,${0.95})`);
    g.addColorStop(0.28, `rgba(212,249,5,${0.75 + pulse * 0.2})`);
    g.addColorStop(0.6, 'rgba(212,249,5,0.12)');
    g.addColorStop(1, 'rgba(212,249,5,0)');
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(cx, cy, cr * 3.2, 0, Math.PI * 2); ctx.fill();
    // stream from the throat into the core
    const [tx, ty] = proj(0, BOTTOM, 0, false);
    const sg = ctx.createLinearGradient(tx, ty, cx, cy);
    sg.addColorStop(0, 'rgba(212,249,5,0)');
    sg.addColorStop(1, 'rgba(212,249,5,0.55)');
    ctx.strokeStyle = sg; ctx.lineWidth = cf * 0.05;
    ctx.beginPath(); ctx.moveTo(tx, ty); ctx.lineTo(cx, cy); ctx.stroke();

    // leads
    for (const p of leads) {
      const r = radius(p.y);
      let x = Math.cos(p.a) * r * 0.96, z = Math.sin(p.a) * r * 0.96, y = p.y;
      if (p.out) { x += p.ox * p.out; z += p.oz * p.out; y += p.oy * p.out; }
      const [sx, sy, d] = proj(x, y, z);
      const prog = Math.min(1, Math.max(0, (1 - p.y) / (1 - BOTTOM)));
      const qual = p.q ? Math.min(1, Math.max(0, (QUALIFY_Y + 0.15 - p.y) / 0.3)) : 0;
      const col = p.out ? [255, 120, 90] : mix(CLOUD, LIME, Math.max(qual, prog * 0.25));
      const fade = p.out ? Math.max(0, 1 - p.out) : Math.min(1, (1.12 - p.y) * 5);
      const near = d < 0 ? 1 : 0.55;
      p.trail.push([sx, sy]);
      if (p.trail.length > 7) p.trail.shift();
      if (p.trail.length > 1) {
        ctx.beginPath();
        p.trail.forEach(([px, py], i) => (i ? ctx.lineTo(px, py) : ctx.moveTo(px, py)));
        ctx.strokeStyle = `rgba(${col},${0.35 * fade * near})`;
        ctx.lineWidth = p.s;
        ctx.stroke();
      }
      ctx.fillStyle = `rgba(${col},${0.18 * fade * near})`;
      ctx.beginPath(); ctx.arc(sx, sy, p.s * 3.2, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = `rgba(${col},${0.95 * fade * near})`;
      ctx.beginPath(); ctx.arc(sx, sy, p.s, 0, Math.PI * 2); ctx.fill();
    }
    ctx.globalCompositeOperation = 'source-over';

    // HTML labels follow the right-hand rim of each stage ring
    labels.forEach((el, i) => {
      const st = STAGES[i];
      const [lx, ly] = proj(radius(st.y), st.y, 0, false);
      el.style.transform = `translate(${Math.round(lx + 14)}px, ${Math.round(ly)}px) translateY(-50%)`;
    });
    if (coreLabel) coreLabel.style.transform = `translate(${Math.round(cx)}px, ${Math.round(cy + cr * 2.2)}px) translateX(-50%)`;
  }

  function step(time) {
    const dt = Math.min(0.05, (time - (last || time)) / 1000);
    last = time;
    yaw += dt * 0.22;
    yawBias += (tYawBias - yawBias) * 0.05;
    tilt += (tTilt - tilt) * 0.05;
    pulse = Math.max(0, pulse - dt * 1.6);
    spawnAcc += dt * 34;
    while (spawnAcc > 1 && leads.length < 240) { spawn(); spawnAcc -= 1; }
    for (let i = leads.length - 1; i >= 0; i--) {
      const p = leads[i];
      if (p.out) {
        p.out += dt * 0.9;
        if (p.out >= 1) leads.splice(i, 1);
        continue;
      }
      const before = p.y;
      const r = radius(p.y);
      p.y -= p.v * dt * (0.7 + (1 - r) * 0.9);
      p.a += p.spin * dt * (0.6 + (1 - r) * 2.4);
      if (!p.q && before > QUALIFY_Y && p.y <= QUALIFY_Y) {
        // poor fit: thrown out sideways at the Qualify ring
        p.out = 0.001;
        p.ox = Math.cos(p.a) * 0.9; p.oz = Math.sin(p.a) * 0.9; p.oy = 0.12;
      } else if (p.y <= BOTTOM) {
        leads.splice(i, 1);
        pulse = Math.min(1, pulse + 0.35);
      }
    }
    draw(time);
    if (running) raf = requestAnimationFrame(step);
  }

  function start() {
    if (running || reduce) return;
    running = true; last = 0;
    raf = requestAnimationFrame(step);
  }
  function stop() { running = false; cancelAnimationFrame(raf); }

  size();
  // prefill so the funnel is already busy on first view
  for (let i = 0; i < 150; i++) spawn(1.05 - Math.random() * 2);
  leads.forEach((p) => { if (!p.q && p.y < QUALIFY_Y) p.q = true; });
  draw(0);
  new ResizeObserver(() => { size(); if (!running) draw(performance.now()); }).observe(canvas);
  document.fonts?.ready.then(() => { size(); if (!running) draw(performance.now()); }); // label widths change once fonts load
  new IntersectionObserver(([en]) => (en.isIntersecting ? start() : stop()), { threshold: 0.05 }).observe(root);
  root.addEventListener('pointermove', (ev) => {
    const r = root.getBoundingClientRect();
    tYawBias = ((ev.clientX - r.left) / r.width - 0.5) * 0.8;
    tTilt = 0.42 + ((ev.clientY - r.top) / r.height - 0.5) * 0.3;
  });
  root.addEventListener('pointerleave', () => { tYawBias = 0; tTilt = 0.42; });
}
