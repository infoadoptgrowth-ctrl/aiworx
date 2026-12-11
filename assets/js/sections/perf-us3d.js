/* Performance marketing hub: a 3D dot map of the contiguous United States drawn on a canvas.
   The map is tilted in perspective and slowly sways; light pillars rise from major metros and
   arcs carry "leads" between them, leaving a ripple where they land. It is an illustration,
   not live data. No library: a small perspective projection on a 2D canvas.
   Pauses off screen; draws one still frame for reduced motion. */

// Simplified outline of the contiguous US (longitude, latitude), clockwise from the north-west.
const OUTLINE = [
  [-124.7, 48.4], [-124.1, 46.2], [-124.0, 43.0], [-124.3, 40.4], [-123.8, 39.0], [-122.4, 37.2], [-120.6, 34.6],
  [-118.4, 34.0], [-117.1, 32.5], [-114.7, 32.7], [-111.0, 31.3], [-108.2, 31.3], [-106.5, 31.8], [-104.5, 29.6],
  [-103.0, 29.0], [-101.4, 29.8], [-99.5, 27.5], [-97.4, 25.9], [-97.4, 27.8], [-95.0, 29.2], [-93.8, 29.7],
  [-91.0, 29.2], [-89.4, 29.0], [-89.6, 30.2], [-88.0, 30.4], [-86.0, 30.4], [-84.0, 30.0], [-82.8, 29.0],
  [-82.6, 27.5], [-81.8, 26.0], [-80.9, 25.1], [-80.1, 25.8], [-80.1, 26.9], [-80.6, 28.5], [-81.3, 30.5],
  [-81.0, 31.9], [-79.2, 33.2], [-77.9, 34.0], [-75.5, 35.2], [-76.0, 37.0], [-75.2, 38.5], [-74.0, 39.7],
  [-73.9, 40.6], [-71.9, 41.1], [-70.0, 41.7], [-70.6, 42.6], [-70.2, 43.7], [-68.0, 44.4], [-67.0, 44.9],
  [-67.8, 47.1], [-69.2, 47.4], [-70.0, 46.0], [-71.5, 45.0], [-74.9, 45.0], [-76.5, 44.0], [-79.0, 43.3],
  [-79.0, 42.8], [-82.5, 41.7], [-83.5, 42.0], [-82.4, 43.0], [-82.1, 45.6], [-84.6, 46.5], [-88.0, 48.0],
  [-89.6, 48.0], [-95.2, 49.0], [-122.8, 49.0], [-123.0, 48.3],
];

const CITIES = [
  ['New York', -74.0, 40.7, 1], ['Los Angeles', -118.2, 34.0, 1], ['Chicago', -87.6, 41.9, 1],
  ['Houston', -95.4, 29.8, 1], ['Phoenix', -112.1, 33.4, 0], ['Dallas', -96.8, 32.8, 0],
  ['Miami', -80.2, 25.8, 1], ['Atlanta', -84.4, 33.7, 0], ['Seattle', -122.3, 47.6, 1],
  ['Denver', -105.0, 39.7, 0], ['Boston', -71.1, 42.4, 0], ['San Francisco', -122.4, 37.8, 0],
  ['Nashville', -86.8, 36.2, 0], ['Minneapolis', -93.3, 45.0, 0],
];

const COS = Math.cos((38 * Math.PI) / 180);
const toXZ = (lon, lat) => [(lon + 96) * COS, lat - 38]; // north is +z, away from the camera

function inside(lon, lat) {
  let c = false;
  for (let i = 0, j = OUTLINE.length - 1; i < OUTLINE.length; j = i++) {
    const [xi, yi] = OUTLINE[i];
    const [xj, yj] = OUTLINE[j];
    if (yi > lat !== yj > lat && lon < ((xj - xi) * (lat - yi)) / (yj - yi) + xi) c = !c;
  }
  return c;
}

function grid() {
  const pts = [];
  for (let lat = 24.6; lat <= 49.2; lat += 0.85) {
    for (let lon = -125; lon <= -66.8; lon += 0.85 / COS) {
      if (inside(lon, lat)) pts.push(toXZ(lon, lat));
    }
  }
  return pts;
}

export function initUS3D(root) {
  const canvas = root.querySelector('canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const dots = grid();
  const cities = CITIES.map(([name, lon, lat, label]) => ({ name, label, p: toXZ(lon, lat), h: 3 + Math.random() * 3.5 }));
  const arcs = [];
  const ripples = [];
  let w = 0, h = 0, dpr = 1, raf = 0, running = false, last = 0, spawn = 0;
  let yaw = 0, tYaw = 0, pitch = 0.8, tPitch = 0.8;

  function size() {
    const r = canvas.getBoundingClientRect();
    dpr = Math.min(2, window.devicePixelRatio || 1);
    w = r.width; h = r.height;
    canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  // world (x, y up, z) -> screen [sx, sy, depth]
  function proj(x, y, z) {
    const cy = Math.cos(yaw), sy = Math.sin(yaw);
    const x1 = x * cy - z * sy;
    const z1 = x * sy + z * cy;
    const cp = Math.cos(pitch), sp = Math.sin(pitch);
    const y2 = y * cp + z1 * sp;
    const z2 = -y * sp + z1 * cp;
    const d = 34;
    const f = (w * 0.7) / (d + z2);
    return [w / 2 + x1 * f, h * 0.55 - y2 * f, z2];
  }

  function newArc() {
    const a = cities[(Math.random() * cities.length) | 0];
    let b = a;
    while (b === a) b = cities[(Math.random() * cities.length) | 0];
    const dist = Math.hypot(a.p[0] - b.p[0], a.p[1] - b.p[1]);
    arcs.push({ a, b, t: 0, H: 2.5 + dist * 0.28, speed: 0.22 + Math.random() * 0.12 });
  }

  function arcPoint(arc, t) {
    const x = arc.a.p[0] + (arc.b.p[0] - arc.a.p[0]) * t;
    const z = arc.a.p[1] + (arc.b.p[1] - arc.a.p[1]) * t;
    return proj(x, 4 * arc.H * t * (1 - t), z);
  }

  function draw(time) {
    const s = time / 1000;
    ctx.clearRect(0, 0, w, h);
    // dots, with a slow wave across the map and depth fog
    for (let i = 0; i < dots.length; i++) {
      const [x, z] = dots[i];
      const y = reduce ? 0 : Math.sin(s * 1.2 + x * 0.22 + z * 0.15) * 0.18;
      const [sx, sy, d] = proj(x, y, z);
      const a = Math.max(0.14, Math.min(0.8, 0.5 - d * 0.03));
      const r = Math.max(0.8, 1.7 - d * 0.06);
      ctx.fillStyle = `rgba(238,238,232,${a})`;
      ctx.fillRect(sx - r / 2, sy - r / 2, r, r);
    }
    // ripples where leads land
    for (let i = ripples.length - 1; i >= 0; i--) {
      const rp = ripples[i];
      rp.t += 0.016;
      if (rp.t > 1) { ripples.splice(i, 1); continue; }
      ctx.beginPath();
      for (let k = 0; k <= 32; k++) {
        const ang = (k / 32) * Math.PI * 2;
        const [sx, sy] = proj(rp.p[0] + Math.cos(ang) * rp.t * 3, 0, rp.p[1] + Math.sin(ang) * rp.t * 3);
        k ? ctx.lineTo(sx, sy) : ctx.moveTo(sx, sy);
      }
      ctx.strokeStyle = `rgba(212,249,5,${0.7 * (1 - rp.t)})`;
      ctx.lineWidth = 1.2;
      ctx.stroke();
    }
    // light pillars on each metro
    const order = cities.map((c) => ({ c, d: proj(c.p[0], 0, c.p[1])[2] })).sort((a, b) => b.d - a.d);
    ctx.font = '500 10px "Geist Mono", ui-monospace, monospace';
    ctx.textAlign = 'center';
    for (const { c } of order) {
      const hh = c.h * (reduce ? 1 : 0.8 + 0.2 * Math.sin(s * 1.6 + c.p[0]));
      const [bx, by] = proj(c.p[0], 0, c.p[1]);
      const [tx, ty] = proj(c.p[0], hh, c.p[1]);
      const g = ctx.createLinearGradient(bx, by, tx, ty);
      g.addColorStop(0, 'rgba(212,249,5,0.9)');
      g.addColorStop(1, 'rgba(212,249,5,0)');
      ctx.strokeStyle = g;
      ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(tx, ty); ctx.stroke();
      ctx.fillStyle = '#d4f905';
      ctx.beginPath(); ctx.arc(bx, by, 2.6, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = 'rgba(212,249,5,0.18)';
      ctx.beginPath(); ctx.arc(bx, by, 7, 0, Math.PI * 2); ctx.fill();
      if (c.label && w > 420) {
        ctx.fillStyle = 'rgba(238,238,232,0.72)';
        ctx.fillText(c.name.toUpperCase(), tx, ty - 6);
      }
    }
    // arcs: a lime head with a fading trail
    for (let i = arcs.length - 1; i >= 0; i--) {
      const arc = arcs[i];
      const head = Math.min(1, arc.t);
      const tail = Math.max(0, head - 0.35);
      let prev = null;
      for (let k = 0; k <= 24; k++) {
        const t = tail + ((head - tail) * k) / 24;
        const p = arcPoint(arc, t);
        if (prev) {
          ctx.strokeStyle = `rgba(212,249,5,${(k / 24) * 0.95})`;
          ctx.lineWidth = 0.6 + (k / 24) * 1.8;
          ctx.beginPath(); ctx.moveTo(prev[0], prev[1]); ctx.lineTo(p[0], p[1]); ctx.stroke();
        }
        prev = p;
      }
      if (arc.t < 1) {
        ctx.fillStyle = '#f4ffb0';
        ctx.shadowColor = '#d4f905'; ctx.shadowBlur = 12;
        ctx.beginPath(); ctx.arc(prev[0], prev[1], 3, 0, Math.PI * 2); ctx.fill();
        ctx.shadowBlur = 0;
      }
    }
  }

  function step(time) {
    const dt = Math.min(0.05, (time - (last || time)) / 1000);
    last = time;
    const s = time / 1000;
    yaw += (tYaw + Math.sin(s * 0.25) * 0.09 - yaw) * 0.04;
    pitch += (tPitch - pitch) * 0.05;
    spawn -= dt;
    if (spawn <= 0 && arcs.length < 6) { newArc(); spawn = 0.5 + Math.random() * 0.7; }
    for (let i = arcs.length - 1; i >= 0; i--) {
      const arc = arcs[i];
      const before = arc.t;
      arc.t += dt * arc.speed;
      if (before < 1 && arc.t >= 1) ripples.push({ p: arc.b.p, t: 0 });
      if (arc.t > 1.35) arcs.splice(i, 1);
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
  if (reduce) {
    for (let i = 0; i < 3; i++) newArc();
    arcs.forEach((a, i) => { a.t = 0.55 + i * 0.15; });
    draw(0);
  }
  new ResizeObserver(() => { size(); if (!running) draw(performance.now()); }).observe(canvas);
  new IntersectionObserver(([en]) => (en.isIntersecting ? start() : stop()), { threshold: 0.05 }).observe(root);
  root.addEventListener('pointermove', (ev) => {
    const r = root.getBoundingClientRect();
    tYaw = ((ev.clientX - r.left) / r.width - 0.5) * 0.24;
    tPitch = 0.8 + ((ev.clientY - r.top) / r.height - 0.5) * 0.24;
  });
  root.addEventListener('pointerleave', () => { tYaw = 0; tPitch = 0.8; });
}
