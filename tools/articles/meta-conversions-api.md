---
title: Meta Conversions API: What It Is and Why Your Facebook Ads Need It
meta_title: Meta Conversions API (CAPI): Setup Guide | OpenAgent
description: What the Meta Conversions API (CAPI) is, how it differs from the pixel, how to set it up on Shopify, and how deduplication and Event Match Quality work.
keyword: meta conversions api
service: meta-ads
category: Meta Ads
image_alt: Hand holding a phone below a large social media like notification, representing ad conversions
---
If your Facebook and Instagram ads report fewer sales than your store actually made, you are not alone. Browser privacy settings, ad blockers and app tracking rules all stop some conversions from reaching Meta through the pixel. The **Meta Conversions API** (often called CAPI) closes much of that gap by sending conversion events from your server as well.

You will also see it called the Facebook Conversions API, the Meta conversion API or simply the conversion API. They are all the same tool. This guide explains what it does, how it differs from the pixel, how to set it up on Shopify and other platforms, which events to send for a store or a lead-generation business, and how to avoid double-counting.

**Short answer:** the Meta Conversions API sends events like purchases and leads directly from your website's server or platform to Meta, alongside the browser pixel. Meta then matches and deduplicates them. Better data means more accurate reporting and better optimisation, because Meta's delivery system learns from the conversions it can see.

## Why the pixel alone isn't enough anymore

The Meta pixel runs in the visitor's browser. That makes it vulnerable to:

- **Ad blockers and privacy extensions** that block tracking scripts.
- **Browser protections** that limit cookies and tracking, such as those in Safari.
- **App Tracking Transparency on iPhone,** which lets users opt out of tracking across apps.
- **Pages that close or redirect** before the pixel fires.

When conversions go missing, two things happen. Your reports under-count results, so campaigns look worse than they are. And Meta's delivery system optimises on less data, so it finds fewer of the right people.

## What the Meta Conversions API does

The Conversions API is a server-to-server connection. When someone buys or submits a lead form, your server (or your platform, such as Shopify) sends that event to Meta directly, with customer information that helps Meta match it to an account. Meta's documentation recommends using the Conversions API together with the pixel rather than replacing it ([Meta for Developers](https://developers.facebook.com/docs/marketing-api/conversions-api/best-practices)).

Using both gives Meta two chances to receive each event, which is why deduplication matters.

## Conversions API vs pixel: what is the difference?

The pixel and the Conversions API send the same kind of events to Meta from two different places. You want both.

| | Meta pixel | Conversions API |
|---|---|---|
| Where it runs | In the visitor's browser | On your server or platform |
| What can block it | Ad blockers, browser privacy settings, pages closing early | Very little, once set up |
| What it sees best | On-site behaviour: page views, add to cart, scroll | Confirmed outcomes: purchases, leads, offline sales |
| Setup | Paste a code snippet or connect an app | Platform integration, Gateway, server-side tagging or a developer |
| Used alone | Misses some conversions | Loses some browser signals the pixel provides |

The practical answer to "conversion API or pixel?" is both, sending the same events with the same event ID so Meta can keep one copy of each.

## Deduplication: avoiding double-counted conversions

If the pixel and the Conversions API both send the same purchase, Meta needs to know it is one purchase, not two. According to Meta's documentation, it treats events as identical when they have the **same event name** and the **same event ID** ([Meta for Developers](https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events)). So the pixel's eventID and the server's event_id must match for every event sent through both.

Events Manager shows whether deduplication is working. If you see a warning about low deduplication, or purchase counts roughly double what your store shows, the event IDs are not matching.

## Event Match Quality: the number to watch

Event Match Quality (EMQ) is a score out of 10, shown in Events Manager, that indicates how well the customer information you send can be matched to Meta accounts. Higher is better ([Meta for Developers](https://developers.facebook.com/docs/marketing-api/conversions-api/best-practices)).

You improve EMQ by sending more matching parameters, hashed where required:

- Email address and phone number (hashed).
- First name, last name, city and postcode, where you collect them.
- External ID (your own customer ID).
- Click ID (fbc) and browser ID (fbp) values.
- Client IP address and user agent.

Only send data you are allowed to collect and share under your privacy policy and local law. In the EU and UK, that means respecting the visitor's consent choices.

## Ways to set up the Conversions API

| Method | Best for | Notes |
|---|---|---|
| Platform integration (Shopify, WooCommerce, Wix and others) | Most small and medium stores | Often a few clicks; check which events and parameters it sends |
| Conversions API Gateway | Sites without a supported integration, minimal coding | Meta-provided setup, usually hosted on a cloud account |
| Server-side tag manager (for example server-side Google Tag Manager) | Businesses already using tag management | More control, more setup and hosting cost |
| Direct API integration | Custom sites, apps and CRMs | Most flexible; needs a developer |

For Shopify, the Facebook and Instagram sales channel app offers a data-sharing setting that includes server-side events. Set it to the highest level your consent setup allows, then check Events Manager.

## Meta Conversions API for Shopify: step by step

Shopify has one of the easiest setups, because Meta's own sales channel app sends server events for you.

1. **Install the Facebook and Instagram app** from the Shopify App Store and connect your Meta business account, ad account, page and dataset (pixel).
2. **Set the data-sharing level.** The app offers three levels: Standard, Enhanced and Maximum ([Shopify Help Center](https://help.shopify.com/en/manual/promoting-marketing/analyze-marketing/meta-data-sharing)). Standard uses the pixel only; Enhanced and Maximum add server-side events through the Conversions API. Choose the highest level your consent setup allows.
3. **Connect consent.** If you show a cookie banner, make sure it uses Shopify's customer privacy settings so events follow each visitor's choice.
4. **Remove duplicate senders.** If an older app, a theme snippet or a tag manager also sends Purchase to Meta, turn it off. Two senders without matching event IDs is the most common cause of doubled sales.
5. **Check Events Manager.** Purchase, Add to Cart and Initiate Checkout should show both Browser and Server, with deduplication working.
6. **Place a test order** (or use Test Events) and confirm it appears once, with value and currency.

WooCommerce and Wix have similar official integrations. For a custom site, the Conversions API Gateway or server-side tagging is usually the next easiest route.

## What to send: an online store vs a lead-generation business

The events that matter depend on how you make money. Send the steps that lead to revenue, and make sure the last one is the real outcome.

| Business type | Events to send | The one to optimise for |
|---|---|---|
| Online store | ViewContent, AddToCart, InitiateCheckout, Purchase (with value and currency) | Purchase |
| Lead generation (services, B2B) | Lead (form or WhatsApp click), then later: qualified lead, booked call, closed sale from your CRM | A qualified lead or sale, once you have enough of them |
| Bookings (clinics, salons, trades) | Lead or Schedule, then a completed booking from your booking system | Completed booking |

For a lead-generation business, the browser only sees the form. The later stages live in your CRM or spreadsheet, which is why the next section matters so much.

## Don't forget offline and CRM conversions

If your sales happen after a lead form, on WhatsApp or over the phone, the website pixel never sees the sale. You can send those later outcomes (qualified lead, booked call, closed sale) back to Meta through the Conversions API from your CRM. That teaches Meta to find people who become customers, not just people who fill in forms.

## Common Conversions API setup mistakes

- **Two integrations sending the same events.** For example a platform app and a tag manager both sending Purchase, which doubles counts.
- **Event names that don't match.** The pixel sends one name and the server another, so deduplication fails.
- **Missing value and currency** on purchase events, which weakens value-based optimisation and reporting.
- **Ignoring consent.** Sending personal data for visitors who declined tracking where consent is required.
- **Leaving test events on** after setup, which adds noise to live data.

## How to check your setup is working

1. Open **Events Manager** and select your dataset.
2. Check that key events (Purchase, Lead, Add to Cart) show both **Browser** and **Server** as sources.
3. Look at the **deduplication** status for events sent both ways.
4. Check **Event Match Quality** for each event and work on the lowest.
5. Use the **Test Events** tool to fire a test purchase or lead and confirm it arrives once.
6. Compare Meta's purchase count with your store's orders over the same period. They will rarely match exactly, but they should be close.

## Conclusion

The Meta Conversions API is no longer an advanced extra. It is the standard way to keep conversion data reliable as browser tracking weakens. Run it alongside the pixel, deduplicate with matching event IDs, improve Event Match Quality, and send offline outcomes where your sales happen after the click.

Our [Meta Ads management service](../services/meta-ads.html) includes Conversions API setup and checks as part of every campaign. If you sell online, our [Shopify store development](../services/shopify-development.html) work includes pixel and Conversions API setup from day one, and our [lead generation](../services/lead-generation.html) service uses the same tracking to report cost per qualified lead. If you are still deciding which platform to start with, read [Meta Ads vs Google Ads](meta-vs-google-ads.html).

## Frequently asked questions

### What is the difference between the Conversions API and the pixel?

The pixel runs in the visitor's browser and can be blocked by ad blockers and privacy settings. The Conversions API sends events from your server or platform, so it still reaches Meta when the browser does not. Meta recommends running both with matching event IDs, so each conversion is counted once.

### How do I set up the Conversions API on Shopify?

Install Meta's Facebook and Instagram app, connect your business account and dataset, then choose a data-sharing level that includes server-side events, as high as your consent setup allows. Remove any other app or snippet that also sends purchases, then check Events Manager and place a test order.

### Do I still need the Meta pixel if I use the Conversions API?

Yes. Meta recommends using both. The pixel captures browser events and on-site behaviour, while the Conversions API sends events from your server that the browser might miss. With matching event IDs, Meta combines them and removes duplicates. Running both also gives you a backup if one of the two connections stops working.

### Is the Conversions API free?

The API itself is free to use. Costs come from setup and hosting: platform integrations are usually free, while the Conversions API Gateway, server-side tag managers or custom integrations may involve cloud hosting fees and developer time. Most small stores on Shopify or WooCommerce can start with the free platform integration.

### What is a good Event Match Quality score?

EMQ is a score out of 10 shown in Events Manager, and higher is better. There is no single pass mark to hit, so work on the events with the lowest scores first. Purchase and lead events usually reach higher scores because customers enter an email or phone number. Send more customer parameters, hashed where required, to improve the score.

### Why are my Meta conversions double-counted?

Usually because the pixel and the Conversions API send the same event without matching event IDs, or with different event names. Meta only deduplicates events with the same name and ID. Check the deduplication status in Events Manager and fix the event ID setup.

### Does the Conversions API work with consent rules in Europe?

It can, but you must respect consent. Only send personal data for visitors who have agreed where consent is required, and make sure your privacy policy explains server-side tracking. Server-side sending is not a way around consent requirements. Many platform integrations let you connect your consent settings so events follow each visitor's choice.

### Can I send WhatsApp or phone sales to Meta?

Yes. If you record leads in a CRM or spreadsheet, you can send later outcomes, such as a qualified lead or a closed sale, to Meta through the Conversions API. This helps Meta optimise for real customers rather than just form submissions.
