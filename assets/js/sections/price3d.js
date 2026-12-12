/* Pricing hero: three 3D coin towers on a platform, one per retainer (Basic $249, Silver $499, Gold $699).
   Coins drop in each "month", the towers hold, then clear and refill. Heights follow the prices.
   No library: a small perspective projection on a 2D canvas. Pauses off screen; one still frame for
   reduced motion. */

const TOWERS = [
  { x: -1.05, coins: 7, top: '#fbfbf7', side: '#c9cac2', rim: '#0d0e10', ink: '#0d0e10' },
  { x: 0, coins: 13, top: '#3a3c40', side: '#17181b', rim: '#d4f905', ink: '#d4f905' },
  { x: 1.05, coins: 18, top: '#d4f905', side: '#7cb203', rim: '#0d0e10', ink: '#0d0e10' },
];
const R = 0.34; // coin radius
const T = 0.085; // coin thickness
const N = 30; // points per circle
const PLAT = 1.42; // platform half size
const PLAT_H = 0.12;

function hull(pts) {
  const p = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const cross = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  const lo = [], up = [];
  for (const q of p) { while (lo.length >= 2 && cross(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
  for (let i = p.length - 1; i >= 0; i--) { const q = p[i]; while (up.length >= 2 && cross(up[up.length - 2], up[up.length - 1], q) <= 0) up.pop(); up.push(q); }
  return lo.slice(0, -1).concat(up.slice(0, -1));
}

export function initPrice3D(root) {
  const canvas = root.querySelector('canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const labels = [...root.querySelectorAll('[data-t]')];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let w = 0, h = 0, dpr = 1, raf = 0, running = false, last = 0, time = 0;
  let yaw = -0.5, tilt = 0.52, mx = 0, tmx = 0, my = 0, tmy = 0;
  let phase = 'fill', phaseT = 0, dropAcc = 0, next = 0, clearK = 1;
  const stacks = TOWERS.map(() => []); // coins: {y, v, landed, s}
  const sparks = [];

  function size() {
    const r = canvas.getBoundingClientRect();
    dpr = Math.min(2, window.devicePixelRatio || 1);
    w = r.width; h = r.height;
    canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  function proj(x, y, z) {
    const a = yaw + mx * 0.35, c = Math.cos(a), s = Math.sin(a);
    const x1 = x * c - z * s, z1 = x * s + z * c;
    const t = tilt + my * 0.12, cp = Math.cos(t), sp = Math.sin(t);
    const y2 = y * cp + z1 * sp, z2 = -y * sp + z1 * cp;
    const D = 5.2;
    const f = (Math.min(w, h) * 1.08) / (D + z2);
    return [w * 0.5 + x1 * f, h * 0.7 - y2 * f, z2, f];
  }

  function circle(cx, y, cz, r) {
    const out = [];
    for (let i = 0; i < N; i++) { const a = (i / N) * Math.PI * 2; out.push(proj(cx + Math.cos(a) * r, y, cz + Math.sin(a) * r)); }
    return out;
  }

  function poly(pts, fill, stroke, lw = 1) {
    ctx.beginPath();
    pts.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])));
    ctx.closePath();
    if (fill) { ctx.fillStyle = fill; ctx.fill(); }
    if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); }
  }

  function platform() {
    const H = PLAT, y0 = 0, y1 = -PLAT_H;
    const c = [[-H, -H], [H, -H], [H, H], [-H, H]];
    const top = c.map(([x, z]) => proj(x, y0, z));
    const bot = c.map(([x, z]) => proj(x, y1, z));
    // soft shadow
    const sh = c.map(([x, z]) => proj(x * 1.06, y1 - 0.02, z * 1.06));
    ctx.save(); ctx.filter = 'blur(14px)'; poly(sh, 'rgba(13,14,16,0.18)'); ctx.restore();
    // visible side faces (draw all four, back ones get hidden by the top)
    for (let i = 0; i < 4; i++) {
      const j = (i + 1) % 4;
      poly([top[i], top[j], bot[j], bot[i]], i % 2 ? '#d9dad2' : '#c6c7be', 'rgba(13,14,16,0.12)');
    }
    poly(top, '#f6f6f1', 'rgba(13,14,16,0.16)');
    // grid on the top face, like a monthly calendar
    ctx.strokeStyle = 'rgba(13,14,16,0.07)'; ctx.lineWidth = 1;
    for (let k = 1; k < 6; k++) {
      const u = -H + (2 * H * k) / 6;
      let a = proj(u, 0, -H), b = proj(u, 0, H); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
      a = proj(-H, 0, u); b = proj(H, 0, u); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
    }
  }

  function coin(tw, y, s) {
    const r = R * s;
    const bot = circle(tw.x, y, 0, r), top = circle(tw.x, y + T, 0, r);
    poly(hull(bot.concat(top)), tw.side, 'rgba(13,14,16,0.25)', 0.8);
    poly(top, tw.top, tw.rim, 1);
    poly(circle(tw.x, y + T + 0.001, 0, r * 0.74), null, tw.rim + '55', 1);
  }

  function dollar(tw, y) {
    const p = proj(tw.x, y + T, 0);
    ctx.save();
    ctx.translate(p[0], p[1]);
    ctx.scale(1, Math.sin(tilt + my * 0.12));
    ctx.fillStyle = tw.ink;
    ctx.font = `700 ${Math.round(p[3] * 0.36)}px system-ui, sans-serif`;
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('$', 0, 0);
    ctx.restore();
  }

  function stackH(i) { return stacks[i].filter((c) => c.landed).length * T; }

  function update(dt) {
    phaseT += dt;
    if (phase === 'fill') {
      dropAcc += dt;
      while (dropAcc > 0.09) {
        dropAcc -= 0.09;
        // next tower that still needs a coin, round robin
        for (let k = 0; k < 3; k++) {
          const i = (next + k) % 3;
          if (stacks[i].length < TOWERS[i].coins) { stacks[i].push({ y: TOWERS[i].coins * T + 0.42, v: 0, landed: false, y0: TOWERS[i].coins * T + 0.42 }); next = (i + 1) % 3; break; }
        }
      }
      if (stacks.every((s, i) => s.length === TOWERS[i].coins && s.every((c) => c.landed))) { phase = 'hold'; phaseT = 0; }
    } else if (phase === 'hold') {
      if (phaseT > 2.8) { phase = 'clear'; phaseT = 0; }
    } else if (phase === 'clear') {
      clearK = Math.max(0, 1 - phaseT / 0.7);
      if (clearK === 0) { stacks.forEach((s) => (s.length = 0)); clearK = 1; phase = 'fill'; phaseT = 0; next = 0; }
    }
    stacks.forEach((s, i) => {
      s.forEach((c, j) => {
        if (c.landed) return;
        const floor = j * T;
        c.v -= 9.5 * dt; c.y += c.v * dt;
        if (c.y <= floor) {
          c.y = floor;
          if (Math.abs(c.v) > 1.2) c.v = -c.v * 0.18; else { c.v = 0; c.landed = true; if (i === 2 && Math.random() < 0.6) spark(); }
        }
      });
    });
    for (let k = sparks.length - 1; k >= 0; k--) {
      const p = sparks[k]; p.t += dt; p.y += dt * 0.6;
      if (p.t > p.life) sparks.splice(k, 1);
    }
  }

  function spark() {
    const a = Math.random() * Math.PI * 2;
    sparks.push({ x: TOWERS[2].x + Math.cos(a) * R * 0.9, z: Math.sin(a) * R * 0.9, y: stackH(2) + 0.1, t: 0, life: 0.9 + Math.random() * 0.6 });
  }

  function draw() {
    ctx.clearRect(0, 0, w, h);
    platform();
    // far to near
    const order = TOWERS.map((tw, i) => [i, proj(tw.x, 0, 0)[2]]).sort((a, b) => b[1] - a[1]).map((a) => a[0]);
    for (const i of order) {
      const tw = TOWERS[i];
      const ring = circle(tw.x, 0.002, 0, R * 1.18);
      poly(ring, 'rgba(13,14,16,0.08)');
      const s = stacks[i];
      const sc = phase === 'clear' ? clearK : 1;
      s.forEach((c) => {
        ctx.globalAlpha = c.landed || !c.y0 ? 1 : Math.max(0, Math.min(1, (c.y0 + 0.15 - c.y) / 0.35));
        coin(tw, c.y * sc, sc);
        ctx.globalAlpha = 1;
      });
      const landed = s.filter((c) => c.landed);
      if (landed.length && sc > 0.2) dollar(tw, landed[landed.length - 1].y * sc);
      // label above the tower
      const lb = labels[i];
      if (lb) {
        const p = proj(tw.x, tw.coins * T + 0.5, 0);
        lb.style.transform = `translate(${p[0].toFixed(1)}px, ${p[1].toFixed(1)}px) translate(-50%, -100%)`;
        lb.classList.toggle('is-on', true);
      }
    }
    ctx.globalCompositeOperation = 'lighter';
    for (const p of sparks) {
      const q = proj(p.x, p.y, p.z), k = 1 - p.t / p.life;
      ctx.fillStyle = `rgba(212,249,5,${(0.9 * k).toFixed(3)})`;
      ctx.beginPath(); ctx.arc(q[0], q[1], 2.2 + 2 * k, 0, Math.PI * 2); ctx.fill();
    }
    ctx.globalCompositeOperation = 'source-over';
  }

  function step(now) {
    const dt = Math.min(0.05, (now - last) / 1000 || 0);
    last = now; time += dt;
    yaw = -0.42 + Math.sin(time * 0.28) * 0.22;
    mx += (tmx - mx) * 0.06; my += (tmy - my) * 0.06;
    update(dt);
    draw();
    if (running) raf = requestAnimationFrame(step);
  }
  function start() { if (running || reduce) return; running = true; last = performance.now(); raf = requestAnimationFrame(step); }
  function stop() { running = false; cancelAnimationFrame(raf); }

  size();
  if (reduce) {
    stacks.forEach((s, i) => { for (let j = 0; j < TOWERS[i].coins; j++) s.push({ y: j * T, v: 0, landed: true }); });
    phase = 'hold';
    draw();
  }
  new ResizeObserver(() => { size(); if (!running) draw(); }).observe(canvas);
  new IntersectionObserver(([en]) => (en.isIntersecting ? start() : stop()), { threshold: 0.05 }).observe(root);
  root.addEventListener('pointermove', (ev) => {
    const r = root.getBoundingClientRect();
    tmx = ((ev.clientX - r.left) / r.width - 0.5) * 2;
    tmy = ((ev.clientY - r.top) / r.height - 0.5) * 2;
  });
  root.addEventListener('pointerleave', () => { tmx = 0; tmy = 0; });
}

const el = document.querySelector('.p3d');
if (el) initPrice3D(el);
