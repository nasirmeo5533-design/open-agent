"""Build OpenAgent service pages from tools/services_data.py.

Run from the repo root:  python tools/build_services.py

It (1) writes services/<slug>.html for every service, (2) writes noindex
redirect stubs for old service URLs, (3) refreshes the services list in the
desktop dropdown, mobile menu and footer of every active page, and
(4) rewrites the service URLs in sitemap.xml.
"""
import glob
import html
import json
import os
from datetime import date
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from services_data import SERVICES, REDIRECTS, OLD_URLS, GENERIC_WHY, IMAGES  # noqa: E402

SITE = "https://open-agent.agency"
WA = "https://wa.me/923703159642"
TOOLS = [("meta.webp", "Meta"), ("google-ads.webp", "Google Ads"), ("google-analytics.webp", "Google Analytics"),
         ("search-console.webp", "Google Search Console"), ("semrush.webp", "SEMrush"), ("chatgpt.webp", "ChatGPT"),
         ("claude.webp", "Claude"), ("gemini.webp", "Google Gemini"), ("n8n.webp", "n8n"), ("zapier.webp", "Zapier")]
CSS_VER = "20261205b"
ORG_SAMEAS = [
    "https://x.com/Abeergrowth",
    "https://www.facebook.com/profile.php?id=61572143246804",
    "https://www.instagram.com/growthbot_02/",
    "https://www.linkedin.com/company/openagent.agency/",
]
PORTFOLIO_SLUGS = {"meta-ads", "social-media-marketing"}
READING = {
    "website-development": [('How Much Does a Small Business Website Cost? What You Are Actually Paying For', 'small-business-website-cost.html')],
    "shopify-development": [('Shopify Speed Optimization: Why Your Store Is Slow and What Fixes It', 'shopify-store-speed.html'), ('How Much Does a Small Business Website Cost? What You Are Actually Paying For', 'small-business-website-cost.html'), ('Ecommerce Category Page SEO: Why Collection Pages Often Outrank Products', 'ecommerce-category-page-seo.html'), ('Meta Conversions API: What It Is and Why Your Facebook Ads Need It', 'meta-conversions-api.html'), ("TikTok Shop vs TikTok Ads: What's the Difference and Which Is Better?", 'tiktok-shop-vs-tiktok-ads.html')],
    "shopify-seo": [('Ecommerce Category Page SEO: Why Collection Pages Often Outrank Products', 'ecommerce-category-page-seo.html'), ('Shopify Speed Optimization: Why Your Store Is Slow and What Fixes It', 'shopify-store-speed.html'), ('How Long Does SEO Take to Work? A Realistic Timeline', 'how-long-does-seo-take.html'), ('ROAS vs ROI: What Is the Difference for Store Owners?', 'roas-vs-roi.html')],
    "search-engine-optimization": [('How Long Does SEO Take to Work? A Realistic Timeline', 'how-long-does-seo-take.html'), ('Ecommerce Category Page SEO: Why Collection Pages Often Outrank Products', 'ecommerce-category-page-seo.html'), ('ChatGPT Ads Explained: How Advertising in ChatGPT Works', 'chatgpt-ads-explained.html')],
    "social-media-marketing": [('Should You Outsource Social Media Management? What to Keep In-House', 'outsource-social-media-management.html'), ('How Often Should a Business Post on Social Media?', 'social-media-posting-frequency.html'), ("TikTok Shop vs TikTok Ads: What's the Difference and Which Is Better?", 'tiktok-shop-vs-tiktok-ads.html')],
    "google-ads": [('ROAS vs ROI: What Is the Difference for Store Owners?', 'roas-vs-roi.html'), ('How Much Should a Small Business Spend on Google Ads?', 'google-ads-budget-small-business.html'), ('Meta Ads vs Google Ads: How to Choose for Your Business', 'meta-vs-google-ads.html'), ('ChatGPT Ads Explained: How Advertising in ChatGPT Works', 'chatgpt-ads-explained.html')],
    "ecommerce-seo": [('Ecommerce Category Page SEO: Why Collection Pages Often Outrank Products', 'ecommerce-category-page-seo.html'), ('Shopify Speed Optimization: Why Your Store Is Slow and What Fixes It', 'shopify-store-speed.html'), ('How Long Does SEO Take to Work? A Realistic Timeline', 'how-long-does-seo-take.html')],
    "meta-ads": [('CBO vs ABO: Which Facebook Ads Budget Should You Use?', 'cbo-vs-abo.html'), ('Facebook Ads Not Working? Why You Get Clicks but No Sales', 'facebook-ads-not-working.html'), ('Meta Conversions API: What It Is and Why Your Facebook Ads Need It', 'meta-conversions-api.html'), ('Meta Ads vs Google Ads: How to Choose for Your Business', 'meta-vs-google-ads.html')],
    "tiktok-marketing": [("TikTok Shop vs TikTok Ads: What's the Difference and Which Is Better?", 'tiktok-shop-vs-tiktok-ads.html'), ('Should You Outsource Social Media Management? What to Keep In-House', 'outsource-social-media-management.html')],
    "chatgpt-ads": [('ChatGPT Ads Explained: How Advertising in ChatGPT Works', 'chatgpt-ads-explained.html')],
    "saas-marketing": [('Free Trial or Demo? How to Choose the Right SaaS Funnel', 'saas-free-trial-vs-demo.html'), ('SaaS Comparison and Alternative Pages That Rank and Convert', 'saas-comparison-pages.html'), ('ChatGPT Ads Explained: How Advertising in ChatGPT Works', 'chatgpt-ads-explained.html')],
    "saas-seo": [('SaaS Comparison and Alternative Pages That Rank and Convert', 'saas-comparison-pages.html'), ('How Long Does SEO Take to Work? A Realistic Timeline', 'how-long-does-seo-take.html'), ('Free Trial or Demo? How to Choose the Right SaaS Funnel', 'saas-free-trial-vs-demo.html')],
    "lead-generation": [('Speed to Lead: Why Response Time Decides Whether a Lead Buys', 'speed-to-lead.html'), ('Meta Conversions API: What It Is and Why Your Facebook Ads Need It', 'meta-conversions-api.html')],
}
# "More Services" on each service page: six related services, chosen by topic and buyer journey,
# so every service gets contextual links (the old SERVICES[:6] never linked the last six).
RELATED = {
    "website-development": ["shopify-development", "search-engine-optimization", "lead-generation", "google-ads", "saas-marketing", "ecommerce-seo"],
    "shopify-development": ["shopify-seo", "website-development", "meta-ads", "google-ads", "tiktok-marketing", "social-media-marketing"],
    "shopify-seo": ["shopify-development", "ecommerce-seo", "search-engine-optimization", "google-ads", "meta-ads", "tiktok-marketing"],
    "search-engine-optimization": ["shopify-seo", "ecommerce-seo", "saas-seo", "chatgpt-ads", "website-development", "google-ads"],
    "social-media-marketing": ["meta-ads", "tiktok-marketing", "lead-generation", "google-ads", "shopify-development", "chatgpt-ads"],
    "google-ads": ["meta-ads", "lead-generation", "chatgpt-ads", "search-engine-optimization", "saas-marketing", "tiktok-marketing"],
    "ecommerce-seo": ["shopify-seo", "shopify-development", "search-engine-optimization", "google-ads", "meta-ads", "website-development"],
    "meta-ads": ["google-ads", "tiktok-marketing", "social-media-marketing", "lead-generation", "shopify-development", "chatgpt-ads"],
    "tiktok-marketing": ["meta-ads", "social-media-marketing", "shopify-development", "google-ads", "lead-generation", "ecommerce-seo"],
    "chatgpt-ads": ["google-ads", "search-engine-optimization", "saas-marketing", "meta-ads", "lead-generation", "saas-seo"],
    "saas-marketing": ["saas-seo", "google-ads", "lead-generation", "chatgpt-ads", "website-development", "meta-ads"],
    "saas-seo": ["saas-marketing", "search-engine-optimization", "chatgpt-ads", "lead-generation", "google-ads", "website-development"],
    "lead-generation": ["google-ads", "meta-ads", "saas-marketing", "website-development", "social-media-marketing", "tiktok-marketing"],
}
BY_SLUG = {o["slug"]: o for o in SERVICES}
assert sorted(RELATED) == sorted(BY_SLUG), "RELATED must list every service"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def esc(t):
    return html.escape(t, quote=True)


def text(t):
    """Escape plain text for HTML body (keeps & as &amp;)."""
    return html.escape(t, quote=False)


def strip_tags(t):
    return html.unescape(re.sub(r"<[^>]+>", "", t))


def svc_links(prefix, icons=False):
    out = []
    for s in SERVICES:
        ic = f'<i class="{s["icon"]}" aria-hidden="true"></i> ' if icons else ""
        out.append(f'<a href="{prefix}{s["slug"]}.html">{ic}{text(s["nav"])}</a>')
    return "".join(out)


def footer_items(prefix):
    return "".join(f'<li><a href="{prefix}{s["slug"]}.html">{text(s["nav"])}</a></li>' for s in SERVICES)


def prefix_for(page):
    # 404.html is served for missing URLs at any depth, so it must use root-absolute links
    if os.path.basename(page) == "404.html":
        return "/services/"
    d = os.path.dirname(page).replace("\\", "/")
    if d == "services":
        return ""
    if d:
        return "../services/"
    return "services/"


def refresh_lists(src, prefix):
    src = re.sub(r'<div class="dropdown[^"]*">.*?</div>',
                 lambda m: f'<div class="dropdown dropdown--mega">{svc_links(prefix, icons=True)}</div>', src, count=1, flags=re.S)
    src = re.sub(r'<div class="oc-sub">.*?</div>',
                 lambda m: f'<div class="oc-sub">{svc_links(prefix)}</div>', src, count=1, flags=re.S)
    src = re.sub(r'(<h[34][^>]*>Services</h[34]>\s*<ul[^>]*>).*?(</ul>)',
                 lambda m: m.group(1) + footer_items(prefix) + m.group(2), src, count=1, flags=re.S)
    return src


# Hero videos (vertical 9:16) shown instead of the hero photo; files live in assets/video/.
HERO_VIDEO = {
    "website-development": {
        "src": "website-development.mp4",
        "poster": "website-development-poster.webp",
        "w": 720, "h": 1280, "duration": "PT30S", "upload": "2026-11-30",
        "name": "Website Development at OpenAgent: built in 4 moves",
        "label": "30-second video: how OpenAgent builds your website in four steps: plan, design, build and launch",
        "desc": "How OpenAgent builds a business website in four steps: plan, design, build and launch, with a written scope before any work starts.",
    },
    "meta-ads": {
        "src": "meta-ads.mp4",
        "poster": "meta-ads-poster.webp",
        "w": 720, "h": 1280, "duration": "PT30S", "upload": "2026-11-30",
        "name": "Meta Ads at OpenAgent: track, create, test and report",
        "label": "30-second video: how OpenAgent runs Meta Ads in four steps: track, create, test and report",
        "desc": "How OpenAgent runs Facebook and Instagram ads in four steps: tracking with Pixel and Conversions API, scroll-stopping creatives, testing offers and clear reporting.",
    },
    "search-engine-optimization": {
        "src": "search-engine-optimization.mp4",
        "poster": "search-engine-optimization-poster.webp",
        "w": 720, "h": 1280, "duration": "PT30S", "upload": "2026-12-04",
        "name": "SEO at OpenAgent: audit, fix, content and report",
        "label": "30-second video: how OpenAgent does SEO in four steps: audit, fix, content and report",
        "desc": "How OpenAgent does SEO in four steps: a site audit, technical fixes, keyword-led content and plain monthly reporting, with realistic timelines set upfront.",
    },
    "shopify-development": {
        "src": "shopify-development.mp4",
        "poster": "shopify-development-poster.webp",
        "w": 720, "h": 1280, "duration": "PT43S", "upload": "2026-12-05",
        "name": "Shopify at OpenAgent: stores built to sell",
        "label": "43-second video with voiceover: how OpenAgent improves a Shopify store, from a written scope to product pages, speed and tracking",
        "desc": "How OpenAgent improves Shopify stores: a written scope, product pages that answer buyers' questions, app and theme cleanup for speed, tracking and pixels, and a plain list of what changed.",
    },
    "social-media-marketing": {
        "src": "social-media-marketing.mp4",
        "poster": "social-media-marketing-poster.webp",
        "w": 720, "h": 1280, "duration": "PT38S", "upload": "2026-12-05",
        "name": "Social media at OpenAgent: posting with a plan",
        "label": "38-second video with voiceover: how OpenAgent runs social media, from a monthly content calendar to replies and monthly reports",
        "desc": "How OpenAgent runs social media: a monthly content calendar around your offers, posts with one clear job, reels for each platform, replies to comments and messages, and a monthly report.",
    },
    "ecommerce-seo": None,  # same SEO video, filled in below
    "saas-seo": None,
    "shopify-seo": None,
    "google-ads": {
        "src": "google-ads.mp4",
        "poster": "google-ads-poster.webp",
        "w": 720, "h": 1280, "duration": "PT30S", "upload": "2026-12-04",
        "name": "Google Ads at OpenAgent: research, build, track and optimize",
        "label": "30-second video: how OpenAgent runs Google Ads in four steps: research, build, track and optimize",
        "desc": "How OpenAgent runs Google Ads in four steps: buying-intent and negative keywords, ads that match the search, conversion tracking before spend and regular optimization.",
    },
}

# E-commerce SEO, SaaS SEO and Shopify SEO reuse the SEO video.
for _s in ("ecommerce-seo", "saas-seo", "shopify-seo"):
    HERO_VIDEO[_s] = HERO_VIDEO["search-engine-optimization"]
# SaaS Marketing reuses the Google Ads video.
HERO_VIDEO["saas-marketing"] = HERO_VIDEO["google-ads"]


def hero_video(slug):
    v = HERO_VIDEO[slug]
    return (f'<figure class="sv-media sv-media--video" data-img-slot="hero">'
            f'<video src="../assets/video/{v["src"]}" poster="../assets/video/{v["poster"]}" '
            f'width="{v["w"]}" height="{v["h"]}" autoplay muted loop playsinline controls '
            f'controlslist="nodownload" preload="auto" aria-label="{esc(v["label"])}"></video></figure>')


def media(icon, label, extra="", slug=None):
    # Photo from IMAGES when there is one; otherwise an icon placeholder.
    img = IMAGES.get(slug, {}).get(label) if slug else None
    if img:
        load = 'loading="eager" fetchpriority="high"' if label == "hero" else 'loading="lazy"'
        pos = f' style="object-position:{img["pos"]}"' if img.get("pos") else ""
        base = f"../assets/images/services/{slug}-{label}"
        # 640px copies (made with Pillow next to each photo) for phones and normal screens.
        sizes = "(max-width: 700px) 90vw, 1200px" if "wide" in extra else "(max-width: 700px) 90vw, 560px"
        small = os.path.join(ROOT, "assets", "images", "services", f"{slug}-{label}-640.webp")
        srcset = (f' srcset="{base}-640.webp 640w, {base}.webp {img["w"]}w" sizes="{sizes}"'
                  if os.path.exists(small) else "")  # tools/make_image_variants.py makes the copies
        return (f'<figure class="sv-media sv-media--photo {extra}" data-img-slot="{esc(label)}">'
                f'<img src="{base}.webp"{srcset} '
                f'alt="{esc(img["alt"])}" '
                f'width="{img["w"]}" height="{img["h"]}"{pos} {load} decoding="async"></figure>')
    return (f'<figure class="sv-media {extra}" data-img-slot="{esc(label)}">'
            f'<i class="{icon}" aria-hidden="true"></i></figure>')


def two_lists(c, tint=False):
    """Optional section: heading, intro, two icon lists and a note. The note may contain links (HTML)."""
    cols = "".join(
        f'<div class="rv" data-delay="{n}"><h3 class="sv-issues-h" style="margin-top:0">{text(h)}</h3><ul class="sv-issues">'
        + "".join(f'<li><i class="fa-solid fa-{ic}" aria-hidden="true"{BAD if ic == "xmark" else ""}></i>{text(i)}</li>' for i in items)
        + "</ul></div>" for n, (h, ic, items) in enumerate(c["cols"]))
    return f"""<section class="section{" tint" if tint else ""} sv-lists">
  <div class="wrap">
    <div class="section-head rv"><h2>{text(c["h"])}</h2><p>{text(c["p"])}</p></div>
    <div class="sv-problem-grid">{cols}</div>
    <p class="sv-reading">{c["note"]}</p>
  </div>
</section>

"""


BAD = ' style="color:#B3123B"'


def steps(c):
    """Optional section: up to four step cards."""
    cards = "".join(f'<article class="sv-why-card rv" data-delay="{n}"><span class="sv-why-ic"><i class="fa-solid fa-{ic}" aria-hidden="true"></i></span><h3>{text(t)}</h3><p>{text(d)}</p></article>'
                    for n, (ic, t, d) in enumerate(c["items"]))
    return f"""<section class="section sv-steps">
  <div class="wrap">
    <div class="section-head rv"><h2>{text(c["h"])}</h2><p>{text(c["p"])}</p></div>
    <div class="sv-why-grid">{cards}</div>
  </div>
</section>

"""


def page(s):
    slug, name = s["slug"], s["name"]
    url = f"{SITE}/services/{slug}.html"
    og_img = f"{SITE}/assets/images/og/services/{slug}.jpg"
    why = [(ic, t, d.format(short=s["short"])) for ic, t, d in GENERIC_WHY]
    # Only services the portfolio actually shows results for link to it.
    if s["slug"] in PORTFOLIO_SLUGS:
        second_cta = '<a href="../portfolio.html" class="btn btn-ghost btn-lg">See Our Work</a>'
    else:
        second_cta = '<a href="#faq" class="btn btn-ghost btn-lg">Read the FAQ</a>'
    # Articles that answer questions buyers of this service ask (internal links both ways).
    reading = ""
    if READING.get(slug):
        links = ' <span aria-hidden="true">&middot;</span> '.join(f'<a href="../blog/{u}">{text(t)}</a>' for t, u in READING[slug])
        reading = f'    <p class="sv-reading"><i class="fa-solid fa-book-open" aria-hidden="true"></i> Related reading: {links}</p>\n'
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faq"]]}
    svc_ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "OpenAgent", "foundingDate": "2024", "alternateName": ["Open Agent", "OpenAgent Digital Marketing Agency"], "url": f"{SITE}/",
         "logo": f"{SITE}/assets/images/branding/favicons/android-chrome-192x192.png", "sameAs": ORG_SAMEAS,
         "founder": {"@type": "Person", "@id": f"{SITE}/#abeer-nasir", "name": "Abeer Nasir", "jobTitle": "Founder",
                     "sameAs": ["https://www.linkedin.com/in/abeer-nasir-3052b628a/", "https://x.com/Abeergrowth"]}},
        {"@type": "Service", "name": name, "serviceType": name, "url": url, "provider": {"@id": f"{SITE}/#organization"},
         "areaServed": [{"@type": "Country", "name": "United States"}, {"@type": "Country", "name": "United Kingdom"}, {"@type": "Country", "name": "Canada"}, {"@type": "Country", "name": "Australia"}, {"@type": "Place", "name": "Europe"}], "description": s["desc"]}]}
    if slug in HERO_VIDEO:
        v = HERO_VIDEO[slug]
        svc_ld["@graph"].append({"@type": "VideoObject", "name": v["name"], "description": v["desc"],
                                 "thumbnailUrl": f"{SITE}/assets/video/{v['poster']}",
                                 "contentUrl": f"{SITE}/assets/video/{v['src']}",
                                 "uploadDate": v["upload"], "duration": v["duration"],
                                 "publisher": {"@id": f"{SITE}/#organization"}})
    bc_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": "Services", "item": f"{SITE}/services.html"},
        {"@type": "ListItem", "position": 3, "name": name}]}
    ld = lambda o: '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "</script>"
    wa_msg = f"{WA}?text=" + re.sub(r"[^A-Za-z0-9]", lambda m: "%%%02X" % ord(m.group()), f"Hi Abeer, I want to discuss {name}.")
    title = esc(s["title"])
    desc = esc(s["desc"])

    head = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{og_img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:site_name" content="OpenAgent"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{og_img}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap"></noscript><link rel="stylesheet" href="../assets/css/icons.css?v={CSS_VER}">
<link rel="stylesheet" href="../assets/css/style.css?v={CSS_VER}"><link rel="stylesheet" href="../assets/css/monochrome.css?v={CSS_VER}"><link rel="stylesheet" href="../assets/css/services.css?v={CSS_VER}">
<script>(function(){{var d=0;function g(){{if(d)return;d=1;var s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id=G-MYQHFB4QNL";document.head.appendChild(s)}}addEventListener("load",g);addEventListener("pointerdown",g,{{once:true,passive:true}});addEventListener("keydown",g,{{once:true}})}})();</script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500,region:['AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE', 'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE', 'IS', 'LI', 'NO', 'GB', 'CH']}});try{{if(localStorage.getItem('oa-consent')==='granted')gtag('consent','update',{{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'}})}}catch(e){{}}gtag('js',new Date());gtag('config','G-MYQHFB4QNL')</script>
{ld(svc_ld)}
{ld(faq_ld)}
{ld(bc_ld)}
<link rel="icon" type="image/png" sizes="32x32" href="../assets/images/branding/favicons/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="96x96" href="../assets/images/branding/favicons/favicon-96x96.png">
<link rel="icon" type="image/png" sizes="192x192" href="../assets/images/branding/favicons/android-chrome-192x192.png">
<link rel="apple-touch-icon" sizes="180x180" href="../assets/images/branding/favicons/apple-touch-icon.png">
<link rel="manifest" href="../site.webmanifest">
<link rel="stylesheet" href="../assets/css/theme.css?v={CSS_VER}">
</head>
"""
    issues = "".join(f'<li><i class="fa-solid fa-circle-check" aria-hidden="true"></i>{text(i)}</li>' for i in s["issues"])
    core = "".join(f'<li><h3>{text(t)}</h3><p>{text(d)}</p></li>' for t, d in s["core"])
    inds = "".join(f'<li class="sv-tl-item"><span class="sv-tl-num">{n}</span><div class="sv-tl-card">{text(i)}</div></li>'
                   for n, i in enumerate(s["industries"], 1))
    whys = "".join(f'<article class="sv-why-card rv" data-delay="{n % 4}"><span class="sv-why-ic"><i class="fa-solid {ic}" aria-hidden="true"></i></span><h3>{text(t)}</h3><p>{text(d)}</p></article>'
                   for n, (ic, t, d) in enumerate(why))
    faqs = "".join(f'<div class="faq-item{" open" if n == 0 else ""}"><button class="faq-q" type="button"><span>{text(q)}</span><span class="chev"><i class="fa-solid fa-chevron-down"></i></span></button><div class="faq-a"><p>{text(a)}</p></div></div>'
                   for n, (q, a) in enumerate(s["faq"]))
    logos = "".join(f'<img src="../{f}" alt="{esc(a)}" width="148" height="148" loading="lazy">' for f, a in TOOLS)
    others = [BY_SLUG[r] for r in RELATED[slug]]
    more = "".join(f'<a class="sv-more-card" href="{o["slug"]}.html"><i class="{o["icon"]}" aria-hidden="true"></i><span>{text(o["nav"])}</span><i class="fa-solid fa-arrow-right sv-more-arrow" aria-hidden="true"></i></a>' for o in others)

    # Optional sections (only services that define them in services_data.py get them).
    extra = (two_lists(s["compare"], tint=True) if s.get("compare") else "") + (steps(s["steps"]) if s.get("steps") else "")
    fit = two_lists(s["fit"]) if s.get("fit") else ""

    main = f"""<main id="main-content" class="sv-page">
<section class="sv-hero">
  <div class="wrap sv-hero-grid">
    <div class="sv-hero-copy">
      <a class="breadcrumb" href="../services.html"><i class="fa-solid fa-arrow-left" aria-hidden="true"></i> All Services</a>
      <h1>{s["h1"]}</h1>
      <p class="sv-kicker">{text(s["kicker"])}</p>
      <p class="lede">{text(s["lede"])}</p>
      <div class="sv-actions">
        <a href="../contact.html" class="btn btn-primary btn-lg">Contact Now</a>
        {second_cta}
        <a href="{wa_msg}" class="btn sv-btn-wa btn-lg" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-whatsapp" aria-hidden="true"></i> WhatsApp Me</a>
      </div>
      <ul class="sv-trust">
        <li><i class="fa-solid fa-check" aria-hidden="true"></i> Direct with Abeer Nasir</li>
        <li><i class="fa-solid fa-check" aria-hidden="true"></i> Written scope first</li>
        <li><i class="fa-solid fa-check" aria-hidden="true"></i> Global clients</li>
      </ul>
    </div>
    {hero_video(slug) if slug in HERO_VIDEO else media(s["icon"], "hero", "sv-media--hero", slug)}
  </div>
</section>

<section class="sv-logos" aria-label="Tools we work with">
  <div class="wrap"><div class="sv-logos-row">{logos}</div></div>
</section>

<section class="section sv-answer" aria-labelledby="sv-answer-h">
  <div class="wrap" style="max-width:820px">
    <h2 id="sv-answer-h" class="rv">{text(s["answer"][0])}</h2>
    {"".join(f'<p class="rv">{text(x)}</p>' for x in s["answer"][1])}
  </div>
</section>

<section class="section sv-problem">
  <div class="wrap sv-problem-grid">
    <div class="rv">
      <h2>{text(s["problem_h"])}</h2>
      <p class="sv-sub">{text(s["problem_sub"])}</p>
      <p>{text(s["problem_p"])}</p>
      <a href="../contact.html" class="btn btn-primary">Book a Free Strategy Call</a>
      <h3 class="sv-issues-h">Common Issues We Fix:</h3>
      <ul class="sv-issues">{issues}</ul>
    </div>
    <div class="sv-promise-wrap rv" data-delay="1">
      {media(s["icon"], "problem", "", slug)}
      <div class="sv-promise"><h3>My Promise:</h3><p>{text(s["promise"])}</p></div>
    </div>
  </div>
</section>

<section class="sv-core">
  <div class="wrap sv-core-grid">
    <div class="rv">
      {media(s["icon"], "core", "sv-media--wide", slug)}
      <h2>{text(s["core_h"])}</h2>
      <p>{text(s["core_p"])}</p>
    </div>
    <div class="sv-core-box rv" data-delay="1">
      <h2 class="sv-core-title">What's Included:</h2>
      <ul class="sv-core-list">{core}</ul>
    </div>
  </div>
</section>

{extra}<section class="section tint sv-industries">
  <div class="wrap sv-ind-grid">
    <div class="sv-ind-copy rv">
      <h2>Industries We Work With</h2>
      <p>Whether you're just starting or ready to scale, {text(s["short"])} is planned around your niche, your audience and your goals.</p>
      <a href="../contact.html" class="btn btn-primary">Contact Now</a>
    </div>
    <ol class="sv-tl rv" data-delay="1">{inds}</ol>
  </div>
</section>

{fit}<section class="section sv-why">
  <div class="wrap">
    <div class="section-head rv"><h2>Why OpenAgent?</h2><p>What working with me on {text(s["short"])} looks like.</p></div>
    <div class="sv-why-grid">{whys}</div>
  </div>
</section>

<section class="sv-cta">
  <div class="wrap sv-cta-inner rv">
    <h2>Ready to Grow With {text(name)}?</h2>
    <p>Tell me what you sell and what you want to improve. I'll reply with a practical first step and a written scope.</p>
    <div class="sv-actions sv-actions--center">
      <a href="../contact.html" class="btn btn-primary btn-lg">Get a Free Plan</a>
      <a href="{wa_msg}" class="btn sv-btn-wa btn-lg" target="_blank" rel="noopener noreferrer"><i class="fa-brands fa-whatsapp" aria-hidden="true"></i> WhatsApp Me</a>
    </div>
  </div>
</section>

<section class="section tint" id="faq">
  <div class="wrap narrow">
    <div class="section-head rv"><h2>Frequently Asked Questions</h2></div>
    <div class="faq-wrap">{faqs}</div>
{reading}  </div>
</section>

<section class="section sv-more">
  <div class="wrap">
    <div class="section-head rv"><h2>More Services</h2></div>
    <div class="sv-more-grid">{more}</div>
    <p class="sv-more-all"><a class="link-arrow" href="../services.html">View all services <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a></p>
  </div>
</section>
</main>
"""
    top = open(os.path.join(ROOT, "tools", "service-shell-top.html"), encoding="utf-8").read()
    bottom = open(os.path.join(ROOT, "tools", "service-shell-bottom.html"), encoding="utf-8").read()
    doc = head + top + main + bottom
    return refresh_lists(doc, "")


def old_url_stub(target):
    """Stub for an old URL at any folder depth: every link is absolute."""
    url = f"{SITE}/{target}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, follow">
<title>Page moved | OpenAgent</title>
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/images/branding/favicons/favicon-32x32.png">
</head>
<body>
<p>This page has moved. <a href="{url}">Continue to the new page</a>.</p>
<script>location.replace('{url}');</script>
</body>
</html>
"""


def stub(target):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, follow">
<title>Page moved | OpenAgent</title>
<link rel="canonical" href="{SITE}/services/{target}.html">
<meta http-equiv="refresh" content="0; url=../services/{target}.html">
<link rel="icon" type="image/png" sizes="32x32" href="../assets/images/branding/favicons/favicon-32x32.png">
</head>
<body>
<p>This page has moved. <a href="../services/{target}.html">Continue to the new page</a>.</p>
<script>location.replace('../services/{target}.html');</script>
</body>
</html>
"""


def write(path, content):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8", newline="") as f:
        f.write(content)


def main_text(html):
    # The part that is about this page: <main> without shared nav/footer markup.
    m = re.search(r"<main\b.*?</main>", html, re.S)
    return re.sub(r"\s+", " ", m.group(0) if m else html)


def main():
    os.chdir(ROOT)
    slugs = {s["slug"] for s in SERVICES}
    sm_old = open("sitemap.xml", encoding="utf-8").read()
    lastmod = {}
    for s in SERVICES:
        path = f"services/{s['slug']}.html"
        html = page(s)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        prev = re.search(rf"<loc>{re.escape(SITE)}/services/{s['slug']}\.html</loc><lastmod>([^<]+)</lastmod>", sm_old)
        # Keep the old date unless what the page says changed (nav/footer edits don't count).
        lastmod[s["slug"]] = prev.group(1) if prev and old and main_text(old) == main_text(html) else date.today().isoformat()
        write(path, html)
    for old, new in REDIRECTS.items():
        assert old not in slugs and new in slugs, (old, new)
        write(f"services/{old}.html", stub(new))
    for path, target in OLD_URLS.items():
        assert os.path.exists(os.path.join(ROOT, target)), target
        os.makedirs(os.path.join(ROOT, os.path.dirname(path)), exist_ok=True)
        write(path, old_url_stub(target))

    # refresh nav/footer lists on every other active page
    pages = glob.glob("*.html") + glob.glob("blog/*.html")
    for p in pages:
        src = open(p, encoding="utf-8", newline="").read()
        if "http-equiv=\"refresh\"" in src or "<body" not in src:
            continue
        new = refresh_lists(src, prefix_for(p))
        if new != src:
            write(p, new)

    # sitemap: replace all service detail URLs
    sm = open("sitemap.xml", encoding="utf-8", newline="").read()
    sm = re.sub(r"\s*<url><loc>https://open-agent\.agency/services/[^<]+</loc>.*?</url>", "", sm)
    entries = "".join(f'\n  <url><loc>{SITE}/services/{s["slug"]}.html</loc><lastmod>{lastmod[s['slug']]}</lastmod><changefreq>monthly</changefreq><priority>0.9</priority></url>' for s in SERVICES)
    sm = sm.replace(f"<url><loc>{SITE}/services.html</loc>", "<url><loc>" + SITE + "/services.html</loc>", 1)
    i = sm.index("</url>", sm.index(f"{SITE}/services.html")) + len("</url>")
    sm = sm[:i] + entries + sm[i:]
    write("sitemap.xml", sm)
    print(f"built {len(SERVICES)} service pages, {len(REDIRECTS)} redirects, {len(OLD_URLS)} old-URL stubs")


if __name__ == "__main__":
    main()
