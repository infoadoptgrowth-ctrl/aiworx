#!/usr/bin/env python3
"""Builds the state pages (/digital-marketing-agency-<state>) and the /locations hub.

Content lives in scripts/state_content.py; the layout reuses the performance-page helpers.
Run:  python3 scripts/build-states.py
"""
import html, importlib.util, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

_spec = importlib.util.spec_from_file_location("bp", os.path.join(ROOT, "scripts", "build-performance.py"))
bp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bp)

from state_content import STATES, WORK_BY_STATE, SERVICES, HUB  # noqa: E402
from contractor_data import CONTRACTORS  # noqa: E402

e = html.escape
ORIGIN = bp.ORIGIN
WORK = {c["slug"]: c for c in CONTRACTORS}
DEFAULT_WORK = ["roofing", "hvac", "plumbing"]
ALL_STATES = ["Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado", "Connecticut", "Delaware", "Florida", "Georgia",
              "Hawaii", "Idaho", "Illinois", "Indiana", "Iowa", "Kansas", "Kentucky", "Louisiana", "Maine", "Maryland",
              "Massachusetts", "Michigan", "Minnesota", "Mississippi", "Missouri", "Montana", "Nebraska", "Nevada", "New Hampshire",
              "New Jersey", "New Mexico", "New York", "North Carolina", "North Dakota", "Ohio", "Oklahoma", "Oregon", "Pennsylvania",
              "Rhode Island", "South Carolina", "South Dakota", "Tennessee", "Texas", "Utah", "Vermont", "Virginia", "Washington",
              "West Virginia", "Wisconsin", "Wyoming"]


def state_path(st):
    return f"digital-marketing-agency-{st['slug']}"


def aside(st):
    rows = "".join(f"<li>{e(m)}</li>" for m in st["metros"])
    return (f'<div class="pm-sys"><p class="pm-sys-t f-d">{e(st["name"])} metros we target</p>'
            f'<ul class="pm-sys-l f-m">{rows}</ul></div>')


def work_cards(st):
    slugs = WORK_BY_STATE.get(st["slug"]) or DEFAULT_WORK
    here = st["slug"] in WORK_BY_STATE
    lis = ""
    for i, s in enumerate(slugs[:6]):
        c = WORK[s]
        lis += (f'<li class="pm-ch st-w rv" style="--rvd: {60 + 50 * i}ms; --rvy: 18px"><a href="/work/{c["url"]}">'
                f'<img alt="{e(c["industry"])} sample plan" decoding="async" height="941" loading="lazy" '
                f'src="/assets/img/work-{s}.webp" width="1672" />'
                f'<span class="pm-tag f-m">Sample plan · {e(c["chip"])}</span><h3 class="f-d">{e(c["title"])}</h3>'
                f'<p>{e(c["card"])}</p><span class="pm-more f-m">Read the plan<i aria-hidden="true">{bp.ICON_ARROW}</i></span></a></li>')
    head = {"eyebrow": "Sample plans",
            "h2": f"Plans set in {st['name']}." if here else "How a plan looks."}
    intro = ("Sample growth plans we wrote for local businesses in this state. They show our method; they are plans, not client results."
             if here else "Sample growth plans that show how we plan local marketing. They are plans, not client results.")
    return bp.sec("pm-oth", bp.head_block(head, intro_html=e(intro)) + f'<ul class="pm-cards pm-c3 pm-small">{lis}</ul>', sid="plans")


def services_block(st):
    lis = "".join(
        f'<li class="pm-ch rv" style="--rvd: {60 + 50 * i}ms; --rvy: 18px"><a href="{u}"><span class="pm-tag f-m">{e(p)}</span>'
        f'<h3 class="f-d">{e(n)}</h3><p>{e(d)}</p><span class="pm-more f-m">Explore<i aria-hidden="true">{bp.ICON_ARROW}</i></span></a></li>'
        for i, (n, u, p, d) in enumerate(SERVICES))
    head = {"eyebrow": "Services", "h2": f"What we do for {st['name']} businesses."}
    intro = (f'The same services and prices for every state. See all plans on the <a href="/pricing">pricing page</a>, '
             f'or how paid channels fit together on the <a href="/performance-marketing">performance marketing</a> page.')
    return bp.sec("pm-oth", bp.head_block(head, intro_html=intro) + f'<ul class="pm-cards pm-c3 pm-small">{lis}</ul>', sid="services")


def others_block(current):
    lis = "".join(
        f'<li><a class="f-m" href="/{state_path(o)}">{e(o["name"])}</a></li>' for o in STATES if o is not current)
    return (f'<nav aria-label="Other states" class="st-other rv"><p class="f-m">Other states</p><ul>{lis}'
            f'<li><a class="f-m" href="/locations">All locations</a></li></ul></nav>')


def build_state(st):
    path = state_path(st)
    name = st["name"]
    title = f"Digital Marketing Agency in {name} | AiWorx LLC"
    desc = (f"AiWorx LLC helps {name} businesses get more calls and customers with SEO, Google Ads, Meta ads, social media "
            f"and web design, targeted to {st['metros'][0]}, {st['metros'][1]} and the rest of {name}.")
    us_faq = ("How much does digital marketing cost in " + name + "?",
              "The same as everywhere we work: plans start at $249 a month, month to month with 30 days notice. "
              "Ad spend is paid directly to Google or Meta and is set by you. See the <a href=\"/pricing\">pricing page</a>.")
    faqs = st["faqs"] + [us_faq]
    url = ORIGIN + "/" + path
    graph = bp.webpage(path, title, desc, [("Home", "/"), ("Locations", "/locations"), (name, "/" + path)])
    graph.append({"@type": "Service", "name": f"Digital marketing for {name} businesses", "serviceType": "Digital marketing",
                  "url": url, "description": desc, "provider": bp.ORG,
                  "areaServed": {"@type": "State", "name": name, "containedInPlace": bp.US}})
    graph.append(bp.faqs_mod.faq_schema(faqs))

    s = bp.read("services.html")
    s = bp.set_head(s, path, title, desc, graph)

    crumb = (f'<nav aria-label="Breadcrumb" class="pm-crumb f-m rv"><a href="/">Home</a><i aria-hidden="true">/</i>'
             f'<a href="/locations">Locations</a><i aria-hidden="true">/</i><span aria-current="page">{e(name)}</span></nav>')
    facts = "".join(f"<li>{e(f)}</li>" for f in (st["tz"], "Remote team: video call, phone and email",
                                                    "Month to month · 30 days notice", "Free audit"))
    below = f'<ul class="pm-facts f-m rv" style="--rvd: 420ms; --rvy: 10px">{facts}</ul>'
    out = bp.hero(f"{name} · {st['abbr']}", f"Digital marketing agency for {name} businesses", 2, st["lead"],
                  ("Get a free audit", "#audit"), ("Our services", "#services"), aside(st), below
                  ).replace('<div class="pm-hero-t">', '<div class="pm-hero-t">' + crumb, 1)

    jump = [("market", f"Marketing in {name}"), ("seasons", "Seasons"), ("services", "Services"), ("plans", "Sample plans"),
            ("faq", "FAQs"), ("audit", "Free audit")]
    links = "".join(f'<li><a href="#{a}">{e(t)}</a></li>' for a, t in jump)
    out += (f'      <nav aria-label="On this page" class="rw pm-jump f-b"><div class="rw-wrap"><span class="f-m">On this page</span>'
            f'<ul class="f-m">{links}</ul></div></nav>\n')

    mk = {"eyebrow": f"Marketing in {name}", "h2": f"What makes {name} different."}
    out += bp.sec("pm-prob", bp.head_block(mk, center=True, intro_html=e(
        f"Every state has its own buyers, seasons and rules. These are the things we plan around for {name} businesses.")) +
        bp.cards(st["notes"], cols=2), sid="market", tone="wt")

    sz = "".join(f'<li class="pm-card rv" style="--rvd: {100 + 60 * i}ms; --rvy: 20px"><span class="pm-tag f-m">{e(t)}</span>'
                 f'<p>{e(d)}</p></li>' for i, (t, d) in enumerate(st["seasons"]))
    out += bp.sec("st-sea", bp.head_block({"eyebrow": "Seasons", "h2": f"When {name} buyers search."}, intro_html=e(
        "We move budget to match these peaks, so you spend most when demand is highest.")) +
        f'<ul class="pm-cards st-c4">{sz}</ul>', sid="seasons")

    out += services_block(st)
    out += work_cards(st)
    out += bp.sec("pm-faq", bp.head_block({"eyebrow": "FAQs", "h2": f"{name} marketing questions, answered."}, center=True) +
                  bp.faq_list(faqs) + others_block(st), sid="faq", tone="wt")

    s = bp.shell(s, out)
    s = bp.patch_nav(s, current=False)
    bp.write(path + ".html", s)
    print("built", path)


def build_hub():
    H = HUB
    path = H["path"]
    graph = bp.webpage(path, H["title"], H["desc"], [("Home", "/"), ("Locations", "/locations")], typ="CollectionPage")
    graph.append({"@type": "ItemList", "name": "AiWorx LLC state pages", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": f"Digital marketing in {st['name']}", "url": ORIGIN + "/" + state_path(st)}
        for i, st in enumerate(STATES)]})
    graph.append(bp.faqs_mod.faq_schema(H["faqs"]))
    s = bp.read("services.html")
    s = bp.set_head(s, path, H["title"], H["desc"], graph)

    crumb = ('<nav aria-label="Breadcrumb" class="pm-crumb f-m rv"><a href="/">Home</a><i aria-hidden="true">/</i>'
             '<span aria-current="page">Locations</span></nav>')
    rows = "".join(f'<li><a href="/{state_path(st)}">{e(st["name"])}</a></li>' for st in STATES[:6])
    side = f'<div class="pm-sys"><p class="pm-sys-t f-d">Largest markets</p><ul class="pm-sys-l f-m">{rows}</ul></div>'
    facts = "".join(f"<li>{e(f)}</li>" for f in ("All 50 states", "Remote team: video call, phone and email",
                                                    "Targeting by state, city or ZIP", "Free audit"))
    below = f'<ul class="pm-facts f-m rv" style="--rvd: 420ms; --rvy: 10px">{facts}</ul>'
    out = bp.hero(H["eyebrow"], H["h1"], 2, H["lead"], ("Get a free audit", "#audit"), ("See the states", "#states"), side, below
                  ).replace('<div class="pm-hero-t">', '<div class="pm-hero-t">' + crumb, 1)

    lis = "".join(
        f'<li class="pm-ch rv" style="--rvd: {60 + 40 * i}ms; --rvy: 18px"><a href="/{state_path(st)}">'
        f'<span class="pm-tag f-m">{e(st["abbr"])} · {e(st["tz"].split(" (")[0])}</span><h3 class="f-d">{e(st["name"])}</h3>'
        f'<p>{e(", ".join(st["metros"][:4]))}</p><span class="pm-more f-m">See {e(st["name"])}<i aria-hidden="true">{bp.ICON_ARROW}</i></span></a></li>'
        for i, st in enumerate(STATES))
    out += bp.sec("pm-oth", bp.head_block({"eyebrow": "States", "h2": "Marketing plans by state."}, intro_html=(
        "The largest US markets, each with notes on local buyers, seasons and rules. Not on the list? "
        "We work in every state; <a href=\"/contact\">tell us where you are</a>.")) +
        f'<ul class="pm-cards pm-c3 pm-small">{lis}</ul>', sid="states", tone="wt")
    names = {st["name"] for st in STATES}
    rest = [n for n in ALL_STATES if n not in names]
    lis2 = "".join(f'<li><span class="f-m">{e(n)}</span></li>' for n in rest)
    out += bp.sec("pm-oth", bp.head_block({"eyebrow": "All 50 states", "h2": "We also work with businesses in:"}, intro_html=(
        "Remote work means we can help a business anywhere in the US, with ads and SEO targeted to the exact cities and ZIP codes "
        "it serves. <a href=\"#audit\">Ask for a free audit</a> from any state.")) +
        f'<nav aria-label="Other states" class="st-other st-all rv"><ul>{lis2}</ul></nav>', sid="all-states")
    out += bp.sec("pm-faq", bp.head_block({"eyebrow": "FAQs", "h2": "Location questions, answered."}, center=True) +
                  bp.faq_list(H["faqs"]), sid="faq")
    s = bp.shell(s, out)
    s = bp.patch_nav(s, current=False)
    bp.write(path + ".html", s)
    print("built", path)


FOOT_RE = re.compile(r'(><a href="/work"><span>Work</span></a></li\n(\s*)><li\n\s*)(><a href="/careers">)')


def patch_footers():
    """Add a Locations link after Work in the footer's Company column on every page."""
    n = 0
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in ("node_modules", "assets", "scripts", "docs", "api") and not d.startswith(".")]
        for f in fn:
            if not f.endswith(".html"):
                continue
            p = os.path.join(dp, f)
            s = open(p, encoding="utf-8").read()
            if 'href="/locations"><span>Locations</span>' in s:
                continue
            t = FOOT_RE.sub(lambda m: m.group(1) + '><a href="/locations"><span>Locations</span></a></li\n'
                            + m.group(2) + "><li\n" + m.group(2) + "  " + m.group(3), s, count=1)
            if t != s:
                open(p, "w", encoding="utf-8").write(t)
                n += 1
    print("footers patched", n)


def main():
    for st in STATES:
        build_state(st)
    build_hub()
    patch_footers()
    subprocess.run(["node", os.path.join(ROOT, "scripts", "build-sitemap.mjs")], check=True)


if __name__ == "__main__":
    main()
