"""Long-form copy for the blog posts (used by scripts/build-blog.py).

Each post: a short answer (shown first, written to be quotable by search and AI answers), key takeaways,
body blocks before and after the mid-article call to action, and a few quick answers (also FAQPage schema).
Advice is general and practical; no invented statistics, clients or results."""

# block types: ("p", html) ("h2", text) ("h3", text) ("ul", [html]) ("ol", [html]) ("quote", text)
POSTS = {
    # ------------------------------------------------------------------------------------------------
    "blog-local-seo-2026": {
        "updated": "2026-12-12",
        "short": ("Local SEO in 2026 still comes down to three things: a complete and active Google Business Profile with "
                  "steady, recent reviews; one genuinely useful page for each service and each area you really serve; and "
                  "links and mentions from other local websites. The tactics change every year. Those three don't."),
        "takeaways": [
            "Reviews: a steady flow every month, with a reply to each one, beats a one-off burst.",
            "Pages: one page per service and per real service area, with real photos and real prices.",
            "Consistency: the same business name, address and phone number everywhere online.",
            "Links: local mentions (chamber, suppliers, local news, sponsorships) matter more than big generic links.",
        ],
        "a": [
            ("p", "Local search still comes down to three things: reviews, pages and links. The tactics change; the three don't. "
                  "If you run a plumbing company, a dental practice, a salon or any business that serves people near you, this is "
                  "what decides whether you appear in the Google map pack (the three businesses shown with the map) or below it."),
            ("h2", "How Google decides who shows up in the map pack"),
            ("p", "Google says local results are based mainly on three factors: <strong>relevance</strong> (how well your profile "
                  "matches the search), <strong>distance</strong> (how far you are from the searcher or the area they named) and "
                  "<strong>prominence</strong> (how well known and trusted your business is, online and off). You can read this in "
                  "Google's own help page, <a href=\"https://support.google.com/business/answer/7091\" rel=\"noopener\" target=\"_blank\">"
                  "How to improve your local ranking on Google</a>."),
            ("p", "You cannot change distance. Everything else in this guide is about relevance and prominence, which you can change."),
            ("h2", "Reviews"),
            ("p", "Volume, freshness and replies. A steady five reviews a month beats fifty in one week, and every reply is a small "
                  "signal that someone is home. Recent reviews also matter to people: a profile whose last review is a year old "
                  "looks like a business that may have closed."),
            ("ul", [
                "<strong>Ask at the right moment.</strong> Right after a finished job or a good appointment, with a direct link to "
                "your review form, sent by text.",
                "<strong>Reply to every review</strong>, good and bad, within a few days. Keep replies short, specific and calm.",
                "<strong>Never buy or gate reviews.</strong> Fake reviews break Google's policies and can get a profile suspended. "
                "Asking only happy customers (review gating) is also against the rules.",
                "<strong>Mention the service and the town naturally</strong> in your replies when it fits, because that is the "
                "language your next customer searches with.",
            ]),
            ("h2", "Your Google Business Profile"),
            ("p", "Your profile is often the first thing a local customer sees, before your website. Treat it like a shop window:"),
            ("ul", [
                "Pick the most precise primary category (for example \"Emergency plumber\" rather than just \"Plumber\" if that is "
                "your main work) and add secondary categories only for services you really offer.",
                "Fill in services, service areas, hours (including holidays), attributes and a plain description of what you do.",
                "Add new photos of real jobs, your team and your vehicles or premises every month.",
                "Post an update, offer or project every week or two. It keeps the profile active and gives customers a reason to call.",
            ]),
            ("h2", "Pages"),
            ("p", "One page per service and per area you actually serve, written for people, with real photos and real prices. A "
                  "single \"Services\" page that lists twelve things in one paragraph cannot rank for twelve searches."),
            ("ul", [
                "Name, address and phone the same everywhere",
                "Opening hours kept current, including holidays",
                "Photos from the real location, updated monthly",
            ]),
            ("p", "Area pages need care. A page for each town you serve only helps if it says something true and useful about working "
                  "there: jobs you have done nearby, local rules or permits, how fast you can get there. Copying the same page fifty "
                  "times with the town name swapped is a doorway page, and Google treats it as spam."),
            ("p", "Need this done for your business? Our <a href=\"/service-seo\">local SEO services</a> cover the Google Business "
                  "Profile, service-area pages, reviews and links."),
        ],
        "b": [
            ("h2", "Links"),
            ("p", "Local links count more than big ones: the chamber of commerce, a nearby school, the paper that covered your opening. "
                  "Each one tells Google that real people in your area know you exist."),
            ("ul", [
                "Join your local chamber of commerce or business association and get listed on their site.",
                "Sponsor a youth team, a charity run or a community event that links to its sponsors.",
                "Ask suppliers, manufacturers and partners you work with to list you as an installer or stockist.",
                "Get listed in the few directories that matter for your trade (for example Yelp, Angi or Houzz for home services, "
                "Healthgrades or Zocdoc for clinics) instead of hundreds of low-quality ones.",
            ]),
            ("quote", "The map pack rewards businesses that look busy, because busy businesses are usually good ones."),
            ("h2", "A simple monthly local SEO routine"),
            ("ol", [
                "Week 1: send review requests to last month's customers and reply to every new review.",
                "Week 2: add fresh photos and one post to your Google Business Profile.",
                "Week 3: improve or add one service or area page, with a real project and real photos.",
                "Week 4: check your name, address and phone on your top directories, and look for one new local link.",
            ]),
            ("p", "Done every month, this routine does more than any single trick. If you want to see how your profile compares with "
                  "the businesses above you, <a href=\"/contact\">book a free audit</a> and we will show you the gaps."),
        ],
        "faq": [
            ("How long does local SEO take to work?",
             "Profile fixes and fresh reviews can move map pack positions within weeks. New pages and links usually take three to "
             "six months to show their full effect, depending on how competitive your area and trade are."),
            ("Do I need a physical address to rank in Google Maps?",
             "You need a real address to verify a Google Business Profile, but service-area businesses that visit customers can hide "
             "the address and list the areas they serve instead. Virtual offices and fake addresses break Google's guidelines."),
            ("Are reviews still important for local SEO in 2026?",
             "Yes. The number of reviews, how recent they are, the rating and whether you reply all affect both your ranking and "
             "whether people choose to call you."),
            ("Should I create a page for every city I serve?",
             "Only for areas where you really work and can say something specific and useful. Thin pages that only swap the city "
             "name can be treated as doorway pages and hurt the whole site."),
        ],
    },
    # ------------------------------------------------------------------------------------------------
    "blog-agency-or-in-house": {
        "updated": "2026-12-12",
        "short": ("Hire in-house when marketing is the product and you can afford a full team for years. Hire an agency when you "
                  "need several channels covered by specialists now, without recruiting, training and buying tools. Many growing "
                  "businesses do both: one marketer in-house who owns the brand, and an agency for specialist channels."),
        "takeaways": [
            "Compare the full yearly cost: salaries, benefits, recruiting, tools and the months before a new hire delivers.",
            "One in-house person rarely covers SEO, social and paid ads well; an agency brings a specialist for each.",
            "Agencies make sense when you need results next quarter; in-house makes sense when marketing is core to the product.",
            "A hybrid (one in-house owner plus an agency) is the most common setup for growing businesses.",
        ],
        "a": [
            ("p", "It depends on three numbers: what you can spend a year, how many channels you need, and how fast you need results. "
                  "Here is an honest way to work it out for your business."),
            ("h2", "What in-house really costs"),
            ("p", "A senior SEO lead, a social media producer and a paid ads specialist can easily cost more than $300k a year "
                  "together in a large US city, before tools, software and management time. Salaries vary a lot by city and "
                  "experience, so treat this as a rough guide and check current salary data for your area. That buys three people, "
                  "each covering one channel."),
            ("ul", [
                "Salaries, benefits and recruiting fees",
                "Tools: rank tracking, ad software, editing, scheduling",
                "The months it takes before a new team ships anything",
                "Cover for holidays, sick days and the day someone leaves",
            ]),
            ("p", "The hidden cost is time. Hiring a good specialist often takes two to three months, and they need another month or "
                  "two to learn your business. That is half a year before the first real result."),
            ("h2", "What an agency gives you"),
            ("p", "For a fraction of that you get a team that already works together, already owns the tools and has seen what works "
                  "in other accounts this month. You also get several specialists for the price of part of one salary."),
            ("ul", [
                "<strong>Speed:</strong> work usually starts within days, not months.",
                "<strong>Range:</strong> SEO, social, ads, content and design from people who each do one thing all day.",
                "<strong>Flexibility:</strong> scale up for a launch or down in a slow season without hiring or firing.",
                "<strong>Benchmarks:</strong> an agency sees many accounts, so it knows what a good cost per lead looks like.",
            ]),
            ("p", "The trade-off is focus. An agency knows marketing well but knows your business less well than someone who sits "
                  "in your office every day. Good agencies close that gap with a proper onboarding, regular calls and clear reports."),
            ("p", "Weighing up an agency? See <a href=\"/services\">what AiWorx does</a> and our <a href=\"/pricing\">monthly "
                  "retainer pricing</a>. For a full breakdown, read <a href=\"/blog-digital-marketing-cost-usa\">how much digital "
                  "marketing costs for a small business in the USA</a>."),
        ],
        "b": [
            ("h2", "When in-house is the better choice"),
            ("ul", [
                "Marketing is the product, for example a media brand or a business built on content.",
                "You need someone in the room every day for fast approvals, product knowledge or regulated messaging.",
                "Your budget can support a full team for several years, not just one generalist.",
            ]),
            ("h2", "When an agency is the better choice"),
            ("ul", [
                "You need results across several channels in the next three to six months.",
                "Your budget is closer to one salary than to a full team.",
                "You do not have a senior marketer to hire, train and manage specialists.",
            ]),
            ("quote", "Hire in-house when marketing is the product. Hire an agency when it has to work next quarter."),
            ("h2", "Questions to ask any agency before you sign"),
            ("ol", [
                "Who will actually work on my account, and how much of their time do I get?",
                "Which numbers will you report every month, and how do they connect to leads and revenue?",
                "Do I own the ad accounts, the website and the content if we stop working together?",
                "How long is the contract, and what is the notice period?",
                "Can you show me results for a business like mine, and can I speak to that client?",
            ]),
            ("h2", "The honest answer"),
            ("p", "Most of our clients use both: one marketer in-house who owns the brand, and us for the channels that need "
                  "specialists. If you are not sure which setup fits, <a href=\"/contact\">book a free 30-minute call</a> and we will "
                  "tell you, even if the answer is to hire."),
        ],
        "faq": [
            ("Is it cheaper to hire a marketing agency or an in-house team?",
             "For most small and mid-sized businesses an agency is cheaper than a full in-house team, because you share specialists "
             "and tools instead of paying full salaries, benefits and software for each channel."),
            ("Can one in-house marketer do SEO, social media and paid ads?",
             "One generalist can keep things running, but it is hard for one person to be an expert in every channel. Most businesses "
             "get better results pairing one in-house owner with specialists for the channels that matter most."),
            ("How long does it take an agency to show results?",
             "Paid ads can show results within the first weeks, social media grows month by month, and SEO usually takes three to "
             "six months to move meaningfully."),
        ],
    },
    # ------------------------------------------------------------------------------------------------
    "blog-landing-pages": {
        "updated": "2026-12-12",
        "short": ("Before you raise your ad budget, fix the page the ads send people to. The five changes that help most are: one "
                  "page with one action, a headline that repeats the ad's promise, a short form, proof next to the button, and a "
                  "page that loads fast on a phone. Test one change at a time and judge it on leads, not clicks."),
        "takeaways": [
            "Remove the menu and every link that is not the main action.",
            "Make the headline match the ad the visitor just clicked.",
            "Ask for as little as possible in the form; ask the rest on the call.",
            "Put proof (a review, a number, a logo) next to the button.",
            "Make the page load fast on a phone, because most ad clicks are mobile.",
        ],
        "a": [
            ("p", "Before you spend more on ads, fix the page they land on. These five changes are the first things we check on every "
                  "new account, and they usually pay for themselves quickly because every click you already buy converts better."),
            ("h2", "Five fixes"),
            ("ol", [
                "<strong>One page, one action.</strong> Remove the menu and every link that isn't the button. A landing page is not "
                "your home page; every extra link is a way out.",
                "<strong>Headline that repeats the ad.</strong> The visitor should see the promise they just clicked. If the ad says "
                "\"Same-day AC repair in Houston\", the headline should say the same thing, not \"Welcome to our company\".",
                "<strong>Short forms.</strong> Name, phone or email, one question. Ask the rest on the call. Every extra field costs "
                "you leads, especially on a phone.",
                "<strong>Proof above the fold.</strong> A number, a review or a logo, next to the button. People decide in seconds "
                "whether you are real.",
                "<strong>Fast on a phone.</strong> Aim for the main content to appear in under about two and a half seconds on a "
                "mobile connection. Google's <a href=\"https://web.dev/articles/vitals\" rel=\"noopener\" target=\"_blank\">Core Web "
                "Vitals</a> guide explains how to measure it.",
            ]),
            ("h2", "What a high-converting landing page includes"),
            ("ul", [
                "A clear headline and one sentence that says who it is for and what they get.",
                "One primary button, repeated after each section, with the same action every time.",
                "Real photos of your work, team or product instead of stock images.",
                "Two or three short reviews with a name and a detail, not just stars.",
                "The answer to the top three questions people ask before buying, especially price and timing.",
                "A phone number that can be tapped on mobile for people who would rather call.",
            ]),
            ("p", "Need a landing page built? Our <a href=\"/service-web-design\">conversion-focused web design service</a> starts "
                  "with these fixes."),
        ],
        "b": [
            ("h2", "How we test"),
            ("p", "One change at a time, two weeks each, judged on leads rather than clicks. Changing five things at once tells you "
                  "the page got better or worse, but not why."),
            ("ol", [
                "Write down the current conversion rate (leads divided by visitors) for the last two to four weeks.",
                "Pick the change most likely to matter, usually the headline or the form.",
                "Run it for at least two weeks or until each version has enough visitors to compare fairly.",
                "Keep the winner, write one line on what you learned, and move to the next change.",
            ]),
            ("quote", "Traffic is rented. Conversion is owned."),
            ("h2", "Common mistakes"),
            ("ul", [
                "Sending all ads to the home page instead of a page built for that offer.",
                "Using the same page for very different audiences or services.",
                "Hiding the price or the next step, so visitors leave to compare elsewhere.",
                "Measuring button clicks instead of real leads that reached your inbox or CRM.",
            ]),
            ("p", "Want us to look at your current page? <a href=\"/contact\">Book a free audit</a> and we will show you the three "
                  "changes we would make first."),
        ],
        "faq": [
            ("What is a good landing page conversion rate?",
             "It depends heavily on the industry, the offer and the traffic source, so compare against your own past results first. "
             "The useful question is whether each change raises the share of visitors who become real leads."),
            ("Should landing pages have a navigation menu?",
             "Usually not. Removing the menu and extra links keeps visitors focused on the one action you want, which tends to raise "
             "conversions on paid traffic."),
            ("How many form fields should a landing page have?",
             "As few as you need to follow up: often a name, a phone number or email, and one qualifying question. Ask for the rest "
             "once you are talking."),
        ],
    },
    # ------------------------------------------------------------------------------------------------
    "blog-content-calendar": {
        "updated": "2026-12-12",
        "short": ("A content calendar works when it is small enough to follow: one page, one idea a week turned into three or four "
                  "formats, one owner and one due day for every post, and one spare slot for whatever is happening now. Plan four "
                  "weeks ahead and review what worked on the last Friday of the month."),
        "takeaways": [
            "Plan one strong idea a week and cut it into several formats instead of thirty unrelated posts.",
            "Every post needs one owner and one due day, or it will not ship.",
            "Keep one open slot a week for news, trends and customer questions.",
            "Review monthly: repeat what worked, write one line on what didn't.",
        ],
        "a": [
            ("p", "Most content calendars die in week two, because they plan thirty posts and nobody owns any of them. The fix is not "
                  "a better tool. It is a smaller, clearer plan."),
            ("h2", "One page, four columns"),
            ("p", "Ours fits on a single page: the week, the one idea, the format and the person who ships it. Nothing else."),
            ("ul", [
                "One idea a week, cut into three or four formats",
                "Every post has one owner and one due day",
                "A spare slot every week for whatever is happening now",
            ]),
            ("h2", "Where the ideas come from"),
            ("p", "The best ideas are the questions your customers already ask. Collect them from sales calls, emails, reviews and "
                  "comments, then turn each one into a week of content."),
            ("ul", [
                "Questions customers ask before buying (price, timing, how it works).",
                "Mistakes you see people make, and how to avoid them.",
                "Behind-the-scenes: a real job, a real day, a real result.",
                "Seasonal moments for your industry, planned a few weeks before they happen.",
            ]),
            ("h2", "How one idea becomes a week of content"),
            ("ol", [
                "A blog post or guide that answers the question in full (this is what search and AI answers can find).",
                "A short reel or video with the key point in the first three seconds.",
                "A carousel or image post with the steps or a checklist.",
                "An email or a Google Business Profile post that links back to the guide.",
            ]),
            ("p", "Want us to plan and write the month for you? See our <a href=\"/service-content\">content marketing service</a>."),
        ],
        "b": [
            ("h2", "Plan a month, not a year"),
            ("p", "We plan four weeks ahead and review on the last Friday. What worked gets a sequel; what flopped gets one line on why."),
            ("quote", "A calendar is a promise to your audience, not a spreadsheet for your team."),
            ("h2", "The monthly review, in 30 minutes"),
            ("ol", [
                "List every post from the month with its reach, saves or clicks, and any leads it brought in.",
                "Mark the top three and the bottom three.",
                "Plan a follow-up or a new angle for each of the top three.",
                "Write one line on why each of the bottom three missed, then fill next month's calendar.",
            ]),
            ("h2", "A simple template you can copy"),
            ("p", "Make a table with four columns: <strong>Week</strong>, <strong>Idea</strong>, <strong>Format</strong> and "
                  "<strong>Owner and due day</strong>. Add four rows for the month and one extra row marked \"open slot\" in each "
                  "week. That is the whole calendar."),
            ("p", "If you would like a second pair of eyes on your plan, <a href=\"/contact\">book a free audit</a>."),
        ],
        "faq": [
            ("How often should a small business post on social media?",
             "Consistency matters more than volume. Three to five good posts a week that you can keep up is better than daily posting "
             "for two weeks followed by silence."),
            ("How far ahead should I plan content?",
             "Four weeks is a good balance: far enough to prepare, close enough to react to what is happening in your market."),
            ("What should be in a content calendar?",
             "At minimum the date or week, the idea, the format and the person responsible. Everything else is optional."),
        ],
    },
    # ------------------------------------------------------------------------------------------------
    "blog-reels-that-sell": {
        "updated": "2026-12-12",
        "short": ("A reel that sells wins the first three seconds and asks for one thing at the end. Open on the result, the problem "
                  "or a face mid-sentence, put the words on screen because many people watch muted, cut every pause, and close with "
                  "a single action: save, follow or tap the link."),
        "takeaways": [
            "The opening frame decides whether anyone sees the rest.",
            "Show the outcome first, then how you got there.",
            "Add on-screen text; many viewers watch without sound.",
            "End with one clear action, not three.",
        ],
        "a": [
            ("p", "Every reel we make starts with one question: why would someone stop scrolling in the first three seconds?"),
            ("h2", "The three-second rule"),
            ("p", "The opening frame has to show the result, the problem or a face mid-sentence. Logos and slow intros lose the viewer "
                  "before the reel starts."),
            ("ul", [
                "Open on the outcome, then show how you got there",
                "Put the words on screen; most people watch muted",
                "Cut every pause longer than half a second",
            ]),
            ("h2", "Hooks that work for local and service businesses"),
            ("ul", [
                "<strong>The before and after:</strong> start on the finished kitchen, lawn or smile, then rewind.",
                "<strong>The mistake:</strong> \"Stop doing this to your AC filter\" with the mistake on screen.",
                "<strong>The number:</strong> a real price, time or result in the first line of text.",
                "<strong>The question:</strong> the exact question customers ask you, read out by you.",
            ]),
            ("h2", "Structure of a 30-second reel"),
            ("ol", [
                "0 to 3 seconds: the hook (result, problem or bold statement).",
                "3 to 20 seconds: three quick steps, tips or shots that deliver on the hook.",
                "20 to 27 seconds: the proof (finished job, happy customer, number).",
                "Last 3 seconds: one action.",
            ]),
            ("p", "Want reels made for you? See our <a href=\"/service-social-media\">social media management service</a>, which "
                  "includes eight reels a month."),
        ],
        "b": [
            ("h2", "Then sell, gently"),
            ("p", "The last three seconds carry one action: save it, follow, or tap the link. One ask, not three."),
            ("quote", "Reach comes from the start of a reel. Sales come from the end."),
            ("h2", "What to measure"),
            ("ul", [
                "<strong>Watch time and replays:</strong> tell you whether the hook and pacing work.",
                "<strong>Saves and shares:</strong> tell you whether the content was useful enough to keep or pass on.",
                "<strong>Profile visits, link taps and messages:</strong> tell you whether it brought in potential customers.",
            ]),
            ("p", "Views alone are a weak signal. A reel with fewer views that brings three enquiries is worth more than a viral one "
                  "that brings none."),
            ("h2", "Turning reels into ads"),
            ("p", "Your best organic reels make good ads. Once a reel has strong watch time and saves, run it as a Meta ad to a local "
                  "audience with a clear offer. Our <a href=\"/performance-meta-ads\">Meta ads service</a> does exactly this."),
        ],
        "faq": [
            ("How long should an Instagram reel be?",
             "Long enough to deliver the promise of the hook and no longer. For most business reels that is 15 to 45 seconds."),
            ("Do reels need captions?",
             "Yes. Many people watch with the sound off, so on-screen text and captions keep them watching and understanding."),
            ("How many reels should a business post?",
             "Two good reels a week, every week, is a strong rhythm for most small businesses."),
        ],
    },
    # ------------------------------------------------------------------------------------------------
    "blog-roas-is-not-profit": {
        "updated": "2026-12-12",
        "short": ("Return on ad spend (ROAS) only compares revenue with ad cost, so a campaign can show a high ROAS and still lose "
                  "money once product costs, shipping, returns and creative are counted. Report contribution after ad spend, the "
                  "cost to win a new customer and the payback period instead, and move budget to the campaigns that make profit."),
        "takeaways": [
            "ROAS = revenue / ad spend. It ignores margins, returns and other costs.",
            "Break-even ROAS = 1 / gross margin. Below that, ads lose money.",
            "Track contribution after ad spend, new-customer cost and payback period.",
            "Some sales would have happened anyway; test incrementality before scaling.",
        ],
        "a": [
            ("p", "Return on ad spend is the number everyone quotes, and it can look great while a business loses money."),
            ("h2", "Why ROAS misleads"),
            ("p", "A 6× ROAS on a product with a 15% margin still loses money once you count shipping, returns and the cost of the "
                  "creative. ROAS also ignores customers who would have bought anyway."),
            ("h2", "How to work out your break-even ROAS"),
            ("p", "Your break-even ROAS is <strong>1 divided by your gross margin</strong>. If you keep 40% of each sale after product "
                  "and delivery costs, your break-even ROAS is 1 / 0.40 = 2.5. Any campaign below 2.5× loses money on the first "
                  "sale; anything above it contributes."),
            ("ul", [
                "Margin 20% → break-even ROAS 5.0×",
                "Margin 40% → break-even ROAS 2.5×",
                "Margin 60% → break-even ROAS about 1.7×",
            ]),
            ("p", "This is why the same ROAS can be excellent for one business and a disaster for another."),
            ("h2", "What we report instead"),
            ("ul", [
                "Contribution after ad spend: revenue minus product costs, shipping and ads",
                "New-customer cost: what it costs to win someone who never bought before",
                "Payback period: how many days until a new customer has paid for their ad",
            ]),
            ("p", "Want ads reported this way? Our <a href=\"/service-paid-ads\">Google and Meta ads management</a> reports profit "
                  "on every account. Agencies can also get this reporting under their own brand with our "
                  "<a href=\"/blog-white-label-meta-ads\">white-label Meta ads</a> service."),
        ],
        "b": [
            ("h2", "Lead-generation businesses: the same idea"),
            ("p", "If you sell services rather than products, replace revenue with the value of closed jobs. Track cost per lead, the "
                  "share of leads that become booked appointments, the share of those that close, and your average job value. "
                  "Cheap leads that never book are expensive."),
            ("quote", "We would rather show you a smaller number that is true than a bigger one that isn't."),
            ("h2", "How to set this up"),
            ("ol", [
                "Agree on your gross margin (or average job value and close rate) with your accountant or sales team.",
                "Send real purchases or qualified leads back to Google Ads and Meta, not just page visits.",
                "Separate new and returning customers in your reports.",
                "Review contribution and payback every month and move budget accordingly.",
            ]),
            ("h2", "The result"),
            ("p", "Budgets move to the campaigns that make money, not the ones that look good in a screenshot. If you would like to "
                  "know your real numbers, <a href=\"/contact\">book a free audit</a>."),
        ],
        "faq": [
            ("What is a good ROAS?",
             "There is no single good ROAS. It must be above your break-even ROAS, which is 1 divided by your gross margin, to make "
             "money on the first sale."),
            ("What is the difference between ROAS and ROI?",
             "ROAS compares revenue with ad spend only. ROI (or profit) also subtracts product costs, delivery, fees and other "
             "expenses, so it shows whether the business actually made money."),
            ("How do I calculate break-even ROAS?",
             "Divide 1 by your gross margin as a decimal. For a 40% margin: 1 / 0.40 = 2.5×."),
        ],
    },
}

# ----------------------------------------------------------------------------------------------------
# New posts (built from blog-local-seo-2026.html as a template)
NEW_POSTS = {
    "blog-digital-marketing-cost-usa": {
        "title": "How Much Does Digital Marketing Cost for a Small Business in the USA? | AiWorx",
        "h1": "How much does digital marketing cost for a small business in the USA?",
        "desc": ("What small businesses in the US typically pay for SEO, social media, paid ads, content and web design, what drives "
                 "the price, and how to set a budget, with AiWorx's own published prices as an example."),
        "lead": "What drives the price, how to set a budget, and what our own plans cost.",
        "kicker": "Strategy",
        "blog_kick": "Strategy",
        "date": "2026-12-12",
        "img": "work-home-remodeling",
        "related": ["blog-agency-or-in-house", "blog-roas-is-not-profit", "blog-landing-pages"],
        "short": ("Most small businesses in the US spend somewhere between a few hundred and a few thousand dollars a month on "
                  "digital marketing management, plus ad spend paid directly to Google or Meta. The price depends on how many "
                  "channels you need, how competitive your market is and how much is done for you. At AiWorx, single services start "
                  "from $150 to $350 a month and full plans are $249, $499 or $699 a month, month to month."),
        "takeaways": [
            "Agency fees and ad spend are separate: ad spend goes to Google or Meta.",
            "Price rises with the number of channels, the competition in your market and the amount of work done for you.",
            "Start with one or two channels that match how your customers buy, then add more.",
            "Judge the cost against leads and revenue, not against a monthly fee alone.",
        ],
        "a": [
            ("p", "\"How much does marketing cost?\" is the first question almost every business owner asks us. The honest answer is "
                  "that it depends, but not in a vague way. It depends on a few clear things you can control."),
            ("h2", "What you actually pay for"),
            ("ul", [
                "<strong>Management fees:</strong> the people who plan, create, run and report on your marketing.",
                "<strong>Ad spend:</strong> the money paid to Google, Meta or other platforms for clicks and views. With reputable "
                "agencies you pay this to the platform directly.",
                "<strong>One-off projects:</strong> a website, a landing page, a brand identity or a video.",
                "<strong>Tools:</strong> sometimes included in the fee, sometimes not. Always ask.",
            ]),
            ("h2", "What drives the price up or down"),
            ("ul", [
                "<strong>Number of channels:</strong> SEO alone costs less than SEO, social and ads together.",
                "<strong>Competition:</strong> ranking a law firm in a big city takes more work than a niche trade in a small town.",
                "<strong>How much is done for you:</strong> strategy only, or strategy plus content, design, ads and reporting.",
                "<strong>Content volume:</strong> the number of posts, reels, articles and pages each month.",
            ]),
            ("h2", "Our own prices, as an example"),
            ("p", "We publish our prices so you can compare. All are in US dollars, billed monthly, with 30 days notice and no long "
                  "contracts. Ad spend is paid to the platforms directly."),
            ("ul", [
                "<a href=\"/service-content\">Content marketing</a>: from $150 a month",
                "<a href=\"/service-social-media\">Social media management</a>: from $200 a month",
                "<a href=\"/service-seo\">SEO</a>: from $250 a month",
                "<a href=\"/service-paid-ads\">Google and Meta ads management</a>: from $300 a month, plus ad spend",
                "<a href=\"/service-branding\">Branding</a>: from $350 a month",
                "<a href=\"/service-web-design\">Web design</a>: from $500, one-off project",
                "<a href=\"/pricing\">Full plans</a>: Basic $249, Silver $499 and Gold $699 a month",
            ]),
        ],
        "b": [
            ("h2", "How to set your budget"),
            ("ol", [
                "Work out what a new customer is worth to you over a year (average sale times how often they buy).",
                "Decide what you can afford to spend to win one customer and still make a profit.",
                "Start with the channel closest to buying: Google Business Profile and search for local services, Meta ads for "
                "offers people do not search for yet.",
                "Give it three months with clear tracking, then add the next channel.",
            ]),
            ("quote", "The right budget is the one you can measure against real leads and sales."),
            ("h2", "Red flags when comparing prices"),
            ("ul", [
                "Guaranteed rankings or \"page one in 30 days\" promises.",
                "Long contracts with no clear notice period.",
                "Ad spend mixed into the fee, so you cannot see what goes to the platform.",
                "Reports full of impressions and clicks but no leads or sales.",
            ]),
            ("p", "Not sure where to start? <a href=\"/contact\">Book a free 30-minute call</a> and we will suggest a budget for your "
                  "business, even if you decide not to work with us."),
        ],
        "faq": [
            ("How much should a small business spend on digital marketing?",
             "Start from what a new customer is worth and how many you need, then set a budget you can measure. Many small "
             "businesses begin with a few hundred to a few thousand dollars a month in fees plus ad spend."),
            ("Is ad spend included in agency fees?",
             "Usually not. At AiWorx, ad spend is paid directly to Google or Meta and is separate from our management fee."),
            ("How much does SEO cost per month?",
             "It depends on competition and scope. AiWorx SEO starts from $250 a month."),
            ("Do I need a long contract?",
             "No. AiWorx retainers run month to month with 30 days notice."),
        ],
    },
    "blog-white-label-meta-ads": {
        "title": "What Is White-Label Meta Ads Management? A Guide for Agencies | AiWorx",
        "h1": "What is white-label Meta ads management?",
        "desc": ("How white-label Facebook and Instagram ads management works for marketing agencies: what the partner does, what "
                 "the agency keeps, pricing models and what to check before you choose a partner."),
        "lead": "How agencies add Facebook and Instagram ads without hiring a media buyer.",
        "kicker": "Paid ads",
        "blog_kick": "Paid ads",
        "date": "2026-12-12",
        "img": "work-hvac",
        "related": ["blog-roas-is-not-profit", "blog-landing-pages", "blog-agency-or-in-house"],
        "short": ("White-label Meta ads management means a specialist team runs Facebook and Instagram ads for an agency's clients "
                  "under the agency's brand. The partner builds, runs and optimizes the campaigns and prepares branded reports; the "
                  "agency keeps the client relationship, sets its own price and pays the partner a wholesale fee."),
        "takeaways": [
            "The partner does the media buying; the agency keeps the client and the brand.",
            "Agencies use it to add a service or scale without hiring senior buyers.",
            "Ask about access, reporting, communication and who owns the ad accounts.",
            "Choose a partner that specializes in your clients' industries.",
        ],
        "a": [
            ("p", "Many agencies sell websites, SEO or social media and get asked the same question by their clients: \"Can you run "
                  "our Facebook ads too?\" Hiring a senior media buyer is slow and expensive. White-label management is the "
                  "alternative."),
            ("h2", "How white-label Meta ads work"),
            ("ol", [
                "<strong>Onboarding:</strong> the agency shares access to the client's ad account, pixel and brand assets.",
                "<strong>Strategy:</strong> the partner plans offers, audiences, creative and the funnel for each client.",
                "<strong>Launch and optimization:</strong> campaigns go live and are adjusted daily to lower cost per lead.",
                "<strong>Reporting:</strong> the partner prepares reports in the agency's branding, ready to send.",
            ]),
            ("h2", "What the agency keeps"),
            ("ul", [
                "The client relationship and all client communication.",
                "The retail price and the margin between that and the wholesale fee.",
                "The brand on every report, dashboard and message.",
            ]),
            ("p", "AiWorx offers this for agencies serving US local and service businesses. See our "
                  "<a href=\"/performance-white-label\">white-label Meta ads page</a> for how we work."),
        ],
        "b": [
            ("h2", "Common pricing models"),
            ("ul", [
                "<strong>Flat monthly fee per client account</strong>, usually depending on ad spend and complexity.",
                "<strong>Percentage of ad spend</strong>, common for larger budgets.",
                "<strong>Setup fee plus monthly fee</strong>, when funnels, tracking or landing pages need to be built first.",
            ]),
            ("quote", "The best partner is the one your clients never notice, because their calendars are full."),
            ("h2", "What to check before choosing a partner"),
            ("ol", [
                "Do they specialize in your clients' industries, for example home services or clinics?",
                "Who owns the ad accounts and pixels? It should be the client or your agency, never the partner.",
                "How will they report, how often, and in whose branding?",
                "How do they communicate with your team, and how fast do they respond?",
                "Can they show results for agencies like yours?",
            ]),
            ("p", "Want to talk it through? <a href=\"/contact\">Book a free strategy call</a> and we will audit one of your live "
                  "accounts."),
        ],
        "faq": [
            ("What does white-label mean in advertising?",
             "It means one company does the work and another company sells it under its own brand. The client only sees the "
             "agency they hired."),
            ("Will my clients know I use a white-label partner?",
             "Not if the partner works properly: reports, dashboards and messages carry your agency's brand."),
            ("Who owns the Facebook ad account in a white-label setup?",
             "The ad account should belong to the client or your agency. The partner gets access to manage it."),
        ],
    },
}

# ----------------------------------------------------------------------------------------------------
# Keyword-cluster guides (each targets one cluster from docs/seo/keywords-100.csv)
_D = "2026-12-12"
NEW_POSTS.update({
    "blog-seo-services-small-business": {
        "title": "SEO Services for Small Businesses in the USA: What You Get and What It Costs | AiWorx",
        "h1": "SEO services for small businesses: what you get and what it costs",
        "desc": ("What professional SEO services for small businesses in the US include, how local SEO differs, how long SEO "
                 "takes and what affordable SEO costs, from AiWorx, an SEO agency for US small businesses."),
        "lead": "What an SEO agency should do every month, how long it takes and what it should cost.",
        "kicker": "SEO", "blog_kick": "SEO", "date": _D, "img": "work-landscaping",
        "related": ["blog-local-seo-2026", "blog-landing-pages", "blog-agency-or-in-house"],
        "short": ("SEO services for a small business should cover four things every month: technical fixes so Google can crawl "
                  "the site, on-page work so each service has a page that matches what people search, local SEO (Google Business "
                  "Profile, reviews and citations) and content and links that build trust. Expect first movement in 4 to 12 weeks "
                  "and solid results in 3 to 6 months. AiWorx SEO starts from $250 a month."),
        "takeaways": [
            "Good SEO is technical SEO, on-page SEO, local SEO and content working together.",
            "Small businesses usually win first with local SEO and service pages.",
            "Expect 3 to 6 months for meaningful results; be wary of guaranteed rankings.",
            "Measure calls, form leads and map pack visibility, not only rankings.",
        ],
        "a": [
            ("p", "Search engine optimization (SEO) is how a business gets found on Google without paying for every click. For a "
                  "small business, it is usually the channel that keeps bringing leads long after the work is done."),
            ("h2", "What professional SEO services include"),
            ("h3", "Technical SEO"),
            ("p", "Fixing what stops Google from reading your site: slow pages, broken links, duplicate pages, missing sitemaps, "
                  "wrong canonical tags and pages blocked by mistake. Google's own <a href=\"https://developers.google.com/search/docs/"
                  "fundamentals/seo-starter-guide\" rel=\"noopener\" target=\"_blank\">SEO Starter Guide</a> is a good reference."),
            ("h3", "On-page SEO"),
            ("p", "One clear page per service, with a title, heading and text that match how customers search, plus real photos, "
                  "prices or ranges, and answers to common questions."),
            ("h3", "Local SEO"),
            ("p", "Your Google Business Profile, reviews, and consistent name, address and phone number across directories. For "
                  "businesses that serve a local area, this is often where the first results come from."),
            ("h3", "Content and links"),
            ("p", "Helpful articles that answer the questions your customers ask, and mentions from other relevant websites, "
                  "which build the trust Google looks for."),
            ("p", "See exactly what is included in our <a href=\"/service-seo\">SEO services</a>."),
        ],
        "b": [
            ("h2", "How long does SEO take?"),
            ("p", "Technical fixes and Google Business Profile improvements can show results within weeks. New pages and content "
                  "usually take three to six months to reach their potential, longer in very competitive markets. Anyone who "
                  "guarantees a number one ranking is promising something nobody controls."),
            ("h2", "What does SEO cost for a small business?"),
            ("ul", [
                "Affordable local SEO for one location and a handful of services: a few hundred dollars a month.",
                "SEO across many services, locations or a competitive market: more, because there is more content and link work.",
                "AiWorx SEO starts from $250 a month, month to month with 30 days notice (<a href=\"/pricing\">see pricing</a>).",
            ]),
            ("quote", "Rankings are the means. Calls and booked jobs are the result."),
            ("h2", "How to choose an SEO company"),
            ("ol", [
                "Ask what they will do each month, in plain words.",
                "Ask which numbers they report: rankings, traffic, calls and form leads.",
                "Check that you keep ownership of your website, content and Google Business Profile.",
                "Avoid anyone offering guaranteed rankings, cheap bulk links or long lock-in contracts.",
            ]),
            ("p", "Want to know where your site stands? <a href=\"/contact\">Book a free SEO audit</a>."),
        ],
        "faq": [
            ("What do SEO services include?",
             "Technical SEO, on-page optimization of service pages, local SEO (Google Business Profile, reviews and citations), "
             "content and link building, plus monthly reporting."),
            ("How much do SEO services cost for a small business?",
             "Many small businesses pay a few hundred to a few thousand dollars a month depending on scope. AiWorx SEO starts from "
             "$250 a month."),
            ("Is local SEO different from regular SEO?",
             "Local SEO focuses on the map pack and nearby searches: Google Business Profile, reviews, citations and area pages. "
             "Regular SEO focuses on ranking pages for broader searches."),
            ("Can an SEO agency guarantee first place on Google?",
             "No. Google decides rankings. A good agency explains what it will do and reports progress honestly."),
        ],
    },
    "blog-google-ads-management": {
        "title": "Google Ads Management for Small Businesses: How It Works and What It Costs | AiWorx",
        "h1": "Google Ads management: how it works and what it costs",
        "desc": ("How Google Ads management works for US small businesses, what a PPC agency does, what Google Ads cost, and how "
                 "to tell if your campaigns are profitable. From AiWorx, a PPC agency in the USA."),
        "lead": "What a PPC agency does every week, what clicks cost, and how to know it is working.",
        "kicker": "Paid ads", "blog_kick": "Paid ads", "date": _D, "img": "work-electrical",
        "related": ["blog-roas-is-not-profit", "blog-landing-pages", "blog-digital-marketing-cost-usa"],
        "short": ("Google Ads management means planning, running and improving your search campaigns every week: choosing keywords "
                  "with buying intent, writing ads, setting bids and budgets, blocking wasted searches and tracking real leads. You "
                  "pay Google for the clicks and the agency a separate fee. AiWorx Google Ads management starts from $300 a month "
                  "plus ad spend."),
        "takeaways": [
            "Google Ads works best for services people already search for.",
            "Most wasted budget comes from broad keywords and missing negative keywords.",
            "Track calls and form leads, not just clicks.",
            "Ad spend goes to Google; the management fee is separate.",
        ],
        "a": [
            ("p", "Google Ads (pay-per-click, or PPC) puts your business at the top of Google the day the campaign starts. It is the "
                  "fastest way to get leads for services people already search for, like \"emergency plumber near me\"."),
            ("h2", "What a Google Ads agency does"),
            ("ol", [
                "<strong>Keyword research:</strong> finds searches with buying intent and leaves out research-only searches.",
                "<strong>Campaign structure:</strong> separates services and areas so budgets go where leads are cheapest.",
                "<strong>Ads and extensions:</strong> clear offers, call buttons, locations and reviews in the ad.",
                "<strong>Negative keywords:</strong> blocks searches like \"jobs\", \"free\" or \"DIY\" that waste money.",
                "<strong>Conversion tracking:</strong> records calls and forms so bids follow real leads.",
                "<strong>Weekly optimization:</strong> adjusts bids, budgets, ads and landing pages.",
            ]),
            ("p", "Our <a href=\"/performance-google-ads\">Google Ads service</a> explains how we set this up for US businesses."),
        ],
        "b": [
            ("h2", "How much do Google Ads cost?"),
            ("p", "You set your own budget. What each click costs depends on your industry and city: competitive services such as "
                  "legal or emergency home services cost more per click than niche services. Google explains bidding in its "
                  "<a href=\"https://support.google.com/google-ads/\" rel=\"noopener\" target=\"_blank\">Google Ads Help Center</a>."),
            ("ul", [
                "Ad spend: paid to Google, set by you.",
                "Management: AiWorx starts from $300 a month (<a href=\"/service-paid-ads\">paid ads service</a>).",
                "Landing page: often worth building first, because it decides how many clicks become leads.",
            ]),
            ("quote", "Clicks are a cost. Leads are the result. Report the result."),
            ("h2", "How to know your Google Ads are working"),
            ("ul", [
                "Cost per lead is stable or falling month to month.",
                "A clear share of leads become booked jobs or sales.",
                "The search terms report shows searches that match what you sell.",
            ]),
            ("p", "Want a second opinion on your account? <a href=\"/contact\">Book a free audit</a>."),
        ],
        "faq": [
            ("How much does Google Ads management cost?",
             "Agencies usually charge a flat monthly fee or a percentage of ad spend. AiWorx starts from $300 a month plus ad spend "
             "paid directly to Google."),
            ("How fast do Google Ads work?",
             "Ads can bring clicks the day they launch. Expect the first few weeks to be spent learning which keywords and ads bring "
             "the cheapest leads."),
            ("Is Google Ads better than SEO?",
             "Google Ads is faster; SEO builds lasting traffic. Many small businesses run ads for leads now while SEO grows."),
        ],
    },
    "blog-facebook-ads-local-business": {
        "title": "Facebook and Instagram Ads for Local Businesses: A Practical Guide | AiWorx",
        "h1": "Facebook and Instagram ads for local businesses",
        "desc": ("How local and service businesses in the US can use Facebook and Instagram (Meta) ads to get leads and booked "
                 "appointments: offers, targeting, lead forms and budgets, from AiWorx, a Meta ads agency."),
        "lead": "Offers, targeting and lead forms that turn local scrollers into booked appointments.",
        "kicker": "Paid ads", "blog_kick": "Paid ads", "date": _D, "img": "work-painting",
        "related": ["blog-reels-that-sell", "blog-roas-is-not-profit", "blog-white-label-meta-ads"],
        "short": ("Facebook and Instagram ads work for local businesses when they combine a clear local offer, simple targeting "
                  "around your service area, short video or photo creative that shows real work, and a fast way to respond: an "
                  "instant form or a landing page with a call button. Follow up within minutes, and judge the ads on booked "
                  "appointments, not likes."),
        "takeaways": [
            "Meta ads create demand; Google Ads catch it. Many businesses need both.",
            "A specific local offer beats a generic brand message.",
            "Real photos and short videos of your work outperform stock images.",
            "Speed of follow-up decides how many leads become appointments.",
        ],
        "a": [
            ("p", "People do not search for a new roof, a teeth whitening offer or a party rental until they need one, but they "
                  "scroll Facebook and Instagram every day. Meta ads put your offer in front of the right local people before "
                  "they search."),
            ("h2", "What makes Meta ads work for local businesses"),
            ("ol", [
                "<strong>A specific offer:</strong> \"Free roof inspection in Dallas this week\" beats \"Quality roofing since 2010\".",
                "<strong>Local targeting:</strong> your service area by city or ZIP code, with broad interests so Meta can find buyers.",
                "<strong>Real creative:</strong> a 15-second video of a finished job or a before and after photo.",
                "<strong>An easy next step:</strong> an instant lead form with two or three questions, or a fast landing page.",
                "<strong>Fast follow-up:</strong> a call or text within minutes, while the person still remembers the ad.",
            ]),
            ("p", "See how our <a href=\"/performance-meta-ads\">Meta ads service</a> builds this for US businesses."),
        ],
        "b": [
            ("h2", "Lead forms or landing pages?"),
            ("p", "Instant forms are quick and bring more leads; landing pages bring fewer but often better leads. Adding one or two "
                  "qualifying questions to an instant form is a good middle ground."),
            ("quote", "On Meta, the offer and the first second of the video do most of the work."),
            ("h2", "Budgets and what to measure"),
            ("ul", [
                "Start with a daily budget you can keep steady for at least two to four weeks so the campaign can learn.",
                "Track cost per lead, the share of leads that book, and the share that buy.",
                "Refresh creative every few weeks when results start to slip.",
            ]),
            ("p", "Run an agency? We also offer <a href=\"/performance-white-label\">white-label Meta ads</a>. Or "
                  "<a href=\"/contact\">book a free audit</a> of your ad account."),
        ],
        "faq": [
            ("Do Facebook ads work for local service businesses?",
             "Yes, when they combine a clear local offer, real creative, simple lead capture and fast follow-up."),
            ("How much should a small business spend on Facebook ads?",
             "Start with a daily budget you can sustain for a month, then scale the ads that bring booked appointments at a "
             "profitable cost per lead."),
            ("What is the difference between Facebook ads and Google Ads?",
             "Google Ads show to people searching now; Facebook and Instagram ads reach people who are not searching yet."),
        ],
    },
    "blog-social-media-management-small-business": {
        "title": "Social Media Management for Small Businesses: What It Includes and Costs | AiWorx",
        "h1": "Social media management for small businesses: what it includes",
        "desc": ("What a social media management company does for US small businesses, how often to post, what Instagram and "
                 "Facebook management costs and how to measure results. From AiWorx, a social media marketing agency."),
        "lead": "What a social media agency should post, how often, and how to measure it.",
        "kicker": "Social media", "blog_kick": "Social media", "date": _D, "img": "work-party-rental",
        "related": ["blog-reels-that-sell", "blog-content-calendar", "blog-facebook-ads-local-business"],
        "short": ("Social media management for a small business usually includes a monthly plan, creating posts, reels and "
                  "stories, publishing on a schedule, replying to comments and messages, and a monthly report. Three to five good "
                  "posts a week, every week, beats daily posting that stops after a month. AiWorx social media management starts "
                  "from $200 a month."),
        "takeaways": [
            "Consistency beats volume: pick a rhythm you can keep.",
            "Reels and short videos reach new people; carousels and stories build trust.",
            "Reply to comments and messages quickly: they are leads.",
            "Measure saves, shares, messages and leads, not only followers.",
        ],
        "a": [
            ("p", "For most small businesses, social media is where customers check you are real, active and trustworthy before "
                  "they call. A social media management company keeps that window busy and useful."),
            ("h2", "What social media management includes"),
            ("ul", [
                "A monthly content plan built around your services, seasons and customer questions.",
                "Creating posts, reels, carousels and stories, with captions and hashtags.",
                "Publishing on Instagram, Facebook and other platforms on a schedule.",
                "Community management: replying to comments, reviews and messages.",
                "A monthly report with what worked and what changes next month.",
            ]),
            ("p", "See what is included in our <a href=\"/service-social-media\">social media management service</a>."),
        ],
        "b": [
            ("h2", "How often should a small business post?"),
            ("p", "Three to five posts a week is a strong rhythm for most small businesses, with at least two reels. More is fine "
                  "only if quality stays high."),
            ("quote", "Followers are an audience. Messages are customers."),
            ("h2", "How to measure social media results"),
            ("ol", [
                "Reach from non-followers: are new people seeing you?",
                "Saves and shares: is the content useful?",
                "Profile visits, link clicks and messages: is it bringing potential customers?",
                "Leads and sales you can trace back to social.",
            ]),
            ("p", "Not sure your social media is working? <a href=\"/contact\">Book a free audit</a>."),
        ],
        "faq": [
            ("How much does social media management cost?",
             "It depends on the number of platforms and posts. AiWorx social media management starts from $200 a month."),
            ("Which social media platform is best for a small business?",
             "Usually Instagram and Facebook for local consumer businesses, and LinkedIn for B2B. Start where your customers "
             "already spend time."),
            ("Do I need to run ads as well as post?",
             "Organic posting builds trust with people who already know you; ads reach new local customers faster."),
        ],
    },
    "blog-contractor-marketing": {
        "title": "Marketing for Contractors and Home Service Businesses: How to Get More Leads | AiWorx",
        "h1": "Marketing for contractors: how to get more leads",
        "desc": ("A practical marketing plan for roofers, HVAC, plumbing, electrical, remodeling and other home service businesses "
                 "in the US: Google Business Profile, local SEO, Google Ads, Meta ads and fast follow-up."),
        "lead": "The channels that bring calls for roofers, HVAC, plumbers and other home service pros.",
        "kicker": "Strategy", "blog_kick": "Strategy", "date": _D, "img": "work-plumbing",
        "related": ["blog-local-seo-2026", "blog-google-ads-management", "blog-landing-pages"],
        "short": ("Contractors get the most leads from five things working together: a complete Google Business Profile with steady "
                  "reviews, a fast website with one page per service and area, Google Ads (including Local Services Ads where "
                  "available) for people searching now, Meta ads with a local offer for people not searching yet, and answering "
                  "every call and form within minutes."),
        "takeaways": [
            "Win the map pack first: Google Business Profile and reviews.",
            "Give every service and every real service area its own page.",
            "Use Google Ads for urgent jobs and Meta ads for planned projects.",
            "Missed calls are lost jobs: answer fast or call back within minutes.",
        ],
        "a": [
            ("p", "Roofing, HVAC, plumbing, electrical, remodeling, landscaping and other home service businesses all have the same "
                  "goal: more calls from homeowners nearby, at a cost that leaves a profit."),
            ("h2", "1. Google Business Profile and reviews"),
            ("p", "For \"near me\" searches, the map pack often gets the call before any website. Choose the right primary category, "
                  "add services and service areas, post photos of real jobs and ask every happy customer for a review."),
            ("h2", "2. A website built for calls"),
            ("ul", [
                "A tap-to-call button at the top of every page on mobile.",
                "One page per service (for example roof repair, roof replacement, storm damage).",
                "Area pages only for places you really serve, with real projects there.",
                "Reviews, licenses, insurance and warranties shown clearly.",
            ]),
            ("h2", "3. Google Ads for urgent jobs"),
            ("p", "Searches like \"AC repair today\" or \"burst pipe plumber\" are urgent. Search ads and, where available in your trade, "
                  "Google Local Services Ads put you in front of them. See our <a href=\"/blog-google-ads-management\">Google Ads "
                  "management guide</a>."),
        ],
        "b": [
            ("h2", "4. Meta ads for planned projects"),
            ("p", "Remodels, new roofs, fences and landscaping are planned. Facebook and Instagram ads with a local offer and before "
                  "and after photos reach homeowners before they start searching."),
            ("h2", "5. Speed of follow-up"),
            ("p", "The first contractor to call back often wins the job. Use call tracking, text-back for missed calls and a simple "
                  "CRM so no lead waits."),
            ("quote", "In home services, the fastest good answer usually wins."),
            ("h2", "See it applied to your trade"),
            ("p", "We have written sample growth plans for <a href=\"/work/roofing-marketing\">roofing</a>, "
                  "<a href=\"/work/hvac-marketing\">HVAC</a>, <a href=\"/work/plumbing-marketing\">plumbing</a> and more on our "
                  "<a href=\"/work\">work page</a>. Or <a href=\"/contact\">book a free audit</a> for your business."),
        ],
        "faq": [
            ("What is the best marketing for contractors?",
             "For most contractors: Google Business Profile and reviews, a fast website with service pages, Google Ads for urgent "
             "jobs, and Meta ads for planned projects, backed by fast follow-up."),
            ("How do contractors get more leads?",
             "Show up in the map pack, run search ads for high-intent jobs, use local offers on Facebook and Instagram, and answer "
             "every lead within minutes."),
            ("Is SEO worth it for contractors?",
             "Yes. Local SEO brings steady calls without paying per click, though it takes a few months to build."),
        ],
    },
    "blog-choose-digital-marketing-agency": {
        "title": "How to Choose a Digital Marketing Agency in the USA: 10 Questions to Ask | AiWorx",
        "h1": "How to choose a digital marketing agency in the USA",
        "desc": ("What a full-service digital marketing agency does, the questions to ask before you hire one, red flags to avoid "
                 "and how to compare marketing agencies for small businesses in the USA."),
        "lead": "Ten questions that separate a good marketing partner from an expensive mistake.",
        "kicker": "Strategy", "blog_kick": "Strategy", "date": _D, "img": "work-limousine",
        "related": ["blog-agency-or-in-house", "blog-digital-marketing-cost-usa", "blog-roas-is-not-profit"],
        "short": ("Choose a digital marketing agency that understands your type of customer, explains exactly what it will do each "
                  "month, reports leads and revenue rather than vanity numbers, lets you own your accounts and content, and does "
                  "not lock you into a long contract. Ask for examples from businesses like yours and speak to one of their clients."),
        "takeaways": [
            "Match the agency to your customers: local, ecommerce or B2B.",
            "Ask for a clear monthly scope and the numbers they will report.",
            "Make sure you own your ad accounts, website and content.",
            "Avoid guaranteed rankings and long lock-in contracts.",
        ],
        "a": [
            ("p", "A full-service digital marketing agency handles several channels for you: SEO, social media, paid ads, content, "
                  "web design and branding. The right one becomes your marketing team; the wrong one burns budget for months."),
            ("h2", "10 questions to ask before you hire"),
            ("ol", [
                "Which businesses like mine have you worked with, and can I speak to one?",
                "What exactly will you do in the first 90 days?",
                "Which numbers will you report each month?",
                "Who will work on my account day to day?",
                "Do I own the ad accounts, analytics, website and content?",
                "How is ad spend handled: paid to the platform directly or through you?",
                "What does it cost, and what is not included?",
                "How long is the contract and the notice period?",
                "How often will we talk, and how fast do you reply?",
                "What would make you say we are not a good fit?",
            ]),
            ("p", "Here is <a href=\"/services\">what AiWorx does</a> and our <a href=\"/pricing\">published pricing</a>."),
        ],
        "b": [
            ("h2", "Red flags"),
            ("ul", [
                "Guaranteed first place on Google.",
                "Reports with impressions and followers but no leads or sales.",
                "The agency owns your ad account or website.",
                "Long contracts with high cancellation fees.",
                "No clear person responsible for your account.",
            ]),
            ("quote", "A good agency is easy to leave, and that is why clients stay."),
            ("h2", "Local agency or national agency?"),
            ("p", "Most marketing is done online, so a good agency can serve you from anywhere in the US. What matters more is "
                  "whether it knows your industry and your type of customer."),
            ("p", "Want to see how we would approach your business? <a href=\"/contact\">Book a free 30-minute call</a>."),
        ],
        "faq": [
            ("What does a full-service digital marketing agency do?",
             "It plans and runs several channels together, such as SEO, social media, paid ads, content, web design and branding, "
             "and reports the results."),
            ("How much does a digital marketing agency cost?",
             "It depends on scope. Small businesses often pay a few hundred to a few thousand dollars a month in fees plus ad spend. "
             "AiWorx plans are $249, $499 and $699 a month."),
            ("Do I need a local marketing agency?",
             "Not necessarily. Industry experience and clear reporting matter more than the agency's city."),
        ],
    },
    "blog-small-business-web-design": {
        "title": "Small Business Web Design: What a Website That Brings Leads Needs | AiWorx",
        "h1": "Small business web design: what a website that brings leads needs",
        "desc": ("What a conversion-focused small business website needs: speed, clear service pages, trust signals, calls to "
                 "action and SEO basics. What website design costs and how to brief a web design company."),
        "lead": "Speed, clear pages, proof and one obvious next step: the parts that turn visitors into leads.",
        "kicker": "Web design", "blog_kick": "Web design", "date": _D, "img": "work-window-door",
        "related": ["blog-landing-pages", "blog-local-seo-2026", "blog-seo-services-small-business"],
        "short": ("A small business website brings leads when it loads fast on a phone, explains in one sentence who you help and "
                  "how, has a page for every main service, shows proof (reviews, photos, guarantees), makes the next step obvious "
                  "with a call button or short form, and is built so Google can read it. AiWorx web design starts from $500."),
        "takeaways": [
            "Design for phones first; most visitors arrive on mobile.",
            "One page per service helps both visitors and Google.",
            "Proof near every button: reviews, photos, guarantees.",
            "Measure form fills and calls, not just visits.",
        ],
        "a": [
            ("p", "A website is often the second impression after your Google profile or an ad. It has a few seconds to answer three "
                  "questions: is this what I need, can I trust them, and what do I do next?"),
            ("h2", "What a conversion-focused website needs"),
            ("ol", [
                "<strong>Speed:</strong> pages that load quickly on a phone. Google's "
                "<a href=\"https://web.dev/articles/vitals\" rel=\"noopener\" target=\"_blank\">Core Web Vitals</a> are the benchmark.",
                "<strong>A clear headline:</strong> who you help, with what, and where.",
                "<strong>Service pages:</strong> one per main service, with prices or ranges and FAQs.",
                "<strong>Proof:</strong> reviews, real photos, certifications and guarantees.",
                "<strong>One clear action:</strong> a call button and a short form on every page.",
                "<strong>SEO basics:</strong> unique titles, headings, fast images and a sitemap.",
            ]),
            ("p", "See our <a href=\"/service-web-design\">web design service</a>."),
        ],
        "b": [
            ("h2", "What does small business web design cost?"),
            ("p", "Simple brochure sites cost less than sites with many service pages, booking systems or online stores. AiWorx web "
                  "design starts from $500 as a one-off project (<a href=\"/pricing\">see pricing</a>)."),
            ("quote", "A beautiful website that nobody contacts is an expensive brochure."),
            ("h2", "How to brief a web design company"),
            ("ul", [
                "Your top three services and the areas you serve.",
                "Who your best customers are and what they ask before buying.",
                "Three websites you like, and why.",
                "The one action you want visitors to take.",
            ]),
            ("p", "Want feedback on your current site? <a href=\"/contact\">Book a free audit</a>."),
        ],
        "faq": [
            ("How much does a small business website cost?",
             "It depends on the number of pages and features. AiWorx web design starts from $500 as a one-off project."),
            ("What makes a website convert visitors into leads?",
             "Fast loading, a clear headline, service pages, visible proof and one obvious next step such as a call button or "
             "short form."),
            ("Does web design affect SEO?",
             "Yes. Speed, structure, headings, titles and mobile usability all affect how Google reads and ranks your pages."),
        ],
    },
})
