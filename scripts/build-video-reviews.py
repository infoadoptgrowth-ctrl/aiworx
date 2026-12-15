"""Write the homepage video-review section after (07) Pricing. Idempotent."""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from video_reviews import VIDEOS

ROOT = os.path.join(os.path.dirname(__file__), "..")
e = html.escape
STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6.1 6.7.9-4.9 4.6 1.2 6.6L12 17.6 6.1 20.8l1.2-6.6L2.4 9.6l6.7-.9z"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
MUTED = ('<svg class="vr-i-off" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M17 9l4 6M21 9l-4 6"/></svg>'
         '<svg class="vr-i-on" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/></svg>')
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def card(slug, name, trade):
    return (
        f'<li class="vr-card">'
        f'<div class="vr-media">'
        f'<video class="vr-v" data-src="/assets/video/review-{slug}.mp4" poster="/assets/img/review-{slug}.webp" '
        f'preload="none" muted loop playsinline aria-label="Video review from {e(name)}"></video>'
        f'<span class="vr-chip"><i aria-hidden="true"></i>Review</span>'
        f'<button class="vr-snd" type="button" aria-label="Turn sound on" aria-pressed="false">{MUTED}</button>'
        f'<button class="vr-play" type="button" aria-label="Play video review from {e(name)}">{PLAY}</button>'
        f'<span class="vr-bar" aria-hidden="true"><i></i></span>'
        f'</div>'
        f'<div class="vr-info"><span class="vr-stars" role="img" aria-label="5 out of 5 stars">{STAR * 5}</span>'
        f'<b>{e(name)}</b><small><i aria-hidden="true"></i>{e(trade)} · client video</small></div>'
        f'</li>'
    )


trades = []
for _, _, t in VIDEOS:
    if t not in trades:
        trades.append(t)

section = (
    '      <!-- ===== Video reviews ===== -->\n'
    '      <section id="video-reviews" class="vr f-b" aria-labelledby="vr-h">'
    '<div class="rw-wrap">'
    '<div class="vr-head"><div>'
    '<p class="vr-eb f-m"><i aria-hidden="true"></i>Client stories</p>'
    '<h2 id="vr-h" class="vr-h2 f-d">Hear it <em>straight from them.</em></h2>'
    '<p class="vr-hint f-m">Hover or tap any video to hear their story.</p>'
    '</div><div class="vr-side">'
    '<p>Business owners we work with, in their own words: what changed once their marketing started bringing in more calls, leads and customers.</p>'
    '<ul class="vr-tags f-m">' + "".join(f'<li>{e(t)}</li>' for t in trades) + '</ul>'
    '</div></div>'
    '<ul class="vr-track" aria-label="Client video reviews">' + "".join(card(*v) for v in VIDEOS) + '</ul>'
    '<div class="vr-foot"><span class="vr-prog" aria-hidden="true"><i></i></span>'
    f'<button class="vr-btn vr-prev" type="button" aria-label="Previous videos">{ARROW}</button>'
    f'<button class="vr-btn vr-next" type="button" aria-label="Next videos">{ARROW}</button>'
    '</div></div></section>\n'
)

p = os.path.join(ROOT, "index.html")
s = open(p, encoding="utf-8").read()
s = re.sub(r"      <!-- ===== Video reviews ===== -->\n.*?</section>\n", "", s, flags=re.S)
anchor = "      <!-- ===== (08) FAQ ===== -->"
assert anchor in s
s = s.replace(anchor, section + anchor, 1)
css = '    <link rel="stylesheet" href="/assets/css/sections/video-reviews.css?v=11" />\n'
if css not in s:
    s = s.replace('    <link rel="stylesheet" href="/assets/css/sections/pricing.css?v=11" />\n',
                  '    <link rel="stylesheet" href="/assets/css/sections/pricing.css?v=11" />\n' + css, 1)
js = '    <script type="module" src="/assets/js/sections/video-reviews.js?v=11"></script>\n'
if js not in s:
    s = s.replace('    <script type="module" src="/assets/js/sections/client-voices.js?v=11"></script>\n',
                  '    <script type="module" src="/assets/js/sections/client-voices.js?v=11"></script>\n' + js, 1)
open(p, "w", encoding="utf-8").write(s)
print("videos:", len(VIDEOS))
