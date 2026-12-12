"""Builds the performance marketing section of the site.

  /performance-marketing           hub page: hero with pipeline card and stats, problems, operating model, process,
                                   channels, leaks, sample plans, comparison, skills, FAQ grid, call to action
  /performance-<channel> (x6)      channel pages: hero with a three-step flow card, on-page links, problems,
                                   definition, process, audit checklist, other channels, FAQ
Both use the services.html shell (head, header, free-audit form, footer) with assets/css/sections/perf.css.

It also adds "Performance marketing" to the header menu (with a dropdown of the six channels), the mobile menu
and the footer of every page. Copy lives in scripts/perf_content.py. Safe to re-run.
Run: python3 scripts/build-performance.py   (then seo_schema + sitemap run automatically)"""
import html, importlib.util, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from perf_content import HUB, CHANNELS, WL  # noqa: E402

_spec = importlib.util.spec_from_file_location("service_faqs", os.path.join(ROOT, "scripts", "build-service-faqs.py"))
faqs_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(faqs_mod)

ORIGIN = "https://aiworxllc.com"
ORG = {"@id": ORIGIN + "/#organization", "@type": "Organization", "name": "AiWorx LLC", "url": ORIGIN + "/"}
US = {"@type": "Country", "name": "United States"}
HUB_URL = "/" + HUB["path"]
e = lambda t: html.escape(t, quote=True)  # noqa: E731

SPARK = ('<svg aria-hidden="true" class="rw-spark" viewbox="0 0 24 24"> <path d="M12 1.5C12.9 8 16 11.1 22.5 12 16 12.9 12.9 16 12 22.5 '
         '11.1 16 8 12.9 1.5 12 8 11.1 11.1 8 12 1.5Z"></path></svg>')
ARROW = ('<svg aria-hidden="true" fill="none" height="14" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" '
         'stroke-width="2" viewbox="0 0 24 24" width="14"><path d="M5 12h14M13 5l7 7-7 7"></path></svg>')
CHECK = ('<svg aria-hidden="true" viewbox="0 0 24 24"><circle cx="12" cy="12" r="11"></circle>'
         '<path d="M6.5 12.5l3.8 3.8 7.2-8" pathlength="1"></path></svg>')


def read(p):
    return open(os.path.join(ROOT, p), encoding="utf-8").read()


def write(p, s):
    open(os.path.join(ROOT, p), "w", encoding="utf-8").write(s)


def sub1(pattern, repl, s, flags=re.S):
    """re.sub that must match exactly once."""
    if isinstance(repl, str):
        txt = repl
        repl = lambda _m: txt  # noqa: E731
    out, n = re.subn(pattern, repl, s, count=1, flags=flags)
    assert n == 1, f"pattern not found: {pattern[:80]}"
    return out


def heading(text, cls, style, tag="h2", delay=80, accent=1):
    """Animated heading in the site's rw-hd format, split over two lines; the last `accent` words are lime."""
    words = text.split()
    cut = max(1, (len(words) + 1) // 2) if len(words) > 1 else 1
    lines = [words[:cut], words[cut:]] if len(words) > 1 else [words]
    out, d, k = [], delay, 0
    for line in lines:
        if not line:
            continue
        spans = ""
        for w in line:
            acc = k >= len(words) - accent
            inner = f'<span class="rw-it">{e(w)}{SPARK}</span>' if acc else e(w)
            spans += (f'<span class="rw-hd-w{" is-accw" if acc else ""}"><span class="rw-hd-i{" is-acc" if acc else ""}" '
                      f'style="transition-delay: {d}ms; --pd: {d + 500}ms">{inner}</span> </span>')
            d += 55
            k += 1
        out.append(f'<span aria-hidden="true" class="rw-hd-l">{spans}</span>')
    return f'<{tag} aria-label="{e(text)}" class="{cls}" style="{style}">{"".join(out)}</{tag}>'


H2_STYLE = "--fs: clamp(40px, 4.6vw, 68px); --fs-ph: clamp(38px, 10.5vw, 48px); font-size: var(--fs); line-height: 0.95"


def eyebrow(t):
    return f'<p class="rw-eb f-m" style="transition-delay: 0ms"><i aria-hidden="true"></i>{e(t)}</p>'


# ------------------------------------------------------------------ head + structured data
def set_head(s, path, title, desc, graph):
    url = ORIGIN + "/" + path
    s = sub1(r"<title>.*?</title>", f"<title>{e(title)}</title>", s)
    for attr, key, val in (("name", "description", desc), ("property", "og:title", title), ("property", "og:description", desc),
                           ("property", "og:url", url), ("name", "twitter:title", title), ("name", "twitter:description", desc)):
        s = sub1(rf'<meta {attr}="{re.escape(key)}" content="[^"]*" />', f'<meta {attr}="{key}" content="{e(val)}" />', s)
    s = sub1(r'<link rel="canonical" href="[^"]*" />', f'<link rel="canonical" href="{url}" />', s)
    body = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)
    body = "\n".join("      " + l for l in body.splitlines())
    s = sub1(r'(<script type="application/ld\+json" data-seo>).*?(</script>)', lambda m: m.group(1) + "\n" + body + "\n    " + m.group(2), s)
    return s


def webpage(path, title, desc, crumbs, typ="WebPage"):
    url = ORIGIN + "/" + path
    return [
        {"@type": typ, "@id": url + "#webpage", "url": url, "name": title, "description": desc, "inLanguage": "en",
         "isPartOf": {"@type": "WebSite", "@id": ORIGIN + "/#website", "url": ORIGIN + "/", "name": "AiWorx"},
         "publisher": {"@id": ORIGIN + "/#organization"},
         "primaryImageOfPage": {"@type": "ImageObject", "url": ORIGIN + "/assets/img/og-cover.jpg", "width": 1200, "height": 630},
         "breadcrumb": {"@id": url + "#breadcrumb"}},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb",
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + u} for i, (n, u) in enumerate(crumbs)]},
    ]


def price_offer(price, url):
    m = re.search(r"\$(\d+)", price[1])
    if not m:
        return None
    return {"@type": "Offer", "price": m.group(1), "priceCurrency": "USD", "url": url, "description": f"{price[0]} {price[1]}"}


# ------------------------------------------------------------------ menu, drawer and footer on every page
def mega_items():
    items = "".join(
        f'<li><a href="/{c["path"]}"><b class="rwhd-mm-n f-m">{i:02d}</b><span class="rwhd-mm-t">{e(c["name"])}</span>'
        f'<span class="rwhd-mm-d">{e(c["short"])}</span></a></li>' for i, c in enumerate(CHANNELS + [WL], 1))
    return (f'<li class="rwhd-has" data-perf><a href="{HUB_URL}" aria-haspopup="true">Performance marketing</a><div class="rwhd-mm">'
            f'<div class="rwhd-mm-in"><ul class="rwhd-mm-g">{items}</ul><a class="rwhd-mm-all f-m" href="{HUB_URL}">'
            f'All performance marketing<span aria-hidden="true"> →</span></a></div></div></li\n                >')


MEGA_RE = re.compile(r'<li class="rwhd-has" data-perf>.*?</div></div></li\n                >', re.S)


def patch_nav(s, current=False):
    # refresh an existing dropdown so new sub-pages show up everywhere
    if "data-perf" in s:
        s = MEGA_RE.sub(lambda _: mega_items(), s, count=1)
    if "data-perf" not in s and 'class="rwhd-lk"' in s:
        m = re.search(r'<li><a (?:aria-current="page" )?href="/work">Work</a></li', s)
        assert m, "work link not found"
        s = s[: m.start()] + mega_items() + s[m.start():]
    # mobile drawer: add the item after Services and renumber
    if 'class="rwhd-dl"' in s and f'href="{HUB_URL}" tabindex="-1"' not in s:
        a = s.index('<ul class="rwhd-dl"')
        b = s.index("</ul></nav", a)
        ul = s[a:b]
        m = re.search(r'<li style="--i: \d+"\s*><a (?:aria-current="page" )?href="/services" tabindex="-1".*?</li', ul, re.S)
        assert m, "drawer services item not found"
        item = m.group(0).replace(' aria-current="page"', "").replace('href="/services"', f'href="{HUB_URL}"')
        item = item.replace('rwhd-dl-t f-d">Services<', 'rwhd-dl-t f-d">Performance marketing<')
        ul = ul[: m.end()] + "\n                    >" + item + ul[m.end():]
        n = iter(range(100))
        ul = re.sub(r'<li style="--i: \d+"', lambda _: f'<li style="--i: {next(n)}"', ul)
        k = iter(range(1, 100))
        ul = re.sub(r'(class="rwhd-dl-n f-m">)\d+(<)', lambda mm: f"{mm.group(1)}{next(k):02d}{mm.group(2)}", ul)
        s = s[:a] + ul + s[b:]
    # footer services column
    if f'<a href="{HUB_URL}"><span>Performance marketing</span></a>' not in s:
        tail = '<a href="/service-branding"><span>Branding</span></a></li'
        i = s.rfind(tail)
        if i > 0:
            j = i + len(tail)
            s = s[:j] + f'\n                    ><li\n                      ><a href="{HUB_URL}"><span>Performance marketing</span></a></li' + s[j:]
    if current:
        s = s.replace('<a aria-current="page" href="/services" aria-haspopup="true">', '<a href="/services" aria-haspopup="true">')
        s = s.replace(f'<li class="rwhd-has" data-perf><a href="{HUB_URL}" aria-haspopup="true">',
                      f'<li class="rwhd-has" data-perf><a aria-current="page" href="{HUB_URL}" aria-haspopup="true">')
    return s


# ------------------------------------------------------------------ long-form layout (hub + channel pages)
from perf_content import HUB_PAGE, CH_PAGE, ORBIT  # noqa: E402

ICON_ARROW = ('<svg aria-hidden="true" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" '
              'stroke-width="2" viewbox="0 0 24 24"><path d="M5 12h14M13 5l7 7-7 7"></path></svg>')
ICON_SEARCH = ('<svg aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" viewbox="0 0 24 24">'
               '<circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5" stroke-linecap="round"></path></svg>')
ICON_CHECK = ('<svg aria-hidden="true" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" '
              'stroke-width="3" viewbox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"></path></svg>')


def btn(label, href, kind="solid"):
    """The site's rolling-label button."""
    arr = f'<span class="rw-a1">{ICON_ARROW}</span><span class="rw-a2">{ICON_ARROW}</span>'
    return (f'<a class="rw-btn rw-{kind}" data-cur="go" data-mag="true" href="{e(href)}"><span class="rw-face">'
            f'<span aria-hidden="true" class="rw-fill"></span><span class="rw-lbl"><span class="rw-roll">'
            f'<span class="rw-l1">{e(label)}</span><span aria-hidden="true" class="rw-l2">{e(label)}</span></span></span>'
            f'<span aria-hidden="true" class="rw-arr">{arr}</span></span></a>')


def pill(t):
    return f'<p class="pm-pill f-m rv" style="--rvy: 10px">{e(t)}</p>'


def accent(text, n):
    """Wrap the last n words in the lime accent."""
    w = text.split()
    if not n:
        return e(text)
    return e(" ".join(w[:-n])) + ' <span class="pm-acc">' + e(" ".join(w[-n:])) + "</span>"


def h2(text, n=2, cls=""):  # every headline gets the lime highlight on its last words
    return f'<h2 class="pm-h2 f-d rv {cls}" style="--rvd: 80ms; --rvy: 18px">{accent(text, n)}</h2>'


def intro(t, d=160):
    return f'<p class="pm-intro rv" style="--rvd: {d}ms; --rvy: 14px">{t}</p>'


def sec(cls, inner, sid="", tone="lt"):
    i = f' id="{sid}"' if sid else ""
    return (f'      <section{i} class="rw rw-sec pm pm-{tone}{' rw-dark' if tone == 'dk' else ''} {cls} is-fin f-b" style="width: 100%">'
            f'<div class="rw-wrap">{inner}</div></section>\n')


def head_block(p, n=2, center=False, intro_html=None):
    c = " pm-head-c" if center else ""
    out = f'<header class="pm-head{c}">{pill(p["eyebrow"])}{h2(p["h2"], n)}'
    if intro_html or p.get("intro"):
        out += intro(intro_html or e(p["intro"]))
    return out + "</header>"


def num(i):
    return f'<span class="pm-num f-m">{i:02d}</span>'


def cards(items, cols=3, numbered=True, cls=""):
    lis = "".join(
        f'<li class="pm-card rv" style="--rvd: {100 + 50 * i}ms; --rvy: 22px">{num(i + 1) if numbered else ""}'
        f'<h3 class="f-d">{e(t)}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(items))
    return f'<ul class="pm-cards pm-c{cols} {cls}">{lis}</ul>'


def hero(eyebrow_t, h1_text, n, lead, b1, b2, aside, below):
    return (
        '      <section class="rw rw-sec pm pm-dk rw-dark pm-hero is-fin f-b" style="width: 100%"><div class="pm-glow" aria-hidden="true"></div>'
        '<div class="rw-wrap"><div class="pm-hero-g"><div class="pm-hero-t">'
        f'{pill(eyebrow_t)}<h1 class="pm-h1 f-d rv" style="--rvd: 80ms; --rvy: 22px">{accent(h1_text, n)}</h1>'
        f'<p class="pm-lead rv" style="--rvd: 200ms; --rvy: 16px">{e(lead)}</p>'
        f'<div class="pm-btns rv" style="--rvd: 300ms; --rvy: 14px">{btn(*b1)}{btn(*b2, kind="ghost")}</div></div>'
        f'<div class="pm-hero-a rv" style="--rvd: 260ms; --rvy: 26px">{aside}</div></div>{below}</div></section>\n'
    )


def faq_grid(faqs):
    items = "".join(
        f'<div class="pm-qa rv" style="--rvd: {80 + 40 * (i % 4)}ms; --rvy: 18px"><h3 class="f-d">{e(q)}</h3><p>{a}</p></div>'
        for i, (q, a) in enumerate(faqs))
    return f'<div class="pm-faqg">{items}</div>'


def faq_list(faqs):
    items = "".join(
        f'<details class="pm-det rv" style="--rvd: {60 + 30 * i}ms; --rvy: 12px"{" open" if i == 0 else ""}>'
        f'<summary class="f-d">{e(q)}<i aria-hidden="true"></i></summary><p>{a}</p></details>'
        for i, (q, a) in enumerate(faqs))
    return f'<div class="pm-faql">{items}</div>'


def band(p):
    return sec("pm-band", (
        '<div class="pm-band-in rv" style="--rvy: 24px"><div>'
        f'{pill(p["eyebrow"])}<h2 class="pm-h2 f-d">{e(p["h2"])}</h2><p class="pm-intro">{e(p["text"])}</p></div>'
        f'{btn(*p["cta"])}</div>'), tone="dk")



def orbit_cta():
    o = ORBIT
    rings = []
    for k, ring in enumerate(o["rings"]):
        arms = "".join(
            f'<span class="pm-arm" style="--a: {a}deg">'
            + (f'<b class="pm-orb-lb f-m">{e(t)}</b>' if t else '<i class="pm-orb-dot"></i>')
            + "</span>"
            for a, t in ring)
        rings.append(f'<div class="pm-ring pm-ring{k + 1}">{arms}</div>')
    return sec("pm-orb", (
        '<div class="pm-orb-g"><div class="pm-orb-t">'
        f'{pill(o["eyebrow"])}<h2 class="pm-h2 pm-orb-h f-d rv" style="--rvd: 80ms; --rvy: 18px">{accent(o["h2"], o["accent"])}</h2>'
        f'{intro(e(o["text"]))}'
        f'<div class="pm-btns rv" style="--rvd: 260ms; --rvy: 14px">{btn(*o["cta"])}'
        f'<a class="pm-orb-alt f-d" href="{e(o["alt"][1])}">{e(o["alt"][0])}</a></div></div>'
        f'<div class="pm-orb-v rv" style="--rvd: 160ms; --rvy: 24px" aria-hidden="true">{"".join(rings)}'
        f'<div class="pm-orb-core"><span class="f-d">{o["core"]}</span></div></div></div>'), tone="wt")

def shell(s, main_html):
    """Replace the template's main content (keeping the free-audit form section) and swap section assets."""
    a = s.index('<main id="main" tabindex="-1">') + len('<main id="main" tabindex="-1">')
    b = s.index("<!-- ===== (11) Free audit ===== -->")
    # the orbit CTA sits just above the free-audit form
    main_html += orbit_cta()
    s = s[:a] + "\n" + main_html + "      " + s[b:]
    s = s.replace('<i aria-hidden="true"></i>(11) Free audit</p', '<i aria-hidden="true"></i>Free audit</p', 1)
    s = re.sub(r'    <link rel="stylesheet" href="/assets/css/sections/(page-hero|services-grid|process|faq|service-detail|perf)\.css\?v=11" />\n', "", s)
    s = re.sub(r'    <script type="module" src="/assets/js/sections/(page-hero|services-grid|process|faq|service-detail|perf)\.js\?v=11"></script>\n', "", s)
    s = s.replace('    <link rel="stylesheet" href="/assets/css/sections/cta.css?v=11" />\n',
                  '    <link rel="stylesheet" href="/assets/css/sections/perf.css?v=11" />\n    <link rel="stylesheet" href="/assets/css/sections/cta.css?v=11" />\n', 1)
    s = s.replace('    <script type="module" src="/assets/js/sections/cta.js?v=11"></script>\n',
                  '    <script type="module" src="/assets/js/sections/perf.js?v=11"></script>\n    <script type="module" src="/assets/js/sections/cta.js?v=11"></script>\n', 1)
    return s


# ---------------- hub
def build_hub():
    H, P = HUB, HUB_PAGE
    s = read("services.html")
    path = H["path"]
    graph = webpage(path, H["title"], H["desc"], [("Home", "/"), ("Performance marketing", HUB_URL)])
    graph.append({"@type": "Service", "name": "Performance marketing", "serviceType": "Performance marketing",
                  "url": ORIGIN + HUB_URL, "description": H["desc"], "provider": ORG, "areaServed": US,
                  "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Performance marketing channels",
                                      "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": c["name"],
                                                                                              "url": ORIGIN + "/" + c["path"]}} for c in CHANNELS]}})
    graph.append(faqs_mod.faq_schema(H["faqs"]))
    s = set_head(s, path, H["title"], H["desc"], graph)

    # 3D lead funnel (perf-funnel3d.js): four stage rings, labels positioned by the script
    stages = "".join(f'<span class="pm-fun-lb f-m" data-stage><b>{i + 1:02d}</b>{e(t)}</span>'
                     for i, t in enumerate(["Attract", "Convert", "Qualify", "Close"]))
    aside = (f'<figure class="pm-fun"><canvas role="img" aria-label="Animated 3D funnel: leads enter at the top, pass the Attract, '
             f'Convert, Qualify and Close stages, poor-fit leads drop out at Qualify and qualified leads reach the pipeline"></canvas>'
             f'{stages}<span class="pm-fun-core f-m" data-core>Qualified pipeline</span>'
             f'<figcaption class="f-m"><span><i aria-hidden="true"></i>B2B lead funnel</span><span>Illustration</span></figcaption></figure>')
    stats = "".join(f'<li class="rv" style="--rvd: {360 + 60 * i}ms; --rvy: 14px"><b class="f-d">{e(v)}</b><span>{e(t)}</span></li>'
                    for i, (v, t) in enumerate(P["stats"]))
    out = hero(P["eyebrow"], P["h1"], P["h1_accent"], P["lead"], P["cta"], P["cta2"], aside, f'<ul class="pm-stats">{stats}</ul>')

    # problems
    out += sec("pm-prob", head_block(P["problems"]) + cards(H["problems"]["items"]))
    # what it does + operating model
    w = P["what"]
    paras = "".join(f'<p class="rv" style="--rvd: {200 + 80 * i}ms; --rvy: 14px">{e(t)}</p>' for i, t in enumerate(w["paras"]))
    model = "".join(f'<li class="rv" style="--rvd: {200 + 110 * i}ms; --rvy: 16px"><b class="f-d">{e(t)}</b><span>{e(d)}</span></li>'
                    for i, (t, d) in enumerate(w["model"]))
    out += sec("pm-what", (
        f'<div class="pm-split"><div class="pm-what-t">{pill(w["eyebrow"])}{h2(w["h2"])}<div class="pm-prose">{paras}</div></div>'
        f'<div class="pm-model rv" style="--rvd: 160ms; --rvy: 24px"><div class="pm-model-h"><span class="pm-lbl f-m">{e(w["model_label"])}</span>'
        f'<span class="pm-flow f-m">{e(w["model_flow"])}</span></div><ol>{model}</ol></div></div>'), tone="wt")
    # process
    pr = P["process"]
    st = "".join(f'<li class="pm-step rv" style="--rvd: {80 + 60 * i}ms; --rvy: 20px"><div class="pm-step-h">{num(i + 1)}'
                 f'<h3 class="f-d">{e(t)}</h3></div><p>{e(d)}</p></li>' for i, (t, d) in enumerate(pr["steps"]))
    out += sec("pm-proc", (
        f'<div class="pm-split pm-split-p"><div class="pm-stick">{pill(pr["eyebrow"])}{h2(pr["h2"])}{intro(e(pr["intro"]))}</div>'
        f'<ol class="pm-steps">{st}</ol></div>'), sid="process", tone="dk")
    # channels
    ch = P["channels"]
    cc = "".join(
        f'<li class="pm-ch rv" style="--rvd: {80 + 50 * i}ms; --rvy: 22px"><a href="/{c["path"]}">'
        f'<span class="pm-tag f-m">{e(ch["tags"][c["path"]])}</span><h3 class="f-d">{e(c["name"])}</h3>'
        f'<p>{e(c["body"])}</p><span class="pm-more f-m">Explore {e(c["name"])}<i aria-hidden="true">{ICON_ARROW}</i></span></a></li>'
        for i, c in enumerate(CHANNELS))
    out += sec("pm-chs", head_block(ch) + f'<ul class="pm-cards pm-c3">{cc}</ul>', sid="channels")
    # leaks
    out += sec("pm-leaks", head_block(P["leaks"]) + cards(P["leaks"]["items"], numbered=False, cls="pm-flat"), tone="wt")
    # sample plans
    pl = P["plans"]
    pc = "".join(
        f'<li class="pm-plan rv" style="--rvd: {80 + 60 * i}ms; --rvy: 22px"><a href="/{u}"><span class="pm-tag f-m">{e(t)}</span>'
        f'<p>{e(d)}</p><span class="pm-more f-m">Read the plan<i aria-hidden="true">{ICON_ARROW}</i></span></a></li>'
        for i, (u, t, d) in enumerate(pl["items"]))
    out += sec("pm-plans", head_block(pl) + f'<ul class="pm-cards pm-c3">{pc}</ul>'
               '<p class="pm-note rv f-m"><a href="/work">See all sample plans and our work →</a></p>', sid="plans")
    # comparison
    cp = P["compare"]
    left = "".join(f"<li>{e(l)}</li>" for l, _ in H["compare"]["rows"])
    right = "".join(f"<li>{e(r)}</li>" for _, r in H["compare"]["rows"])
    out += sec("pm-cmp", (
        f'<div class="pm-box rv" style="--rvy: 24px">{pill(cp["eyebrow"])}<h2 class="pm-h2 f-d">{accent(cp["h2"], 2)}</h2>'
        f'<p class="pm-intro">{e(cp["intro"])}</p><div class="pm-vs"><div class="pm-vs-a"><h3 class="f-d">{e(cp["left"])}</h3><ul>{left}</ul></div>'
        f'<div class="pm-vs-b"><h3 class="f-d">{e(cp["right"])}</h3><ul>{right}</ul></div></div></div>'), tone="wt")
    # skills
    out += sec("pm-skills", head_block(P["skills"]) + cards(P["skills"]["items"], numbered=False, cls="pm-flat"))
    # faq
    out += sec("pm-faq", head_block(P["faq"]) + faq_grid(H["faqs"]), sid="faq", tone="wt")

    s = shell(s, out)
    s = patch_nav(s, current=True)
    write(path + ".html", s)
    print("built", path)


# ---------------- channel pages
def flow_card(steps):
    out = ""
    for i, (lbl, title, extra) in enumerate(steps):
        last = i == len(steps) - 1
        if extra == "search":
            body = f'<span class="pm-q f-m">{ICON_SEARCH}{e(title)}</span>'
        elif "|" in extra:
            chips = "".join(f'<span class="pm-chip f-m">{e(x)}</span>' for x in extra.split("|"))
            body = f'<b class="f-d">{e(title)}</b><span class="pm-chips">{chips}</span>'
        else:
            body = f'<b class="f-d pm-ok"><i>{ICON_CHECK}</i>{e(title)}</b><span class="pm-sub">{e(extra)}</span>'
        out += (f'<li class="pm-fl{" is-last" if last else ""} rv" style="--rvd: {300 + 180 * i}ms; --rvy: 16px">'
                f'<i class="pm-dot" aria-hidden="true"></i><div><p class="pm-lbl f-m">{e(lbl)}</p>{body}</div></li>')
    return f'<ol class="pm-flowc">{out}</ol>'


def build_channel(c, n):
    us_faq = ("Do you work with businesses outside the US?",
              f"No. AiWorx works only with businesses in the United States, and every {c['name']} plan is built for US buyers: "
              "targeting by state, metro area or ZIP code, US search terms and pricing, and reports in US dollars.")
    if us_faq not in c["faqs"]:
        c["faqs"].append(us_faq)
    P = CH_PAGE[c["path"]]
    s = read("services.html")
    url = ORIGIN + "/" + c["path"]
    graph = webpage(c["path"], c["title"], c["desc"], [("Home", "/"), ("Performance marketing", HUB_URL), (c["name"], "/" + c["path"])])
    svc = {"@type": "Service", "name": c["name"], "serviceType": c["service_type"], "url": url, "description": c["desc"],
           "provider": ORG, "areaServed": US, "isRelatedTo": {"@type": "Service", "name": "Performance marketing", "url": ORIGIN + HUB_URL}}
    offer = price_offer(c["price"], url)
    if offer:
        svc["offers"] = offer
    graph += [svc, faqs_mod.faq_schema(c["faqs"])]
    s = set_head(s, c["path"], c["title"], c["desc"], graph)

    crumb = (f'<nav aria-label="Breadcrumb" class="pm-crumb f-m rv"><a href="/">Home</a><i aria-hidden="true">/</i>'
             f'<a href="{HUB_URL}">Performance marketing</a><i aria-hidden="true">/</i><span aria-current="page">{e(c["name"])}</span></nav>')
    facts = "".join(f"<li>{e(f)}</li>" for f in P["facts"])
    below = f'<ul class="pm-facts f-m rv" style="--rvd: 420ms; --rvy: 10px">{facts}</ul>'
    out = hero(P["eyebrow"], P["h1"], P["h1_accent"], P["lead"], ("Get a free audit", "#audit"), ("How we work", "#how"),
               flow_card(P["flow"]), below).replace('<div class="pm-hero-t">', '<div class="pm-hero-t">' + crumb, 1)

    jump = [("problems", "Wasted spend"), ("what", "What it is"), ("how", "How we work"), ("check", "Audit checklist"),
            ("faq", "FAQs"), ("audit", "Free audit")]
    links = "".join(f'<li><a href="#{a}">{e(t)}</a></li>' for a, t in jump)
    out += (f'      <nav aria-label="On this page" class="rw pm-jump f-b"><div class="rw-wrap"><span class="f-m">On this page</span>'
            f'<ul class="f-m">{links}</ul></div></nav>\n')

    pb = P["problems"]
    out += sec("pm-prob", head_block(pb, center=True) + cards(pb["items"], cols=2) +
               f'<p class="pm-close f-d rv">{e(pb["close"])}</p>', sid="problems", tone="wt")
    q, a = P["define"]
    out += sec("pm-def", f'<div class="pm-def-in rv" style="--rvy: 18px"><h2 class="pm-h3 f-d">{accent(q, 2)}</h2><blockquote><p>{e(a)}</p></blockquote></div>', sid="what")

    hw = P["how"]
    hs = ""
    for i, (lbl, t, d, bl) in enumerate(hw["steps"]):
        lis = "".join(f"<li>{e(x)}</li>" for x in bl)
        hs += (f'<li class="pm-how-s rv" style="--rvd: {120 + 120 * i}ms; --rvy: 22px"><span class="pm-hn f-m">{i + 1}</span>'
               f'<p class="pm-lbl f-m">{e(lbl)}</p><h3 class="f-d">{e(t)}</h3><p>{e(d)}</p><ul>{lis}</ul></li>')
    out += sec("pm-how", head_block(hw, center=True) + f'<ol class="pm-hows">{hs}</ol>', sid="how", tone="dk")

    ad = P["audit"]
    ck = "".join(f'<li class="rv" style="--rvd: {120 + 70 * i}ms; --rvy: 14px"><i aria-hidden="true">{ICON_CHECK}</i><div><b class="f-d">{e(t)}</b>'
                 f'<span>{e(d)}</span></div></li>' for i, (t, d) in enumerate(ad["items"]))
    out += sec("pm-check", (
        f'<div class="pm-split"><div>{pill(ad["eyebrow"])}{h2(ad["h2"])}<blockquote class="pm-quote rv" style="--rvd: 200ms">'
        f'<p>{e(ad["quote"])}</p></blockquote></div><ul class="pm-ck">{ck}</ul></div>'), sid="check", tone="wt")

    others = "".join(
        f'<li class="pm-ch rv" style="--rvd: {60 + 50 * i}ms; --rvy: 18px"><a href="/{o["path"]}"><span class="pm-tag f-m">'
        f'{e(HUB_PAGE["channels"]["tags"][o["path"]])}</span><h3 class="f-d">{e(o["name"])}</h3><p>{e(o["short"])}</p>'
        f'<span class="pm-more f-m">Explore<i aria-hidden="true">{ICON_ARROW}</i></span></a></li>'
        for i, o in enumerate([x for x in CHANNELS if x is not c]))
    oth = {"eyebrow": "More channels", "h2": "One plan, six channels."}
    out += sec("pm-oth", head_block(oth, intro_html=f'{e(c["name"])} works best as part of a wider plan. See how the channels fit together on the '
                                                     f'<a href="{HUB_URL}">performance marketing</a> page.') +
               f'<ul class="pm-cards pm-c3 pm-small">{others}</ul>')

    out += sec("pm-faq", head_block({"eyebrow": "FAQs", "h2": f'{c["name"]} questions, answered.'}, center=True) + faq_list(c["faqs"]),
               sid="faq", tone="wt")

    s = shell(s, out)
    s = patch_nav(s, current=True)
    write(c["path"] + ".html", s)
    print("built", c["path"])


# ---------------- white-label Meta ads page
WL_ICONS = {
    "target": '<circle cx="12" cy="12" r="9"></circle><circle cx="12" cy="12" r="5"></circle><circle cx="12" cy="12" r="1.5"></circle>',
    "filter": '<path d="M4 5h16l-6 7.5V19l-4 1.5v-8L4 5z"></path>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15" rx="2.5"></rect><path d="M3.5 10h17M8 3v4M16 3v4M9 15l2 2 4-4"></path>',
    "chart": '<path d="M4 20V4M4 20h16"></path><path d="M8 16v-4M12 16V8M16 16v-6"></path>',
}


def wl_icon(k):
    return (f'<span class="wl-ic" aria-hidden="true"><svg fill="none" stroke="currentColor" stroke-linecap="round" '
            f'stroke-linejoin="round" stroke-width="1.8" viewbox="0 0 24 24">{WL_ICONS[k]}</svg></span>')


def build_wl():
    W = WL
    path = W["path"]
    s = read("services.html")
    url = ORIGIN + "/" + path
    graph = webpage(path, W["title"], W["desc"], [("Home", "/"), ("Performance marketing", HUB_URL), (W["name"], "/" + path)])
    graph.append({"@type": "Service", "name": "White-label Meta ads for agencies", "serviceType": "White-label Meta advertising",
                  "url": url, "description": W["desc"], "provider": ORG, "areaServed": US,
                  "audience": {"@type": "BusinessAudience", "audienceType": "Marketing agencies"}})
    s = set_head(s, path, W["title"], W["desc"], graph)

    H = W["hero"]
    words = "".join(f'<span class="wl-w{" is-on" if i == 0 else ""}">{e(t)}</span>' for i, t in enumerate(H["words"]))
    checks = "".join(f'<li>{ICON_CHECK}{e(t)}</li>' for t in H["checks"])
    lines = "".join(f'<span class="wl-ln">{e(t)}</span> ' for t in H["h1_lines"])
    chips = "".join(f'<li class="wl-chip wl-chip{i + 1}"><b class="f-d">{e(v)}</b><span>{e(t)}</span></li>'
                    for i, (v, t) in enumerate(H["chips"]))
    out = (
        '      <section class="rw rw-sec pm pm-dk rw-dark pm-hero wl-hero is-fin f-b" style="width: 100%"><div class="pm-glow" aria-hidden="true"></div>'
        '<div class="wl-glow2" aria-hidden="true"></div><div class="rw-wrap">'
        f'<ul class="wl-chips rv" style="--rvd: 420ms; --rvy: 18px" aria-label="Partner results">{chips}</ul>'
        f'<div class="wl-hero-t">{pill(H["eyebrow"])}'
        f'<h1 class="pm-h1 wl-h1 f-d rv" style="--rvd: 80ms; --rvy: 22px">{lines}'
        f'<span class="wl-rot" aria-hidden="true">{words}</span>'
        f'<span class="wl-vh">{e(", ".join(H["words"][:-1]))} and {e(H["words"][-1])}</span></h1>'
        f'<p class="pm-lead rv" style="--rvd: 200ms; --rvy: 16px">{e(H["lead"])}</p>'
        f'<div class="pm-btns rv" style="--rvd: 300ms; --rvy: 14px">{btn(*H["cta"])}{btn(*H["cta2"], kind="ghost")}</div>'
        f'<ul class="wl-checks rv" style="--rvd: 360ms; --rvy: 12px">{checks}</ul></div></div></section>\n')

    # niche marquee + stats
    row = "".join(f'<li>{SPARK}<span>{e(t)}</span></li>' for t in W["niches"])
    stats = "".join(f'<li class="rv" style="--rvd: {80 + 70 * i}ms; --rvy: 16px"><b class="f-d">{e(v)}</b><span>{e(t)}</span></li>'
                    for i, (v, t) in enumerate(W["stats"]))
    out += sec("wl-trust", (
        f'<p class="wl-mq-l f-m">{e(W["niches_label"])}</p>'
        f'<div class="wl-mq"><ul class="wl-mq-r f-d">{row}</ul><ul class="wl-mq-r f-d" aria-hidden="true">{row}</ul></div>'
        f'<ul class="pm-stats wl-stats">{stats}</ul>'), tone="dk")

    # what we do
    w = W["what"]
    items = "".join(f'<li class="pm-card wl-card rv" style="--rvd: {100 + 60 * i}ms; --rvy: 22px">{wl_icon(k)}'
                    f'<h3 class="f-d">{e(t)}</h3><p>{e(d)}</p></li>' for i, (k, t, d) in enumerate(w["items"]))
    out += sec("wl-what", head_block(w, n=2, center=True) + f'<ul class="pm-cards wl-c4">{items}</ul>', sid="services")

    # why partner + dashboard
    y = W["why"]
    pts = "".join(f'<li class="rv" style="--rvd: {200 + 70 * i}ms; --rvy: 14px">{ICON_CHECK}<p><b>{e(t)}</b> {e(d)}</p></li>'
                  for i, (t, d) in enumerate(y["points"]))
    d = y["dash"]
    kpis = "".join(f'<li><span class="f-m">{e(k)}</span><b class="f-d">{e(v)}'
                   + (f' <i class="{"is-dn" if m.startswith("▼") else "is-up"}">{e(m)}</i>' if m else "") + '</b></li>'
                   for k, v, m in d["kpis"])
    bars = "".join(f'<i style="--h: {h}%; --d: {i * 90}ms"></i>' for i, h in enumerate(d["bars"]))
    out += sec("wl-why", (
        f'<div class="pm-split wl-why-g"><div>{pill(y["eyebrow"])}{h2(y["h2"])}{intro(e(y["text"]))}'
        f'<ul class="wl-pts">{pts}</ul></div>'
        f'<div class="wl-dash rv" style="--rvd: 160ms; --rvy: 26px"><div class="wl-dash-h"><span class="f-d">{e(d["title"])}</span>'
        f'<span class="wl-live f-m"><i aria-hidden="true"></i>{e(d["live"])}</span></div>'
        f'<ul class="wl-kpi">{kpis}</ul><div class="wl-bars" aria-hidden="true">{bars}</div></div></div>'), tone="dk")

    # how it works
    h = W["how"]
    steps = "".join(f'<li class="rv" style="--rvd: {100 + 90 * i}ms; --rvy: 20px"><span class="wl-n f-d">{i + 1}</span>'
                    f'<h3 class="f-d">{e(t)}</h3><p>{e(dd)}</p></li>' for i, (t, dd) in enumerate(h["steps"]))
    out += sec("wl-how", f'<div class="wl-how-p">{head_block(h, n=2, center=True)}<ol class="wl-steps">{steps}</ol></div>',
               sid="how", tone="wt")

    # proof
    pr = W["proof"]
    qs = "".join(
        f'<li class="wl-q rv" style="--rvd: {100 + 80 * i}ms; --rvy: 22px"><span class="wl-stars" aria-label="5 out of 5 stars">★★★★★</span>'
        f'<blockquote><p>&ldquo;{e(q)}&rdquo;</p></blockquote><div class="wl-who"><span class="wl-av f-d" aria-hidden="true">'
        f'{e("".join(x[0] for x in n.replace(".", "").split()))}</span><span><b>{e(n)}</b><small>{e(r)}</small></span></div></li>'
        for i, (q, n, r) in enumerate(pr["quotes"]))
    out += sec("wl-proof", head_block(pr, n=2, center=True) + f'<ul class="wl-qs">{qs}</ul>')

    # CTA band
    c = W["cta"]
    out += sec("wl-cta", (
        f'<div class="wl-cta-in rv" style="--rvy: 24px"><h2 class="pm-h2 f-d">{accent(c["h2"], 2)}</h2>'
        f'<p class="pm-intro">{e(c["text"])}</p><div class="pm-btns">{btn(*c["b1"])}{btn(*c["b2"], kind="ghost")}</div>'
        f'<p class="wl-small f-m">{e(c["small"])}</p></div>'), tone="dk")

    s = shell(s, out)
    s = s.replace('    <link rel="stylesheet" href="/assets/css/sections/perf.css?v=11" />\n',
                  '    <link rel="stylesheet" href="/assets/css/sections/perf.css?v=11" />\n'
                  '    <link rel="stylesheet" href="/assets/css/sections/perf-wl.css?v=11" />\n', 1)
    s = patch_nav(s, current=True)
    write(path + ".html", s)


def main():
    build_hub()
    build_wl()
    for n, c in enumerate(CHANNELS, 1):
        build_channel(c, n)
    skip = {HUB["path"] + ".html", WL["path"] + ".html"} | {c["path"] + ".html" for c in CHANNELS}
    for f in sorted(os.listdir(ROOT)) + ["work/" + x for x in sorted(os.listdir(os.path.join(ROOT, "work")))]:
        if f.endswith(".html") and f not in skip:
            s = read(f)
            n = patch_nav(s)
            if n != s:
                write(f, n)
    print("menu and footer links updated")
    import seo_schema
    seo_schema.main()
    subprocess.run(["node", os.path.join(ROOT, "scripts", "build-sitemap.mjs")], check=True)


if __name__ == "__main__":
    main()
