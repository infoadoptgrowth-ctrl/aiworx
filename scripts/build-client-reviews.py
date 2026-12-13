"""Write the homepage client-review carousel between the hero and (00) Clients. Idempotent."""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from client_reviews import REVIEWS

ROOT = os.path.join(os.path.dirname(__file__), "..")
e = html.escape


def initials(name):
    w = [x for x in re.split(r"\s+", name) if x[:1].isalpha() and x.upper() != "LLC"]
    return (w[0][0] + (w[1][0] if len(w) > 1 else "")).upper()


COLORS = ["#3f8f9a", "#6f9a3f", "#8a6a5e", "#2f4a6b", "#9a5a3f", "#5b5f9a", "#3f9a6e", "#9a3f6a", "#7a7f3f", "#3f6f9a"]


STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6.1 6.7.9-4.9 4.6 1.2 6.6L12 17.6 6.1 20.8l1.2-6.6L2.4 9.6l6.7-.9z"/></svg>'
STARS = '<span class="cv-stars" role="img" aria-label="5 out of 5 stars">' + STAR * 5 + '</span>'


def card(i, trade, name, quote):
    return (
        f'<li class="cv-card" data-i="{i}"><figure>'
        f'<figcaption><span class="cv-av" style="--av: {COLORS[i % len(COLORS)]}" aria-hidden="true">{e(name[0])}</span>'
        f'<span class="cv-who"><b>{e(name)}</b><small>{e(trade)} client</small></span>'
        f'<span class="cv-trade" aria-hidden="true">{e(trade)}</span></figcaption>'
        f'{STARS}'
        f'<blockquote><p>{e(quote)}</p></blockquote>'
        f'<button class="cv-more" type="button" aria-expanded="false">See more</button>'
        f'<a class="cv-cta" href="/contact">Get a free audit</a>'
        f'</figure></li>'
    )


ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
section = (
    '      <!-- ===== Client voices (carousel) ===== -->\n'
    '      <section id="client-voices" class="cv f-b" aria-labelledby="cv-h">'
    '<div class="rw-wrap">'
    '<div class="cv-top"><div>'
    '<h2 id="cv-h" class="cv-h2">What our clients say</h2>'
    '<p class="cv-rate">' + STARS + '<span>5.0 rating of ' + str(len(REVIEWS)) + ' client reviews</span></p>'
    '</div><a class="cv-top-btn" href="/contact">Get a free audit</a></div>'
    '<div class="cv-row">'
    f'<button class="cv-btn cv-prev" type="button" aria-label="Previous reviews">{ARROW}</button>'
    '<div class="cv-view" aria-roledescription="carousel" aria-label="Client reviews">'
    '<ul class="cv-track">' + "".join(card(i, *r) for i, r in enumerate(REVIEWS)) + '</ul></div>'
    f'<button class="cv-btn cv-next" type="button" aria-label="Next reviews">{ARROW}</button>'
    '</div>'
    '<div class="cv-dots" aria-hidden="true"></div>'
    '</div></section>\n'
)

p = os.path.join(ROOT, "index.html")
s = open(p, encoding="utf-8").read()
s = re.sub(r"      <!-- ===== Client voices \(carousel\) ===== -->\n.*?</section>\n", "", s, flags=re.S)
anchor = "      <!-- ===== (00) Clients — radar ===== -->"
assert anchor in s
s = s.replace(anchor, section + anchor, 1)
css = '    <link rel="stylesheet" href="/assets/css/sections/client-voices.css?v=11" />\n'
if css not in s:
    s = s.replace('    <link rel="stylesheet" href="/assets/css/sections/clients.css?v=11" />\n',
                  '    <link rel="stylesheet" href="/assets/css/sections/clients.css?v=11" />\n' + css, 1)
js = '    <script type="module" src="/assets/js/sections/client-voices.js?v=11"></script>\n'
if js not in s:
    s = s.replace('    <script type="module" src="/assets/js/sections/clients.js?v=11"></script>\n',
                  '    <script type="module" src="/assets/js/sections/clients.js?v=11"></script>\n' + js, 1)
open(p, "w", encoding="utf-8").write(s)
print("reviews:", len(REVIEWS))
