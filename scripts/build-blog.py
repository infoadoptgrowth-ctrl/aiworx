"""Long-form blog posts: rewrites the article body of each post from scripts/blog_content.py, creates new posts from a
template post, lists them on /blog, updates read times everywhere, and adds FAQPage + dateModified + wordCount to the
JSON-LD. Safe to re-run.  Run: python3 scripts/build-blog.py"""
import datetime, html, json, math, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from blog_content import POSTS, NEW_POSTS  # noqa: E402

ORIGIN = "https://aiworxllc.com"
TEMPLATE = "blog-local-seo-2026.html"
e = lambda t: html.escape(t, quote=True)  # noqa: E731


def read(p):
    return open(os.path.join(ROOT, p), encoding="utf-8").read()


def write(p, s):
    open(os.path.join(ROOT, p), "w", encoding="utf-8").write(s)


def blocks(bs):
    out = []
    for kind, v in bs:
        if kind == "p":
            out.append(f"<p>{v}</p\n                >")
        elif kind in ("h2", "h3"):
            out.append(f'<{kind} class="f-d7">{e(v)}</{kind}\n                >')
        elif kind in ("ul", "ol"):
            lis = "".join(f"<li>{x}</li\n                  >" for x in v)
            out.append(f"<{kind}\n                  >{lis}</{kind}\n                >")
        elif kind == "quote":
            out.append(f'<blockquote class="f-d7">{e(v)}</blockquote\n                >')
    return "".join(out)


def part_a(p):
    keys = "".join(f"<li>{e(t)}</li\n                    >" for t in p["takeaways"])
    return (f'<div class="po-ans"><p class="po-ans-k f-m">Short answer</p><p>{e(p["short"])}</p></div\n                >'
            f'<div class="po-key"><p class="po-ans-k f-m">Key takeaways</p><ul\n                    >{keys}</ul></div\n                >'
            + blocks(p["a"]))


def part_b(p):
    qa = "".join(f'<div class="po-qa"><h3 class="f-d7">{e(q)}</h3><p>{e(a)}</p></div\n                  >' for q, a in p["faq"])
    return blocks(p["b"]) + f'<h2 class="f-d7">Quick answers</h2\n                ><div class="po-faq"\n                  >{qa}</div\n                >'


def words(*parts):
    return len(re.sub(r"<[^>]+>", " ", " ".join(parts)).split())


def nice(d):
    return datetime.date.fromisoformat(d).strftime("%b %-d, %Y")


def set_body(s, p):
    a, b = part_a(p), part_b(p)
    if s.count('class="rw-md"') == 1 and "<!--po-b-->" not in s:  # posts with the CTA last get a second block after it
        i = s.index("</aside", s.index('class="rwpo-cta"'))
        j = s.index(">", i) + 1
        s = s[:j] + '<div class="rw-md"\n                ></div\n              >' + s[j:]
    if "<!--po-a-->" not in s:  # first run: the original blocks have no nested divs, so mark them
        ms = list(re.finditer(r'(<div class="rw-md"\s*>)(.*?)(</div\s*>)', s, re.S))
        assert len(ms) >= 2, "article blocks not found"
        for m, k in reversed(list(zip(ms[:2], ("a", "b")))):
            s = s[: m.start(2)] + f"<!--po-{k}--><!--/po-{k}-->" + s[m.end(2):]
    for k, inner in (("a", a), ("b", b)):
        s = re.sub(rf"<!--po-{k}-->.*?<!--/po-{k}-->", lambda _: f"<!--po-{k}-->{inner}<!--/po-{k}-->", s, count=1, flags=re.S)
    return s, words(a, b)


def set_schema(s, slug, p, wc, extra=None):
    def sub(m):
        data = json.loads(m.group(2))
        g = data.get("@graph", [])
        g = [n for n in g if n.get("@type") != "FAQPage"]
        for n in g:
            if n.get("@type") == "BlogPosting":
                n["dateModified"] = p["updated"] if "updated" in p else p["date"]
                n["wordCount"] = wc
                if extra:
                    n.update(extra)
        g.append({"@type": "FAQPage", "@id": f"{ORIGIN}/{slug}#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]})
        data["@graph"] = g
        body = json.dumps(data, indent=2, ensure_ascii=False)
        return m.group(1) + "\n" + "\n".join("      " + l for l in body.splitlines()) + "\n    " + m.group(3)
    return re.sub(r'(<script type="application/ld\+json" data-seo>)(.*?)(</script>)', sub, s, count=1, flags=re.S)


def set_updated(s, d):
    s = re.sub(r'<span class="rwpo-upd">[^<]*</span>', "", s)
    return re.sub(r'(<span class="rwpo-read">[^<]*</span>)', rf'\1<span class="rwpo-upd">Updated {nice(d)}</span>', s, count=1)


def img_tag(name, sizes, lazy=True, w=1672, h=941):
    v = f"/assets/img/{name}"
    return (f'<img alt="" decoding="async" draggable="false" loading="{"lazy" if lazy else "eager"}" src="{v}.webp" '
            f'srcset="{v}-640.webp 640w, {v}-1024.webp 1024w, {v}-1280.webp 1280w, {v}.webp {w}w" sizes="{sizes}" '
            f'width="{w}" height="{h}" />')


def hd_words(text, base=120, step=36):
    return "".join(f'<span class="rw-hd-w"><span class="rw-hd-i" style="transition-delay: {base + step * i}ms; '
                   f'--pd: {base + 500 + step * i}ms">{e(w)}</span> </span\n                >' for i, w in enumerate(text.split()))


def card_info(slug):
    """kicker, read text, title, lead, image html of an existing post (from its own page)."""
    s = read(slug + ".html")
    kick = re.search(r'rwpo-kick"><i aria-hidden="true"></i>([^<]*)', s).group(1)
    rt = re.search(r'rwpo-read">([^<]*)', s).group(1)
    title = re.search(r'<h1\s+aria-label="([^"]*)"', s).group(1)
    lead = re.search(r'class="rwpo-lead[^"]*"[^>]*\n?\s*>([^<]*)</p', s).group(1).strip()
    img = re.search(r'<div class="rwpo-cov.*?(<img.*?/>)', s, re.S).group(1)
    date = re.search(r'rwpo-kick">.*?</span><span>([^<]*)</span>', s, re.S).group(1)
    return kick, rt, html.unescape(title), lead, img, date


def related_cards(slugs):
    out = []
    for sl in slugs:
        kick, rt, title, _, img, _ = card_info(sl)
        img = re.sub(r'loading="eager"', 'loading="lazy"', img)
        img = re.sub(r'sizes="[^"]*"', 'sizes="(max-width: 809px) 90vw, 29vw"', img)
        img = re.sub(r'\sstyle="[^"]*"', "", img)
        out.append(f'<a class="rwpo-card" href="/{sl}"\n                ><span class="rwpo-mc"\n                  >{img}</span\n'
                   f'                ><span class="rwpo-mm f-m"><span class="rwpo-mk">{e(kick)}</span><span class="rwpo-mr">{rt}</span></span\n'
                   f'                ><h3 class="rwpo-mt f-d7"><span>{e(title)}</span></h3></a\n              >')
    return "".join(out)


def build_new(slug, p):
    s = read(TEMPLATE)
    url = f"{ORIGIN}/{slug}"
    old_title = re.search(r"<title>(.*?)</title>", s).group(1)
    old_h = re.search(r'<h1\s+aria-label="([^"]*)"', s).group(1)
    old_desc = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    s = s.replace(old_title, e(p["title"]))
    s = s.replace(old_desc, e(p["desc"]))
    s = s.replace(f"{ORIGIN}/{TEMPLATE[:-5]}", url)
    s = s.replace(f'"name": "{old_h}"', f'"name": "{p["h1"]}"').replace(f'"headline": "{old_h}"', f'"headline": "{p["h1"]}"')
    s = s.replace('"datePublished": "2026-09-18"', f'"datePublished": "{p["date"]}"')
    s = s.replace('"image": "https://aiworxllc.com/assets/img/og-cover.jpg"', f'"image": "{ORIGIN}/assets/img/{p["img"]}.webp"', 1)
    # heading
    s = re.sub(r'(<h1\s+aria-label=")[^"]*(".*?<span aria-hidden="true" class="rw-hd-l"\s*>).*?(</span\s*>\s*</h1)',
               lambda m: m.group(1) + e(p["h1"]) + m.group(2) + hd_words(p["h1"]) + m.group(3), s, count=1, flags=re.S)
    s = re.sub(r'(rwpo-kick"><i aria-hidden="true"></i>)[^<]*(</span><span>)[^<]*', rf'\g<1>{e(p["kicker"])}\g<2>{nice(p["date"])}', s, count=1)
    s = re.sub(r'(class="rwpo-lead[^"]*"[^>]*\n?\s*>)[^<]*', lambda m: m.group(1) + e(p["lead"]), s, count=1)
    s = re.sub(r'(<div class="rwpo-cov.*?)<img.*?/>', lambda m: m.group(1) + img_tag(p["img"], "(max-width: 809px) 90vw, 91vw", lazy=False)
               .replace(' />', ' style="object-position: 50% 50%" />'), s, count=1, flags=re.S)
    s = s.replace("text=Local%20SEO%20in%202026%3A%20what%20still%20moves%20the%20map%20pack", "text=" + re.sub(r"[^A-Za-z0-9]", lambda m: "%%%02X" % ord(m.group(0)), p["h1"]))
    s = re.sub(r'(<div class="rwpo-mg rwpo-n3"\s*>).*?(</div\s*>\s*</div\s*>\s*</div\s*>\s*</section)',
               lambda m: m.group(1) + related_cards(p["related"]) + m.group(2), s, count=1, flags=re.S)
    return s


def blog_card(slug, p, col):
    v = f"/assets/img/{p['img']}"
    return (f'<a class="rwbl-card rv" data-col="{col}" href="/{slug}" style="--rvd: 120ms; --rvy: 26px"\n'
            f'              ><div class="rwbl-cov"\n                ><span class="rwbl-img"\n                  >'
            f'{img_tag(p["img"], "(max-width: 809px) 90vw, 29vw")}</span\n'
            f'                ><i aria-hidden="true" class="rwbl-ring"></i><i aria-hidden="true" class="rwbl-src"></i></div\n'
            f'              ><div class="rwbl-txt"\n                ><p class="rwbl-meta f-m"\n'
            f'                  ><span class="rwbl-kick">{e(p["blog_kick"])}</span><span>{nice(p["date"])}</span><span class="rwbl-read">0 min read</span></p\n'
            f'                ><h2 class="rwbl-t f-d7"><span>{e(p["h1"])}</span></h2\n'
            f'                ><p class="rwbl-ex">{e(p["lead"])}</p\n'
            f'                ><span aria-hidden="true" class="rwbl-go"\n                  ><svg aria-hidden="true" fill="none" height="16" '
            f'stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" viewbox="0 0 24 24" width="16">'
            f'<path d="M5 12h14M13 5l7 7-7 7"></path></svg></span></div></a\n            >')


def update_blog_index():
    s = read("blog.html")
    order = sorted(NEW_POSTS, key=lambda k: NEW_POSTS[k]["date"])  # newest last -> inserted first
    for slug in order:
        if f'href="/{slug}"' in s:
            continue
        i = s.index('<div aria-live="polite" class="rwbl-list"') + len('<div aria-live="polite" class="rwbl-list"')
        s = s[:i] + "\n            >" + blog_card(slug, NEW_POSTS[slug], 0) + s[i:]
    # the "Latest" flag goes on the first card (written the way the original markup has it)
    s = re.sub(r'\n\s*><span class="rwbl-flag f-m"><i aria-hidden="true"></i>Latest</span(?=>)', "", s)
    first = s.index('class="rwbl-card', s.index('class="rwbl-list"'))
    src = s.index('<i aria-hidden="true" class="rwbl-src"></i>', first) + len('<i aria-hidden="true" class="rwbl-src"></i')
    s = s[:src] + '\n                ><span class="rwbl-flag f-m"><i aria-hidden="true"></i>Latest</span' + s[src:]
    s = s.replace('class="rwbl-card is-feat rv"', 'class="rwbl-card rv"')
    first = s.index('class="rwbl-card', s.index('class="rwbl-list"'))
    s = s[:first] + 'class="rwbl-card is-feat rv"' + s[first + len('class="rwbl-card rv"'):]
    # topic chip counts
    kicks = re.findall(r'class="rwbl-kick">([^<]*)', s)
    s = re.sub(r'(rwbl-chip f-m" type="button"><i aria-hidden="true"></i>)([^<]*)<sup>\d+</sup>',
               lambda m: f"{m.group(1)}{m.group(2)}<sup>{kicks.count(m.group(2)) if m.group(2) != 'All' else len(kicks)}</sup>", s)
    write("blog.html", s)


def set_read_times(times):
    files = [f for f in os.listdir(ROOT) if f.endswith(".html")]
    for f in files:
        s = read(f)
        n = s
        for slug, rt in times.items():
            n = re.sub(rf'(href="/{slug}"(?:(?!href=).)*?)\d+ min read', rf"\g<1>{rt} min read", n, flags=re.S)
            if f == slug + ".html":
                n = re.sub(r'(rwpo-read">)\d+ min read', rf"\g<1>{rt} min read", n, count=1)
        if n != s:
            write(f, n)


def main():
    times = {}
    for slug, p in POSTS.items():
        s = read(slug + ".html")
        s, wc = set_body(s, p)
        s = set_schema(s, slug, p, wc)
        s = set_updated(s, p["updated"])
        write(slug + ".html", s)
        times[slug] = max(3, math.ceil(wc / 230))
    for slug, p in NEW_POSTS.items():
        s = build_new(slug, p)
        s, wc = set_body(s, p)
        s = set_schema(s, slug, dict(p, updated=p["date"]), wc,
                       extra={"articleSection": p["blog_kick"]})
        s = re.sub(r'<span class="rwpo-upd">[^<]*</span>', "", s)
        write(slug + ".html", s)
        times[slug] = max(3, math.ceil(wc / 230))
    update_blog_index()
    set_read_times(times)
    for k, v in times.items():
        print(f"{k}: {v} min read")
    subprocess.run(["node", os.path.join(ROOT, "scripts", "build-sitemap.mjs")], check=True)


if __name__ == "__main__":
    main()
