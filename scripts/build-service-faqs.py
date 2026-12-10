"""Adds a FAQ section (and matching FAQPage structured data) to each service page.

The section reuses the site's FAQ component (assets/css/sections/faq.css + assets/js/sections/faq.js), sits
between the service section and the free-audit call to action, and is written between
<!-- service-faq:start --> and <!-- service-faq:end -->, so the script can be re-run after editing the answers.
Answers only repeat facts already published on the site (prices, what is included, timelines, how ad spend works).
Run: python3 scripts/build-service-faqs.py"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FAQS = {
    "service-seo.html": ("SEO", "SEO questions, answered.", [
        ("What do your SEO services include?",
         "Every month you get a technical audit, a keyword map, four long-form articles, link building and a ranking report. Plans start at $250 a month, month to month."),
        ("How long does SEO take to work?",
         "SEO usually moves in 3 to 6 months. Technical fixes come first, then content and links build on them, and every monthly report shows where your rankings and organic visits stand."),
        ("Do you do local SEO for businesses that serve one city or region?",
         'Yes. For local businesses we build out the Google Business Profile, service-area pages, a steady review process and local links. Our guide <a href="/blog-local-seo-2026">Local SEO in 2026</a> explains what still moves the map pack.'),
        ("Can you guarantee a #1 ranking on Google?",
         "No, and you should be wary of anyone who does: nobody controls Google's rankings. We commit to the work, show it in every report and tell you plainly which searches are moving and which are not."),
        ("Can you work on our existing website?",
         'Yes. We fix technical issues and add content on the site you already have. If a rebuild would help more than fixes, we say so and point you to our <a href="/service-web-design">web design service</a>.'),
    ]),
    "service-social-media.html": ("Social media", "Social media questions, answered.", [
        ("What is included in social media management?",
         "Each month: 12 posts and 8 reels, a content calendar, replies to comments and messages, and a monthly report. Plans start at $200 a month, month to month."),
        ("Which platforms do you manage?",
         "Instagram, TikTok and LinkedIn. We pick the ones your customers actually use rather than posting everywhere."),
        ("Who creates the posts and reels?",
         "Our in-house team writes, shoots and edits. You approve everything before it goes live."),
        ("How fast does social media grow a business?",
         'Social grows month by month rather than overnight. Strong hooks matter most: our post on <a href="/blog-reels-that-sell">reels that sell</a> shows the three-second rule we use.'),
        ("Can you run social media ads as well?",
         'Yes. Paid campaigns on Meta (Facebook and Instagram) and TikTok are part of our <a href="/service-paid-ads">paid ads service</a>, and they work best alongside organic posts.'),
    ]),
    "service-paid-ads.html": ("Paid ads", "Paid ads questions, answered.", [
        ("What does PPC and paid ads management include?",
         "Account setup, creative testing, weekly optimization and a revenue dashboard that ties spend to sales. Management starts at $300 a month plus ad spend, month to month."),
        ("Is ad spend included in the price?",
         "No. Ad spend is paid straight to Google, Meta or TikTok from your own account, so you always own the account and the data."),
        ("Which ad platforms do you manage?",
         "Google Ads, Meta ads on Facebook and Instagram, and TikTok ads."),
        ("How soon will we see results from paid ads?",
         "Paid ads show results in the first two weeks. The first month is for learning what converts, and we scale what works from there."),
        ("How do you measure whether ads are working?",
         'By profit, not only return on ad spend. A high ROAS can still lose money, as we explain in <a href="/blog-roas-is-not-profit">ROAS is not profit</a>, so every report shows what the ads earned after costs.'),
    ]),
    "service-content.html": ("Content", "Content questions, answered.", [
        ("What does content marketing include?",
         "An editorial plan, four long-form articles and two email newsletters a month, plus short clips repurposed from them. Plans start at $150 a month, month to month."),
        ("How do you choose topics?",
         'We plan around what your customers search for and share, so each piece has a job. Our <a href="/blog-content-calendar">one-page content calendar</a> shows how we lay out a month.'),
        ("Who writes the content?",
         "Our in-house team writes, shoots and edits. You approve every piece before it is published."),
        ("Does content marketing help SEO?",
         'Yes. Articles are written against the keyword map, which is why content and <a href="/service-seo">SEO</a> work best planned together.'),
        ("Can you reuse content we already have?",
         "Yes. Repurposing is part of the plan: one article can become a newsletter, several social posts and short video clips."),
    ]),
    "service-web-design.html": ("Web design", "Web design questions, answered.", [
        ("What is included in a website project?",
         "Wireframes, design and build, CMS setup so you can edit pages yourself, and speed and SEO basics. Projects start at $500, paid once."),
        ("Will the website work well on phones?",
         "Yes. Every page is designed for phones as well as desktops and built to load fast, because most visitors arrive on a phone."),
        ("Can you redesign our existing website?",
         "Yes. We start from what already brings you calls and leads, keep it, and fix what gets in the way."),
        ("Do you build landing pages for ads?",
         'Yes. Landing pages with one clear call to action convert far better than a home page. Read <a href="/blog-landing-pages">five landing page fixes</a> for what we change first.'),
        ("Will the new site be ready for SEO?",
         'Speed and SEO basics are part of every build. For ongoing rankings, pair the site with our <a href="/service-seo">SEO service</a>.'),
    ]),
    "service-branding.html": ("Branding", "Branding questions, answered.", [
        ("What does branding include?",
         "A brand workshop, logo and visual identity, brand guidelines and templates for social posts. Plans start at $350 a month."),
        ("How long does a brand project take?",
         "About two weeks from the workshop to launch."),
        ("Is branding just a logo?",
         "No. The logo is one part of an identity system: colors, type, imagery and the guidelines that keep every ad and post looking like the same company."),
        ("Can you refresh an existing brand instead of starting over?",
         "Yes. We keep what customers already recognize and modernize the rest."),
        ("How does branding help our other marketing?",
         'Consistent templates make <a href="/service-social-media">social posts</a> and <a href="/service-paid-ads">ads</a> faster to produce and easier to recognize.'),
    ]),
}

SPARK = ('<svg aria-hidden="true" class="rw-spark" viewbox="0 0 24 24"> <path d="M12 1.5C12.9 8 16 11.1 22.5 12 16 12.9 12.9 16 12 22.5 '
         '11.1 16 8 12.9 1.5 12 8 11.1 11.1 8 12 1.5Z"></path></svg>')
PLUS = '<span aria-hidden="true" class="rwfq-pl"><i></i><i></i></span>'


def heading(text):
    """Two-line animated heading in the site's rw-hd format; the last word is the lime accent."""
    words = text.split()
    first, last = words[:-1], words[-1]
    out, d = [], 120
    line1 = ""
    for w in first:
        line1 += f'<span class="rw-hd-w"><span class="rw-hd-i" style="transition-delay: {d}ms; --pd: {d + 500}ms">{html.escape(w)}</span> </span>'
        d += 55
    line2 = (f'<span class="rw-hd-w is-accw"><span class="rw-hd-i is-acc" style="transition-delay: {d}ms; --pd: {d + 500}ms">'
             f'<span class="rw-it">{html.escape(last)}{SPARK}</span></span> </span>')
    return (f'<h2 aria-label="{html.escape(text)}" class="rw-hd rwfq-h f-d7" style="font-size: clamp(40px, 4.6vw, 68px); line-height: 0.95">'
            f'<span aria-hidden="true" class="rw-hd-l">{line1}</span><span aria-hidden="true" class="rw-hd-l">{line2}</span></h2>')


def side_card(pricing):
    """The 'Still unsure?' card, copied from the pricing page so it stays identical."""
    i = pricing.index('<div class="rwfq-card')
    j = pricing.index('<div class="rwfq-list"', i)
    card = pricing[i:j]
    # the card closes inside rwfq-stick / rwfq-side; keep the card itself only
    card = card[: card.rindex("</p")] + "</p></div>"
    return card


def section(label, title, faqs, card):
    rows = []
    for n, (q, a) in enumerate(faqs, 1):
        on = n == 1
        rows.append(
            f'<div class="rwfq-row{" is-open" if on else ""} rv" style="--rvd: {140 + 60 * n}ms; --rvy: 18px">'
            f'<i aria-hidden="true" class="rwfq-dot"></i><h3 class="rwfq-q">'
            f'<button aria-controls="rwfq-a-s{n}" aria-expanded="{str(on).lower()}" type="button">'
            f'<span class="rwfq-no f-m">{n:02d}</span><span class="rwfq-qt f-d7">{html.escape(q)}</span>'
            f'<span class="rwfq-g f-m">{html.escape(label)}</span>{PLUS}</button></h3>'
            f'<div aria-hidden="{str(not on).lower()}" class="rwfq-a" id="rwfq-a-s{n}" role="region"><div><p>{a}</p></div></div></div>'
        )
    return (
        "<!-- service-faq:start -->\n"
        '      <section id="faq" class="rw rw-sec rwfq is-set f-b" style="width: 100%">'
        '<div class="rw-wrap rwfq-in"><div class="rwfq-side"><div class="rwfq-stick">'
        '<p class="rw-eb f-m" style="transition-delay: 0ms"><i aria-hidden="true"></i>(10) FAQ</p>'
        f"{heading(title)}{card}</div></div>"
        '<div class="rwfq-list"><i aria-hidden="true" class="rwfq-line"><b></b></i>' + "".join(rows) + "</div></div></section>\n"
        "      <!-- service-faq:end -->\n      "
    )


def faq_schema(faqs):
    def plain(a):
        return re.sub(r"<[^>]+>", "", a)
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faqs
        ],
    }


def main():
    pricing = open(os.path.join(ROOT, "pricing.html"), encoding="utf-8").read()
    card = side_card(pricing)
    for page, (label, title, faqs) in FAQS.items():
        path = os.path.join(ROOT, page)
        s = open(path, encoding="utf-8").read()
        s = re.sub(r"<!-- service-faq:start -->.*?<!-- service-faq:end -->\n\s*", "", s, flags=re.S)
        anchor = "<!-- ===== (11) Free audit ===== -->"
        assert anchor in s, page
        s = s.replace(anchor, section(label, title, faqs, card) + anchor, 1)
        css = '<link rel="stylesheet" href="/assets/css/sections/faq.css?v=11" />'
        if css not in s:
            s = s.replace('    <link rel="stylesheet" href="/assets/css/sections/cta.css?v=11" />',
                          "    " + css + '\n    <link rel="stylesheet" href="/assets/css/sections/cta.css?v=11" />', 1)
        js = '<script type="module" src="/assets/js/sections/faq.js?v=11"></script>'
        if js not in s:
            s = s.replace('    <script type="module" src="/assets/js/sections/cta.js?v=11"></script>',
                          "    " + js + '\n    <script type="module" src="/assets/js/sections/cta.js?v=11"></script>', 1)

        def ld(m):
            data = json.loads(m.group(2))
            graph = [g for g in data["@graph"] if g.get("@type") != "FAQPage"] + [faq_schema(faqs)]
            data["@graph"] = graph
            body = "\n".join("      " + l for l in json.dumps(data, indent=2, ensure_ascii=False).splitlines())
            return m.group(1) + "\n" + body + "\n    " + m.group(3)

        s = re.sub(r'(<script type="application/ld\+json" data-seo>)(.*?)(</script>)', ld, s, count=1, flags=re.S)
        open(path, "w", encoding="utf-8").write(s)
        print("FAQ added:", page)


if __name__ == "__main__":
    main()
