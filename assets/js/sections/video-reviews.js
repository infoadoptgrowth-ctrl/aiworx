/* Homepage video reviews: videos load only near the viewport; hover plays (muted, browsers block
   sound without a click), a click or tap plays with sound; one video at a time; arrows + progress bar. */
const sec = document.getElementById('video-reviews');
if (sec) {
  const track = sec.querySelector('.vr-track');
  const cards = Array.from(sec.querySelectorAll('.vr-card'));
  const prog = sec.querySelector('.vr-prog i');
  const hover = matchMedia('(hover: hover) and (pointer: fine)').matches;
  let current = null;

  const load = (v) => {
    if (!v.src && v.dataset.src) {
      v.src = v.dataset.src;
      v.preload = 'auto';
    }
  };
  new IntersectionObserver(
    (ents, io) => {
      if (ents.some((en) => en.isIntersecting)) {
        cards.forEach((c) => load(c.querySelector('video')));
        io.disconnect();
      }
    },
    { rootMargin: '400px 0px' },
  ).observe(sec);

  const setSound = (card, on) => {
    const v = card.querySelector('video');
    const b = card.querySelector('.vr-snd');
    v.muted = !on;
    b.setAttribute('aria-pressed', String(on));
    b.setAttribute('aria-label', on ? 'Turn sound off' : 'Turn sound on');
  };
  const stop = (card) => {
    if (!card) return;
    const v = card.querySelector('video');
    v.pause();
    card.classList.remove('is-play');
    setSound(card, false);
    if (current === card) current = null;
  };
  const play = (card, sound) => {
    if (current && current !== card) stop(current);
    const v = card.querySelector('video');
    load(v);
    if (sound) setSound(card, true);
    current = card;
    card.classList.add('is-play');
    const p = v.play();
    if (p && p.catch)
      p.catch(() => {
        // sound refused: fall back to muted playback
        setSound(card, false);
        v.play().catch(() => card.classList.remove('is-play'));
      });
  };

  cards.forEach((card) => {
    const v = card.querySelector('video');
    const media = card.querySelector('.vr-media');
    const bar = card.querySelector('.vr-bar i');
    v.addEventListener('timeupdate', () => {
      if (v.duration) bar.style.width = `${(v.currentTime / v.duration) * 100}%`;
    });
    if (hover) {
      media.addEventListener('pointerenter', () => play(card, false));
      media.addEventListener('pointerleave', () => {
        if (v.muted) stop(card);
      });
    }
    card.querySelector('.vr-snd').addEventListener('click', (ev) => {
      ev.stopPropagation();
      if (v.muted || v.paused) play(card, true);
      else setSound(card, false);
    });
    media.addEventListener('click', (ev) => {
      if (ev.target.closest('.vr-snd')) return;
      if (card.classList.contains('is-play') && !v.muted) stop(card);
      else play(card, true);
    });
  });

  // pause when the section leaves the screen
  new IntersectionObserver(([en]) => {
    if (!en.isIntersecting) stop(current);
  }).observe(sec);

  const step = () => {
    const a = cards[0].getBoundingClientRect();
    const b = cards[1].getBoundingClientRect();
    return b.left - a.left;
  };
  sec.querySelector('.vr-next').addEventListener('click', () => {
    const max = track.scrollWidth - track.clientWidth;
    track.scrollTo({ left: track.scrollLeft >= max - 4 ? 0 : track.scrollLeft + step() });
  });
  sec.querySelector('.vr-prev').addEventListener('click', () => {
    track.scrollTo({ left: track.scrollLeft <= 4 ? track.scrollWidth : track.scrollLeft - step() });
  });
  const sync = () => {
    const max = track.scrollWidth - track.clientWidth;
    const vis = track.clientWidth / track.scrollWidth;
    const pos = max > 0 ? track.scrollLeft / max : 1;
    prog.style.width = `${Math.min(100, (vis + (1 - vis) * pos) * 100)}%`;
  };
  track.addEventListener('scroll', sync, { passive: true });
  new ResizeObserver(sync).observe(track);
  sync();
}
