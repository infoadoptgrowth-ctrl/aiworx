"""Write the homepage client-review carousel between the hero and (00) Clients. Idempotent."""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from client_reviews import REVIEWS

ROOT = os.path.join(os.path.dirname(__file__), "..")
e = html.escape


def initials(name):
    w = [x for x in re.split(r"\s+", name) if x[:1].isalpha() and x.upper() != "LLC"]
    return (w[0][0] + (w[1][0] if len(w) > 1 else "")).upper()


def card(i, trade, name, quote):
    return (
        f'<li class="cv-card" data-i="{i}"><figure>'
        f'<span class="cv-tag f-m">{e(trade)}</span>'
        f'<svg class="cv-q" aria-hidden="true" viewBox="0 0 32 24"><path d="M0 24V13.6C0 5.9 4.4 1.3 12 0l1.4 3.4C9 4.6 6.9 7.4 6.6 11H12v13H0Zm19 0V13.6C19 5.9 23.4 1.3 31 0l1.4 3.4C28 4.6 25.9 7.4 25.6 11H31v13H19Z"/></svg>'
        f'<blockquote><p>{e(quote)}</p></blockquote>'
        f'<figcaption><span class="cv-av f-d" aria-hidden="true">{initials(name)}</span>'
        f'<span><b class="f-d">{e(name)}</b><small class="f-m">{e(trade)} client</small></span></figcaption>'
        f'</figure></li>'
    )


ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
section = (
    '      <!-- ===== Client voices (carousel) ===== -->\n'
    '      <section id="client-voices" class="cv f-b" aria-labelledby="cv-h">'
    '<div class="rw-wrap">'
    '<div class="cv-head">'
    '<div><p class="cv-eb f-m"><i aria-hidden="true"></i>Client reviews</p>'
    '<h2 id="cv-h" class="cv-h2 f-d">What our clients <span class="cv-acc">say about AiWorx</span></h2></div>'
    '<div class="cv-nav">'
    f'<button class="cv-btn cv-prev" type="button" aria-label="Previous reviews">{ARROW}</button>'
    f'<button class="cv-btn cv-next" type="button" aria-label="Next reviews">{ARROW}</button>'
    '</div></div>'
    '<div class="cv-view" aria-roledescription="carousel" aria-label="Client reviews">'
    '<ul class="cv-track">' + "".join(card(i, *r) for i, r in enumerate(REVIEWS)) + '</ul></div>'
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
