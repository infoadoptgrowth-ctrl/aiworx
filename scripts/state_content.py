"""Content for the state pages (/digital-marketing-agency-<state>) and the /locations hub.

Rules for this file:
  * Only facts that are public and stable: metro areas, time zones, climate seasons, which state body
    licenses contractors. No invented client counts, results, offices or addresses.
  * AiWorx works with these states remotely (video call, phone, email). Do not claim an office in a state.
  * Each state page must say something specific about marketing in that state, so the pages are not
    copies of each other with the name swapped.
"""

STATES = [
    {
        "slug": "california", "name": "California", "abbr": "CA",
        "metros": ["Los Angeles", "San Diego", "San Francisco Bay Area", "Sacramento", "Fresno", "Inland Empire"],
        "tz": "Pacific Time",
        "lead": ("California has the largest economy in the US and some of the most expensive ad auctions in the country. "
                 "We help California businesses spend less per lead by targeting the right metro, the right language and the right season."),
        "notes": [
            ("Every metro is its own market",
             "Los Angeles, the Bay Area and San Diego behave like separate countries for ad costs. We split campaigns by metro "
             "so a cheap click in Fresno never pays for an expensive one in San Francisco."),
            ("Spanish-language search is big",
             "A large share of Californians search in Spanish. For many local services, a Spanish landing page and Spanish ad copy "
             "reach buyers your competitors ignore."),
            ("Privacy law shapes tracking",
             "California's privacy law (CCPA, amended by CPRA) gives visitors rights over their data. We set up cookie notices and "
             "consent-aware tracking so your reporting still works."),
            ("Contractors must show their license",
             "The Contractors State License Board (CSLB) licenses contractors, and the license number belongs in your ads and on "
             "your site. We build it into every ad and landing page."),
        ],
        "seasons": [
            ("Spring", "Home improvement, landscaping and solar enquiries rise as the weather settles."),
            ("Summer", "AC, pool and outdoor services peak inland; coastal demand stays steadier."),
            ("Fall", "Wildfire season drives demand for air quality, roofing checks and restoration."),
            ("Winter", "Rain brings leaks, gutters and drainage; retail and events peak for the holidays."),
        ],
        "faqs": [
            ("Do you work with businesses all over California?",
             "Yes. We work remotely with businesses anywhere in California, from Los Angeles and San Diego to Sacramento and the Central Valley, by video call, phone and email."),
            ("Why are Google Ads so expensive in California?",
             "Big metros like Los Angeles and San Francisco have many advertisers bidding for the same searches. Splitting campaigns by metro, using exact local terms and blocking wasted searches brings the cost per lead down."),
            ("Should my California business advertise in Spanish?",
             "If your customers speak Spanish, yes. Spanish ads usually face fewer competitors, so clicks can cost less. We write Spanish ads and landing pages rather than machine-translating the English ones."),
        ],
    },
    {
        "slug": "texas", "name": "Texas", "abbr": "TX",
        "metros": ["Houston", "Dallas–Fort Worth", "San Antonio", "Austin", "El Paso", "Rio Grande Valley"],
        "tz": "Central Time (El Paso: Mountain Time)",
        "lead": ("Texas is huge, fast-growing and split into very different markets. We help Texas businesses win calls in Houston, "
                 "Dallas–Fort Worth, San Antonio and Austin with local SEO, Google Ads and Meta ads built for each metro."),
        "notes": [
            ("Four big metros, four strategies",
             "Houston, Dallas–Fort Worth, San Antonio and Austin each have different competitors and costs. We build a separate "
             "campaign and landing page for each metro you serve."),
            ("Storms create sudden demand",
             "Spring hail in North Texas and hurricane season on the Gulf Coast create short spikes in roofing, restoration and "
             "tree work. We prepare storm-ready ads so you can switch them on the same day."),
            ("Bilingual buyers",
             "Many Texans search in Spanish, especially in South Texas, San Antonio and Houston. Bilingual ads and pages reach "
             "them without paying for the most crowded English searches."),
            ("Trade licenses are checked",
             "Texas licenses trades like plumbing, electrical and HVAC at state level. Showing your license in ads and on your "
             "Google Business Profile builds trust and avoids disapproved ads."),
        ],
        "seasons": [
            ("Spring", "Hail and severe storms bring roofing, siding and auto glass searches."),
            ("Summer", "Long heat drives AC repair, pools, pest control and energy upgrades."),
            ("Fall", "Hurricane clean-up, fencing and landscaping; back-to-school for local services."),
            ("Winter", "Freeze warnings push plumbing, heating and generator searches."),
        ],
        "faqs": [
            ("Do you work with businesses across Texas?",
             "Yes. We work remotely with businesses in Houston, Dallas–Fort Worth, San Antonio, Austin and the rest of Texas, by video call, phone and email."),
            ("Can you target only part of a Texas metro?",
             "Yes. Google Ads and Meta ads can target by city, ZIP code or radius, so you only pay for areas your team actually drives to."),
            ("How fast can storm ads go live?",
             "We prepare storm campaigns in advance, so they can usually go live the same day a storm hits your area."),
        ],
    },
    {
        "slug": "florida", "name": "Florida", "abbr": "FL",
        "metros": ["Miami–Fort Lauderdale", "Tampa Bay", "Orlando", "Jacksonville", "Southwest Florida", "Tallahassee"],
        "tz": "Eastern Time (western Panhandle: Central Time)",
        "lead": ("Florida's buyers change with the seasons: winter residents, tourists and hurricane season all move demand. "
                 "We help Florida businesses plan their marketing around those swings and stay visible all year."),
        "notes": [
            ("Seasonal residents",
             "Many people spend only the winter months in Florida. We shift budget and messaging to reach them while they are in "
             "the state and to win them back before they return."),
            ("Hurricane season planning",
             "Hurricane season runs from June 1 to November 30. Roofing, restoration, generators and shutters need ready-made "
             "campaigns and pages before a storm, not after."),
            ("Spanish and Portuguese speakers",
             "South Florida has large Spanish- and Portuguese-speaking communities. Ads in the customer's language often cost "
             "less and convert better."),
            ("Licensed contractors win trust",
             "Florida licenses contractors through the Department of Business and Professional Regulation (DBPR). We show your "
             "license number in ads and on your site, where buyers look for it."),
        ],
        "seasons": [
            ("Winter", "Seasonal residents and tourists peak: home services, dining, health care and events."),
            ("Spring", "Pre-storm roofing inspections, pest control and pool work."),
            ("Summer", "Hurricane season starts; AC repair and storm preparation lead searches."),
            ("Fall", "Storm repair and restoration; planning for the winter season."),
        ],
        "faqs": [
            ("Do you work with businesses all over Florida?",
             "Yes. We work remotely with businesses in Miami, Tampa, Orlando, Jacksonville and the rest of Florida, by video call, phone and email."),
            ("How should a Florida business plan for hurricane season?",
             "Build storm-ready ads and landing pages before June, keep your Google Business Profile hours up to date, and post updates during a storm so customers know you are working."),
            ("Can you run ads for winter residents only?",
             "Yes. We can raise budget during the winter months and target people who are in your area, or reach them in their home states before they travel."),
        ],
    },
    {
        "slug": "new-york", "name": "New York", "abbr": "NY",
        "metros": ["New York City", "Long Island", "Hudson Valley", "Albany", "Buffalo", "Rochester"],
        "tz": "Eastern Time",
        "lead": ("New York City is one of the most competitive ad markets in the world, and upstate New York is a very different one. "
                 "We help New York businesses get found without paying Manhattan prices for every click."),
        "notes": [
            ("NYC is crowded, upstate is not",
             "Clicks in Manhattan and Brooklyn cost far more than in Buffalo or Rochester. We split budgets by area so each "
             "dollar goes where it brings the cheapest real customer."),
            ("Neighborhood-level targeting",
             "In New York City, people search by neighborhood. Pages and ads for the neighborhoods you serve beat a single "
             "“New York” page."),
            ("Commuters and mobile search",
             "A lot of New York searching happens on phones, on the move. Fast mobile pages and click-to-call ads matter more "
             "here than almost anywhere."),
            ("Licenses and reviews",
             "New York City licenses home improvement contractors, and buyers read reviews closely. We help you show licenses "
             "and ask happy customers for honest reviews."),
        ],
        "seasons": [
            ("Winter", "Heating, plumbing, snow removal and holiday retail peak."),
            ("Spring", "Renovations, moving season and outdoor services begin."),
            ("Summer", "AC, events, tourism and home projects; city residents travel."),
            ("Fall", "Back-to-school, roofing and gutter work before winter."),
        ],
        "faqs": [
            ("Do you work with businesses in New York City and upstate?",
             "Yes. We work remotely with businesses in New York City, Long Island, the Hudson Valley and upstate New York, by video call, phone and email."),
            ("How do you keep ad costs down in New York City?",
             "We target only the boroughs and neighborhoods you serve, block searches that will not buy, and send clicks to fast pages built for each service."),
            ("Do I need a page for each NYC neighborhood?",
             "Only for neighborhoods where you really work and can say something useful. A few strong area pages beat dozens of copies."),
        ],
    },
    {
        "slug": "pennsylvania", "name": "Pennsylvania", "abbr": "PA",
        "metros": ["Philadelphia", "Pittsburgh", "Allentown–Lehigh Valley", "Harrisburg", "Lancaster", "Scranton–Wilkes-Barre"],
        "tz": "Eastern Time",
        "lead": ("Pennsylvania has two big metros at opposite ends of the state and many strong mid-size markets between them. "
                 "We help Pennsylvania businesses reach buyers in Philadelphia, Pittsburgh and everywhere in between."),
        "notes": [
            ("Two big metros, one state",
             "Philadelphia and Pittsburgh have different buyers and competitors. We plan separate campaigns for each and for "
             "growing areas like the Lehigh Valley and Lancaster."),
            ("Older homes, steady repair work",
             "Pennsylvania has many older houses, which keeps demand for plumbing, roofing, windows and heating steady. Search "
             "ads for repair terms bring in buyers with a real need."),
            ("Home improvement registration",
             "Pennsylvania requires home improvement contractors to register with the Attorney General's office, and the "
             "registration number belongs in your ads. We include it."),
            ("Cold winters change demand",
             "Freezing weather brings heating and burst-pipe emergencies. We prepare winter emergency ads in advance."),
        ],
        "seasons": [
            ("Winter", "Heating, frozen pipes and snow services lead searches."),
            ("Spring", "Roofing, windows, remodeling and landscaping projects begin."),
            ("Summer", "AC, decks, fencing and outdoor events."),
            ("Fall", "Gutters, roofing checks and heating tune-ups before winter."),
        ],
        "faqs": [
            ("Do you work with businesses across Pennsylvania?",
             "Yes. We work remotely with businesses in Philadelphia, Pittsburgh, the Lehigh Valley, Harrisburg and the rest of Pennsylvania, by video call, phone and email."),
            ("Do Pennsylvania contractors need to show anything in ads?",
             "Home improvement contractors must register with the Pennsylvania Attorney General and show their registration number. Check the current rules for your trade; we add the number to every ad and page."),
            ("Can you run ads in both Philadelphia and Pittsburgh?",
             "Yes, as separate campaigns, so each area gets its own budget, ads and landing page."),
        ],
    },
    {
        "slug": "new-jersey", "name": "New Jersey", "abbr": "NJ",
        "metros": ["Newark", "Jersey City", "Paterson", "Trenton", "South Jersey", "Jersey Shore"],
        "tz": "Eastern Time",
        "lead": ("New Jersey is small, crowded and wedged between the New York and Philadelphia markets. "
                 "We help New Jersey businesses win local customers town by town without paying for clicks they cannot serve."),
        "notes": [
            ("Two big media markets",
             "North Jersey shares its audience with New York City and South Jersey with Philadelphia. We fence ads to the "
             "towns you serve so you do not pay for clicks from across the river."),
            ("People search by town",
             "New Jersey has hundreds of towns close together, and buyers often add their town name to a search. Strong "
             "Google Business Profiles and pages for the towns you really serve help you show up."),
            ("Shore season",
             "The Jersey Shore gets busy in summer. Rentals, restaurants, events and home services there need campaigns "
             "that start before Memorial Day and slow after Labor Day."),
            ("Home improvement registration",
             "New Jersey requires home improvement contractors to register with the Division of Consumer Affairs and to show "
             "the registration number in their ads. We add it to every ad and page."),
        ],
        "seasons": [
            ("Winter", "Heating, frozen pipes, snow removal and holiday retail."),
            ("Spring", "Roofing, remodeling, landscaping and moving season."),
            ("Summer", "Shore tourism, events, AC and outdoor projects."),
            ("Fall", "Back-to-school, gutters and heating tune-ups."),
        ],
        "faqs": [
            ("Do you work with businesses across New Jersey?",
             "Yes. We work remotely with businesses in North, Central and South Jersey and at the Shore, by video call, phone and email."),
            ("Can you keep my ads out of New York City or Philadelphia?",
             "Yes. We target only the New Jersey towns, ZIP codes or radius you choose, and exclude areas you do not serve."),
            ("Do New Jersey contractors need to show anything in ads?",
             "Home improvement contractors must register with the New Jersey Division of Consumer Affairs and show their registration number. Check the current rules for your trade; we include the number in every ad and page."),
        ],
    },
    {
        "slug": "illinois", "name": "Illinois", "abbr": "IL",
        "metros": ["Chicago", "Chicago suburbs", "Rockford", "Peoria", "Springfield", "Champaign–Urbana"],
        "tz": "Central Time",
        "lead": ("Chicagoland is one of the biggest markets in the Midwest, and the rest of Illinois is far cheaper to advertise in. "
                 "We help Illinois businesses win customers in Chicago, the suburbs and downstate."),
        "notes": [
            ("City and suburbs are different",
             "People in Chicago neighborhoods and in suburbs like Naperville or Schaumburg search differently and compare "
             "different competitors. We build separate ads and pages for each."),
            ("Harsh winters",
             "Long, cold winters drive heating, plumbing and snow removal searches. Seasonal campaigns catch that demand "
             "when it arrives."),
            ("Roofers need a state license",
             "Illinois licenses roofing contractors at state level. Showing the license builds trust with careful buyers."),
            ("Downstate costs less",
             "Ads in Peoria, Springfield or Rockford cost much less than in Chicago. If you serve those areas, they often bring "
             "the cheapest leads."),
        ],
        "seasons": [
            ("Winter", "Heating, frozen pipes, snow removal and indoor events."),
            ("Spring", "Roofing after winter damage, landscaping and remodeling."),
            ("Summer", "AC, decks, events and outdoor services."),
            ("Fall", "Gutters, heating tune-ups and holiday planning."),
        ],
        "faqs": [
            ("Do you work with businesses across Illinois?",
             "Yes. We work remotely with businesses in Chicago, the suburbs and the rest of Illinois, by video call, phone and email."),
            ("Is it worth targeting the Chicago suburbs separately?",
             "Usually yes. Suburban buyers search by their own town name, and suburban clicks often cost less than city clicks."),
            ("When should an Illinois business start winter ads?",
             "Before the first cold snap. We prepare heating and plumbing emergency ads in the fall so they are ready the day temperatures drop."),
        ],
    },
    {
        "slug": "ohio", "name": "Ohio", "abbr": "OH",
        "metros": ["Columbus", "Cleveland", "Cincinnati", "Toledo", "Akron", "Dayton"],
        "tz": "Eastern Time",
        "lead": ("Ohio has several large cities of similar size instead of one giant metro. "
                 "We help Ohio businesses compete in Columbus, Cleveland, Cincinnati and beyond with local SEO and focused ads."),
        "notes": [
            ("Several mid-size metros",
             "Columbus, Cleveland and Cincinnati each support strong local businesses. Ad costs are lower than on the coasts, so "
             "a modest budget goes further."),
            ("Google Maps matters most",
             "In mid-size cities, the Google map pack decides many local purchases. A well-run Google Business Profile with "
             "real reviews is often the best first investment."),
            ("Four real seasons",
             "Snowy winters and warm summers create clear seasonal swings for home services, events and retail."),
            ("Trade licensing",
             "Ohio licenses some trades, such as HVAC, plumbing and electrical contractors, through the Ohio Construction "
             "Industry Licensing Board, and many cities add their own rules. We show your licenses where buyers look."),
        ],
        "seasons": [
            ("Winter", "Heating, plumbing and snow services peak."),
            ("Spring", "Roofing, windows and outdoor projects start."),
            ("Summer", "AC, events, decks and landscaping."),
            ("Fall", "Back-to-school, gutters and heating tune-ups."),
        ],
        "faqs": [
            ("Do you work with businesses across Ohio?",
             "Yes. We work remotely with businesses in Columbus, Cleveland, Cincinnati, Toledo, Akron, Dayton and the rest of Ohio, by video call, phone and email."),
            ("Is advertising cheaper in Ohio than in big coastal cities?",
             "Generally yes. Click costs in Ohio metros are usually lower, so the same budget buys more clicks. Exact costs depend on your industry."),
            ("What should an Ohio business do first?",
             "Usually your Google Business Profile and website basics: correct details, photos, services and a steady flow of honest reviews."),
        ],
    },
    {
        "slug": "georgia", "name": "Georgia", "abbr": "GA",
        "metros": ["Atlanta", "Savannah", "Augusta", "Columbus", "Macon", "Athens"],
        "tz": "Eastern Time",
        "lead": ("Metro Atlanta is one of the fastest-growing areas in the country, and the rest of Georgia is full of loyal local markets. "
                 "We help Georgia businesses keep up with that growth online."),
        "notes": [
            ("Atlanta is spread out",
             "Metro Atlanta covers many counties and suburbs. Buyers search by suburb, like Marietta or Alpharetta, so we target "
             "the areas you actually serve."),
            ("New residents need new providers",
             "People moving to Georgia need a new dentist, plumber, gym and school. Search ads and a strong Google profile catch "
             "them in their first weeks."),
            ("Hot, humid summers",
             "Long summers drive AC, pest control and pool searches. We plan budgets around that peak."),
            ("Contractor licensing",
             "Georgia licenses residential and general contractors at state level. Showing your license helps buyers choose you."),
        ],
        "seasons": [
            ("Spring", "Landscaping, pest control and home projects ramp up."),
            ("Summer", "AC repair, pools and outdoor services peak."),
            ("Fall", "Back-to-school, roofing and events."),
            ("Winter", "Heating, plumbing and holiday retail."),
        ],
        "faqs": [
            ("Do you work with businesses across Georgia?",
             "Yes. We work remotely with businesses in Atlanta, Savannah, Augusta and the rest of Georgia, by video call, phone and email."),
            ("How do you target people new to Atlanta?",
             "Search ads catch people looking for a new provider, and Meta ads can target areas with lots of new residents. A strong Google Business Profile helps both."),
            ("Do I need separate pages for Atlanta suburbs?",
             "Only for suburbs you really serve and can write something useful about. A few strong pages are better than many thin ones."),
        ],
    },
    {
        "slug": "north-carolina", "name": "North Carolina", "abbr": "NC",
        "metros": ["Charlotte", "Raleigh–Durham", "Greensboro", "Winston-Salem", "Asheville", "Wilmington"],
        "tz": "Eastern Time",
        "lead": ("North Carolina is growing fast, led by Charlotte and the Raleigh–Durham area. "
                 "We help North Carolina businesses stand out as new competitors arrive every year."),
        "notes": [
            ("Two fast-growing hubs",
             "Charlotte and Raleigh–Durham attract many new residents and businesses. Competition rises every year, so a solid "
             "SEO base pays off over time."),
            ("Mountains to coast",
             "Asheville, the Triad and Wilmington have very different buyers. We tailor messages to each region you serve."),
            ("Coastal storms",
             "Hurricanes and tropical storms reach the coast and inland. Restoration, roofing and tree services need ready "
             "storm campaigns."),
            ("Contractor licensing",
             "North Carolina licenses general contractors above a set project value, and trades like plumbing, HVAC and "
             "electrical have their own boards. We show your licenses in ads and on your site."),
        ],
        "seasons": [
            ("Spring", "Home projects, landscaping and pest control start."),
            ("Summer", "AC, pools and coastal tourism peak; hurricane season begins."),
            ("Fall", "Storm repair, roofing and back-to-school."),
            ("Winter", "Heating, plumbing and holiday retail."),
        ],
        "faqs": [
            ("Do you work with businesses across North Carolina?",
             "Yes. We work remotely with businesses in Charlotte, Raleigh–Durham, the Triad, Asheville, Wilmington and the rest of North Carolina, by video call, phone and email."),
            ("Is SEO worth it in a fast-growing market like Charlotte?",
             "Yes, because competition keeps rising. SEO work done now compounds, while ad costs tend to climb as more businesses arrive."),
            ("Can you run storm ads for the North Carolina coast?",
             "Yes. We prepare them before the season so they can go live as soon as a storm hits."),
        ],
    },
    {
        "slug": "michigan", "name": "Michigan", "abbr": "MI",
        "metros": ["Detroit", "Grand Rapids", "Lansing", "Ann Arbor", "Flint", "Kalamazoo"],
        "tz": "Eastern Time (four western Upper Peninsula counties: Central Time)",
        "lead": ("Michigan combines metro Detroit with strong West Michigan and college-town markets. "
                 "We help Michigan businesses reach local buyers through long winters and busy summers."),
        "notes": [
            ("Metro Detroit is many towns",
             "Buyers in Detroit's suburbs search by their own city name. We target the communities you serve instead of one "
             "broad area."),
            ("West Michigan is its own market",
             "Grand Rapids and the lakeshore have their own competitors and lower ad costs. They deserve their own campaigns."),
            ("Winter drives demand",
             "Heavy snow and cold make heating, plumbing, roofing and snow removal the biggest searches of the year."),
            ("Builder licensing",
             "Michigan licenses residential builders and maintenance contractors through the state. Show your license to "
             "build trust."),
        ],
        "seasons": [
            ("Winter", "Heating, snow removal, ice dams and frozen pipes."),
            ("Spring", "Roofing repairs, landscaping and remodeling."),
            ("Summer", "Lake tourism, events, decks and outdoor work."),
            ("Fall", "Heating tune-ups, gutters and holiday planning."),
        ],
        "faqs": [
            ("Do you work with businesses across Michigan?",
             "Yes. We work remotely with businesses in metro Detroit, Grand Rapids, Lansing, Ann Arbor and the rest of Michigan, by video call, phone and email."),
            ("How should a Michigan business plan for winter?",
             "Prepare heating, plumbing and snow ads in the fall, keep your Google Business Profile hours current, and post when you are taking emergency calls."),
            ("Are ads cheaper in West Michigan than metro Detroit?",
             "Often yes, but it depends on your industry. We measure cost per lead in each area and move budget to the cheaper one."),
        ],
    },
    {
        "slug": "arizona", "name": "Arizona", "abbr": "AZ",
        "metros": ["Phoenix", "Tucson", "Mesa", "Scottsdale", "Chandler", "Flagstaff"],
        "tz": "Mountain Standard Time all year (no daylight saving, except the Navajo Nation)",
        "lead": ("Arizona's heat, growth and winter visitors shape how people buy. "
                 "We help Arizona businesses in Phoenix, Tucson and beyond plan marketing around those patterns."),
        "notes": [
            ("Extreme summer heat",
             "In Phoenix and Tucson, AC repair, pool service and solar are urgent summer searches. We run fast, call-focused "
             "ads for these peaks."),
            ("Winter visitors",
             "Many seasonal residents arrive for the winter. Restaurants, health care, golf and home services see a second busy "
             "season."),
            ("No daylight saving time",
             "Arizona stays on Mountain Standard Time all year, so its time difference with other states changes twice a year. "
             "We schedule ads and calls in your local time."),
            ("Registrar of Contractors",
             "Arizona licenses contractors through the Registrar of Contractors (ROC). We put your ROC number in ads and on "
             "your site."),
        ],
        "seasons": [
            ("Spring", "Landscaping, pest control and pre-summer AC checks."),
            ("Summer", "AC repair, pools, solar and indoor activities peak."),
            ("Fall", "Monsoon damage repair, roofing and outdoor projects return."),
            ("Winter", "Winter visitors: dining, health care, events and home services."),
        ],
        "faqs": [
            ("Do you work with businesses across Arizona?",
             "Yes. We work remotely with businesses in Phoenix, Tucson, Mesa, Scottsdale, Chandler, Flagstaff and the rest of Arizona, by video call, phone and email."),
            ("How do you handle Arizona's summer peak?",
             "We raise budgets and run call-only ads for urgent services like AC repair during the hottest months, and pull back when demand drops."),
            ("Can you reach winter visitors before they arrive?",
             "Yes. Meta and Google ads can reach people in other states who are planning a winter stay, as well as those already in Arizona."),
        ],
    },
    {
        "slug": "tennessee", "name": "Tennessee", "abbr": "TN",
        "metros": ["Nashville", "Memphis", "Knoxville", "Chattanooga", "Clarksville", "Murfreesboro"],
        "tz": "Central Time (East Tennessee: Eastern Time)",
        "lead": ("Nashville's growth, Memphis's size and East Tennessee's mountain towns make Tennessee a varied market. "
                 "We help Tennessee businesses reach buyers in each region."),
        "notes": [
            ("Nashville is booming",
             "Nashville and nearby towns like Murfreesboro and Franklin keep adding residents and businesses. Early SEO work "
             "helps you stay ahead as competition grows."),
            ("Two time zones",
             "East Tennessee runs on Eastern Time and the rest of the state on Central. We schedule ads and call hours in your "
             "local time."),
            ("Tourism matters",
             "Nashville, Memphis and the Smoky Mountains draw visitors all year. Restaurants, rentals and events can target "
             "people planning trips."),
            ("Contractor licensing",
             "Tennessee licenses contractors above set project values through the Board for Licensing Contractors. Showing your "
             "license builds trust."),
        ],
        "seasons": [
            ("Spring", "Home projects, landscaping and tourism pick up."),
            ("Summer", "AC, events, music tourism and outdoor services."),
            ("Fall", "Mountain tourism, roofing and gutters."),
            ("Winter", "Heating, plumbing and holiday events."),
        ],
        "faqs": [
            ("Do you work with businesses across Tennessee?",
             "Yes. We work remotely with businesses in Nashville, Memphis, Knoxville, Chattanooga and the rest of Tennessee, by video call, phone and email."),
            ("Can you target tourists visiting Tennessee?",
             "Yes. Meta and Google ads can reach people planning trips to Nashville, Memphis or the Smoky Mountains, as well as visitors already there."),
            ("Do you handle both Central and Eastern time?",
             "Yes. Ads, call schedules and reports follow the time zone your business is in."),
        ],
    },
]

# sample plans (from the contractor/local-business work pages) mapped to the state they are set in
WORK_BY_STATE = {
    "texas": ["roofing", "hvac", "landscaping", "towing", "daycare", "party-rental"],
    "north-carolina": ["home-remodeling", "painting"],
    "pennsylvania": ["plumbing"],
    "arizona": ["concrete", "garage-door"],
    "california": ["electrical", "photo-booth"],
    "florida": ["water-damage-restoration", "home-health-care"],
    "ohio": ["window-door"],
    "tennessee": ["fencing"],
    "illinois": ["limousine"],
}

SERVICES = [
    ("SEO", "/service-seo", "From $250/mo", "Local and national SEO so buyers in your state find you on Google and Google Maps."),
    ("Paid ads", "/service-paid-ads", "From $300/mo + ad spend", "Google Ads and Meta ads targeted by state, metro, city or ZIP code."),
    ("Social media", "/service-social-media", "From $200/mo", "Posts, reels and community management for your local audience."),
    ("Content", "/service-content", "From $150/mo", "Blog posts and pages that answer the questions your local customers ask."),
    ("Web design", "/service-web-design", "From $500", "Fast websites and landing pages built to turn visits into calls."),
    ("Branding", "/service-branding", "From $350", "Logos and brand identity that look as good on a truck as on a phone."),
]

HUB = {
    "path": "locations",
    "title": "Digital Marketing Agency by State | AiWorx LLC USA",
    "desc": ("AiWorx LLC works with businesses across the United States. See how we approach marketing in California, Texas, "
             "Florida, New York and other large states."),
    "eyebrow": "Where we work",
    "h1": "Digital marketing for businesses in every US state",
    "lead": ("AiWorx LLC works remotely with businesses across the United States. Every market is different, so here is how we "
             "approach marketing in the largest states."),
    "faqs": [
        ("Do you only work with businesses in these states?",
         "No. We work with businesses in all 50 states. These pages cover the largest markets, where local details make the biggest difference."),
        ("Do you have offices in these states?",
         "We work remotely, by video call, phone and email. That keeps our prices low and lets us work with businesses anywhere in the US."),
        ("Can you target only my city or ZIP codes?",
         "Yes. Google Ads, Meta ads and local SEO can all be focused on the exact cities, ZIP codes or radius you serve."),
    ],
}
