# AiWorx LLC: SEO audit and implementation report

Date: 10 December 2026 · Site: https://aiworxllc.com · Branch: `main` (Vercel production)

Companion files: `docs/seo/keyword-map.csv` (keyword research and mapping) and `docs/seo/content-calendar.md` (90-day plan).
`SEO-REPORT.md` and `docs/` are listed in `.vercelignore`, so they are not published on the website.

Honest limits of this work:
- The live domain (aiworxllc.com) and Google services cannot be reached from the build environment. Everything was tested in the code and on a local server that mirrors the Vercel config (`npm run dev`). Live checks are listed in section 9.
- No paid keyword tool was available. Volumes and difficulty in the keyword map are estimated tiers, not measured numbers.
- Nothing here guarantees rankings, AI Overview placement or indexing speed.

## 1. Stack and baseline

- Plain HTML, CSS and ES modules; no framework, no CMS, no build step. One Vercel serverless function (`api/contact.js`) sends form emails.
- Hosting: Vercel, `cleanUrls: true`, `trailingSlash: false`. 42 HTML pages (41 indexable plus `404.html`).
- Generated pages: `scripts/build-contractors.py` writes the 12 contractor sample pages under `/work/` and the matching blocks on other pages.
- An earlier SEO pass (26 November 2026) had already fixed clean URLs, absolute canonicals, robots.txt, a sitemap, JSON-LD on every page, Open Graph/Twitter tags, image dimensions, `srcset`, lazy loading and the 404 page. This audit started from that state.

Baseline crawl (all 42 pages, before this work):

| Check | Result |
| --- | --- |
| Status / crawlability | All internal links resolve; no broken internal links; no redirect chains inside the site |
| robots.txt | Allows everything except `/api/`; lists the sitemap. Correct |
| Sitemap | 41 URLs, all canonical and indexable, but every `lastmod` frozen at 2026-11-26 and maintained by hand |
| Canonicals | Self-referencing absolute canonical on all 41 indexable pages; `404` is `noindex` with no canonical. Correct |
| Titles / descriptions | Unique on every page; no duplicates |
| H1 | Exactly one per page. Home H1 read as "Get seen **bythe** right crowd" to text extractors (missing space). Service H1s are a single word ("SEO", "Paid ads") |
| Images | Every `<img>` has `alt`, `width` and `height` |
| Structured data | Valid JSON-LD everywhere; Organization only had name, logo, contact and social links; no `areaServed`; Service had no area; BlogPosting had no `dateModified` |
| Brand naming | Three spellings: "AiWorx", "AiWorx LLC" and "AI WORX" (12 contractor pages) |
| www vs apex | No host redirect in the repo; depends on the Vercel domain settings |
| Service pages | About 500 words each including navigation; no FAQs; no links to blog posts |
| Blog | 6 posts, roughly 100 to 250 words of body text each (thin); no in-text links to services |
| Layout shift (mobile) | CLS 0.42 on service pages, 0.22 on blog posts |

## 2. Issues found, by severity

| # | Severity | Issue | Status |
| --- | --- | --- | --- |
| 1 | High | Mobile layout shift on first paint (CLS 0.35–0.42 on service pages, 0.21–0.22 on posts): phone classes were added by JavaScript after the page was painted | Fixed |
| 2 | High | Unverified trust claims on the site (see section 8) | Needs owner decision |
| 3 | High | Footer and header show "New York" as the location while the phone number is a Houston (346) number, and no address is published | Needs owner decision |
| 4 | Medium | Thin service pages and thin blog posts | Service pages expanded with FAQs; posts need rewriting (calendar) |
| 5 | Medium | Brand spelled three ways; Organization schema missing alternate names, area served and contact point | Fixed |
| 6 | Medium | Titles did not target US commercial searches ("agency", "USA", "PPC", "Meta ads") | Fixed |
| 7 | Medium | Sitemap `lastmod` hand-maintained and stale | Fixed (generated from git) |
| 8 | Medium | No www → apex redirect in the code | Fixed in `vercel.json` (verify live) |
| 9 | Medium | Slow mobile LCP (4–8 s in lab runs) from the first-visit loader animation and render-blocking Google Fonts | Partly addressed; needs a design decision (section 6) |
| 10 | Low | Home H1 text read as "bythe" | Fixed |
| 11 | Low | Blog posts not linked to their service pages in the body; services not linking to posts | Fixed |
| 12 | Low | Service H1s are one word | Left as designed; titles, FAQ headings and schema carry the keywords |
| 13 | Low | Case studies `work-*` use only `WebPage` schema | Left; adding Article/Review markup to unverified results would be misleading |

## 3. What was implemented

### Phase 1 – Technical
- `vercel.json`: permanent redirect from `www.aiworxllc.com/*` to `aiworxllc.com/*`, and `/index` to `/`. Existing `/team-*` redirect kept.
- `scripts/build-sitemap.mjs` (`npm run sitemap`): builds `sitemap.xml` from every page that has a self-referencing canonical and no `noindex`; `lastmod` is the page's last git commit date. `scripts/build-contractors.py` now calls it, so generated pages are always listed.
- robots.txt, canonicals and the 404 page were already correct and were left as they are.

### Phase 2 – On-page and brand
- New titles and descriptions (section 4) for the home page, services hub and all six service pages, kept under 60/160 characters, and updated in `og:`, `twitter:` and JSON-LD at the same time.
- One brand spelling: "AI WORX" replaced with "AiWorx" on the 12 contractor pages (in the generator, so it stays fixed); footer copyright now reads "© AiWorx LLC" on every page.
- Home H1 whitespace fixed ("Get seen by the right crowd."). The hero sentence now starts "AiWorx LLC is a digital marketing agency for businesses across the US", so the page states who the company is and where it works.
- Each service page has a new FAQ section with five questions (`scripts/build-service-faqs.py`), using the site's existing FAQ component and design. Answers only repeat facts already published on the site: prices, what is included, timelines, how ad spend works. They also link to related services and posts.
- Each blog post now ends with one sentence linking to its service page (and, for paid ads, the Fitloop case study).
- `llms.txt` added: a plain summary of the company, services, prices and key pages. It is a convenience for AI tools, not a ranking factor.

### Phase 3 – Performance
- Inline script on every page sets the phone/tablet layout classes before first paint, and on service pages places the live preview where `service-detail.js` would move it. `core.js` still handles resizing.
- No images, fonts or animations were removed.

### Phase 4 – Structured data (`scripts/seo_schema.py`)
- Organization (home): `legalName`, `alternateName` (AiWorx, AIWORX, AI WORX, AiWorx Digital Marketing), logo as `ImageObject`, `contactPoint`, `areaServed: United States`, `knowsAbout`, `sameAs` (Facebook, Instagram, LinkedIn).
- WebSite (home): `name: AiWorx`, `alternateName: AiWorx LLC, AIWORX`, which helps Google show the right site name for brand searches.
- Service (6 pages): `areaServed: United States`, provider linked to the Organization `@id`, prices from the page.
- FAQPage (6 service pages): matches the visible FAQ text exactly.
- BlogPosting (6 posts): author linked to the Organization, `dateModified`, `inLanguage`.
- No `aggregateRating`, `Review`, `LocalBusiness` or address markup was added: there is no verified address and the ratings are unverified.

All JSON-LD blocks on all 42 pages parse as valid JSON (checked in the final crawl). Run Google's Rich Results Test and the Schema Markup Validator on the live URLs after deploy; they cannot be reached from here.

## 4. On-page summary (key pages)

| URL | Title | H1 | Primary keyword | Structured data |
| --- | --- | --- | --- | --- |
| / | AiWorx LLC \| USA Digital Marketing Agency: SEO, Social & Ads | Get seen by the right crowd. | AIWORX LLC, digital marketing agency USA | Organization, WebSite, WebPage, FAQPage |
| /services | Digital Marketing Services: SEO, Social, Ads & Web \| AiWorx | Six channels. One growth plan. | full service digital marketing agency | CollectionPage, BreadcrumbList, FAQPage |
| /service-seo | SEO Agency & SEO Services for US Businesses \| AiWorx | SEO | SEO agency USA | WebPage, BreadcrumbList, Service, FAQPage |
| /service-social-media | Social Media Marketing Agency & Management \| AiWorx | Social media | social media marketing agency | WebPage, BreadcrumbList, Service, FAQPage |
| /service-paid-ads | PPC Agency: Google Ads & Meta Ads Management \| AiWorx | Paid ads | PPC agency, Google Ads management | WebPage, BreadcrumbList, Service, FAQPage |
| /service-content | Content Marketing Agency: Articles, Video & Email \| AiWorx | Content | content marketing agency | WebPage, BreadcrumbList, Service, FAQPage |
| /service-web-design | Conversion-Focused Web Design Agency \| AiWorx | Web design | conversion focused web design | WebPage, BreadcrumbList, Service, FAQPage |
| /service-branding | Branding Agency: Logo & Brand Identity Design \| AiWorx | Branding | brand identity design | WebPage, BreadcrumbList, Service, FAQPage |
| /about | About AiWorx LLC \| Digital Marketing Agency in the USA | We put brands in front of people. | AiWorx LLC (brand) | AboutPage, BreadcrumbList |
| /pricing | Digital Marketing Pricing: Monthly Retainer Plans \| AiWorx | Simple monthly retainers. | digital marketing pricing | WebPage, BreadcrumbList, FAQPage |
| /contact | Contact AiWorx LLC \| Book a Free Digital Marketing Audit | Let's get you seen. | AiWorx contact | ContactPage, BreadcrumbList |
| /blog | Digital Marketing Blog: SEO, Social & Paid Ads Tips \| AiWorx | Ideas we test first. | digital marketing blog | CollectionPage, BreadcrumbList |
| /work | Marketing Case Studies & Client Results \| AiWorx | Results you can count. | marketing case studies | CollectionPage, BreadcrumbList |

The full keyword map, with intent, estimated volume tier, difficulty, priority and target URL for 42 keywords, is in `docs/seo/keyword-map.csv`. One primary topic per page; no two pages target the same primary keyword.

## 5. Internal linking

- Home → services hub, all 6 service pages, pricing, work, blog, about, contact (header, menu, footer and body).
- Service ↔ service: every service page links to the other five ("Other services").
- Service → blog (new, in the FAQ answers): SEO → Local SEO 2026; Social → Reels that sell; Paid ads → ROAS is not profit; Content → Content calendar; Web design → Landing page fixes.
- Service → related service (new, in FAQ answers): SEO → Web design; Social → Paid ads; Content → SEO; Web design → SEO; Branding → Social, Paid ads.
- Blog → service (new, end of each post): Local SEO → SEO; ROAS → Paid ads + Fitloop case study; Reels → Social; Content calendar → Content; Landing pages → Web design; Agency or in-house → Services + Pricing.
- Case studies → service pages through the "Proof" blocks; contractor sample plans ↔ relevant service pages (generated).
- Every indexable page is reachable within 2 clicks of the home page; no orphan pages.

## 6. Performance (lab measurements)

Lighthouse 12, mobile emulation, local server (no CDN or compression, so absolute numbers are worse than production; compare before vs after only):

| Page | Performance | CLS | LCP | SEO score |
| --- | --- | --- | --- | --- |
| /service-seo | 61 → 78 | 0.348 → 0.003 | 4.4 s → 4.4 s | 100 → 100 |
| /blog-local-seo-2026 | 66 → 76 | 0.207 → 0.002 | 4.9 s → 4.9 s | 100 → 100 |
| / (home) | 60 → 56* | 0.001 → 0.001 | 7.9 s → 7.7 s | 100 → 100 |

\* Within run-to-run noise (total blocking time varied 180–340 ms between identical runs).

Layout shift measured in a 412 px phone viewport across 10 more pages after the fix: all between 0.001 and 0.035 (target ≤ 0.1).

What still limits LCP, and why it was not changed without approval:
1. The first-visit intro loader (counter animation) is the LCP element on most pages. Removing or shortening it would improve LCP noticeably but changes the brand experience. Decision needed.
2. Google Fonts CSS is render-blocking (about 0.8 s in lab). Self-hosting the three font families with `preload` would remove that request. It is safe but touches every page; recommended as the next step.
3. 22 separate CSS files load on the home page. Combining them needs a build step, which the project deliberately does not have.

INP could not be measured in lab conditions; total blocking time is 0–340 ms. Check field data in Search Console's Core Web Vitals report once traffic builds.

## 7. Location, Google Business Profile and E-E-A-T

- No physical address is published anywhere, and the site shows "New York" next to a Houston (346) phone number. No LocalBusiness markup, address or city pages were created.
- Recommendation: if AiWorx LLC has a real office or registered address where it meets clients, confirm it and I will add it consistently (footer, contact page, Organization schema). If the team works remotely, describe the service area as "serving businesses across the United States" and remove the "New York" label, or change it to the real time zone.
- Google Business Profile: only if the business has a verifiable address or serves customers at their locations. A service-area business can hide its address. Do not create a profile with a virtual office address; Google suspends those.
- E-E-A-T gaps: no named team members or authors, no founding year, no verified client logos or reviews. Adding a real founder/strategist profile with a photo and LinkedIn link, and author bylines on posts, is the strongest trust improvement available.

## 8. Claims that need the owner's confirmation

These are visible on the site and were not changed. Each one should be backed by evidence or reworded; I will make the change once you decide.

| Claim | Where | Question |
| --- | --- | --- |
| "140+ growing brands" | About page, meta description, About schema | Is the client count documented? |
| "4.9 · 126 client reviews" and ratings "Google 4.9 / Clutch 5.0 / G2 4.8" | Home page, About page and other pages | Do these profiles exist? If not, remove them; fake review counts break Google's spam policies and FTC rules |
| "38 specialists on the team" | Site-wide menu and About page | Team size |
| "#1 for 212 keywords", "6.2× return on ad spend", "48k average reel views", "+64% conversion rate", "3.4× more leads from blog", "2 weeks to launch" | Service page badges | Which client and period? |
| Six case studies with numbers (Northside Dental, Fitloop, Haven Realty, Kettlebrook Coffee, Lumen Skin, Orbit Legal) and testimonials | Home, Work, service pages | Are these real clients who agreed to be named? |
| "Now booking Q4 · 3 spots left", live counter "People reached for clients this month", "+318 profile visits", "48k video views" | Home hero | Are these live figures from real accounts? A counter that is not wired to data should be removed |
| "We reply within 2 hours" | Pricing, service FAQ cards, contact | Is this the actual policy? |
| "4-day summer weeks and profit share" | Careers | Current policy? |
| "New York" | Header menu, footer | See section 7 |

## 9. Manual steps and access needed

Google Search Console (owner, about 15 minutes):
1. Go to search.google.com/search-console, add a **Domain** property for `aiworxllc.com`.
2. Add the TXT record Google shows at your domain registrar (or in Vercel → Domains if Vercel manages DNS). Wait for verification.
3. Sitemaps → submit `https://aiworxllc.com/sitemap.xml`.
4. URL Inspection → request indexing for `/`, `/services` and the six service pages.
5. Check Pages (indexing) and Core Web Vitals weekly for the first month.
If you want me to read Search Console data, add a service account or share the property with an account this environment can use; I cannot log in to your Google account.

Google Analytics 4: create a GA4 property and web stream, then send me the Measurement ID (G-XXXXXXX). Adding the tag needs a cookie-consent decision first, because the site's cookie policy describes analytics cookies. Track `generate_lead` on contact and audit form success.

Bing Webmaster Tools: import the site from Search Console (one click) and submit the same sitemap.

Live checks after deploy (could not be done from here):
- `http://aiworxllc.com` and `https://www.aiworxllc.com/about` both 301/308 to `https://aiworxllc.com/about`.
- `https://aiworxllc.com/sitemap.xml` and `/robots.txt` return 200.
- Rich Results Test on `/`, `/service-seo`, `/blog-local-seo-2026`.
- SSL certificate valid for both apex and www (Vercel issues these automatically).

## 10. Competitors and off-page roadmap

Competitor notes come from general knowledge of the US agency market; their sites were not crawled in this session, and no backlink data was available.

| Agency | Positioning | Gap for AiWorx |
| --- | --- | --- |
| WebFX | Huge content library, pricing pages, proprietary tools | Cannot match volume; win on clear flat retainers and fast, senior contact |
| Thrive Internet Marketing Agency | Many service and city pages | Avoid thin city pages; build fewer, deeper service pages |
| Ignite Visibility | Enterprise SEO/PPC, thought leadership | Focus on small and home-service businesses instead |
| SmartSites | Small-business web design + PPC, reviews-led trust | Needs genuine reviews (see section 8) |
| Disruptive Advertising | PPC/Meta specialist, profit-focused messaging | AiWorx's "ROAS is not profit" angle competes directly; expand that post |
| LYFE Marketing | Social media for small businesses at low monthly prices | Compete with the reels/content angle and transparent pricing |
| Contractor-focused agencies (e.g. Scorpion, Hook Agency) | Home-service niche | AiWorx's 12 contractor sample plans are a real niche asset; add real results when available |

Off-page plan (nothing contacted or purchased; all needs your approval):
1. Brand profiles with identical name, URL, phone and description: Google Business Profile (if eligible), Bing Places, LinkedIn, Facebook, Instagram, Clutch, DesignRush, UpCity, GoodFirms, the BBB.
2. Ask real clients for reviews on Google and Clutch. Never buy or write reviews.
3. Publish one original data piece per quarter (for example, cost-per-lead benchmarks from your own anonymized accounts) and pitch it to marketing and small-business publications.
4. Guest articles on small-business and home-service trade sites, one per month, written by a named person.
5. Partnerships: web hosts, local chambers of commerce, trade associations for contractors.
Avoid paid links, private blog networks, link farms, automated directory blasts and fake reviews.

## 11. Files changed

Created:
- `scripts/build-sitemap.mjs`, `scripts/seo_schema.py`, `scripts/build-service-faqs.py`
- `llms.txt`
- `docs/seo/keyword-map.csv`, `docs/seo/content-calendar.md`

Modified:
- `vercel.json` (redirects), `package.json` (`npm run sitemap`), `.vercelignore` (exclude `docs/`), `sitemap.xml` (regenerated)
- `scripts/build-contractors.py` (brand spelling, calls sitemap and schema scripts), `scripts/contractor_data.py` (brand spelling)
- All 42 HTML pages: footer "© AiWorx LLC", early layout-class script, JSON-LD formatting/fields
- `index.html`, `services.html`, `about.html`, `contact.html`, `pricing.html`: titles/descriptions (home H1 spacing)
- `service-*.html` (6): titles, descriptions, FAQ section, FAQ schema, faq.css/faq.js
- `blog-*.html` (6): related-service sentence, BlogPosting author/dateModified
- `work/*.html` (12): brand spelling, schema
- `SEO-REPORT.md` (this file, replacing the 26 November report)

Deleted: none.

## 12. How to keep it right

- After adding or editing pages: `npm run sitemap`.
- After editing contractor data: `python3 scripts/build-contractors.py` (also refreshes schema and sitemap).
- After editing service FAQ answers: `python3 scripts/build-service-faqs.py`.
- New blog post: copy an existing `blog-*.html`, update title, description, canonical, H1 and JSON-LD, add it to `blog.html`, then run `python3 scripts/seo_schema.py` and `npm run sitemap`.
