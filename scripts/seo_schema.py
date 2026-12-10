"""Shared structured data for the static pages (run: python3 scripts/seo_schema.py).

Rewrites the JSON-LD block (<script type="application/ld+json" data-seo>) of each page so that:
  - the home page carries the full Organization and WebSite entities (brand names, logo, contact, area served),
  - every Service entity names the area served and links back to the Organization,
  - every BlogPosting has an author, dateModified and language.
Only facts already published on the site are used. Safe to run more than once."""
import glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGIN = "https://aiworxllc.com"
ORG_ID = ORIGIN + "/#organization"
US = {"@type": "Country", "name": "United States"}

ORGANIZATION = {
    "@type": "Organization",
    "@id": ORG_ID,
    "name": "AiWorx LLC",
    "legalName": "AiWorx LLC",
    "alternateName": ["AiWorx", "AIWORX", "AI WORX", "AiWorx Digital Marketing"],
    "url": ORIGIN + "/",
    "logo": {"@type": "ImageObject", "url": ORIGIN + "/assets/img/aiworx-logo.png"},
    "image": ORIGIN + "/assets/img/og-cover.jpg",
    "email": "info@aiworxllc.com",
    "telephone": "+1-346-681-4133",
    "contactPoint": {
        "@type": "ContactPoint",
        "contactType": "sales",
        "telephone": "+1-346-681-4133",
        "email": "info@aiworxllc.com",
        "areaServed": "US",
        "availableLanguage": "English",
    },
    "areaServed": US,
    "knowsAbout": [
        "Digital marketing",
        "Search engine optimization",
        "Local SEO",
        "Social media marketing",
        "Pay-per-click advertising",
        "Google Ads",
        "Meta ads",
        "Content marketing",
        "Web design",
        "Branding",
    ],
    "sameAs": [
        "https://www.facebook.com/aiworxllc/",
        "https://www.instagram.com/aiworx.llc/",
        "https://www.linkedin.com/company/ai-worx-llc",
    ],
}
WEBSITE = {
    "@type": "WebSite",
    "@id": ORIGIN + "/#website",
    "url": ORIGIN + "/",
    "name": "AiWorx",
    "alternateName": ["AiWorx LLC", "AIWORX"],
    "inLanguage": "en-US",
    "publisher": {"@id": ORG_ID},
}


def fix(node, page):
    if isinstance(node, list):
        return [fix(x, page) for x in node]
    if not isinstance(node, dict):
        return node
    node = {k: fix(v, page) for k, v in node.items()}
    t = node.get("@type")
    if t == "Organization" and node.get("@id") == ORG_ID and page == "index.html":
        desc = node.get("description")
        node = dict(ORGANIZATION, **({"description": desc} if desc else {}))
    elif t == "WebSite" and node.get("@id") == ORIGIN + "/#website" and page == "index.html":
        node = dict(WEBSITE)
    elif t == "Service":
        node.setdefault("areaServed", US)
        node["provider"] = {"@id": ORG_ID, "@type": "Organization", "name": "AiWorx LLC", "url": ORIGIN + "/"}
        node.setdefault("brand", {"@id": ORG_ID})
    elif t == "BlogPosting":
        node.setdefault("dateModified", node.get("datePublished"))
        node.setdefault("inLanguage", "en-US")
        node["author"] = {"@type": "Organization", "@id": ORG_ID, "name": "AiWorx LLC", "url": ORIGIN + "/about"}
    return node


def main():
    files = glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "work", "*.html"))
    for f in sorted(files):
        s = open(f, encoding="utf-8").read()
        page = os.path.relpath(f, ROOT)

        def sub(m):
            data = fix(json.loads(m.group(2)), page)
            body = json.dumps(data, indent=2, ensure_ascii=False)
            body = "\n".join("      " + line for line in body.splitlines())
            return m.group(1) + "\n" + body + "\n    " + m.group(3)

        n = re.sub(r'(<script type="application/ld\+json" data-seo>)(.*?)(</script>)', sub, s, flags=re.S)
        if n != s:
            open(f, "w", encoding="utf-8").write(n)
            print("schema updated:", page)


if __name__ == "__main__":
    main()
