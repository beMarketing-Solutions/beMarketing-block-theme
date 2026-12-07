# Master Architecture and Keyword-to-Page Map

## Decision: keep the existing URLs and build spokes underneath them

Recommendation: keep `/who-we-help/home-services/markets/hvac/` as the HVAC pillar and add spokes as child pages. Do not move to a short `/hvac-marketing/` structure now.

Why: the HVAC URL already has 40,635 impressions of history and sitewide navigation links. Moving it trades a known asset for a cosmetic gain and needs redirects during a sprint where nothing should break. Internal links and page quality matter more than folder depth.

Tradeoff: the URLs are long (five levels). If rankings stall at day 90 with everything else done, a short-URL migration becomes the next test, with redirects, on staging first.

## Architecture

```
beMarketing homepage
|
+-- Home Services Marketing            /who-we-help/home-services/                      (industry hub, REFRESH)
|   |
|   +-- HVAC Marketing                 .../markets/hvac/                                (trade pillar, REFRESH)
|   |   +-- HVAC SEO                   .../markets/hvac/seo/                            (NEW)
|   |   +-- HVAC Google Ads            .../markets/hvac/google-ads/                     (NEW)
|   |   +-- HVAC Local Services Ads    .../markets/hvac/local-services-ads/             (NEW)
|   |   +-- HVAC Website Design        .../markets/hvac/website-design/                 (NEW)
|   |   +-- HVAC AI Search             .../markets/hvac/ai-search/                      (NEW)
|   |
|   +-- Plumbing Marketing             .../markets/plumbers/                            (REFRESH, sprint day 6)
|   |   +-- Google Ads, LSA            (NEW, proof: Connor Plumbing. SEO spoke held: no plumbing SEO result with lead numbers yet)
|   +-- Roofing Marketing              .../markets/roofers/                             (REFRESH, sprint day 7)
|   |   +-- SEO, Google Ads, Website Design   (NEW, proof: Porter, Glick's, Bachman's)
|   +-- Electrical Marketing           .../markets/electricians/                        (REFRESH, sprint day 8)
|   |   +-- Google Ads only to start   (proof: Raynor Services)
|   +-- Landscapers, Painters, Pest Control, Restoration, Movers   (KEEP as is, no spokes yet)
|   |
|   +-- Cross-trade service pages      .../services/...                                 (REFRESH the 5 that matter)
|       +-- search-engine-optimization/     Home services SEO
|       +-- pay-per-click/                  Home services Google Ads
|       +-- website-design-development/     Home services web design
|       +-- social-advertising/             Paid social
|       +-- organic-social-media/           Organic social
|       +-- local-services-ads/             (NEW)
|       +-- ai-search/                      (NEW)
|
+-- Healthcare Marketing               /who-we-help/healthcare/                         (second hub, same model, after HVAC is proven)
|
+-- Proof                              /case-studies/                                   (one canonical page per client, linked from every relevant spoke)
+-- Pricing                            /how-we-help/pricing-estimates/                  (link to trade pillars)
+-- Blog                               /{post}/                                         (every post assigned to one commercial page)
+-- Local                              one Greater Philadelphia page, if justified by named local clients
```

## Which spokes get built, and which do not

| Trade | SEO | Google Ads | LSA | Web Design | AI Search | Paid Social | Organic Social |
|---|---|---|---|---|---|---|---|
| HVAC | Build | Build | Build | Build | Build | Later | Later |
| Plumbing | Hold | Build | Build | Hold | Hold | Hold | Hold |
| Roofing | Build | Build | Hold | Build | Hold | Hold | Hold |
| Electrical | Hold | Build | Hold | Hold | Hold | Hold | Hold |

Rule: a spoke gets built only when there is a named, published case study to put on it. "Hold" means no published proof for that trade and service yet. That is 5 + 2 + 3 + 1 = 11 new trade spokes plus 2 cross-trade pages, not 32. Hook has 110, most of them thin. Eleven pages with real numbers on each beat that.

Organic social for plumbing and HVAC is the one place beMarketing already got an AI mention (Perplexity) and already ranks (position 17 to 48 for "social media marketing for plumbers"). It is the next spoke after the first eleven, once there is a contractor social case study with numbers. Carolina Custom Air is the candidate.

## Keyword-to-page map

Volume, difficulty and competitor rank need Search Atlas. The Philly volume column comes from Jordyn's tracker. Current rank is from the Dec 4 baseline (AgencyAnalytics national desktop unless noted). NR = not in top 100.

| Cluster / primary keyword | Secondary keywords | Philly vol | Current rank | Destination | Action | Priority |
|---|---|---|---|---|---|---|
| home services marketing agency | home service marketing agency, contractor marketing agency, home services digital marketing | 10 | #10 desktop, #2 mobile local (homepage) | Home Services hub | Refresh. Fix nofollow, title, H1, description | 1 |
| hvac marketing agency | hvac marketing, hvac marketing company, hvac advertising agency | 10 | #53 national, #45 local | HVAC pillar | Refresh | 1 |
| hvac seo | hvac seo company, hvac seo services, seo for hvac companies | 10 | NR | HVAC SEO spoke | New | 1 |
| hvac google ads | hvac ppc, hvac ppc agency, google ads for hvac | 10 | NR | HVAC Google Ads spoke | New | 1 |
| hvac local services ads | hvac lsa management, google guaranteed hvac | 0 | NR | HVAC LSA spoke | New | 1 |
| hvac website design | hvac web design company, hvac websites | 20 | NR | HVAC Website Design spoke | New | 2 |
| hvac ai search | ai search optimization for hvac, hvac aeo, get recommended by chatgpt hvac | 0 | NR | HVAC AI Search spoke | New | 2 |
| home services seo | seo for contractors, contractor seo services, local seo for contractors | 10 | NR | `/services/search-engine-optimization/` | Rewrite | 2 |
| ppc for home services | google ads for contractors, home services google ads management | 24 | NR | `/services/pay-per-click/` | Light refresh (already has FAQ and Service schema) | 2 |
| local services ads management | lsa management for contractors, google local services ads agency | 0 | NR | `/services/local-services-ads/` | New | 2 |
| ai search optimization for contractors | ai seo for home services, generative engine optimization agency | 0 to 10 | NR | `/services/ai-search/` | New | 2 |
| contractor website design | home services website design, websites for contractors | 10 | NR | `/services/website-design-development/` | Rewrite | 3 |
| facebook ads for contractors | hvac facebook ads, roofing facebook ads | 10 | NR | `/services/social-advertising/` | Rewrite, add Detmer & Sons proof | 3 |
| social media marketing for contractors | social media marketing for plumbers, hvac social media marketing | 70 / 30 / 70 | #48 national (plumbers) | `/services/organic-social-media/` | Refresh. Highest local volume of any tracked cluster | 2 |
| plumbing marketing agency | plumber marketing, plumbing marketing company | n/a | NR (page has 5,377 impressions) | Plumbing pillar | Refresh | 2 |
| plumber seo | plumbing seo company | 10 | NR | Plumbing SEO spoke | New | 3 |
| plumbing google ads, plumbing lsa | plumbing ppc agency | n/a | NR | Plumbing Google Ads and LSA spokes | New | 3 |
| roofing marketing agency | roofer marketing, roofing marketing company | n/a | NR (page has 7,802 impressions) | Roofing pillar | Refresh | 2 |
| roofing seo | roofing seo company | 10 | NR | Roofing SEO spoke | New | 3 |
| roofing ppc | roofing google ads, roofing ppc agency | n/a | NR | Roofing Google Ads spoke | New | 3 |
| roofing website design | roofing web design, roofer websites | 260 | NR | Roofing Website Design spoke | New. Only tracked keyword with real local volume | 2 |
| electrical contractor marketing | electrician marketing agency | n/a | NR (page has 18,382 impressions) | Electrical pillar | Refresh | 3 |
| home services marketing agency philadelphia | contractor marketing agency philadelphia, montgomery county | n/a | NR | One regional page | Build only with named local clients | 3 |

Keywords in the 25-term tracker that have no page today and get one from this plan: hvac seo, hvac google ads, local services ads management, hvac website design, roofing website design, ai search optimization for contractors, ai seo for home services, generative engine optimization agency. That is 8 of the 21 that currently rank nowhere.

## Existing blog posts mapped to commercial pages

There are 60+ home services posts already live. None of them link to a trade spoke because none exist. Once the spokes are up, add one contextual link from each post below.

| Existing post | Link to |
|---|---|
| /5-benefits-of-hvac-companies-using-seo-tactics/ | HVAC SEO |
| /how-to-get-your-hvac-company-listed-on-first-page-of-google/ | HVAC SEO |
| /power-up-your-gmb-this-is-how-google-my-business-rankings-really-work-for-home-services-businesses/ | HVAC SEO |
| /how-can-local-seo-help-my-home-service-business/ | Home services SEO |
| /local-service-ads-for-hvac-companies/ | HVAC LSA |
| /surviving-the-lsa-to-performance-max-migration-for-hvac-businesses/ | HVAC LSA |
| /google-new-lsa-policies-impact-your-home-service-business-and-how-to-stay-competitive/ | Home services LSA |
| /googles-newest-update-what-the-local-services-ads-transition-to-performance-max-means-for-home-services/ | Home services LSA |
| /stop-losing-jobs-how-google-local-services-ads-help-plumbers-and-electricians-win-more-leads/ | Plumbing LSA |
| /is-your-hvac-ad-strategy-keeping-up-mid-summer-tactics-for-emergency-ac-repairs/ | HVAC Google Ads |
| /how-hvac-owners-can-prepare-for-ai-max-and-what-happens-to-broad-match-in-september/ | HVAC Google Ads |
| /beating-the-10-5-percent-jump-in-hvac-lead-costs-this-year/ | HVAC Google Ads |
| /how-google-meridian-ai-updates-help-hvac-owners-measure-ads/ | HVAC Google Ads |
| /home-services-ppc-reasons/ | Home services Google Ads |
| /why-your-hvac-business-needs-a-well-designed-website/ | HVAC Website Design |
| /how-to-build-a-high-conversion-home-services-landing-page-that-books-more-jobs/ | HVAC Website Design |
| /what-businesses-in-chatgpt-means-for-home-services/ | HVAC AI Search |
| /seo-vs-geo-vs-aeo-unlocking-ai-search-visibility/ | Home services AI Search |
| /faq-schema-guide-why-it-matters-for-geo-and-ai-search-results/ | Home services AI Search |
| /yelp-and-chatgpt-team-up-how-home-service-pros-can-land-more-local-leads/ | HVAC AI Search |
| /how-googles-new-ai-update-changes-the-game-for-home-services/ | Home services AI Search |
| /maximize-plumbing-and-hvac-revenue-by-connecting-your-field-service-software-to-your-marketing-campaigns/ | HVAC pillar (attribution section) |
| /why-call-tracking-is-essential-for-the-home-service-industry/ | HVAC pillar |
| /winter-hvac-marketing-strategies-to-keep-your-trucks-rolling-when-calls-dip/ | HVAC pillar |
| /5-winter-hvac-marketing-strategies-to-keep-your-schedule-packed-all-season/ | HVAC pillar. Also fix its dead /contact-us/ link |
| /top-hvac-digital-marketing-trends-to-grow-your-business-in-2026/ | HVAC pillar |
| /hvac-marketing-strategies-for-2022-success/ | Update or redirect to the 2026 trends post |
| /social-media-marketing-strategies-for-plumbing-businesses/ | Organic social page |
| /how-to-get-more-plumbing-leads-a-blueprint-for-consistent-growth/ | Plumbing pillar |
| /digital-marketing-trends-for-roofing-in-2026/ and /the-homeowner-roofing-journey-in-2026/ | Roofing pillar |
| /how-local-seo-helps-your-electrical-business-rank-first-in-your-service-area/ | Electrical pillar |

Overlap to resolve: two winter HVAC posts cover the same topic, and two posts about using AI to reply to reviews are near duplicates. Merge each pair into the stronger URL and redirect the other, after checking which one has traffic.

## Core internal linking rules

1. Homepage links to the Home Services hub and the Healthcare hub in the body, not only the menu.
2. Hub links to all four priority trade pillars and all cross-trade service pages, in body copy, with descriptive anchors.
3. Each pillar links to every one of its spokes. Each spoke links back to its pillar, to its cross-trade parent service page, to one or two sibling spokes, and to one named case study.
4. Each case study links to its trade pillar and to the spoke for the service it proves.
5. Pricing page links to each trade pillar.
6. Every blog post has one assigned commercial destination and links to it in the first half of the post.
7. Replace every internal link that currently hits a redirect, starting with `/project-request/` (110 pages).

The full source-to-destination matrix is in the workbook, "Link Matrix" tab.
