# Service catalogue for OpenAgent service pages.
# Edit copy here, then run:  python tools/build_services.py
# Copy is original (written for OpenAgent). Do not paste competitor text here.

GENERIC_WHY = [
    ("fa-user-check", "You talk to the people doing the work", "No account managers in between. Your messages go to me, the founder, or to the specialist running {short}."),
    ("fa-file-signature", "Scope in writing before anything starts", "Deliverables, timeline, price and reporting are agreed in writing first, so there are no surprises later."),
    ("fa-chart-simple", "Plain-language reporting", "You get the numbers that matter for {short}, what they mean, and what changes next. No vanity metrics."),
    ("fa-shield-halved", "Honest about what's realistic", "No guaranteed rankings, sales or overnight results. You get a clear plan and real effort, not empty promises."),
]

SERVICES = [
    {
        "slug": "website-development",
        "name": "Website Development & Optimization",
        "short": "your website",
        "nav": "Website Development",
        "icon": "fa-solid fa-laptop-code",
        "title": "Website Development Services & Web Design | OpenAgent",
        "desc": 'Website development and web design for growing businesses: fast, mobile-first sites and landing pages that rank, load quickly and turn visitors into enquiries.',
        "answer": ('What does website development include?', ['Website development is the planning, design and build of a site that loads fast, works on every phone and makes the next step obvious for a visitor. For a growing business that usually means a clear offer, a short path to contact, clean technical SEO and tracking on every form and call.', 'At OpenAgent the work starts with a written scope: which pages you need, what each one should achieve and how success will be measured. The web specialist on my team then builds or fixes the site, often on WordPress or Webflow so you can edit it yourself. Before launch, speed, mobile layout, forms and analytics are all tested, and I stay your single point of contact throughout.']),
        "h1": "Website Development <strong>That Turns Visitors Into Customers.</strong>",
        "kicker": "Fast, mobile-first and built to convert",
        "lede": "A website is often the first real conversation a customer has with your business. My team builds and improves websites and landing pages that load fast, read clearly on a phone and make the next step obvious.",
        "problem_h": "Is Your Website Losing You Customers?",
        "problem_sub": "Slow pages and unclear messages quietly cost you enquiries every day.",
        "problem_p": "Many business websites look fine but don't do their job. Pages take too long to load, the offer is buried, the contact form breaks on mobile and nobody knows which pages actually bring leads. We fix the foundations first, then improve the pages that matter most.",
        "issues": ["Slow loading on mobile", "Visitors leave without contacting you", "Outdated design that hurts trust", "No tracking of forms, calls or sales", "Hard to update without a developer"],
        "promise": "Every site we build is planned around one question: what should a visitor do next? Speed, structure, copy and tracking all support that answer.",
        "core_h": "From First Wireframe to a Website That Works",
        "core_p": "Whether you need a new site, a redesign or a few high-impact fixes, the work is scoped around your goals and the pages your customers actually use.",
        "core": [
            ("Business Websites", "Clean, professional sites for service businesses, brands and B2B companies."),
            ("Landing Pages for Ads", "Focused pages that match your Meta or Google Ads offer."),
            ("WordPress & Webflow Builds", "Sites you can update yourself without touching code."),
            ("Speed & Core Web Vitals", "Image, code and hosting fixes so pages load fast."),
            ("Conversion Improvements", "Clearer offers, better forms and stronger calls to action."),
            ("Technical SEO Setup", "Clean structure, metadata and schema from day one."),
            ("Tracking & Analytics", "GA4, form and call tracking so you can see what works."),
            ("Ongoing Care", "Updates, backups and small changes when you need them."),
        ],
        "industries": ["Local Service Businesses", "E-commerce Brands", "B2B & Professional Services", "Clinics & Wellness", "Real Estate & Property", "Startups & New Launches"],
        "faq": [
            ("How long does a new website take?", "A focused business site usually takes 2 to 6 weeks depending on pages, content and revisions. You get a timeline in writing before work starts."),
            ("Can you improve my existing site instead of rebuilding it?", "Yes. Often a set of targeted fixes to speed, structure and key pages is the better first step. I'll tell you honestly which option makes sense."),
            ("Will I be able to edit the site myself?", "Yes. Sites are built on platforms like WordPress or Webflow so you can update text and images without a developer."),
            ("Do you guarantee more leads?", "No one can honestly guarantee that. What we do is remove the obvious blockers, track results properly and keep improving based on real data."),
        ],
    },
    {
        "slug": "shopify-development",
        "name": "Shopify Development",
        "short": "your Shopify store",
        "nav": "Shopify Development",
        "icon": "fa-brands fa-shopify",
        "title": "Shopify Store Development Services & Experts | OpenAgent",
        "desc": 'Shopify store development services for growing brands: store setup, theme customization, speed fixes and app cleanup so shoppers get through checkout.',
        "answer": ('What does a Shopify developer do?', ['A Shopify developer sets up, customizes and fixes Shopify stores so they load fast and sell well. That covers theme changes, product and collection structure, apps, checkout settings, speed improvements and the tracking that tells you which products and pages actually bring in sales.', 'At OpenAgent, the Shopify specialist on my team works from a written scope, whether you are launching a first store or improving one that already sells. Common jobs are removing slow or unused apps, cleaning up theme code, improving product pages and fixing mobile layout problems. You get a plain list of what changed and why, and I handle all communication so you always know where the project stands.']),
        "h1": "Shopify Development <strong>That Makes Buying Easy.</strong>",
        "kicker": "Store setup, themes, speed and apps",
        "lede": "A Shopify store earns money when shoppers find the right product and get through checkout without friction. Our Shopify store development services cover setup, customization and fixes for growing brands, from a first launch to a store that already sells and needs to sell better.",
        "problem_h": "Getting Visits but Not Enough Sales?",
        "problem_sub": "Small problems in a store add up to abandoned carts.",
        "problem_p": "Many Shopify stores run on a theme that was never fully set up. Product pages load slowly, collections are hard to browse, apps conflict with each other and nobody is sure the tracking is right. We fix the store's foundations first, then improve the pages that lead to a sale.",
        "issues": ["Slow product and collection pages", "Too many apps slowing the store down", "A theme that breaks when you change it", "Shipping and checkout settings that confuse buyers", "No reliable tracking from add-to-cart to purchase"],
        "promise": "Every change is judged by one test: does it make it easier for a shopper to find a product and buy it?",
        "core_h": "From Store Setup to a Store That Sells",
        "core_p": "Launching a new store, moving from another platform or fixing one that already runs: the work is scoped around your products and the way your customers shop.",
        "core": [
            ("New Store Setup", "Theme, products, collections, payments, shipping and taxes set up properly."),
            ("Theme Customization", "Sections and templates shaped to your brand, without hacks that break on updates."),
            ("Product & Collection Pages", "Layouts, filters and content that help shoppers choose."),
            ("Speed Optimization", "Image, app and theme fixes so pages load fast on phones."),
            ("App Setup & Cleanup", "The apps you need set up correctly, and the ones you don't removed."),
            ("Store Migration", "Products, customers and orders moved from WooCommerce or other platforms."),
            ("Tracking & Pixels", "GA4, Meta pixel and purchase events checked from product view to order."),
            ("Ongoing Support", "Monthly fixes, updates and small improvements when you need them."),
        ],
        "industries": ["Fashion & Apparel", "Beauty & Skincare", "Home & Lifestyle", "Health & Supplements", "Food & Beverage", "New Brand Launches"],
        "faq": [
            ("Do I need a Shopify plan before we start?", "Yes. The store and its subscription stay in your name, so you own everything. I can help you choose a plan that fits your size."),
            ("Can you work on my existing theme?", "Yes. Improving the theme you already have is often better than starting over. I'll tell you honestly if a new theme makes more sense."),
            ("Can you move my store from WooCommerce?", "Yes. Products, collections, customers and order history can usually be moved, and old URLs redirected so you keep your search traffic."),
            ("How much does Shopify store development cost?", "It depends on the scope: a new store with a ready-made theme costs far less than a custom theme, a migration or ongoing support. After a short call about your products and goals, you get a written quote with a fixed scope, so the price does not change halfway through."),
            ("Do you guarantee more sales?", "No. Sales depend on your products, prices and traffic. What we do is remove what gets in the shopper's way and track results properly."),
        ],
    },
    {
        "slug": "shopify-seo",
        "name": "Shopify SEO Services",
        "short": "your Shopify SEO",
        "nav": "Shopify SEO",
        "icon": "fa-solid fa-store",
        "title": "Shopify SEO Services for Growing Stores | OpenAgent",
        "desc": "Shopify SEO services for growing stores: collection and product page SEO, technical fixes and buying guides, with a written scope before work starts.",
        "answer": ("What are Shopify SEO services?", ["Shopify SEO services help a Shopify store show up on Google when people search for the products it sells. The work covers collection and product pages, the way Shopify builds its URLs, theme and app speed, structured data, and content that answers buying questions.", "At OpenAgent, the SEO specialist on my team starts with your collection pages, because they usually match the searches shoppers make before they have picked a product. Next come best-selling products and technical fixes. When a fix needs theme code, our Shopify specialist handles it, so you don't get a list of problems with nobody to fix them."]),
        "h1": "Shopify SEO Services <strong>That Help Shoppers Find You.</strong>",
        "kicker": "Collections, products, speed and content",
        "lede": "If most of your sales depend on ads, every order has a cost before it ships. My team improves the collection pages, product pages and technical setup of your Shopify store so more shoppers can find you through search.",
        "problem_h": "Is Your Shopify Store Hard to Find on Google?",
        "problem_sub": "A good-looking store can still be almost invisible in search.",
        "problem_p": "Many Shopify stores have collections with a one-word title and no text, product descriptions copied from the supplier, and apps that slow every page. Google can crawl the store, but it finds little reason to rank it. We find what is holding your store back and fix the most valuable pages first.",
        "issues": ["Collection pages with no useful text", "Internal links to duplicate product URLs", "Supplier descriptions used by other stores", "Too many apps slowing the store down", "Traffic lost after moving to Shopify"],
        "promise": "You will know which pages we are working on, which search each one targets and why it matters to your sales.",
        "core_h": "SEO Built Around How Shopify Works",
        "core_p": "Shopify decides parts of your store's structure for you, so general SEO advice does not always fit. We work with those rules and put the effort into the pages most likely to bring buyers.",
        "core": [("Shopify SEO Audit", "Theme, apps, URLs, indexing and content checked, with fixes ranked by impact."), ("Keyword Map", "One clear target search for each important collection and product."), ("Collection Page SEO", "Titles, headings, buying advice and links that match how shoppers search."), ("Product Page SEO", "Original descriptions, image alt text and answers to common buyer questions."), ("Technical Fixes", "Duplicate URLs, redirects, broken links and slow theme or app code."), ("Product Schema", "Structured data for price, stock and reviews, checked for errors."), ("Buying Guides", "Helpful articles that lead readers to the right collection."), ("Monthly Report", "Organic clicks, sales and page changes explained in plain English.")],
        "compare": {
            "h": "What Shopify Handles, and What Still Needs Work",
            "p": "Shopify gives you a solid starting point for SEO. It does not choose your keywords, write your pages or keep your apps under control.",
            "cols": [
                ("Shopify handles", "check", ["Creates your sitemap and robots.txt file", "Provides canonical tags for themes to use", "Tells search engines not to crawl many filtered collection pages", "Hosts your store on a secure connection"]),
                ("We work on", "bullseye", ["Collections matched to real searches", "Product links that use one main address", "Speed lost to apps and heavy theme sections", "Redirects for renamed or deleted pages", "Content that gives Google a reason to rank you"]),
            ],
            "note": 'Want to check your own store first? Read our guides to <a href="../blog/ecommerce-category-page-seo.html">collection page SEO</a> and <a href="../blog/shopify-store-speed.html">Shopify store speed</a>. If your theme needs bigger changes, see our <a href="shopify-development.html">Shopify development service</a>.',
        },
        "steps": {
            "h": "What Happens in the First 90 Days",
            "p": "The exact plan depends on your store, but this is the usual order of work.",
            "items": [("magnifying-glass-chart", "Weeks 1 to 2: Audit", "We review your store, Search Console data and competitors, then agree the priority pages with you."), ("bullseye", "Weeks 3 to 4: Fix", "We fix the technical problems that affect the most pages and set up reporting."), ("store", "Month 2: Collections", "We improve your main collections and best-selling products, one target search at a time."), ("book-open", "Month 3: Content", "We publish buying guides, strengthen internal links and review the first results with you.")],
        },
        "fit": {
            "h": "Is Shopify SEO Right for Your Store?",
            "p": "SEO is a longer-term channel. It is better to know that before you spend money on it.",
            "cols": [
                ("A good fit if", "check", ["Your products already sell through ads, social media or repeat customers", "People search Google for the kind of products you sell", "You can give SEO at least six months", "You want to rely less on paid ads over time"]),
                ("Not the right time if", "xmark", ["You need sales this week", "You have not tested whether your product sells", "You want a guaranteed number one ranking", "Your product range changes completely every few weeks"]),
            ],
            "note": 'If you need sales sooner, paid ads are usually the better first step. See our <a href="google-ads.html">Google Ads</a> and <a href="meta-ads.html">Meta Ads</a> services.',
        },
        "industries": ["Fashion & Apparel", "Beauty & Fragrance", "Home & Furniture", "Health & Supplements", "Food & Beverage", "Niche & Specialty Stores"],
        "faq": [("How much do Shopify SEO services cost?", "It depends on the size of your store, its current condition and how competitive your products are. A one-time audit costs less than monthly work across hundreds of products. After a short call you get a written quote with a fixed scope."), ("How long does Shopify SEO take?", "As a rough guide, expect early signs within three months and clearer results in six to twelve. An established store with technical problems can move faster than a new store with no history."), ("Is Shopify good for SEO?", "Yes. It covers many of the technical basics, such as sitemaps and secure hosting. The limits are mostly fixed URL paths like /products/ and /collections/, plus speed problems caused by apps. Neither stops a well-run store from ranking."), ("Is a Shopify SEO app enough?", "An app can help with small jobs such as image alt text or finding broken links. It cannot decide which searches matter to your business or make your collection pages more useful than a competitor's."), ("Should I hire a Shopify SEO expert or an agency?", "A solo expert gives you direct contact, while an agency can cover more kinds of work. OpenAgent sits between the two: you deal with me directly, and a small team handles SEO and Shopify development."), ("Can you help if I lost traffic after moving to Shopify?", "Yes. We compare your old and new URLs, look for missing redirects and lost content, and fix the pages that brought the most traffic first. How much returns depends on what changed and how long ago."), ("Do you guarantee first-page rankings?", "No. Nobody controls Google's results, so be careful with anyone who promises them. You get a clear plan, the agreed work and honest reporting.")],
    },
    {
        "slug": "search-engine-optimization",
        "name": "Search Engine Optimization",
        "short": "your SEO",
        "nav": "Search Engine Optimization",
        "icon": "fa-solid fa-magnifying-glass-chart",
        "title": "SEO Services & SEO Consultant for Businesses | OpenAgent",
        "desc": 'SEO services for growing businesses: technical fixes, keyword research and content that helps the right pages rank on Google and turn search visits into leads.',
        "answer": ('What do SEO services include?', ['SEO services improve how a website appears in Google and other search engines so the right people find it when they search. The work covers three areas: technical fixes that help pages get crawled and indexed, content that answers what buyers search for, and links and mentions that build trust.', 'At OpenAgent, the SEO specialist on my team starts with an audit of your site and your search data, then agrees a written plan with clear priorities. Monthly work usually mixes technical fixes, page improvements and new content aimed at keywords with buying intent. Reports show rankings, organic traffic and leads, and realistic timelines are set in the first conversation, because SEO builds over months rather than weeks.']),
        "h1": "SEO Services <strong>That Bring the Right Visitors.</strong>",
        "kicker": "Technical, on-page, content and local SEO",
        "lede": "When customers search for what you sell, your business should be easy to find. My team improves the technical health, content and local presence of your site so it earns visibility for searches that actually lead to customers.",
        "problem_h": "Struggling to Show Up on Google?",
        "problem_sub": "If customers can't find you, they find a competitor instead.",
        "problem_p": "Many businesses have a website that barely appears in search. Pages aren't indexed properly, content doesn't match what people search for and the Google Business Profile is incomplete. SEO fixes those foundations and builds steady visibility over time.",
        "issues": ["Pages not showing up in Google", "Traffic that never turns into leads", "Technical errors and slow pages", "Weak or missing local listings", "Content that targets the wrong keywords"],
        "promise": "SEO is a long-term channel. We focus on the fixes and content most likely to move the needle for your business, and report progress in plain language every month.",
        "core_h": "Complete SEO, From Audit to Growth",
        "core_p": "Every engagement starts with an audit, then a prioritized plan so the most valuable work happens first.",
        "core": [
            ("SEO Audit", "A clear list of technical, content and authority issues to fix."),
            ("Keyword Research", "Find the searches your best customers actually use."),
            ("Technical SEO", "Indexing, speed, structure, schema and crawl fixes."),
            ("On-Page Optimization", "Titles, headings, content and internal links done properly."),
            ("Content Strategy", "Pages and articles that answer real customer questions."),
            ("Local SEO", "Google Business Profile and local citations for nearby customers."),
            ("Link Building", "Earning relevant, quality mentions from other sites."),
            ("Monthly Reporting", "Rankings, traffic and leads explained in plain language."),
        ],
        "industries": ["Local Service Businesses", "E-commerce Stores", "B2B & SaaS Companies", "Clinics & Healthcare", "Legal & Professional Services", "Home Services & Trades"],
        "faq": [
            ("How long does SEO take to work?", "Most sites see early movement in 3 to 6 months, with stronger results building over time. It depends on competition and where your site starts."),
            ("Do you guarantee first-page rankings?", "No. Nobody controls Google's rankings, and guarantees are a red flag. We focus on the work most likely to improve visibility and report honestly on progress."),
            ("Do you do local SEO?", "Yes. Google Business Profile optimization and local citations are included where local customers matter to your business."),
            ("What do I need to provide?", "Access to your website, Google Search Console and Analytics, plus a short conversation about your customers and services."),
        ],
    },
    {
        "slug": "social-media-marketing",
        "name": "Social Media Marketing",
        "short": "your social media",
        "nav": "Social Media Marketing",
        "icon": "fa-solid fa-share-nodes",
        "title": "Social Media Marketing & Management Services | OpenAgent",
        "desc": 'Social media marketing for growing businesses: content planning, posting, community management and reporting on Instagram, Facebook, LinkedIn and TikTok.',
        "answer": ('What does social media management include?', ['Social media management is the planning, creation and publishing of content on your business profiles, plus replying to comments and messages and reporting on what works. The aim is a steady, recognisable presence that keeps your brand visible and turns followers into enquiries over time.', 'At OpenAgent, the social media specialist on my team builds a monthly content calendar around your offers, then produces and schedules posts on the platforms your customers actually use. Each post has one clear job: explain, prove or start a conversation. A monthly report covers reach, engagement and enquiries, and the plan is adjusted based on those numbers rather than on how many posts went out.']),
        "h1": "Social Media Marketing <strong>That Keeps Your Brand Visible.</strong>",
        "kicker": "Strategy, content, publishing and community",
        "lede": "Consistent, on-brand social media builds trust long before a customer contacts you. My team plans, creates and publishes content for your platforms every month, and keeps your community engaged in between.",
        "problem_h": "Posting Without a Plan?",
        "problem_sub": "Random posts and long silences make a brand easy to forget.",
        "problem_p": "Most businesses post in bursts, then go quiet when things get busy. Content doesn't match the platform, nobody replies to comments and there's no way to tell what's working. A simple monthly system fixes that.",
        "issues": ["Inconsistent posting", "Low engagement and reach", "Content that looks generic", "Comments and messages left unanswered", "No idea which posts bring customers"],
        "promise": "You get a monthly content calendar approved before the month starts, content made for each platform and a short report on what happened and what's next.",
        "core_h": "Everything Your Social Channels Need",
        "core_p": "Social media marketing covers the planning, the content and the daily care that keeps a brand active and believable.",
        "core": [
            ("Social Media Strategy", "Platforms, audience, tone and goals defined clearly."),
            ("Monthly Content Calendar", "Every post planned and approved before the month starts."),
            ("AI-Assisted Content Creation", "Graphics, captions, carousels and short videos, human-reviewed."),
            ("Reels & Short-Form Video", "Vertical video made for Instagram, Facebook and TikTok."),
            ("Publishing & Scheduling", "Content goes out on time, every week."),
            ("Community Management", "Comments and messages handled within the agreed scope."),
            ("Profile Optimization", "Bios, highlights and links set up to convert visitors."),
            ("Monthly Reporting", "Reach, engagement and follower growth explained simply."),
        ],
        "industries": ["E-commerce & Retail Brands", "Restaurants & Hospitality", "Clinics, Spas & Wellness", "Real Estate", "B2B & Professional Services", "Local Service Businesses"],
        "faq": [
            ("Which platforms do you manage?", "Usually Instagram, Facebook, LinkedIn and TikTok. We pick the ones where your customers actually spend time instead of trying to be everywhere."),
            ("How many posts per month?", "It depends on your package. Most businesses do best with a steady schedule they can sustain, typically 8 to 20 posts a month."),
            ("Do I approve content before it goes live?", "Yes. The monthly calendar and content are shared for approval before publishing."),
            ("Is social media marketing the same as paid ads?", "No. This is organic content and community. Paid campaigns are covered by Meta Ads or TikTok Marketing, and they work well together."),
        ],
    },
    {
        "slug": "google-ads",
        "name": "Google Ads Services",
        "short": "your Google Ads",
        "nav": "Google Ads Services",
        "icon": "fa-brands fa-google",
        "title": "Google Ads Management Services & PPC Consultant | OpenAgent",
        "desc": 'Google Ads management for growing businesses: search, shopping and Performance Max campaigns built around leads and sales, with clear monthly reporting.',
        "answer": ('What is Google Ads management?', ['Google Ads management is the setup and ongoing running of paid campaigns on Google Search, Shopping, YouTube and Performance Max. A good manager chooses keywords with buying intent, writes the ads, sets budgets and bids, and tracks which clicks turn into enquiries or sales.', 'At OpenAgent, the ads specialist on my team starts by checking your tracking, because campaigns cannot improve on data they do not have. Then comes a focused structure built around your best products or services, a negative keyword list to cut wasted spend, and landing pages that match each search. Every month you get a plain report on cost per lead or sale and what will change next.']),
        "h1": "Google Ads Management <strong>That Catches Ready-to-Buy Customers.</strong>",
        "kicker": "Search, Performance Max, Shopping and YouTube",
        "lede": "Google Ads puts your business in front of people who are already searching for what you sell. My team plans, builds and manages campaigns around one clear objective, whether that's calls, leads or sales.",
        "problem_h": "Spending on Google Ads Without Results?",
        "problem_sub": "Wasted clicks add up fast when campaigns aren't set up properly.",
        "problem_p": "Common problems include broad keywords that attract the wrong searches, no conversion tracking, ads sending people to a weak page and nobody reviewing search terms. Fixing the structure usually matters more than raising the budget.",
        "issues": ["High cost per click, few leads", "Ads showing for irrelevant searches", "No conversion tracking", "Landing pages that don't match the ad", "No clear reporting on what you get"],
        "promise": "Every campaign has one stated objective, proper tracking and a review schedule. You see what's spent, what came back and what changes next.",
        "core_h": "Google Ads Built Around Your Goal",
        "core_p": "From a first campaign to restructuring an existing account, the work is scoped around your offer, budget and the customers you want.",
        "core": [
            ("Account Audit", "Find wasted spend and missed opportunities in existing campaigns."),
            ("Keyword & Intent Research", "Target searches from people ready to act."),
            ("Search Campaigns", "Tightly themed ad groups with relevant ads."),
            ("Performance Max & Shopping", "Product and catalog campaigns for e-commerce."),
            ("YouTube & Display", "Awareness and remarketing across Google's network."),
            ("Conversion Tracking", "Calls, forms and purchases tracked properly in GA4 and Ads."),
            ("Ongoing Optimization", "Search terms, bids, ads and budgets reviewed regularly."),
            ("Clear Reporting", "Spend, leads and cost per result in plain language."),
        ],
        "industries": ["Home Services & Trades", "E-commerce Stores", "Legal & Professional Services", "Clinics & Healthcare", "B2B & SaaS Companies", "Local Businesses"],
        "faq": [
            ("What budget do I need for Google Ads?", "It depends on your market and what a customer is worth to you. After one conversation I'll suggest a realistic starting range. Ad spend is paid directly to Google."),
            ("How soon will I see results?", "Search campaigns can bring traffic within days, but most need a few weeks of data before they're properly optimized."),
            ("Do you guarantee leads or sales?", "No. Results depend on your offer, market, budget and website. We set up campaigns properly, track everything and report honestly."),
            ("Can you fix my existing account?", "Yes. An audit of your current account is often the best first step."),
        ],
    },
    {
        "slug": "ecommerce-seo",
        "name": "Ecommerce SEO Services",
        "short": "your store's SEO",
        "nav": "Ecommerce SEO",
        "icon": "fa-solid fa-cart-shopping",
        "title": "Ecommerce SEO Services for Online Stores | OpenAgent",
        "desc": 'Ecommerce SEO for online stores: category and product page optimization, technical fixes and content that helps shoppers find your products on Google.',
        "answer": ('What is ecommerce SEO?', ['Ecommerce SEO is search engine optimization built for online stores. It focuses on helping category and product pages rank for the searches shoppers make before they buy, while fixing the technical problems stores often have, such as duplicate pages from filters, slow loading and thin product descriptions.', 'At OpenAgent, the SEO specialist on my team starts with your category pages, because they usually match the broad searches with the most buying intent. Work then moves to product page copy, structured data, internal links and site speed. It suits WooCommerce, custom stores and other platforms, and reports show organic revenue, not just traffic, so you can see what the work is worth.']),
        "h1": "Ecommerce SEO <strong>That Grows Organic Sales.</strong>",
        "kicker": "WooCommerce, custom stores and other platforms",
        "lede": "Organic search can become one of your most profitable sales channels. My team optimizes product pages, category pages and the technical setup of your store so shoppers find your products without paying for every click.",
        "problem_h": "Is Your Store Invisible in Search?",
        "problem_sub": "Relying only on paid ads makes every sale more expensive.",
        "problem_p": "Online stores often have thin product descriptions, duplicate pages, weak category pages and technical issues that stop Google from understanding the catalog. Fixing them builds traffic that keeps working without ad spend.",
        "issues": ["Product pages not ranking", "Duplicate and thin content", "Slow store and poor mobile speed", "Weak category pages", "Too much dependence on paid ads"],
        "promise": "The work focuses on the pages closest to revenue first: categories and best-selling products, then content that supports them.",
        "core_h": "SEO Built for Online Stores",
        "core_p": "Ecommerce SEO has its own challenges, from large catalogs to faceted navigation. Each plan is built around your platform and product range.",
        "core": [
            ("Store SEO Audit", "Technical, content and structure issues ranked by impact."),
            ("Product Page Optimization", "Titles, descriptions and images that help products rank."),
            ("Category Page SEO", "Strong category pages that target high-intent searches."),
            ("Technical Fixes", "Duplicate content, canonicals, speed and indexing."),
            ("Product Schema", "Rich results with price, stock and review data."),
            ("Platform Setup & Fixes", "Work adapted to WooCommerce, custom stores and other platforms."),
            ("Content & Buying Guides", "Articles that bring shoppers into your categories."),
            ("Sales-Focused Reporting", "Organic traffic, revenue and top pages tracked monthly."),
        ],
        "industries": ["Fashion & Apparel", "Beauty & Skincare", "Home & Furniture", "Health & Supplements", "Electronics & Accessories", "Niche & Specialty Stores"],
        "faq": [
            ("Which platforms do you work with?", "WooCommerce, custom stores and most other major platforms. For Shopify stores we have a separate Shopify SEO service, because Shopify has its own rules for URLs, themes and apps."),
            ("How long until organic sales grow?", "Usually 3 to 6 months for meaningful movement, depending on competition, catalog size and your starting point."),
            ("Do you write product descriptions?", "Yes, where the scope includes it. Priority goes to best-sellers and high-potential products first."),
            ("Can SEO replace my paid ads?", "Over time it can reduce dependence on them. Most stores do best with both working together."),
        ],
    },
    {
        "slug": "meta-ads",
        "name": "Meta Ads Management",
        "short": "your Meta Ads",
        "nav": "Meta Ads Management",
        "icon": "fa-brands fa-meta",
        "title": "Meta Ads Agency: Facebook & Instagram Ads | OpenAgent",
        "desc": 'Meta Ads management for Facebook and Instagram: campaign setup, creative testing, pixel and Conversions API tracking, and reporting on cost per lead or sale.',
        "answer": ('What does Meta Ads management include?', ['Meta Ads management is the planning and running of paid campaigns on Facebook and Instagram. It covers audience strategy, ad creative, budgets, the Meta pixel and Conversions API, and regular testing to find which offers and formats bring in leads or sales at a cost the business can afford.', 'At OpenAgent, the ads specialist on my team begins with tracking, so Meta optimises on real results rather than guesses. Campaigns then test a small number of offers and creative angles, keep the winners and replace the rest. Retargeting reaches people who already visited or engaged. You get a monthly report on cost per lead or purchase, with plain notes on what is working and what changes next.']),
        "h1": "Meta Ads Management <strong>For Facebook &amp; Instagram Growth.</strong>",
        "kicker": "Facebook and Instagram ads with a clear objective",
        "lede": "Meta Ads create demand by putting your offer in front of the right people before they start searching. My team plans, creates and manages Facebook and Instagram campaigns built around leads, sales or booked calls.",
        "problem_h": "Struggling With High Ad Costs and Low Returns?",
        "problem_sub": "Boosting posts and hoping for the best rarely works.",
        "problem_p": "If you're spending on Facebook or Instagram ads that don't convert, you're not alone. Common causes are the wrong audience, tired creatives, broken tracking and no follow-up on leads. We fix the system, not just the ad.",
        "issues": ["Ads shown to the wrong audience", "Creatives that don't stop the scroll", "High costs and low conversions", "No pixel or conversion tracking", "Leads that never get followed up"],
        "promise": "Each campaign has one stated objective, proper tracking with Pixel and Conversions API, and a regular review of what's working and what's changing.",
        "core_h": "From Creative to Conversion: Everything Your Meta Ads Need",
        "core_p": "Whether you want more leads, more online sales or more booked calls, the work covers strategy, creative, tracking and optimization.",
        "core": [
            ("Funnel Strategy & Campaign Planning", "Map the customer journey so ads reach people at the right moment."),
            ("Scroll-Stopping Creatives", "Reels, carousels and image ads made for each placement."),
            ("Lead Generation Campaigns", "Instant forms and landing pages that capture real interest."),
            ("E-commerce & Catalog Ads", "Dynamic product ads and offers for online stores."),
            ("Retargeting & Lookalikes", "Bring back warm visitors and find people like your best customers."),
            ("Pixel, Events & CAPI", "Accurate tracking so you know what's really working."),
            ("WhatsApp & CRM Follow-Up", "Fast lead follow-up so enquiries don't go cold."),
            ("Clear Reporting", "Spend, results and cost per result explained simply."),
        ],
        "industries": ["E-commerce & Product Brands", "Real Estate & Property", "Clinics, Spas & Aesthetics", "Travel & Hospitality", "Coaches & Course Creators", "Local Service Businesses"],
        "faq": [
            ("How much should I spend on Meta Ads?", "There's no fixed number. It depends on your offer and market. I'll suggest a realistic starting budget after one conversation. Ad spend is paid directly to Meta."),
            ("Do you create the ad creatives?", "Yes. Images, carousels and short-form video ads can be included in the scope."),
            ("How quickly will I see results?", "Campaigns need a learning period, usually 1 to 3 weeks, before performance stabilizes and optimization becomes meaningful."),
            ("Do you guarantee results?", "No. Performance depends on your offer, creative, budget and market. You get proper setup, honest reporting and continuous improvement."),
        ],
    },
    {
        "slug": "tiktok-marketing",
        "name": "TikTok Marketing",
        "short": "your TikTok",
        "nav": "TikTok Marketing",
        "icon": "fa-brands fa-tiktok",
        "title": "TikTok Marketing Agency & TikTok Ads Management | OpenAgent",
        "desc": 'TikTok marketing for brands: short video content, TikTok Ads, creator partnerships and TikTok Shop support, planned around reach, engagement and sales.',
        "answer": ('What does TikTok marketing include?', ['TikTok marketing is the use of short video, paid ads and creators to reach new customers on TikTok. It can include organic content on your own account, TikTok Ads campaigns, partnerships with creators who already have your audience, and setting up TikTok Shop so viewers can buy without leaving the app.', 'At OpenAgent, the specialist on my team who runs TikTok starts by deciding which of those pieces fits your product and budget. Most brands begin with a content plan and a small ads test, then add creators or TikTok Shop once the message is proven. Video ideas are planned around hooks and real product use, and reports cover views, clicks and sales, not just follower counts.']),
        "h1": "TikTok Marketing <strong>That Gets Your Brand Seen.</strong>",
        "kicker": "Organic content, TikTok Ads and TikTok Shop",
        "lede": "TikTok rewards brands that feel native to the platform. My team helps businesses plan short-form content, run TikTok Ads and turn attention into followers, traffic and sales.",
        "problem_h": "Not Sure How to Make TikTok Work?",
        "problem_sub": "Repurposed ads and polished videos often fall flat on TikTok.",
        "problem_p": "Many brands post content that looks like an ad, get little reach and give up. TikTok needs hooks in the first seconds, native-feeling videos and a consistent rhythm. With the right approach it can reach new audiences fast.",
        "issues": ["Low views and reach", "Content that feels like an ad", "No clear posting strategy", "Ads that burn budget quickly", "No link between views and sales"],
        "promise": "You get a content plan built for TikTok, videos with strong hooks and, where it fits, ad campaigns tracked back to real results.",
        "core_h": "Organic and Paid TikTok, Under One Plan",
        "core_p": "TikTok works best when organic content and paid campaigns support each other.",
        "core": [
            ("TikTok Content Strategy", "Content pillars, formats and posting rhythm for your brand."),
            ("Short-Form Video Production", "AI-assisted, human-edited videos with strong hooks."),
            ("Trend & Hook Research", "Ideas grounded in what's working on the platform now."),
            ("TikTok Ads Campaigns", "In-feed ads, Spark Ads and conversion campaigns."),
            ("TikTok Shop Support", "Product listings and promotion for TikTok Shop sellers."),
            ("Creator & UGC Coordination", "Content from creators that feels authentic."),
            ("Pixel & Events Setup", "Tracking so ads optimize for real actions."),
            ("Performance Reporting", "Views, engagement and conversions explained clearly."),
        ],
        "industries": ["Fashion & Beauty Brands", "E-commerce Products", "Food & Restaurants", "Fitness & Wellness", "Apps & Consumer Tech", "Entertainment & Events"],
        "faq": [
            ("Is TikTok right for my business?", "If your customers are on TikTok and your product can be shown visually, it's often worth testing. I'll tell you honestly if it isn't a fit."),
            ("Do you make the videos?", "Yes. Video production can be included, and we can also work with footage you or creators provide."),
            ("Do you run TikTok Ads?", "Yes, including Spark Ads and conversion campaigns, with Pixel tracking set up properly."),
            ("Can you guarantee viral videos?", "No one can. The focus is on consistent, platform-native content that builds reach over time."),
        ],
    },
    {
        "slug": "chatgpt-ads",
        "name": "ChatGPT Ads Management",
        "short": "your ChatGPT Ads",
        "nav": "ChatGPT Ads Management",
        "icon": "fa-solid fa-robot",
        "title": "ChatGPT Ads Management & AI Visibility | OpenAgent",
        "desc": 'ChatGPT Ads management for early advertisers: setup, targeting, ad copy and tracking, plus an AI visibility audit so assistants describe your brand correctly.',
        "answer": ('What is ChatGPT Ads management?', ['ChatGPT Ads management is the setup and running of paid placements inside ChatGPT, where ads appear alongside answers to what people are asking. Because the channel is new, good management means careful testing, clear tracking and honest expectations about what the early data can and cannot show.', 'At OpenAgent, the specialist on my team who focuses on ChatGPT advertising sets up campaigns around the questions your buyers ask, writes ads that fit a conversational setting and connects tracking to your site. Tests start small, and results are compared with your other channels on cost per lead or sale. You get plain reporting and a clear call on whether the channel deserves more budget.']),
        "h1": "ChatGPT Ads Management <strong>For the New AI Search Era.</strong>",
        "kicker": "AI assistant ads and AI search visibility",
        "lede": "More customers now ask AI assistants what to buy and who to hire. My team helps businesses get ready for advertising inside ChatGPT where it's available, and make their brand easier for AI tools to understand and recommend.",
        "problem_h": "Is Your Brand Missing From AI Answers?",
        "problem_sub": "Search behaviour is shifting from search boxes to conversations.",
        "problem_p": "When someone asks an AI assistant for a recommendation, brands with clear, well-structured information are easier to surface. Most business websites aren't built for this yet, and AI advertising is still new and changing fast.",
        "issues": ["Brand not mentioned by AI assistants", "Website content AI tools can't parse", "Unsure how ChatGPT ads work", "No way to measure AI-driven traffic", "Competitors moving first"],
        "promise": "You get practical, honest guidance on a channel that's still evolving: what's available now, what to test and how to measure it.",
        "core_h": "Get Ready for AI-Driven Discovery",
        "core_p": "This service combines ad management on AI platforms, where available, with the content and technical work that improves AI visibility.",
        "core": [
            ("ChatGPT Ads Setup", "Campaign setup and management as the ad platform becomes available."),
            ("AI Visibility Audit", "How AI assistants currently describe your brand and competitors."),
            ("AI-Friendly Content", "Clear, factual pages that answer the questions customers ask."),
            ("Structured Data & llms.txt", "Technical signals that help AI tools understand your site."),
            ("Brand Mention Strategy", "Earn mentions on sources AI assistants rely on."),
            ("Offer & Message Testing", "Find the messages that work in conversational contexts."),
            ("Traffic & Lead Tracking", "Measure visits and enquiries coming from AI platforms."),
            ("Monthly Insights", "What changed in AI search and what to do next."),
        ],
        "industries": ["SaaS & Tech Companies", "Professional Services", "E-commerce Brands", "Education & Courses", "Health & Wellness", "B2B Service Providers"],
        "faq": [
            ("Are ChatGPT ads available now?", "Advertising inside ChatGPT is new and access is still rolling out. I'll explain what's available for your business today and help you prepare for what's coming."),
            ("What is AI search visibility?", "It's how easily AI assistants can find, understand and mention your business when users ask for recommendations."),
            ("Can you guarantee my brand gets mentioned?", "No. AI answers can't be controlled. The work improves the signals AI tools use, which raises your chances over time."),
            ("Does this replace SEO?", "No. Strong SEO and clear content are the foundation of AI visibility. They work together."),
        ],
    },
    {
        "slug": "saas-marketing",
        "name": "SaaS Digital Marketing",
        "short": "your SaaS marketing",
        "nav": "SaaS Digital Marketing",
        "icon": "fa-solid fa-cloud",
        "title": "SaaS Marketing Agency for B2B Software Companies | OpenAgent",
        "desc": 'SaaS marketing for software companies: positioning, paid acquisition, content and conversion work that brings in trials, demos and paying customers.',
        "answer": ('What does SaaS marketing include?', ['SaaS marketing is the work of bringing in trials, demo requests and paying customers for a software product. It covers positioning, website and pricing page copy, paid acquisition on Google, Meta and LinkedIn, content that answers buyer questions, and the onboarding emails that turn signups into active users.', 'At OpenAgent, the specialist on my team who handles SaaS work starts with your funnel: where signups come from, where they drop off and what a customer is worth. The plan then focuses on the weakest stage first, whether that is traffic, the trial or demo page, or activation. Reporting tracks cost per trial, demo and customer, so spend can be judged against revenue.']),
        "h1": "SaaS Digital Marketing <strong>Built Around Trials, Demos and MRR.</strong>",
        "kicker": "Acquisition, activation and growth for software",
        "lede": "SaaS marketing is about more than clicks. My team helps software companies attract the right users, turn them into trials and demos, and measure everything against pipeline and recurring revenue.",
        "problem_h": "Signups That Never Turn Into Customers?",
        "problem_sub": "Cheap clicks and vanity metrics don't pay for a SaaS business.",
        "problem_p": "Many SaaS teams run ads and publish content without a clear funnel. Trials don't activate, demos don't convert and nobody can say which channel brings paying customers. A connected strategy fixes that.",
        "issues": ["High cost per trial or demo", "Low trial-to-paid conversion", "Unclear positioning against competitors", "Content that doesn't drive signups", "No attribution to revenue"],
        "promise": "Every recommendation is tied to the metrics that matter for SaaS: qualified signups, activation, pipeline and MRR.",
        "core_h": "A Full-Funnel Plan for Software Companies",
        "core_p": "From early-stage startups to growing SaaS teams, the work is scoped around your stage, budget and sales model.",
        "core": [
            ("Positioning & Messaging", "Make your product's value clear in seconds."),
            ("Paid Acquisition", "Google, Meta and LinkedIn campaigns for trials and demos."),
            ("Landing Pages", "High-converting pages for each campaign and audience."),
            ("Content Marketing", "Articles and guides that attract your ideal users."),
            ("Free Trial & Demo Funnels", "Remove friction between first visit and signup."),
            ("Email Nurture & Onboarding", "Sequences that help trial users find value faster."),
            ("Retargeting", "Bring back visitors who didn't sign up the first time."),
            ("SaaS Metrics Reporting", "CAC, conversion rates and pipeline in one view."),
        ],
        "industries": ["B2B SaaS", "Productivity & Collaboration Tools", "Marketing & Sales Software", "Fintech & HR Tech", "Developer Tools", "Vertical SaaS"],
        "faq": [
            ("Do you work with early-stage startups?", "Yes. The scope is sized to your stage, often starting with positioning, a landing page and one acquisition channel."),
            ("Which channels work best for SaaS?", "It depends on your audience and price point. Google Search, LinkedIn and content usually lead for B2B, but I'll recommend based on your situation."),
            ("Can you work with our in-house team?", "Yes. We can run specific channels or support your team with strategy and execution."),
            ("Do you guarantee a CAC target?", "No. We set realistic benchmarks, test properly and report honestly against them."),
        ],
    },
    {
        "slug": "saas-seo",
        "name": "SaaS SEO",
        "short": "your SaaS SEO",
        "nav": "SaaS SEO",
        "icon": "fa-solid fa-chart-line",
        "title": "SaaS SEO Agency: Content & Technical SEO | OpenAgent",
        "desc": 'SaaS SEO for software companies: keyword strategy, comparison and use-case pages, technical fixes and content that brings in trials and demo requests.',
        "answer": ('What is SaaS SEO?', ['SaaS SEO is search engine optimization for software companies. It targets the searches buyers make while choosing a tool, such as problems to solve, use cases, integrations, alternatives and comparisons, so the right pages rank and turn visits into trials or demo requests rather than just traffic.', 'At OpenAgent, the SEO specialist on my team begins with keyword research mapped to your funnel, from early problem searches to high-intent comparison terms. Work then covers technical fixes, product and feature pages, comparison and alternative pages, and helpful articles. Reports track rankings, organic signups and demos, so you can see how search contributes to pipeline and not only to visits.']),
        "h1": "SaaS SEO <strong>That Turns Searches Into Signups.</strong>",
        "kicker": "Product-led content and technical SEO for software",
        "lede": "The best SaaS SEO brings in people actively looking for a solution like yours. My team builds content and technical foundations that attract qualified searchers and guide them toward a trial or demo.",
        "problem_h": "Blog Traffic That Never Converts?",
        "problem_sub": "Ranking for the wrong keywords looks good on a chart and does nothing for revenue.",
        "problem_p": "Many SaaS blogs target broad topics that attract readers who will never buy. Meanwhile, high-intent searches like comparisons, alternatives and use cases go to competitors. SaaS SEO should start where buying intent is highest.",
        "issues": ["Traffic that doesn't convert", "Competitors own comparison searches", "Thin feature and use-case pages", "Technical issues on JS-heavy sites", "No link between SEO and pipeline"],
        "promise": "Content is prioritized by buying intent: bottom-of-funnel pages first, then supporting content that builds topical authority.",
        "core_h": "SEO Built for Software Products",
        "core_p": "Each plan maps keywords to your funnel so every page has a clear job.",
        "core": [
            ("SaaS SEO Audit", "Technical health, content gaps and quick wins."),
            ("Intent-Led Keyword Mapping", "Keywords grouped by funnel stage and value."),
            ("Comparison & Alternative Pages", "Win searches from buyers comparing tools."),
            ("Use-Case & Feature Pages", "Pages that match how customers describe their problem."),
            ("Product-Led Content", "Articles that show your product solving real problems."),
            ("Technical SEO for SaaS", "Rendering, site structure, speed and indexing."),
            ("Link Earning", "Mentions from relevant industry sites and publications."),
            ("Signup-Focused Reporting", "Organic traffic tied to trials and demos."),
        ],
        "industries": ["B2B SaaS", "Marketing & Sales Tools", "HR & Recruiting Software", "Fintech Platforms", "Developer Tools", "Healthcare & Vertical SaaS"],
        "faq": [
            ("How is SaaS SEO different from normal SEO?", "It focuses on product-led and comparison content, longer sales cycles and measuring success in trials, demos and pipeline rather than just traffic."),
            ("How long until we see signups from SEO?", "Bottom-of-funnel pages can start contributing in a few months; broader authority builds over 6 to 12 months."),
            ("Do you write the content?", "Yes, with input from your team on product details so the content is accurate."),
            ("Do you guarantee rankings?", "No. We focus on the work most likely to improve visibility for valuable searches and report progress honestly."),
        ],
    },
    {
        "slug": "lead-generation",
        "name": "Lead Generation",
        "short": "your lead generation",
        "nav": "Lead Generation",
        "icon": "fa-solid fa-filter",
        "title": "B2B Lead Generation Services & Lead Funnels | OpenAgent",
        "desc": 'Lead generation for service and B2B businesses: landing pages, paid campaigns, lead forms and fast follow-up systems that turn interest into booked calls.',
        "answer": ('What does a lead generation service include?', ['A lead generation service brings in enquiries from people likely to buy and makes sure each one gets a fast reply. It usually combines a focused offer, landing pages or lead forms, paid campaigns on Google or Meta, tracking, and a follow-up process by WhatsApp, email or phone.', 'At OpenAgent, the specialist on my team who runs lead generation starts by defining what a qualified lead means for your business, so campaigns are judged on the right number. Then comes the offer, the page or form, the traffic source and the follow-up steps. Reports show cost per qualified lead and how many became calls or customers, not just how many forms were filled.']),
        "h1": "Lead Generation <strong>That Fills Your Pipeline With Real Enquiries.</strong>",
        "kicker": "Campaigns, landing pages and fast follow-up",
        "lede": "More leads only help if they're the right leads and someone follows up quickly. My team builds lead generation systems that combine targeted campaigns, focused landing pages and fast follow-up.",
        "problem_h": "Getting Leads That Go Nowhere?",
        "problem_sub": "Low-quality leads and slow follow-up waste most marketing budgets.",
        "problem_p": "Businesses often get form fills from people who never answer the phone, or good leads that wait days for a reply. Lead generation works when targeting, qualification and follow-up are designed together.",
        "issues": ["Too few enquiries", "Leads that don't qualify", "Slow follow-up and lost deals", "No idea which source brings sales", "High cost per lead"],
        "promise": "The goal is qualified enquiries, not just form fills. Every system includes tracking from first click to booked call where the scope covers it.",
        "core_h": "A Complete Lead Generation System",
        "core_p": "Each system is built around your offer, your ideal customer and how your team handles enquiries.",
        "core": [
            ("Offer & Audience Strategy", "Define who you want and what will make them enquire."),
            ("Paid Lead Campaigns", "Meta, Google and LinkedIn campaigns built for leads."),
            ("Landing Pages & Forms", "Focused pages with forms that qualify as they capture."),
            ("Lead Magnets", "Guides, checklists and offers that attract the right people."),
            ("Instant Follow-Up", "WhatsApp, SMS and email replies within minutes."),
            ("CRM Integration", "Every lead lands in one place with its source attached."),
            ("Lead Qualification", "Questions and scoring that filter out poor fits."),
            ("Cost-Per-Lead Reporting", "Leads, quality and cost by channel, every month."),
        ],
        "industries": ["Home Services & Contractors", "Real Estate & Mortgage", "Clinics & Healthcare", "Legal & Financial Services", "B2B Service Companies", "Education & Coaching"],
        "faq": [
            ("How many leads will I get?", "It depends on your market, offer and budget. I'll give you a realistic estimate after reviewing your situation, not a promised number."),
            ("Which channels do you use?", "Usually Meta Ads, Google Ads or LinkedIn, chosen based on where your customers are and how they buy."),
            ("Can you connect leads to my CRM?", "Yes. Leads can be sent to most CRMs, such as HubSpot, Zoho or Pipedrive."),
            ("What makes a lead 'qualified'?", "We define it together, based on budget, location, need and timing, so you only pay attention to the right enquiries."),
        ],
    },
]

# Old URLs -> new slug (redirect stubs)
REDIRECTS = {
    "ai-content-images-videos": "social-media-marketing",
    "social-media-management": "social-media-marketing",
    "performance-marketing": "meta-ads",
    "ai-agent-development": "social-media-marketing",
    "ai-automation": "social-media-marketing",
    "full-stack-development": "website-development",
    "meta-google-ads": "meta-ads",
    "app-development": "website-development",
    "gohighlevel": "lead-generation",
}

# Old URLs from earlier versions of the site that Google still shows. Each gets a
# redirect stub (meta refresh + canonical) at the old path, pointing to the closest
# live page. Paths are repo-relative; targets are root-relative live pages.
# Left as 404 on purpose: blog/ai-tools-small-business.html, refund.html (no
# matching page), about/, contact/, pricing/ (a folder next to about.html etc. can
# change how GitHub Pages serves /about).
OLD_URLS = {
    "services/index.html": "services.html",
    "services/social-media/index.html": "services/social-media-marketing.html",
    "services/meta-google-ads/index.html": "services/meta-ads.html",
    "services/ai-website-development/index.html": "services/website-development.html",
    "blog/index.html": "blogs.html",
    "blog.html": "blogs.html",
    "blog-post/index.html": "blogs.html",
    "pricing.html": "services.html",
    "blog/interior-design-clients-online.html": "services/social-media-marketing.html",
    "blog/meta-ads-real-estate-leads.html": "services/meta-ads.html",
    "blog/ai-chatbot-property-inquiries.html": "blog/speed-to-lead.html",
}

# --- Photos ---
# assets/images/services/<slug>-<slot>.webp. Stock photos from Unsplash (Unsplash License:
# free for commercial use, no attribution required). Replace a file with your own photo
# (same name) and update the alt text and size here, then rebuild. Optional "pos" sets
# the CSS object-position when the frame crops the photo.
IMAGES = {
    "website-development": {
        "hero": {
            "alt": "Laptop showing website code on a bright desk, a site being built",
            "w": 1200,
            "h": 799
        },
        "problem": {
            "alt": "Hands typing on a laptop",
            "w": 1200,
            "h": 799
        },
        "core": {
            "alt": "Laptop with a glowing screen on a dark desk",
            "w": 1200,
            "h": 849
        }
    },
    "shopify-development": {
        "hero": {
            "alt": "Store owner managing a Shopify store on a laptop among clothing racks",
            "w": 1200,
            "h": 675
        },
        "problem": {
            "alt": "Shopper holding a card while buying on a laptop",
            "w": 1200,
            "h": 675
        },
        "core": {
            "alt": "Laptop showing an online store on a white table",
            "w": 1200,
            "h": 793
        }
    },
    "search-engine-optimization": {
        "hero": {
            "alt": "SEO traffic graphs on a laptop screen",
            "w": 1200,
            "h": 855
        },
        "problem": {
            "alt": "Performance dashboard on a laptop",
            "w": 1200,
            "h": 800
        },
        "core": {
            "alt": "Person reviewing a search report on a laptop",
            "w": 1200,
            "h": 904
        }
    },
    "social-media-marketing": {
        "hero": {
            "alt": "Person managing social media posts on a laptop and a phone",
            "w": 1200,
            "h": 800
        },
        "problem": {
            "alt": "Hands holding a phone with a social media feed",
            "w": 1200,
            "h": 1800
        },
        "core": {
            "alt": "Person working on a laptop at a desk",
            "w": 1200,
            "h": 800
        }
    },
    "google-ads": {
        "hero": {
            "alt": "Marketer reviewing a Google Ads analytics dashboard on a laptop",
            "w": 1200,
            "h": 800
        },
        "problem": {
            "alt": "Close-up of campaign performance charts on a screen",
            "w": 1200,
            "h": 864
        },
        "core": {
            "alt": "Laptop on a table outdoors",
            "w": 1200,
            "h": 822
        }
    },
    "shopify-seo": {
        "hero": {
            "alt": "Diagram of the path from a Google search to a Shopify collection page to a product page",
            "w": 1200,
            "h": 675
        },
        "problem": {
            "alt": "Example of one Shopify product with two web addresses, with the shorter /products/ address marked as the main one",
            "w": 1200,
            "h": 900
        },
        "core": {
            "alt": "Order of Shopify SEO work: collections first, then best-selling products, then buying guides",
            "w": 1200,
            "h": 750
        }
    },
    "ecommerce-seo": {
        "hero": {
            "alt": "Online seller checking an ecommerce order with boxes beside her",
            "w": 1200,
            "h": 800
        },
        "problem": {
            "alt": "Keyboard with a Buy key",
            "w": 1200,
            "h": 797
        },
        "core": {
            "alt": "Search performance report on a monitor",
            "w": 1200,
            "h": 732
        }
    },
    "meta-ads": {
        "hero": {
            "alt": "Hand holding a phone under a large like icon, illustrating Facebook and Instagram ads",
            "pos": "50% 32%",
            "w": 1200,
            "h": 1797
        },
        "problem": {
            "alt": "Person scrolling a social profile on a phone",
            "w": 1200,
            "h": 1500
        },
        "core": {
            "alt": "Laptop with code on a desk among plants",
            "w": 1200,
            "h": 800
        }
    },
    "tiktok-marketing": {
        "hero": {
            "alt": "Phone mounted on a tripod, ready to film TikTok videos",
            "w": 1200,
            "h": 1800
        },
        "problem": {
            "alt": "Creator filming himself on a phone",
            "w": 1200,
            "h": 679
        },
        "core": {
            "alt": "Woman photographing food with her phone",
            "w": 1200,
            "h": 1800
        }
    },
    "chatgpt-ads": {
        "hero": {
            "alt": "Robot and human hands reaching toward the letters AI, illustrating ChatGPT ads",
            "w": 1200,
            "h": 675
        },
        "problem": {
            "alt": "Smartphone open on the ChatGPT app asking what it can help with",
            "w": 1200,
            "h": 675
        },
        "core": {
            "alt": "3D letters AI on a dark digital background",
            "w": 1200,
            "h": 675
        }
    },
    "saas-marketing": {
        "hero": {
            "alt": "SaaS team planning marketing together on laptops",
            "w": 1200,
            "h": 801
        },
        "problem": {
            "alt": "Team meeting around a table with laptops",
            "w": 1200,
            "h": 822
        },
        "core": {
            "alt": "Team discussing a plan in a meeting room",
            "w": 1200,
            "h": 1799
        }
    },
    "saas-seo": {
        "hero": {
            "alt": "SaaS analytics data on a computer screen",
            "w": 1200,
            "h": 800
        },
        "problem": {
            "alt": "Open-plan software company office",
            "w": 1200,
            "h": 900
        },
        "core": {
            "alt": "Rising line chart on a screen",
            "w": 1200,
            "h": 800
        }
    },
    "lead-generation": {
        "hero": {
            "alt": "Smiling sales agent wearing a headset, following up on new leads",
            "w": 1200,
            "h": 801
        },
        "problem": {
            "alt": "Man on a phone call at his desk",
            "w": 1200,
            "h": 675
        },
        "core": {
            "alt": "Headset next to a laptop",
            "w": 1200,
            "h": 800
        }
    }
}
