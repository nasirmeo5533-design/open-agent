---
title: Ecommerce Category Page SEO: Why Collection Pages Often Outrank Products
meta_title: Category Page SEO: A Checklist for Online Stores | OpenAgent
description: Ecommerce category page SEO: a checklist, Shopify collection page tips, an example layout, and how to handle filters so they don't waste crawl.
keyword: ecommerce category page SEO
service: ecommerce-seo
category: Ecommerce SEO
image_alt: Ecommerce store owner checking an order on her phone beside packed parcels
---
When store owners think about SEO, they usually think about product pages. But for many searches, the page Google ranks is a category page: "women's running shoes", "oak dining tables", "vegan protein powder". Shoppers searching broad terms want to compare options, and a category page shows them options. That is why **ecommerce category page SEO** is often the biggest opportunity an online store has.

This guide explains why category pages rank, gives you a checklist and an example layout you can copy, covers Shopify collection page SEO in detail, and shows how to handle filters so they don't create thousands of near-duplicate pages.

**Short answer:** category (or collection) pages match the intent of broad, high-volume shopping searches, collect internal links from your navigation, and stay live while individual products come and go. Optimise them with a clear title and heading, a short useful introduction, well-organised products, helpful buying information further down, and controlled filter URLs.

## Why category pages often outrank product pages

### They match the search intent

Someone searching "men's waterproof jackets" hasn't chosen a product yet. Google tends to show pages that let them compare: category pages, marketplace listings and buying guides. A single product page is a weaker match for that search.

### They collect internal links

Your main navigation, breadcrumbs and product pages all link to categories. That internal linking tells Google these pages are important.

### They are stable

Products sell out, get discontinued or change names. Categories stay. A category URL that has existed for years builds history and links that a short-lived product page never will.

Product pages still matter: they rank for specific searches like a model name plus "price" or "review". A healthy store needs both.

## How to optimise ecommerce category pages for SEO

### 1. Choose one main keyword per category

Map each category to the search that best describes it, using the words customers actually type. "Sofas" or "couches"? "Trainers" or "sneakers"? Check search volumes and the wording your target market uses. Avoid two categories targeting the same keyword; they compete with each other.

### 2. Write a clear title tag and H1

Include the category keyword naturally: "Oak Dining Tables | Brand" as the title and "Oak Dining Tables" as the heading. Keep it plain. The title is what shoppers see in search results.

### 3. Add a short introduction above the products

Two or three sentences that confirm the shopper is in the right place and highlight what makes your range different. Keep it short above the product grid so products remain visible on mobile.

### 4. Put helpful buying information below the products

This is where most stores either do nothing or paste a block of keyword-stuffed text. Instead, answer the questions buyers ask: how to choose a size, which material suits which use, how care differs. Short sections with headings and a few FAQs are useful to shoppers and give Google more context.

### 5. Show products in a sensible order

Lead with best sellers and in-stock items. A category page whose first row is out of stock frustrates shoppers and wastes attention.

### 6. Link to subcategories and related categories

Clear links to subcategories ("Extendable oak dining tables", "Round oak dining tables") help shoppers narrow down and help Google understand your site structure.

### 7. Use structured data and breadcrumbs

Breadcrumb navigation with BreadcrumbList structured data ([Google's breadcrumb documentation](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb)) helps Google understand where the category sits in your store. Product pages should carry Product structured data with price and availability.

## An example category page layout

Here is how a well-built category page for "oak dining tables" might be laid out, from top to bottom:

1. **Breadcrumb:** Home > Dining > Oak Dining Tables.
2. **H1:** Oak Dining Tables.
3. **Intro (two or three sentences):** what the range covers, sizes available, and one reason to buy from you, such as solid wood or free delivery.
4. **Subcategory links:** Extendable, Round, 4-seater, 6-seater.
5. **Filters and sort:** size, finish, price; sorted by best sellers.
6. **Product grid:** in-stock best sellers first.
7. **Buying guide below the grid:** how to choose the right size for your room, solid oak vs oak veneer, how to care for an oak table.
8. **Short FAQ:** delivery time, assembly, whether chairs are included.
9. **Related categories:** oak dining chairs, sideboards.

Shoppers see products straight away, and the useful text sits where it helps both buyers and Google without pushing the products down.

## Category page SEO checklist

Check each category or collection page against this list:

- One main keyword, not shared with another category
- Keyword in the title tag, H1 and URL
- Unique meta description that tells shoppers what they will find
- Two or three sentence intro above the products
- Buying guidance or FAQs below the products, written for this category only
- Best sellers and in-stock items in the first row
- Links to subcategories and related categories
- Breadcrumbs with BreadcrumbList structured data
- Filter URLs controlled: only proven searches indexable
- Images with descriptive alt text and sensible file sizes
- Page loads quickly on mobile
- Linked from the main menu or a parent category

## Shopify collection page SEO

Shopify calls category pages "collections", and a few settings decide how well they rank.

- **Title and description:** in the collection editor, open "Search engine listing" to set the page title, meta description and URL handle. By default Shopify uses the collection name, which is often too short.
- **Collection description:** most themes show the description above the products. Keep it short there. If you want a longer buying guide below the grid, use a theme section or a metafield so the products stay near the top.
- **URL handle:** keep it short and keyword-led, for example /collections/oak-dining-tables. If you change an existing handle, tick the option to create a redirect from the old one.
- **Automated collections:** useful for keeping ranges full, but check that the rules don't pull in unrelated products.
- **Tag filters:** older themes create URLs such as /collections/tables/oak. These can multiply quickly; decide which ones deserve to be indexed.
- **Product links:** make sure products in a collection link to the canonical /products/ URL rather than /collections/.../products/... (see the section below).

## Site structure: keep products close to the home page

Category pages only work if shoppers and crawlers can reach them easily. A common guideline is to keep any product within three or four clicks of the home page: home, category, subcategory, product. Deeper structures hide products from shoppers and make them harder for Google to discover.

- Link your main categories from the top menu.
- Use breadcrumbs on category and product pages.
- Don't paste the same introduction or FAQ block across many categories. Each page should say something specific about its own products.

## Filters and faceted navigation: the hidden SEO problem

Filters for size, colour, price and brand are essential for shoppers. But each filter combination can create a new URL, and a store with a few hundred products can generate thousands of filter URLs. Google's own [guide to faceted navigation](https://developers.google.com/crawling/docs/faceted-navigation) explains that crawling all these URLs wastes resources and can slow down discovery of the pages that matter.

Google describes two approaches:

- **If you don't need filtered pages in search,** prevent crawling of filter URLs, for example with robots.txt rules on the filter parameters.
- **If some filtered pages deserve to rank** (for example "black leather sofas" has real search demand), make them proper landing pages: stable URLs, a consistent parameter order, unique titles and some unique content.

A practical rule: let a filter combination become an indexable page only when people actually search for it and you have enough products to fill it.

### Shopify and WooCommerce specifics

Shopify creates collection URLs and product URLs inside collections (for example /collections/shoes/products/item). Current themes link to the canonical /products/ URL, but older or customised themes sometimes don't. Check that internal links point to the canonical product URL. On WooCommerce, filter plugins vary widely in how they build URLs, so check what your plugin generates before letting it loose on a large catalogue.

## Common category page mistakes

| Mistake | Why it hurts | Fix |
|---|---|---|
| No text at all | Google has little context beyond product names | Short intro plus buying guidance below products |
| Long keyword-stuffed text above products | Pushes products down, reads badly | Keep above-grid text short and useful |
| Two categories targeting one keyword | Pages compete with each other | Merge, or give each a distinct target |
| Every filter combination indexable | Thousands of thin pages, wasted crawl | Control filter URLs; index only proven demand |
| Empty or tiny categories | Thin pages with little value | Merge or hide until stocked |
| Deleting seasonal categories | Loses history and links each year | Keep the URL live and update it each season |

## How to measure category page SEO

In Google Search Console, filter the Performance report to your /collections/ or /category/ pages. Watch impressions, clicks and average position for each category's main keyword. Then connect it to revenue in your analytics: which categories bring organic visitors who actually buy.

## Conclusion

For most online stores, ecommerce category page SEO is where effort pays off fastest. Give each category one clear target, a useful introduction, real buying guidance, good internal links and controlled filters.

If you want an audit of your store's categories and filters, our [ecommerce SEO service](../services/ecommerce-seo.html) covers Shopify and WooCommerce. If your collection templates need rebuilding, our [Shopify development](../services/shopify-development.html) team can set them up for SEO. If your store also feels slow, start with [why Shopify stores slow down](shopify-store-speed.html), and for realistic expectations read [how long SEO takes to work](how-long-does-seo-take.html).

## Frequently asked questions

### How do I do SEO for a Shopify collection page?

Set a keyword-led title, meta description and URL handle under "Search engine listing" in the collection editor. Keep the description above the products short, add buying guidance below the grid with a theme section, link to related collections, and check that product links use the canonical /products/ URL.

### What should a category page SEO checklist include?

One main keyword per category, the keyword in the title, H1 and URL, a short intro, buying guidance below the products, best sellers first, links to subcategories, breadcrumbs with structured data, controlled filter URLs and fast mobile loading.

### Are category pages more important than product pages for SEO?

For broad shopping searches, usually yes, because category pages match the intent of shoppers who are still comparing. Product pages rank for specific searches like model names. A strong store optimises both, but category pages often bring the most organic traffic.

### How much text should a category page have?

Enough to help shoppers, not to hit a word count. A short introduction of two or three sentences above the products, and a few hundred words of genuinely useful buying advice or FAQs below them, works well for most categories.

### Should filter pages be indexed by Google?

Only when a filter combination matches real search demand and has enough products. Most filter combinations, like a price range plus a colour plus a size, should not be indexed. Google's faceted navigation guide recommends controlling these URLs so they don't waste crawling.

### What is the difference between a collection and a category?

They are the same idea with different names. Shopify calls product groupings "collections"; WooCommerce and most other platforms call them "categories". The SEO approach is the same for both. Whichever name your platform uses, give each one a clear keyword target, a useful introduction and a stable URL.

### Should I delete out-of-stock categories?

Usually not. If a category is seasonal or temporarily empty, keep the URL live, explain availability and link to related categories. Deleting and recreating it each year throws away its history and any links it earned. If a category is gone for good, redirect it to the closest relevant category instead of leaving a broken page.

### How do I find keywords for category pages?

Start with how customers describe the product, then check volumes in a keyword tool or Google Keyword Planner. Look at the search results: if category pages from other stores rank, the keyword suits a category page. Use autocomplete and "related searches" for subcategory ideas.
