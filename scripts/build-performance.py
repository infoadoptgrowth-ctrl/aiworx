"""Builds the performance marketing section of the site.

  /performance-marketing           hub page, built from services.html (hero, channel cards, FAQ, call to action)
                                   plus four sections of its own (problems, what it is, process, comparison)
  /performance-<channel> (x6)      channel pages, each built from the service page with the closest live preview

It also adds "Performance marketing" to the header menu (with a dropdown of the six channels), the mobile menu
and the footer of every page. Copy lives in scripts/perf_content.py. Safe to re-run.
Run: python3 scripts/build-performance.py   (then seo_schema + sitemap run automatically)"""
import html, importlib.util, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from perf_content import HUB, CHANNELS  # noqa: E402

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
        f'<span class="rwhd-mm-d">{e(c["short"])}</span></a></li>' for i, c in enumerate(CHANNELS, 1))
    return (f'<li class="rwhd-has" data-perf><a href="{HUB_URL}" aria-haspopup="true">Performance marketing</a><div class="rwhd-mm">'
            f'<div class="rwhd-mm-in"><ul class="rwhd-mm-g">{items}</ul><a class="rwhd-mm-all f-m" href="{HUB_URL}">'
            f'All performance marketing<span aria-hidden="true"> →</span></a></div></div></li\n                >')


def patch_nav(s, current=False):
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


# ------------------------------------------------------------------ hub page
def hub_sections():
    p, w, pr, cmp = HUB["problems"], HUB["what"], HUB["process"], HUB["compare"]
    probs = "".join(
        f'<li class="rwpf-card rv" style="--rvd: {120 + 60 * i}ms; --rvy: 22px"><span class="rwpf-n f-m">{i + 1:02d}</span>'
        f'<h3 class="f-d">{e(t)}</h3><p>{e(d)}</p></li>' for i, (t, d) in enumerate(p["items"]))
    what = "".join(
        f'<li class="rwpf-pt rv" style="--rvd: {200 + 80 * i}ms; --rvy: 18px"><span class="rwpf-ck" aria-hidden="true">{CHECK}</span>'
        f'<div><h3 class="f-d">{e(t)}</h3><p>{e(d)}</p></div></li>' for i, (t, d) in enumerate(w["items"]))
    steps = "".join(
        f'<li class="rwpf-step rv" style="--rvd: {120 + 60 * i}ms; --rvy: 22px"><div class="rwpf-step-h"><span class="rwpf-step-n f-d">{i + 1:02d}</span>'
        f'<span class="rwpf-when f-m">{e(when)}</span></div><h3 class="f-d">{e(t)}</h3><p>{e(d)}</p></li>'
        for i, (t, when, d) in enumerate(pr["steps"]))
    rows = "".join(
        f'<tr class="rv" style="--rvd: {160 + 50 * i}ms; --rvy: 12px"><td class="rwpf-no"><i aria-hidden="true">×</i>{e(l)}</td>'
        f'<td class="rwpf-yes"><i aria-hidden="true">✓</i>{e(r)}</td></tr>' for i, (l, r) in enumerate(cmp["rows"]))
    return (
        "<!-- perf-sections:start -->\n"
        '      <section class="rw rw-sec rwpf rwpf-prob is-fin f-b" style="width: 100%"><div class="rw-wrap">'
        f'<header class="rwpf-head">{eyebrow(p["eyebrow"])}{heading(p["h2"], "rw-hd f-d", H2_STYLE)}'
        f'<p class="rwpf-intro rv" style="--rvd: 300ms; --rvy: 14px">{e(p["intro"])}</p></header>'
        f'<ul class="rwpf-grid">{probs}</ul></div></section>\n'
        '      <section class="rw rw-sec rw-dark rwpf rwpf-what is-fin f-b" style="width: 100%"><div class="rw-wrap rwpf-split">'
        f'<div class="rwpf-head">{eyebrow(w["eyebrow"])}{heading(w["h2"], "rw-hd f-d", H2_STYLE)}'
        f'<p class="rwpf-intro rv" style="--rvd: 300ms; --rvy: 14px">{e(w["intro"])}</p></div>'
        f'<ul class="rwpf-pts">{what}</ul></div></section>\n'
        '      <section id="process" class="rw rw-sec rwpf rwpf-proc is-fin f-b" style="width: 100%"><div class="rw-wrap">'
        f'<header class="rwpf-head">{eyebrow(pr["eyebrow"])}{heading(pr["h2"], "rw-hd f-d", H2_STYLE)}</header>'
        f'<ol class="rwpf-steps">{steps}</ol></div></section>\n'
        "      <!-- perf-sections:end -->\n      "
    ), (
        "<!-- perf-compare:start -->\n"
        '      <section class="rw rw-sec rw-dark rwpf rwpf-cmp is-fin f-b" style="width: 100%"><div class="rw-wrap">'
        f'<header class="rwpf-head">{eyebrow(cmp["eyebrow"])}{heading(cmp["h2"], "rw-hd f-d", H2_STYLE)}</header>'
        f'<div class="rwpf-tbl rv" style="--rvd: 120ms; --rvy: 20px"><table><thead><tr><th scope="col">{e(cmp["left"])}</th>'
        f'<th scope="col"><span class="rwpf-us">{e(cmp["right"])}</span></th></tr></thead><tbody>{rows}</tbody></table></div>'
        '<div class="rwpf-cta rv" style="--rvd: 300ms; --rvy: 14px"><a class="rwpf-link f-m" href="/work">See our work<span aria-hidden="true"> →</span></a>'
        '<a class="rwpf-link f-m" href="/pricing">See pricing<span aria-hidden="true"> →</span></a></div></div></section>\n'
        "      <!-- perf-compare:end -->\n      "
    )


def card_from(template_cards, ui, c, i):
    card = template_cards[ui]
    card = re.sub(r'style="--i: \d+"', f'style="--i: {i}"', card, count=1)
    card = re.sub(r'(<span class="rwsg-st f-m"><i></i>[^<]*<em>)[^<]*(</em>)', lambda m: m.group(1) + e(c["name"]) + m.group(2), card)
    card = re.sub(r'(<span class="rwsg-no f-m">)\d+(</span>)', lambda m: f"{m.group(1)}{i + 1:02d}{m.group(2)}", card)
    if ui == "ads" and c.get("ad"):
        card = re.sub(r'(<div class="rwsg-ad"\s*><span class="rwsg-spon f-m"><i class="rwsg-av"></i>Sponsored</span\s*><b class="f-d">)[^<]*',
                      lambda m: m.group(1) + e(c["ad"][0]), card)
    a = card.index('<div class="rwsg-tx"')
    tx = card[a:]
    tx = sub1(r'(<div class="rwsg-tt"\s*><h2 class="f-d">)[^<]*(</h2><span class="rwsg-stat f-m"><i></i>)[^<]*',
              lambda m: m.group(1) + e(c["name"]) + m.group(2) + e(c["stat"]), tx)
    tx = sub1(r'(<p class="rwsg-short">)[^<]*', lambda m: m.group(1) + e(c["short"]), tx)
    tx = sub1(r'(<p class="rwsg-body">)[^<]*', lambda m: m.group(1) + e(c["body"]), tx)
    lis = "".join(f'<li style="--j: {j}">{CHECK}{e(t)}</li>' for j, t in enumerate(c["inc"]))
    tx = sub1(r'<ul class="rwsg-inc".*?</ul\s*>', f'<ul class="rwsg-inc">{lis}</ul>', tx)
    tx = sub1(r'(<p class="rwsg-pr f-m"><small>)[^<]*(</small><span>)[^<]*', lambda m: m.group(1) + e(c["price"][0]) + m.group(2) + e(c["price"][1]), tx)
    tx = sub1(r'aria-label="[^"]*"\s+(class="rw-btn rw-ghost"\s+data-cur="go"\s+data-mag="true"\s+)href="[^"]*"',
              lambda m: f'aria-label="{e(c["name"])} Explore" {m.group(1)}href="/{c["path"]}"', tx)
    return card[:a] + tx


def build_hub():
    s = read("services.html")
    path = HUB["path"]
    faqs_html = faqs_mod.section("Performance", HUB["faq_title"], HUB["faqs"], faqs_mod.side_card(read("pricing.html")))
    faqs_html = faqs_html.replace("(10) FAQ", "(06) FAQ").replace("service-faq:", "perf-faq:")

    graph = webpage(path, HUB["title"], HUB["desc"], [("Home", "/"), ("Performance marketing", HUB_URL)])
    graph.append({"@type": "Service", "name": "Performance marketing", "serviceType": "Performance marketing",
                  "url": ORIGIN + HUB_URL, "description": HUB["desc"], "provider": ORG, "areaServed": US,
                  "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Performance marketing channels",
                                      "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": c["name"],
                                                                                              "url": ORIGIN + "/" + c["path"]}} for c in CHANNELS]}})
    graph.append(faqs_mod.faq_schema(HUB["faqs"]))
    s = set_head(s, path, HUB["title"], HUB["desc"], graph)

    # styles and scripts: drop the funnel, add the section styles
    s = s.replace('    <link rel="stylesheet" href="/assets/css/sections/process.css?v=11" />\n',
                  '    <link rel="stylesheet" href="/assets/css/sections/perf.css?v=11" />\n')
    s = s.replace('    <script type="module" src="/assets/js/sections/process.js?v=11"></script>\n',
                  '    <script type="module" src="/assets/js/sections/perf.js?v=11"></script>\n')

    # hero
    s = s.replace('<i aria-hidden="true"></i>(02) Services</p', f'<i aria-hidden="true"></i>{e(HUB["eyebrow"])}</p', 1)
    h1_style = ("--fs: clamp(60px, 6.4vw, 104px); --fs-tab: clamp(52px, 7.4vw, 76px); --fs-ph: clamp(44px, 12.4vw, 60px); "
                "font-size: var(--fs); line-height: 0.93;")
    s = sub1(r'<h1\s+aria-label="[^"]*"\s+class="rw-hd rwph-h1 f-d".*?</h1', heading(HUB["h1"], "rw-hd rwph-h1 f-d", h1_style, "h1", accent=1)[:-1], s)
    s = sub1(r'(<p class="rwph-lead rv"[^>]*\s*>)[^<]*', lambda m: m.group(1) + e(HUB["lead"]), s)
    s = sub1(r'(<span class="rwph-qt">)', lambda m: m.group(1) + e(HUB["query"]), s)
    s = s.replace('aria-label="Search results for marketing agency near me"', f'aria-label="Search results for {e(HUB["query"])}"')
    s = s.replace("AiWorx · Digital marketing agency in New York", e(HUB["serp_us"]))
    meta = "".join(f"<li><span>{i:02d}</span>{e(c['name'])}</li>" for i, c in enumerate(CHANNELS, 1))
    s = sub1(r'(<div class="rw-wrap rwph-meta f-m rv"[^>]*\s*><ul\s*>).*?(</ul\s*>)', lambda m: m.group(1) + meta + m.group(2), s)

    # problem / what / process sections before the channel grid
    top, cmp = hub_sections()
    s = s.replace("<!-- ===== All channels ===== -->", top + "<!-- ===== Channels ===== -->", 1)

    # channel grid
    s = s.replace('<section class="rw rw-sec rwsg is-fin f-b"', '<section id="channels" class="rw rw-sec rwsg is-fin f-b"', 1)
    g = HUB["grid"]
    s = s.replace("(01) All channels", e(g["eyebrow"]), 1)
    s = sub1(r'<h2\s+aria-label="Pick one channel, or all six\."[^>]*>.*?</h2', heading(g["h2"], "rw-hd f-d", H2_STYLE)[:-1], s)
    s = sub1(r'(<div class="rwsg-hr rv"[^>]*\s*><p\s*>)[^<]*', lambda m: m.group(1) + e(g["intro"]), s)
    a = s.index('<div class="rwsg-grid"')
    b = s.index("></section", a)
    grid = s[a:b]
    cards = re.findall(r'<article class="rwsg-card.*?</article\s*>', grid, re.S)
    by_ui = {re.search(r'rwsg-ui rwsg-([a-z]+)', c).group(1): c for c in cards}
    new = "".join(card_from(by_ui, c["card_ui"], c, i) for i, c in enumerate(CHANNELS))
    first, last = grid.index(cards[0]), grid.rindex(cards[-1]) + len(cards[-1])
    s = s[:a] + grid[:first] + new + grid[last:] + s[b:]

    # funnel → comparison; FAQ
    a = s.index("<!-- ===== (04) How we work")
    b = s.index("<!-- ===== (09) FAQ ===== -->")
    s = s[:a] + cmp + "<!-- ===== (06) FAQ ===== -->" + s[b + len("<!-- ===== (09) FAQ ===== -->"):]
    a = s.index('<section id="faq"')
    end = "></section\n      >"
    b = s.index(end, a) + len(end)
    s = s[:a] + faqs_html.split("\n", 1)[1].rsplit("\n      <!-- perf-faq:end -->", 1)[0].strip() + s[b:]

    s = s.replace("<i aria-hidden=\"true\"></i>(11) Free audit</p", "<i aria-hidden=\"true\"></i>(07) Free audit</p", 1)
    s = patch_nav(s, current=True)
    write(path + ".html", s)
    print("built", path)


# ------------------------------------------------------------------ channel pages
def other_nav(cur):
    items = "".join(
        f'<li><a href="/{c["path"]}"><span class="f-m">{i:02d}</span><b class="f-d">{e(c["name"])}</b><i aria-hidden="true">{ARROW}</i></a></li>'
        for i, c in enumerate(CHANNELS, 1) if c is not cur)
    items += f'<li><a href="{HUB_URL}"><span class="f-m">All</span><b class="f-d">Performance marketing</b><i aria-hidden="true">{ARROW}</i></a></li>'
    return f'<nav aria-label="Other channels" class="rwsd-oth rv" style="--rvd: 300ms; --rvy: 16px"><p class="rwsd-ol f-m">Other channels</p><ul>{items}</ul></nav>'


def build_channel(c, n):
    s = read(c["template"])
    s = re.sub(r"<!-- service-faq:start -->.*?<!-- service-faq:end -->\n\s*", "", s, flags=re.S)
    url = ORIGIN + "/" + c["path"]
    graph = webpage(c["path"], c["title"], c["desc"], [("Home", "/"), ("Performance marketing", HUB_URL), (c["name"], "/" + c["path"])])
    svc = {"@type": "Service", "name": c["name"], "serviceType": c["service_type"], "url": url, "description": c["desc"],
           "provider": ORG, "areaServed": US, "isRelatedTo": {"@type": "Service", "name": "Performance marketing", "url": ORIGIN + HUB_URL}}
    offer = price_offer(c["price"], url)
    if offer:
        svc["offers"] = offer
    graph += [svc, faqs_mod.faq_schema(c["faqs"])]
    s = set_head(s, c["path"], c["title"], c["desc"], graph)
    css = '    <link rel="stylesheet" href="/assets/css/sections/service-detail.css?v=11" />\n'
    s = s.replace(css, css + '    <link rel="stylesheet" href="/assets/css/sections/perf.css?v=11" />\n', 1)

    s = sub1(r'<nav aria-label="Breadcrumb" class="rwsd-crumb([^"]*)"([^>]*)\s*><a href="/services">Services</a><i aria-hidden="true">/</i><span aria-current="page">[^<]*</span></nav',
             lambda m: f'<nav aria-label="Breadcrumb" class="rwsd-crumb{m.group(1)}"{m.group(2)}><a href="{HUB_URL}">Performance marketing</a>'
                       f'<i aria-hidden="true">/</i><span aria-current="page">{e(c["name"])}</span></nav', s)
    s = sub1(r'(<i aria-hidden="true"></i>)Service \d+(</p)', lambda m: f"{m.group(1)}Channel {n:02d}{m.group(2)}", s)
    h1_style = "--fs: clamp(72px, 8.2vw, 136px); --fs-ph: clamp(56px, 16vw, 76px); font-size: var(--fs); line-height: 0.9"
    s = sub1(r'<h1\s+aria-label="[^"]*"\s+class="rw-hd rwsd-h1 f-d".*?</h1', heading(c["h1"], "rw-hd rwsd-h1 f-d", h1_style, "h1", 100, accent=0)[:-1], s)
    s = sub1(r'(<p class="rwsd-lead f-d rv"[^>]*>)[^<]*', lambda m: m.group(1) + e(c["lead"]), s)
    s = sub1(r'(<p class="rwsd-body rv"[^>]*\s*>)[^<]*', lambda m: m.group(1) + e(c["body"]), s)
    s = sub1(r'(<p class="rwsd-pr f-m"><small>)[^<]*(</small><span>)[^<]*', lambda m: m.group(1) + e(c["price"][0]) + m.group(2) + e(c["price"][1]), s)
    s = sub1(r'(<span class="rwsd-stat f-m"><i></i>)[^<]*', lambda m: m.group(1) + e(c["stat"]), s)
    names = iter(c["steps"])
    s, k = re.subn(r'(<span class="rwsd-st f-d">)[^<]*', lambda m: m.group(1) + e(next(names)), s)
    assert k == len(c["steps"]), f"{c['path']}: template has {k} steps"
    s = sub1(r'(<span class="rwsd-live f-m"><i></i>Live preview<em>)[^<]*', lambda m: m.group(1) + e(c["name"]), s)
    s = sub1(r'(<span class="rwsd-no f-m">)\d+ / \d+', lambda m: f"{m.group(1)}{n:02d} / {len(CHANNELS):02d}", s)
    s = sub1(r'(<span class="rwsd-ptoast is-on f-m"><b>✓</b><span>)[^<]*', lambda m: m.group(1) + e(c["steps"][-1]) + " · done", s)
    if c.get("ad"):
        s = sub1(r'(<span class="rwsd-spon f-m"><i class="rwsd-av"></i>Sponsored</span\s*><b class="f-d">)[^<]*', lambda m: m.group(1) + e(c["ad"][0]), s)
        s = sub1(r'(<span class="rwsd-adbtn f-m">)[^<]*', lambda m: m.group(1) + e(c["ad"][1]), s)
    if c.get("query"):
        q = c["query"]
        s = s.replace("<span>dentist near me</span>", f"<span>{e(q)}</span>")
        s = s.replace("Your brand · dentist near me", f"Your brand · {e(q)}")
        for old, new in (("citydentalcare.com", "vendorlist.co › agencies"), ("yelp.com › dentists", "reviewhub.io › top-10"),
                         ("smilecentre.co", "industryblog.net"), ("healthgrades.com", "buyersguide.com")):
            s = s.replace(f">{old}<", f">{new}<")

    # proof band → links to the other channels (no client results are claimed for these pages)
    a = s.index('<div class="rwsd-band')
    b = s.index("></section>", a)
    band = (f'<div class="rwsd-band rw-dark" data-own-on id="results"><div class="rw-wrap"><header class="rwsd-bh"><div>'
            f'{eyebrow("More channels")}{heading("One plan, six channels.", "rw-hd f-d", H2_STYLE)}</div>'
            f'<p class="rv" style="--rvd: 280ms; --rvy: 12px">{e(c["name"])} works best as part of the wider plan. '
            f'See how the channels fit together on the <a href="{HUB_URL}">performance marketing</a> page.</p></header>'
            f'{other_nav(c)}</div></div\n      ')
    s = s[:a] + band + s[b:]

    faqs_html = faqs_mod.section(c["name"], f'{c["name"]} questions, answered.', c["faqs"], faqs_mod.side_card(read("pricing.html")))
    s = s.replace("<!-- ===== (11) Free audit ===== -->", faqs_html.replace("service-faq:", "perf-faq:") + "<!-- ===== (11) Free audit ===== -->", 1)
    s = s.replace(">See the results<", ">Other channels<").replace('aria-label="See the results"', 'aria-label="Other channels"')
    s = patch_nav(s, current=True)
    write(c["path"] + ".html", s)
    print("built", c["path"])


def main():
    build_hub()
    for n, c in enumerate(CHANNELS, 1):
        build_channel(c, n)
    skip = {HUB["path"] + ".html"} | {c["path"] + ".html" for c in CHANNELS}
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
