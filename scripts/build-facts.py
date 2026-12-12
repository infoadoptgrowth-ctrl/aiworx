"""Adds an "AiWorx at a glance" facts section and quick answers to /about (with FAQPage JSON-LD).
Only facts already published elsewhere on the site. Safe to re-run.  Run: python3 scripts/build-facts.py"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGIN = "https://aiworxllc.com"
e = lambda t: html.escape(t, quote=True)  # noqa: E731

FACTS = [
    ("Company", "AiWorx LLC (also written AIWORX), a digital marketing agency"),
    ("Website", '<a href="/">aiworxllc.com</a>'),
    ("Serves", "Businesses across the United States, with a focus on local and service-based businesses"),
    ("Services", '<a href="/service-seo">SEO</a>, <a href="/service-social-media">social media</a>, '
                 '<a href="/service-paid-ads">Google and Meta ads</a>, <a href="/service-content">content</a>, '
                 '<a href="/service-web-design">web design</a>, <a href="/service-branding">branding</a> and '
                 '<a href="/performance-marketing">performance marketing</a>, including '
                 '<a href="/performance-white-label">white-label Meta ads</a> for agencies'),
    ("Pricing", 'Plans at $249, $499 and $699 a month; single services from $150 a month '
                '(<a href="/pricing">see pricing</a>). Ad spend is paid to the platforms directly.'),
    ("Contracts", "Month to month, 30 days notice"),
    ("First step", 'A free 30-minute audit of your website, social media and ads (<a href="/contact">book it here</a>)'),
    ("Contact", '<a href="mailto:info@aiworxllc.com">info@aiworxllc.com</a> · <a href="tel:+13466814133">+1 (346) 681-4133</a>'),
]

QA = [
    ("What is AiWorx LLC?",
     "AiWorx LLC is a US digital marketing agency that runs SEO, social media, Google and Meta ads, content, web design and "
     "branding for businesses across the United States, with a focus on local and service-based businesses."),
    ("What does AiWorx cost?",
     "AiWorx plans cost $249, $499 or $699 a month, and single services start from $150 a month. Ad spend is paid directly to "
     "Google or Meta. Contracts run month to month with 30 days notice."),
    ("Does AiWorx offer white-label services for agencies?",
     "Yes. AiWorx runs white-label Meta (Facebook and Instagram) ads for agencies that serve US local and service businesses, "
     "with reports in the agency's own branding."),
    ("How do I start working with AiWorx?",
     "Book a free 30-minute audit on the contact page or email info@aiworxllc.com. AiWorx reviews your website, social media "
     "and ads and shows you the fastest wins before you decide."),
]

START, END = "      <!-- ===== AiWorx at a glance ===== -->\n", "      <!-- ===== /AiWorx at a glance ===== -->\n"


def section():
    dl = "".join(f'<div class="rwfx-r"><dt class="f-m">{e(k)}</dt><dd>{v}</dd></div>' for k, v in FACTS)
    qa = "".join(f'<div class="rwfx-q"><h3 class="f-d7">{e(q)}</h3><p>{e(a)}</p></div>' for q, a in QA)
    return (START + '      <section id="at-a-glance" class="rw rw-sec rwfx f-b" style="width: 100%"><div class="rw-wrap">'
            '<p class="rwfx-eb f-m"><i aria-hidden="true"></i>At a glance</p>'
            '<h2 class="rwfx-h f-d7">AiWorx LLC in <span>one minute</span></h2>'
            f'<div class="rwfx-g"><dl class="rwfx-dl">{dl}</dl><div class="rwfx-qa">{qa}</div></div></div></section>\n' + END)


def main():
    s = open(os.path.join(ROOT, "about.html"), encoding="utf-8").read()
    s = re.sub(re.escape(START) + ".*?" + re.escape(END), "", s, flags=re.S)
    mark = "      <!-- ===== (11) Free audit ===== -->"
    s = s.replace(mark, section() + mark, 1)
    if "/assets/css/sections/facts.css" not in s:
        s = s.replace('    <link rel="stylesheet" href="/assets/css/sections/cta.css?v=11" />\n',
                      '    <link rel="stylesheet" href="/assets/css/sections/facts.css?v=11" />\n'
                      '    <link rel="stylesheet" href="/assets/css/sections/cta.css?v=11" />\n', 1)

    def sub(m):
        data = json.loads(m.group(2))
        g = [n for n in data["@graph"] if n.get("@type") != "FAQPage"]
        g.append({"@type": "FAQPage", "@id": ORIGIN + "/about#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in QA]})
        data["@graph"] = g
        body = json.dumps(data, indent=2, ensure_ascii=False)
        return m.group(1) + "\n" + "\n".join("      " + l for l in body.splitlines()) + "\n    " + m.group(3)
    s = re.sub(r'(<script type="application/ld\+json" data-seo>)(.*?)(</script>)', sub, s, count=1, flags=re.S)
    open(os.path.join(ROOT, "about.html"), "w", encoding="utf-8").write(s)
    print("about.html: facts section + FAQPage")


if __name__ == "__main__":
    main()
