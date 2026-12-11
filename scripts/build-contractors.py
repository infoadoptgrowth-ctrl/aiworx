#!/usr/bin/env python3
"""Build the sample growth plans (home-service trades and other local businesses).

  python3 scripts/build-contractors.py

Writes work/<slug>-marketing.html from the shell of work-fitloop.html (header, audit CTA, footer, floating buttons),
then refreshes the contractor cards and industry filter on work.html and the entries in sitemap.xml. Safe to run
again: generated blocks sit between marker comments and are replaced, never duplicated.
"""
from urllib.parse import quote_plus
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from contractor_data import CONTRACTORS, BY_SLUG, STEP_LINKS, STEP_KICKER, CHANNEL_LINKS, CONTRACTOR_PHOTOS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://aiworxllc.com"
V = re.search(r"base\.css\?v=(\d+)", open(os.path.join(ROOT, "work-fitloop.html"), encoding="utf-8").read()).group(1)  # follow the site's cache-bust version
PHONE_TEL = "+13466814133"
PHONE_TXT = "+1 (346) 681-4133"
WA = "https://wa.me/13466814133?text=Hi%20AiWorx%2C%20I%27d%20like%20to%20talk%20about%20marketing%20for%20my%20business."
TOTAL = len(CONTRACTORS)
# Monthly targets each sample plan is built to reach. Always shown labelled "Target", never as an achieved result.
TARGETS = {
    "roofing": ("Website visits a month", "3,000+"),
    "hvac": ("Calls a month", "500+"),
    "home-remodeling": ("Website visits a month", "2,500+"),
    "landscaping": ("Quote requests a month", "300+"),
    "plumbing": ("Calls a month", "600+"),
    "concrete": ("Website visits a month", "1,500+"),
    "electrical": ("Calls a month", "400+"),
    "garage-door": ("Calls a month", "450+"),
    "painting": ("Estimate requests a month", "250+"),
    "water-damage-restoration": ("Emergency calls a month", "350+"),
    "window-door": ("Consultation requests a month", "200+"),
    "fencing": ("Quote requests a month", "300+"),
    "limousine": ("Booking requests a month", "150+"),
    "daycare": ("Tour bookings a month", "40+"),
    "towing": ("Calls a month", "300+"),
    "home-health-care": ("Care consultations a month", "80+"),
    "party-rental": ("Online bookings a month", "200+"),
    "photo-booth": ("Quote requests a month", "120+"),
}


def metric(c):
    return f"Target · {TARGETS[c['slug']][0]}"


def target(c):
    return TARGETS[c["slug"]][1]
ORIGINALS = ["northside-dental", "kettlebrook-coffee", "fitloop", "haven-realty", "lumen-skin", "orbit-legal"]

BRAND = {
    "Restoration": "Your Restoration Co.",
    "Windows & Doors": "Your Window & Door Co.",
    "Garage Doors": "Your Garage Door Co.",
    "HVAC": "Your HVAC Co.",
    "Limousine": "Your Limo Co.",
    "Daycare": "Your Daycare Center",
    "Towing": "Your Towing Co.",
    "Home Health": "Your Home Care Agency",
    "Party Rental": "Your Party Rentals",
    "Photo Booth": "Your Photo Booth Co.",
}

e = lambda s: html.escape(str(s), quote=True)  # noqa: E731


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()


def write(p, s):
    full = os.path.join(ROOT, p)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(s)


def brand(c):
    return BRAND.get(c["chip"], f"Your {c['chip']} Co.")


def img(c):
    """The 1280px version where one exists (the roofing photo is smaller than that)."""
    base = CONTRACTOR_PHOTOS[c["slug"]]
    big = base[:-5] + "-1280.webp"
    return big if os.path.exists(os.path.join(ROOT, big.lstrip("/"))) else base


# ---------------------------------------------------------------- before/after viewer (same as the original case pages)
def _hash(t):
    h = 7
    for ch in t:
        h = (h * 31 + ord(ch)) & 0xFFFFFFFF
    return h


def after_path(slug):
    t, pts = _hash(slug), []
    for i in range(13):
        r = i / 12
        y = 276 - r ** 1.7 * 236
        j = 0 if i in (0, 12) else (((t >> ((i % 10) * 3)) & 7) - 3.5) * 7
        pts.append((r * 1000, max(22, min(290, y + j))))
    d = f"M{pts[0][0]:g},{pts[0][1]:g}"
    for i in range(1, 13):
        (x0, y0), (x1, y1) = pts[i - 1], pts[i]
        m = (x0 + x1) / 2
        d += f" C{m:g},{y0:g} {m:g},{y1:g} {x1:g},{y1:g}"
    return d


def before_path(slug):
    t = _hash(slug + "b")
    d = "M0,262"
    for i in range(1, 13):
        d += f" L{i / 12 * 1000:g},{262 + (((t >> ((i % 10) * 3)) & 7) - 3.5) * 2.2:.1f}"
    return d


def viewer(c):
    """Drag/scroll before-after viewer. The number is the count of steps in this sample plan, not a client result."""
    a, n = after_path(c["slug"]), len(c["steps"])
    pic = lambda alt: f'<img alt="{alt}" decoding="async" draggable="false" fetchpriority="high" src="{img(c)}" width="1000" height="1500" />'
    alt = f'{e(c["industry"])} photo for this sample growth plan'
    return (
        f'<div class="rwcs-view rwcc-view rv" style="--rvd: 460ms; --rvy: 30px; --dv: 0.5; --dt: 1">'
        f'<div class="rwcs-lay rwcs-after">{pic(alt)}<i class="rwcs-scrim"></i>'
        f'<svg aria-hidden="true" class="rwcs-ch rwcs-ch-a" preserveAspectRatio="none" viewBox="0 0 1000 300"><defs>'
        f'<linearGradient id="rwcs-g" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="var(--rw-brass)" stop-opacity=".42"></stop>'
        f'<stop offset="1" stop-color="var(--rw-brass)" stop-opacity="0"></stop></linearGradient></defs>'
        f'<path d="{a} L1000,300 L0,300 Z" fill="url(#rwcs-g)"></path><path class="rwcs-ln" d="{a}" vector-effect="non-scaling-stroke"></path></svg>'
        f'<div class="rwcs-num rwcs-num-a"><span class="rwcs-pill is-a f-m"><i></i>After</span><span class="rwcs-big f-d"><span>{target(c)}</span></span></div></div>'
        f'<div class="rwcs-lay rwcs-before">{pic("")}<i class="rwcs-scrim"></i>'
        f'<svg aria-hidden="true" class="rwcs-ch" preserveAspectRatio="none" viewBox="0 0 1000 300"><path class="rwcs-fl" d="{before_path(c["slug"])}" vector-effect="non-scaling-stroke"></path></svg>'
        f'<div class="rwcs-num rwcs-num-b"><span class="rwcs-pill f-m">Before</span><span class="rwcs-ghost f-d">0</span></div></div>'
        f'<div class="rwcs-vt f-m"><span class="rwcs-cl"><i class="rw-port"></i>{e(c["chip"])} · Sample plan</span><span class="rwcs-ml">{e(metric(c))}</span></div>'
        f'<div aria-hidden="true" class="rwcs-div"><i></i></div>'
        f'<div aria-label="Compare before and after" aria-valuemax="100" aria-valuemin="0" aria-valuenow="50" class="rwcs-handle" role="slider" tabindex="0">'
        f'<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M9 7l-5 5 5 5M15 7l5 5-5 5" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"></path></svg></div>'
        f'<div aria-hidden="true" class="rwcs-cur"><b class="f-m">Drag</b></div></div>'
        f'<div class="rwcs-strip"><div class="rwcs-sc"><p class="rwcs-lab f-m"><i></i>{e(metric(c))}</p>'
        f'<p class="rwcs-ba f-d"><s>0</s><span aria-hidden="true">→</span><b>{target(c)}</b></p></div>'
        f'<div class="rwcs-sc rwcs-chart"><svg aria-hidden="true" preserveAspectRatio="none" viewBox="0 0 1000 300">'
        f'<path class="rwcs-base" d="M0,299 H1000" vector-effect="non-scaling-stroke"></path>'
        f'<path class="rwcs-draw" d="{a}" pathLength="1" vector-effect="non-scaling-stroke"></path></svg>'
        f'<p class="rwcs-lab f-m">Rollout · step by step</p></div>'
        f'<div class="rwcs-sc rwcs-gr"><p class="rwcs-lab f-m">Steps in the plan</p><p class="rwcs-grn f-d">{n}</p></div></div>'
    )


def dims(c):
    from PIL import Image
    with Image.open(os.path.join(ROOT, CONTRACTOR_PHOTOS[c["slug"]].lstrip("/"))) as im:
        return im.size


def og(c):
    return SITE + CONTRACTOR_PHOTOS[c["slug"]]


def url(c):
    return f"/work/{c['url']}"


ARROW = (
    '<svg aria-hidden="true" fill="none" height="13" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" '
    'stroke-width="2" viewbox="0 0 24 24" width="13"><path d="M5 12h14M13 5l7 7-7 7"></path></svg>'
)
TICK = '<span aria-hidden="true" class="rwcs-tick"><svg viewbox="0 0 24 24"><path d="M6 12.5l4 4 8-9"></path></svg></span>'
CAL = (
    '<svg aria-hidden="true" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" '
    'viewbox="0 0 24 24"><rect height="15" rx="3" width="17" x="3.5" y="5"></rect><path d="M3.5 10h17M8 3v4M16 3v4"></path></svg>'
)
PHONE_ICO = (
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
    'stroke-linejoin="round" d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 '
    '2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2Z"/></svg>'
)
WA_ICO = (
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12.04 2a9.9 9.9 0 0 0-8.5 15l-1.4 5.1 5.24-1.37A9.9 9.9 0 1 0 12.04 '
    '2Zm0 18.1a8.2 8.2 0 0 1-4.18-1.15l-.3-.18-3.1.81.83-3.03-.2-.31a8.22 8.22 0 1 1 6.95 3.86Zm4.5-6.15c-.25-.12-1.46-.72-1.69-.8-.23-.08-.39-.12-.55.12-.16.25-.63.8-.78.96-.14.16-.29.18-.53.06-.25-.12-1.04-.38-1.98-1.22-.73-.65-1.23-1.46-1.37-1.7-.14-.25-.02-.38.11-.5.11-.11.25-.29.37-.43.12-.15.16-.25.25-.41.08-.17.04-.31-.02-.43-.06-.13-.55-1.33-.76-1.82-.2-.48-.4-.41-.55-.42h-.47c-.16 '
    '0-.43.06-.65.31-.23.25-.86.84-.86 2.04 0 1.2.88 2.37 1 2.53.12.16 1.73 2.64 4.2 3.7.58.25 1.04.4 1.4.52.59.19 1.12.16 1.55.1.47-.07 1.46-.6 '
    '1.66-1.18.21-.58.21-1.07.14-1.18-.06-.1-.22-.16-.47-.29Z"/></svg>'
)


def btn(label, href, icon=CAL, extra=""):
    lab = e(label)
    return (
        f'<a class="rw-btn rw-solid" data-cur="go" data-mag="true" href="{href}"{extra}>'
        f'<span class="rw-face"><span aria-hidden="true" class="rw-fill"></span>'
        f'<span class="rw-lbl"><span class="rw-roll"><span class="rw-l1">{lab}</span><span aria-hidden="true" class="rw-l2">{lab}</span></span></span>'
        f'<span aria-hidden="true" class="rw-arr"><span class="rw-a1">{icon}</span><span class="rw-a2">{icon}</span></span></span>'
        f'<span aria-hidden="true" class="rw-ping"><i class="rw-ping-r"></i><b><span>1</span><span>+1</span></b></span></a>'
    )


def alt_links():
    return (
        f'<div class="rwcc-alt">'
        f'<a class="rwcc-pill" href="tel:{PHONE_TEL}">{PHONE_ICO}<span>Call {PHONE_TXT}</span></a>'
        f'<a class="rwcc-pill" href="{WA}" target="_blank" rel="noopener">{WA_ICO}<span>WhatsApp us</span></a></div>'
    )


def h1(text):
    words = text.split()
    spans = "".join(
        f'<span class="rw-hd-w"><span class="rw-hd-i" style="transition-delay: {140 + i * 40}ms; --pd: {640 + i * 40}ms">{e(w)}</span> </span>'
        for i, w in enumerate(words)
    )
    return (
        f'<h1 aria-label="{e(text)}" class="rw-hd f-d" style="--fs: clamp(40px, 4.4vw, 72px); --fs-ph: clamp(34px, 9.6vw, 46px); '
        f'font-size: var(--fs); line-height: 0.98"><span aria-hidden="true" class="rw-hd-l">{spans}</span></h1>'
    )


# ---------------------------------------------------------------- mockups
def mk_fig(cls, label, inner, wide=False):
    return (
        f'<figure class="rwcc-mk {cls}{" is-wide" if wide else ""}"><div class="rwcc-mk-in" aria-hidden="true">{inner}</div>'
        f'<figcaption class="f-m"><b>Sample creative</b>{e(label)}</figcaption></figure>'
    )


def mk_web(c):
    head = c["ad"]["h"].split("|")[0].strip()
    return mk_fig(
        "mk-web",
        "Website homepage mockup",
        f'<div class="mk-bar"><i></i><i></i><i></i><span class="f-m">example.com</span></div>'
        f'<div class="mk-web-nav"><b class="f-d">{e(brand(c))}</b><span class="f-m">Services · Projects · Reviews · Contact</span><em class="f-m">(555) 010-2030</em></div>'
        f'<div class="mk-web-hero"><div><small class="f-m">{e(c.get("web_tag", "Free estimates · Local crew"))}</small><strong class="f-d">{e(head)}</strong>'
        f'<p>{e(c["ad"]["d"])}</p><span class="mk-cta f-m">{e(c["lp"]["btn"])}</span><span class="mk-cta is-o f-m">Call now</span></div>'
        f'<img alt="" loading="lazy" decoding="async" src="{img(c)}" width="1000" height="1500" /></div>'
        f'<div class="mk-web-tr f-m"><span>Upfront pricing</span><span>Photo-documented work</span><span>Fast scheduling</span></div>',
        wide=True,
    )


def mk_serp(c):
    q = c["keywords"][0][1][0]
    links = "".join(f"<span>{e(x)}</span>" for x in c["ad"]["links"])
    return mk_fig(
        "mk-serp",
        "Google Search ad mockup",
        f'<div class="mk-q"><i></i><span>{e(q)}</span></div>'
        f'<div class="mk-ad"><small class="f-m">Sponsored</small><div class="mk-src"><i class="f-d">{e(c["chip"][0])}</i><span><b>{e(brand(c))}</b>'
        f'<em>www.example.com › {e(c["ad"]["path"])}</em></span></div>'
        f'<strong>{e(c["ad"]["h"])}</strong><p>{e(c["ad"]["d"])}</p><div class="mk-sl">{links}</div></div>',
    )


def mk_fb(c):
    s = c["social"]
    return mk_fig(
        "mk-fb",
        "Facebook / Instagram ad mockup",
        f'<div class="mk-fb-h"><i class="f-d">{e(c["chip"][0])}</i><span><b>{e(brand(c))}</b><small>Sponsored</small></span></div>'
        f'<p>{e(s["text"])}</p><img alt="" loading="lazy" decoding="async" src="{img(c)}" width="1000" height="1500" />'
        f'<div class="mk-fb-f"><span><small class="f-m">EXAMPLE.COM</small><b>{e(s["head"])}</b></span><em class="f-m">{e(s["btn"])}</em></div>',
    )


# A real US metro for each trade's Google Maps embed, picked from the service areas in contractor_data.py.
MAP_CITY = {
    "roofing": "Dallas, TX",
    "hvac": "Houston, TX",
    "home-remodeling": "Charlotte, NC",
    "landscaping": "Plano, TX",
    "plumbing": "Philadelphia, PA",
    "concrete": "Phoenix, AZ",
    "electrical": "San Diego, CA",
    "garage-door": "Scottsdale, AZ",
    "painting": "Raleigh, NC",
    "water-damage-restoration": "Tampa, FL",
    "window-door": "Columbus, OH",
    "fencing": "Nashville, TN",
    "limousine": "Chicago, IL",
    "daycare": "Austin, TX",
    "towing": "Houston, TX",
    "home-health-care": "Orlando, FL",
    "party-rental": "San Antonio, TX",
    "photo-booth": "Los Angeles, CA",
}


def mk_gbp(c):
    g = c["gbp"]
    city = MAP_CITY[c["slug"]]
    svcs = "".join(f"<span>{e(x)}</span>" for x in g["svcs"])
    return mk_fig(
        "mk-gbp",
        "Google Business Profile mockup",
        f'<div class="mk-map"><iframe src="https://maps.google.com/maps?q={quote_plus(g["cat"] + "s near " + city)}&amp;z=11&amp;output=embed" '
        f'title="Google map of {e(g["cat"])}s near {e(city)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>'
        f'<div class="mk-gbp-c"><b class="f-d">{e(brand(c))}</b><small>{e(g["cat"])} · Serves {e(city)}</small>'
        f'<div class="mk-gbp-a f-m"><span>Call</span><span>Website</span><span>Directions</span><span>Quote</span></div>'
        f'<div class="mk-gbp-s">{svcs}</div></div>',
    )


def mk_lp(c):
    lp = c["lp"]
    fields = "".join(f'<span class="mk-in">{e(x)}</span>' for x in lp["fields"])
    return mk_fig(
        "mk-lp",
        "Landing page preview (mobile)",
        f'<div class="mk-ph"><div class="mk-ph-n"><b class="f-d">{e(brand(c))}</b><i>{PHONE_ICO}</i></div>'
        f'<img alt="" loading="lazy" decoding="async" src="{img(c)}" width="1000" height="1500" />'
        f'<strong class="f-d">{e(lp["h"])}</strong>{fields}<span class="mk-cta f-m">{e(lp["btn"])}</span>'
        f'<small class="f-m">Takes under a minute · No obligation</small></div>',
    )


def mk_posts(c):
    tiles = "".join(
        f'<div class="mk-post is-{i}"><small class="f-m">{e(k)}</small><b class="f-d">{e(t)}</b><span class="f-m">{e(brand(c))}</span></div>'
        for i, (k, t) in enumerate(c["posts"])
    )
    return mk_fig("mk-posts", "Social media content mockups", tiles, wide=True)


def mk_seo(c):
    rows = "".join(
        f'<div class="mk-kw"><b class="f-m">{e(p)}</b><span>{"".join(f"<i>{e(k)}</i>" for k in kws)}</span></div>' for p, kws in c["keywords"]
    )
    return mk_fig("mk-seo", "SEO keyword map (themes, not rankings)", f'<div class="mk-kw-h f-m"><span>Page</span><span>Keyword themes</span></div>{rows}')


def mk_crm(c):
    cols = [("New", c["leads"][:2]), ("Contacted", c["leads"][2:3]), ("Estimate booked", c["leads"][3:])]
    inner = "".join(
        f'<div class="mk-col"><small class="f-m">{e(n)}</small>'
        + "".join(f'<div class="mk-lead"><b>{e(t)}</b><span class="f-m">{e(s)}</span></div>' for t, s in items)
        + "</div>"
        for n, items in cols
    )
    return mk_fig("mk-crm", "Lead tracking dashboard (sample data)", f'<div class="mk-crm-h f-m"><b>Lead pipeline</b><span>Sample data</span></div><div class="mk-cols">{inner}</div>', wide=True)


# ---------------------------------------------------------------- page
RAIL = ["Introduction", "Business overview", "Challenges", "Strategy", "Execution", "Services", "Marketing visuals", "Expected outcomes"]


def block(i, title, body, cls=""):
    return f'<article class="rwcs-blk{(" " + cls) if cls else ""}" id="s{i:02d}"><p class="rwcs-k f-m">({i:02d})</p><h2 class="rwcs-h2 f-d">{e(title)}</h2>{body}</article>'


def ul(items, cls="rwcc-list"):
    return f'<ul class="{cls}">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"


def page_main(c, idx):
    n = idx + 1
    nxt = CONTRACTORS[(idx + 1) % TOTAL]
    chips = "".join(f"<span>{e(s)}</span>" for s in c["channels"])
    # ---- top
    top = (
        f'<div class="rwcs-top rw-dark"><div class="rw-wrap">'
        f'<nav aria-label="Breadcrumb" class="rwcs-crumb f-m rv" style="--rvd: 40ms; --rvy: 10px">'
        f'<a href="/work"><span aria-hidden="true" class="rwcs-crumb-a">{ARROW}</span>All case studies</a>'
        f'<span>Sample plan {n:02d} / {TOTAL:02d}</span></nav>'
        f'<ol class="rwcc-bc f-m rv" style="--rvd: 60ms; --rvy: 10px"><li><a href="/">Home</a></li><li><a href="/work">Work</a></li>'
        f'<li aria-current="page">{e(c["chip"])} marketing</li></ol>'
        f'<div class="rwcs-head"><div class="rwcs-hl">'
        f'<p class="rw-eb f-m" style="transition-delay: 80ms"><i aria-hidden="true"></i>Sample growth plan · {e(c["chip"])}</p>'
        f'{h1(c["title"])}<p class="rwcc-sub rv" style="--rvd: 300ms; --rvy: 14px">{e(c["lead"])}</p></div>'
        f'<dl class="rwcs-meta rv" style="--rvd: 380ms; --rvy: 14px">'
        f'<div><dt class="f-m">Project type</dt><dd>Sample growth plan</dd></div>'
        f'<div><dt class="f-m">Industry</dt><dd>{e(c["industry"])}</dd></div>'
        f'<div><dt class="f-m">Market</dt><dd>US local service area</dd></div>'
        f'<div><dt class="f-m">Status</dt><dd>Proposed growth strategy</dd></div>'
        f'<div class="rwcs-meta-s"><dt class="f-m">Services</dt><dd class="rwcs-svs f-m">{chips}</dd></div></dl></div>'
        f'{viewer(c)}'
        f"</div></div>"
    )
    # ---- body blocks
    intro = "".join(f'<p class="rwcs-p{" rwcs-p-l" if i == 0 else ""}">{e(p)}</p>' for i, p in enumerate(c["intro"]))
    b1 = block(1, "Introduction", f'<div class="rwcc-stack">{intro}</div>')
    ov = (
        '<dl class="rwcc-ov">'
        f'<div><dt class="f-m">Core services</dt><dd>{ul(c["services"])}</dd></div>'
        f'<div><dt class="f-m">Target customers</dt><dd>{ul(c["customers"])}</dd></div>'
        f'<div><dt class="f-m">Typical US service areas</dt><dd><p>{e(c["areas"])}</p></dd></div>'
        f'<div><dt class="f-m">Growth objectives</dt><dd>{ul(c["goals"])}</dd></div></dl>'
    )
    b2 = block(2, "Business overview", f'<p class="rwcs-p rwcc-mb">A typical {e(c["industry"].lower())} we would plan for looks like this.</p>{ov}')
    ch = "".join(f'<li><span class="f-m">{i + 1:02d}</span><div><h3 class="f-d">{e(t)}</h3><p>{e(d)}</p></div></li>' for i, (t, d) in enumerate(c["challenges"]))
    b3 = block(3, "Initial challenges", f'<ol class="rwcc-ch">{ch}</ol>')
    pil = "".join(f'<div class="rwcc-pil"><h3 class="f-d">{e(t)}</h3><p>{e(d)}</p></div>' for t, d in c["pillars"])
    b4 = block(4, "The strategy", f'<p class="rwcs-lead f-d">{e(c["strategy_lead"])}</p><div class="rwcc-pils">{pil}</div>')
    steps = ""
    for i, (k, t, d) in enumerate(c["steps"]):
        link = STEP_LINKS.get(k)
        more = f'<a class="rwcc-more f-m" href="{link[0]}">{e(link[1])} services{ARROW}</a>' if link else ""
        steps += (
            f"<li>{TICK}<div><small class=\"rwcc-sk f-m\">Step {i + 1:02d} · {e(STEP_KICKER[k])}</small>"
            f'<h3 class="rwcc-st f-d">{e(t)}</h3><p>{e(d)}</p>{more}</div></li>'
        )
    b5 = block(5, "Step-by-step execution", f'<p class="rwcs-p rwcc-mb">Only the steps that fit this industry, in the order we would run them.</p><ol class="rwcs-steps rwcc-steps">{steps}</ol>')
    svc = ""
    for ch_name in c["channels"]:
        href, desc = CHANNEL_LINKS[ch_name]
        tasks = [STEP_KICKER[k] for k, _, _ in c["steps"] if STEP_LINKS.get(k) and STEP_LINKS[k][1] == ch_name]
        tl = f'<p class="rwcc-svt f-m">{e(" · ".join(tasks))}</p>' if tasks else ""
        svc += f'<a class="rwcc-svc" href="{href}"><h3 class="f-d">{e(ch_name)}</h3><p>{e(desc)}</p>{tl}<span class="rwcc-more f-m">Explore {e(ch_name.lower() if ch_name != "SEO" else "SEO")}{ARROW}</span></a>'
    b6 = block(6, "Service breakdown", f'<div class="rwcc-svcs">{svc}</div>')
    vis = mk_web(c) + mk_serp(c) + mk_fb(c) + mk_gbp(c) + mk_lp(c) + mk_seo(c) + mk_posts(c) + mk_crm(c)
    b7 = block(
        7,
        "Marketing visuals",
        f'<p class="rwcs-p rwcc-mb">These are sample marketing mockups for this sample plan, not screenshots of a real client\'s website, ads or data.</p>'
        f'<div class="rwcc-mks">{vis}</div>',
    )
    kp = "".join(f"<li>{e(k)}</li>" for k in c["kpis"])
    out = "".join(f"<li>{TICK}<span>{e(o)}</span></li>" for o in c["outcomes"])
    b8 = block(
        8,
        "Expected outcomes",
        f'<div class="rwcc-exp"><p class="rwcc-exp-l f-m"><i aria-hidden="true"></i>Expected outcomes · not achieved results</p>'
        f'<p class="rwcs-p">These are the outcomes this strategy is designed to produce. Actual results depend on the market, budget, '
        f"competition, reviews and how quickly leads are answered, and we never promise specific rankings or lead volumes.</p>"
        f'<ul class="rwcc-out">{out}</ul><p class="rwcc-kh f-m">What we would measure</p><ul class="rwcc-kpi f-m">{kp}</ul></div>',
    )
    rail = "".join(f'<li class="is-on"><span>{i + 1:02d}</span>{e(t)}</li>' for i, t in enumerate(RAIL))
    grid = (
        f'<div class="rwcs-grid" style="--rp: 1"><aside aria-hidden="true" class="rwcs-rail"><div class="rwcs-rail-in"><i class="rwcs-rail-l"><b></b></i>'
        f'<ol class="f-m">{rail}</ol></div></aside><i aria-hidden="true" class="rwcs-bar"></i>'
        f'<div class="rwcs-body">{b1}{b2}{b3}{b4}{b5}{b6}{b7}{b8}</div></div>'
    )
    # ---- end: CTA + next
    cta_h = c["cta"]
    primary = ("Book a Free Strategy Call", "/contact") if cta_h != "Book a Free Strategy Call" else ("Get a Free Marketing Audit", "#audit")
    end = (
        f'<div class="rwcs-end"><div class="rwcs-cta"><h2 class="rwcs-cta-h f-d">{e(cta_h)}</h2>'
        f"<p>Want a plan like this for your {e(c['chip'].lower() if c['chip'] != 'HVAC' else 'HVAC')} business? Book a free 30-minute strategy call. "
        f"We review your website, Google Business Profile and ads, and show you the fastest wins.</p>"
        f"{btn(primary[0], primary[1])}{alt_links()}</div>"
        f'<a class="rwcs-next rw-dark" href="{url(nxt)}"><span class="rwcs-next-t"><small class="f-m">Next sample plan{ARROW}</small>'
        f'<b class="f-d">{e(nxt["title"])}</b><span class="f-m">{e(nxt["chip"])} · Sample growth plan</span>'
        f'<em class="f-d">View the strategy</em></span>'
        f'<span class="rwcs-next-i"><img alt="" decoding="async" loading="lazy" src="{img(nxt)}" width="1000" height="1500" /></span></a></div>'
    )
    rel = "".join(
        f'<a class="rwcc-rc" href="{url(r)}"><span class="rwcc-rc-i"><img alt="" decoding="async" loading="lazy" src="{img(r)}" width="1000" height="1500" /></span>'
        f'<span class="rwcc-rc-t"><small class="f-m">{e(r["chip"])} · Sample plan</small><b class="f-d">{e(r["title"])}</b>'
        f'<em class="f-m">View case study{ARROW}</em></span></a>'
        for r in (BY_SLUG[s] for s in c["related"])
    )
    related = (
        f'<div class="rwcc-rel"><div class="rwcc-rel-h"><h2 class="rwcs-h2 f-d">Related projects</h2>'
        f'<a class="rwcc-more f-m" href="/work">All case studies{ARROW}</a></div><div class="rwcc-rels">{rel}</div></div>'
    )
    return (
        f'<section class="rw rw-sec rwcs rwcc is-fin is-drawn f-b" style="width: 100%">{top}'
        f'<div class="rwcs-art"><div class="rw-wrap">{grid}{end}{related}</div></div></section>'
    )


def head_meta(c):
    u = SITE + url(c)
    title, desc = c["meta_title"], c["meta_desc"]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": u + "#webpage",
                "url": u,
                "name": title,
                "description": desc,
                "inLanguage": "en",
                "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "AiWorx LLC"},
                "publisher": {"@type": "Organization", "@id": SITE + "/#organization", "name": "AiWorx LLC"},
                "primaryImageOfPage": {"@type": "ImageObject", "url": og(c), "width": dims(c)[0], "height": dims(c)[1]},
                "breadcrumb": {"@id": u + "#breadcrumb"},
                "about": {
                    "@type": "Service",
                    "name": f"{c['chip']} marketing",
                    "serviceType": f"Digital marketing for {c['industry'].lower()}s",
                    "provider": {"@id": SITE + "/#organization"},
                    "areaServed": {"@type": "Country", "name": "United States"},
                },
            },
            {
                "@type": "BreadcrumbList",
                "@id": u + "#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                    {"@type": "ListItem", "position": 2, "name": "Work", "item": SITE + "/work"},
                    {"@type": "ListItem", "position": 3, "name": c["title"], "item": u},
                ],
            },
        ],
    }
    return title, desc, u, json.dumps(ld, indent=2)


def build_pages():
    shell = read("work-fitloop.html")
    h_end = shell.index("<main")
    head, mid = shell[: shell.index("</head>")], shell[shell.index("</head>"): h_end]
    tail = shell[shell.index("<!-- ===== (11) Free audit ===== -->"):]
    # drop page-specific head bits we regenerate
    head = re.sub(r'\s*<script type="application/ld\+json" data-seo>.*?</script>', "", head, flags=re.S)
    head = re.sub(r"\s*<title>.*?</title>", "", head, flags=re.S)
    head = re.sub(r'\s*<meta (name|property)="(description|og:[a-z:]+|twitter:[a-z]+)"[^>]*/>', "", head)
    head = re.sub(r'\s*<link rel="canonical"[^>]*/>', "", head)
    head = head.replace(
        f'<link rel="stylesheet" href="/assets/css/sections/case-study.css?v={V}" />',
        f'<link rel="stylesheet" href="/assets/css/sections/case-study.css?v={V}" />\n    <link rel="stylesheet" href="/assets/css/sections/contractor.css?v={V}" />',
    )
    assert "contractor.css" in head and "case-study.js" in tail
    for i, c in enumerate(CONTRACTORS):
        title, desc, u, ld = head_meta(c)
        meta = (
            f"    <title>{e(title)}</title>\n"
            f'    <meta name="description" content="{e(desc)}" />\n'
            f'    <link rel="canonical" href="{u}" />\n'
            f'    <meta property="og:type" content="article" />\n'
            f'    <meta property="og:site_name" content="AiWorx LLC" />\n'
            f'    <meta property="og:url" content="{u}" />\n'
            f'    <meta property="og:title" content="{e(title)}" />\n'
            f'    <meta property="og:description" content="{e(desc)}" />\n'
            f'    <meta property="og:image" content="{og(c)}" />\n'
            f'    <meta property="og:image:width" content="{dims(c)[0]}" />\n'
            f'    <meta property="og:image:height" content="{dims(c)[1]}" />\n'
            f'    <meta property="og:image:alt" content="{e(c["industry"])} photo for a sample growth plan" />\n'
            f'    <meta name="twitter:card" content="summary_large_image" />\n'
            f'    <meta name="twitter:title" content="{e(title)}" />\n'
            f'    <meta name="twitter:description" content="{e(desc)}" />\n'
            f'    <meta name="twitter:image" content="{og(c)}" />\n'
            f'    <script type="application/ld+json" data-seo>\n{ld}\n    </script>\n'
        )
        h = head.replace('<meta name="viewport" content="width=device-width, initial-scale=1" />', '<meta name="viewport" content="width=device-width, initial-scale=1" />\n' + meta, 1)
        out = h + "  " + mid + "<main id=\"main\" tabindex=\"-1\">\n      <!-- ===== Contractor case study (generated by scripts/build-contractors.py) ===== -->\n      " + page_main(c, i) + "\n      " + tail

        def replace_shell_photo(match):
            tag = match.group(0)
            if 'src="/assets/img/' not in tag or ".webp" not in tag or 'src="/assets/img/work-' in tag:
                return tag  # leave other images and every project photo (related, next) as generated
            tag = re.sub(r' src="/assets/img/[^\"]+"', f' src="{img(c)}"', tag)
            tag = re.sub(r' srcset="[^"]*"', "", tag)
            tag = re.sub(r' width="[^"]*"', ' width="1000"', tag)
            tag = re.sub(r' height="[^"]*"', ' height="1500"', tag)
            return tag

        out = re.sub(r"<img\b[^>]*>", replace_shell_photo, out)
        write(f"work/{c['url']}.html", out)
    print(f"pages: {TOTAL}")


# ---------------------------------------------------------------- work.html
def card(c, i):
    svs = "".join(f'<li class="">{e(s)}</li>' for s in c["channels"])
    pic = f'<img alt="{e(c["industry"])} photo for a sample growth plan" class="rwwg-col" decoding="async" draggable="false" loading="lazy" src="{img(c)}" width="1000" height="1500" />'
    gry = f'<div aria-hidden="true" class="rwwg-gry"><img alt="" decoding="async" draggable="false" loading="lazy" src="{img(c)}" width="1000" height="1500" /></div>'
    return (
        f'<article class="rwwg-card rwwg-demo rv" data-i="{i}" data-k="{c["slug"]}" data-ind="{e(c["chip"])}" style="--rvd: 120ms; --rvy: 36px">'
        f'<div class="rwwg-cov"><div class="rwwg-zoom">{pic}{gry}</div><i aria-hidden="true" class="rwwg-scan"></i>'
        f'<span class="rwwg-tag f-m"><i aria-hidden="true" class="rw-port"></i>Sample plan · {e(c["chip"])}</span>'
        f'<span aria-hidden="true" class="rwwg-lab f-m"><span class="rwwg-lb">Before</span><span class="rwwg-la">After</span></span>'
        f'<span aria-hidden="true" class="rwwg-view"><b class="f-m">View case{ARROW}</b></span></div>'
        f'<div class="rwwg-body"><p class="rwwg-ind f-m">{e(c["industry"])}</p>'
        f'<h2 class="rwwg-title f-d"><a href="{url(c)}">{e(c["title"])}</a></h2>'
        f'<p class="rwwg-res"><span class="rwwg-ml f-m">{e(metric(c))}</span>'
        f'<span class="rwwg-ba f-d"><s>0</s><i aria-hidden="true">→</i><b class="rwwg-after">{target(c)}</b></span></p>'
        f'<p class="rwwg-desc">{e(c["card"])}</p>'
        f'<ul class="rwwg-svs f-m">{svs}</ul>'
        f'<span class="rwwg-cs f-m">View Case Study{ARROW}</span></div></article>'
    )


def build_work():
    s = read("work.html")
    # industry chips
    chips = '<button aria-pressed="true" class="rwwg-chip rwwg-ichip is-sel" type="button" data-ind=""><span>All Projects</span></button>'
    chips += "".join(
        f'<button aria-pressed="false" class="rwwg-chip rwwg-ichip" type="button" data-ind="{e(c["chip"])}"><span>{e(c["chip"])}</span></button>' for c in CONTRACTORS
    )
    ind = (
        "<!-- contractor-filter:start -->"
        f'<div class="rwwg-bar rwwg-bar-i rv" style="--rvd: 40ms; --rvy: 14px"><p class="rwwg-bl f-m" id="rwwg-il"><i aria-hidden="true"></i>Filter by industry</p>'
        f'<div aria-labelledby="rwwg-il" class="rwwg-chips" role="group">{chips}</div></div>'
        "<!-- contractor-filter:end -->"
    )
    if "<!-- contractor-filter:start -->" in s:
        s = re.sub(r"<!-- contractor-filter:start -->.*?<!-- contractor-filter:end -->", lambda m: ind, s, flags=re.S)
    else:
        anchor = '><div class="rwwg-bar rv"'
        assert anchor in s
        s = s.replace(anchor, ">" + ind + '<div class="rwwg-bar rv"', 1)
    cards = "<!-- contractor-cards:start -->" + "".join(card(c, i) for i, c in enumerate(CONTRACTORS)) + "<!-- contractor-cards:end -->"
    if "<!-- contractor-cards:start -->" in s:
        s = re.sub(r"<!-- contractor-cards:start -->.*?<!-- contractor-cards:end -->", lambda m: cards, s, flags=re.S)
    else:
        # append inside the last column of the grid; work-grid.js re-flows every card into columns on load
        g = s.index('<div class="rwwg-grid"')
        close = s.index("></section", g)
        # the grid closes with: ...</article\n ></div\n ></div\n ></div\n > </section ; insert after last </article
        last = s.rindex("</article", g, close)
        endtag = s.index(">", last) + 1
        s = s[:endtag] + cards + s[endtag:]
    # the original six case studies sit after the contractor cards (work-grid.js orders cards by data-i)
    for j, k in enumerate(ORIGINALS):
        s, n = re.subn(rf'data-i="\d+" data-k="{k}"', f'data-i="{TOTAL + j}" data-k="{k}"', s)
        assert n == 1, k
    write("work.html", s)
    print("work.html updated")


# ---------------------------------------------------------------- home page case-study slider
def home_case(c):
    return {
        "slug": c["slug"], "href": url(c), "name": c["chip"], "title": c["title"], "kind": c["industry"],
        "services": ";".join(c["channels"]), "metric": metric(c), "from": "0", "to": target(c),
        "unit": "", "year": "Sample plan", "sum": c["card"], "img": img(c),
    }


def build_home():
    cases = [home_case(c) for c in CONTRACTORS]
    # 1) the data work.js animates through
    js = read("assets/js/sections/work.js")
    data = "const CASES = [\n" + "".join(f"  {json.dumps(x, ensure_ascii=False)},\n" for x in cases) + "];"
    js, n = re.subn(r"const CASES = \[\n.*?\n\];", lambda m: data, js, count=1, flags=re.S)
    assert n == 1
    write("assets/js/sections/work.js", js)
    # 2) server-rendered tabs, first case and info panel in index.html
    s = read("index.html")
    tabs = "".join(
        f'<button aria-controls="rwwk-panel" aria-selected="{"true" if i == 0 else "false"}" class="rwwk-tab{" is-sel" if i == 0 else ""}" id="rwwk-t-{i}" role="tab" tabindex="{0 if i == 0 else -1}" type="button">'
        f'<img alt="" decoding="async" draggable="false" loading="lazy" src="{x["img"]}" width="1000" height="1500" />'
        f'<span class="rwwk-tab-t"><b>{e(x["name"])}</b><small class="f-m">{x["from"]} → {x["to"]}</small></span>'
        f'{"<i aria-hidden=\"true\" class=\"rwwk-prog\"></i>" if i == 0 else ""}</button>'
        for i, x in enumerate(cases)
    )
    tabs = f'<!-- home-cases-tabs:start --><div aria-label="Case studies" class="rwwk-tabs rv" role="tablist" style="--rvd: 360ms; --rvy: 16px">{tabs}</div><!-- home-cases-tabs:end -->'
    c0, x0 = CONTRACTORS[0], cases[0]
    a = after_path(c0["slug"])
    pic = f'<img alt="" decoding="async" draggable="false" loading="lazy" src="{x0["img"]}" width="1000" height="1500" />'
    case = (
        '<!-- home-cases-view:start --><div class="rwwk-case">'
        f'<div class="rwwk-lay rwwk-after">{pic}<i class="rwwk-scrim"></i>'
        f'<svg aria-hidden="true" class="rwwk-ch rwwk-ch-a" preserveAspectRatio="none" viewBox="0 0 1000 300"><defs><linearGradient id="rwwk-g-c0" x1="0" x2="0" y1="0" y2="1">'
        f'<stop offset="0" stop-color="var(--rw-brass)" stop-opacity=".42"></stop><stop offset="1" stop-color="var(--rw-brass)" stop-opacity="0"></stop></linearGradient></defs>'
        f'<path d="{a} L1000,300 L0,300 Z" fill="url(#rwwk-g-c0)"></path><path class="rwwk-ln" d="{a}" vector-effect="non-scaling-stroke"></path></svg>'
        f'<div class="rwwk-num rwwk-num-a"><span class="rwwk-pill is-a f-m"><i></i>After</span><span class="rwwk-big f-d"><span>{x0["to"]}</span></span></div></div>'
        f'<div class="rwwk-lay rwwk-before">{pic}<i class="rwwk-scrim"></i>'
        f'<svg aria-hidden="true" class="rwwk-ch rwwk-ch-b" preserveAspectRatio="none" viewBox="0 0 1000 300"><path class="rwwk-fl" d="{before_path(c0["slug"])}" vector-effect="non-scaling-stroke"></path></svg>'
        f'<div class="rwwk-num rwwk-num-b"><span class="rwwk-pill f-m">Before</span><span class="rwwk-ghost f-d">{x0["from"]}</span></div></div></div>'
        f'<div class="rwwk-top f-m"><span class="rwwk-cl"><i class="rw-port"></i>{e(x0["name"])} · {e(x0["year"])}</span><span class="rwwk-ml">{e(x0["metric"])}</span></div>'
        "<!-- home-cases-view:end -->"
    )
    svs = "".join(f"<span>{e(v)}</span>" for v in c0["channels"])
    info = (
        '<!-- home-cases-info:start --><div class="rwwk-info-in"><div class="rwwk-il">'
        f'<p class="rwwk-meta f-m"><span>{e(x0["kind"])}</span><span>{e(x0["year"])}</span></p>'
        f'<h3 class="rwwk-title f-d"><a href="{x0["href"]}">{e(x0["title"])}</a></h3></div>'
        f'<div class="rwwk-ir"><p class="rwwk-sum">{e(x0["sum"])}</p><div class="rwwk-foot"><span class="rwwk-svs f-m">{svs}</span>'
        f'<a class="rwwk-read f-m" href="{x0["href"]}">Read the case{ARROW}</a></div></div></div><!-- home-cases-info:end -->'
    )
    if "<!-- home-cases-tabs:start -->" not in s:
        i = s.index('<div aria-label="Case studies" class="rwwk-tabs')
        j = s.index('><div class="rwwk-view', i)
        s = s[:i] + "<!-- home-cases-tabs:start --><!-- home-cases-tabs:end -->" + s[j + 1:]
        i = s.index('<div class="rwwk-case"')
        j = s.index('<div aria-hidden="true" class="rwwk-div"', i)
        s = s[:i] + "<!-- home-cases-view:start --><!-- home-cases-view:end -->" + s[j:]
        i = s.index('<div class="rwwk-info-in"')
        j = s.index("</div></div></div></div></div></div", i) + len("</div></div></div>")
        s = s[:i] + "<!-- home-cases-info:start --><!-- home-cases-info:end -->" + s[j:]
    for k, v in (("tabs", tabs), ("view", case), ("info", info)):
        s, n = re.subn(rf"<!-- home-cases-{k}:start -->.*?<!-- home-cases-{k}:end -->", lambda m: v, s, count=1, flags=re.S)
        assert n == 1, k
    words = {12: "Twelve", 18: "Eighteen"}
    line = f"{words.get(TOTAL, TOTAL)} local businesses, one playbook: see each growth plan, step by step, before and after."
    s = re.sub(r"(?:Six clients, six channels, one habit: we report the number that pays the bills, before and after\.|"
               r"Twelve home-service trades, one playbook: see each contractor growth plan, step by step, before and after\.|"
               r"\w+ local businesses, one playbook: see each growth plan, step by step, before and after\.)", line, s)
    write("index.html", s)
    print("index.html updated")


def build_sitemap():
    """Regenerate sitemap.xml for every indexable page (scripts/build-sitemap.mjs)."""
    import subprocess
    subprocess.run(["node", os.path.join(ROOT, "scripts", "build-sitemap.mjs")], check=True)


SERVICE_PAGES = {
    "service-seo.html": "SEO",
    "service-paid-ads.html": "Paid ads",
    "service-social-media.html": "Social media",
    "service-content.html": "Content",
    "service-web-design.html": "Web design",
    "service-branding.html": "Branding",
}


def build_service_links():
    """Link each service page to the contractor demos that use that channel (internal links for SEO)."""
    arrow = ARROW.replace('height="13"', 'height="14"').replace('width="13"', 'width="14"')
    for f, ch in SERVICE_PAGES.items():
        s = read(f)
        items = [c for c in CONTRACTORS if ch in c["channels"]]
        lis = "".join(
            f'<li><a href="{url(c)}"><span class="f-m">Sample</span><b class="f-d">{e(c["chip"])} marketing</b><i aria-hidden="true">{arrow}</i></a></li>'
            for c in items
        )
        block = (
            "<!-- contractor-links:start -->"
            f'<nav aria-label="Sample growth plans" class="rwsd-oth rwsd-ctr rv" style="--rvd: 380ms; --rvy: 16px">'
            f'<p class="rwsd-ol f-m">Sample {e(ch if ch == "SEO" else ch.lower())} strategies for local businesses</p><ul>{lis}</ul></nav>'
            "<!-- contractor-links:end -->"
        )
        if "<!-- contractor-links:start -->" in s:
            s = re.sub(r"<!-- contractor-links:start -->.*?<!-- contractor-links:end -->", lambda m: block, s, flags=re.S)
        else:
            anchor = '><nav aria-label="Other services"'
            assert anchor in s, f
            s = s.replace(anchor, ">" + block + '<nav aria-label="Other services"', 1)
        write(f, s)
    print("service pages linked")


if __name__ == "__main__":
    build_pages()
    build_work()
    build_home()
    import seo_schema
    seo_schema.main()
    build_sitemap()
    build_service_links()
