# beMarketing Search Authority Accelerator: Audit Findings

Run date: Dec 7, 2026. Sources: full crawl of all 1,203 URLs in the live XML sitemaps, Jordyn's Dec 4 baseline workbook (AI checks, rank tracker, Search Console snapshot), live fetches of Hook Agency and Momentum Digital, and a third-party footprint check.

Every finding is tagged:

- **VERIFIED**: I saw it on the live page or in the data.
- **INFERRED**: a reasonable read of verified data, not proven.
- **NOT CHECKED**: needs Search Console, GA4, a backlink tool or GBP access that this session does not have.

## The diagnosis in one paragraph

The hypothesis holds, with one addition. It is an architecture, proof and authority problem, not an activity problem. But there is also a plain technical fault on the two pages that matter most: the Home Services hub and the Healthcare hub both carry a `nofollow` robots tag, and the hub has no H1, no meta description and a title of "Home Services - beMarketing". The HVAC page earned 18,233 Google impressions in three months and zero clicks. Google is already testing that page for HVAC marketing searches. It just is not good enough to win, and nothing on the site supports it.

## Priority findings

### 1. The industry hubs tell Google not to follow their links (VERIFIED)

All ten `/who-we-help/{industry}/` hub pages return `<meta name="robots" content="index, nofollow">`. That includes `/who-we-help/home-services/` and `/who-we-help/healthcare/`. Every other page on the site (1,193 of 1,203) is `index, follow`.

Effect: the hub is the natural parent of every trade and service page, and it is instructed to pass nothing to them. This is a Yoast "Advanced" setting on each page. It is a five-minute fix and the single highest-return change in this audit.

### 2. The Home Services hub is the weakest important page on the site (VERIFIED)

| Element | Current | 
|---|---|
| Title | Home Services - beMarketing |
| Meta description | none |
| H1 | none (the visible heading is an H2 reading "home services") |
| Robots | index, nofollow |
| Last modified (schema) | May 7, 2024 |
| Words | 464 |
| Search Console, 16 months | 13,235 impressions, 21 clicks, avg position 61.5 |

`/lp/home-services/` is indexable with the identical title "Home Services - beMarketing", so the paid landing page and the hub compete on the title tag. The LP also says "15 Years" while other copy says 16.

### 3. The HVAC page has demand and no conversion to clicks (VERIFIED)

Search Console snapshot, Nov 17: `/who-we-help/home-services/markets/hvac/` had **18,233 impressions and 0 clicks in 3 months** (40,635 impressions and 0 clicks in 16 months), average position 49. Electricians: 18,382 impressions, 0 clicks in 16 months. Roofers: 7,802 and 4 clicks.

What is wrong with the page itself:

- Two of its only three body links are dead: `/contact-us/` and `/our-work/case-studies/` both return 404.
- It links to no SEO, Google Ads, web design or LSA page. The six service tiles are plain text.
- The "Real Results" block claims "3x Increase in Qualified Leads, 47% Lower Cost Per Lead, #1 Google Maps Rankings" as what clients "typically see within the first 6 months". No source. The testimonial under it is attributed to "Raynor Services" with no person named, and the published Raynor case study is about electrical PPC. Treat all of this as unverified until someone signs off.
- "No long-term contracts" is stated as fact. Confirm that is true before it stays.
- 676 words. Hook's HVAC hub is about 3,800 words with 2 videos and sits on top of 19 child URLs.

### 4. There are no trade-by-service pages at all (VERIFIED)

beMarketing: 9 trade pages, 11 generic home services service pages, 0 trade-by-service spokes.
Hook Agency: 34 trade hubs, 110 trade-by-service spokes, 17 third-level guides. HVAC alone has 20 URLs.

When someone asks an AI assistant for "the best SEO agency for HVAC companies", Hook has a page whose title and H1 are literally "HVAC SEO Services". beMarketing has nothing to cite.

### 5. Strong proof exists and is buried (VERIFIED)

The case study library has real numbers. The commercial pages do not use them.

| Case study | Published result | Internal links pointing to it |
|---|---|---|
| Frank's AC (LSA, Apr to Jun 2026) | $56,292 attributed revenue on $1,787 spend, 31.5x | low |
| Connor Plumbing (one quarter) | 280 leads, LSA at $37 per lead, 21.71% search conversion rate | low |
| Advanced Comfort Specialists | 512 leads from paid search and LSA, forms up 66.7% | low |
| Porter Family Exteriors | cost per conversion down 40% ($429 to $259) | 3 |
| Unique Indoor Comfort | cooling page conversions 14 to 140 in July, year over year | linked from hub |
| Bachman's Roofing | 69,000+ tracked conversions 2015 to 2025, $178 average | linked from hub |

Hook puts the same six-card case study carousel on every HVAC page. Momentum puts "1,794% Return on Ad Spend, Home Services Client" on its homepage.

Problems inside the library:
- The Clays Climate Control case study has an unfinished placeholder live on the page: "(insert stat about attention spans)".
- Duplicate pairs with the same client and near-identical titles: Connor Plumbing (2), Bachman's Roofing (2), GasTec (2), Guide to Wellness (2), Med-Tex (2), Snap Custom Pizza (2), MLB CMA (2). Pick one canonical page per client.
- 24 of 60 case studies have no meta description. Most titles are just "Client Name - beMarketing".
- The Advanced Comfort client is named "Advanced Comfort Specialists" in the case study and "Advanced Comfort Solutions" on `/lp/nexstar/`.

### 6. The rank tracker is measuring keywords almost nobody searches locally (VERIFIED)

21 of the 25 tracked keywords show 10 or fewer monthly searches in Philadelphia. Two show zero. Only "roofing website design" (260) has real local volume. A contractor in Blue Bell does not search "hvac marketing agency Philadelphia". They search nationally or ask an assistant.

Implication: the local keyword targets (20 of 25 ranking by day 90) can be hit and still produce no leads. Local visibility is better measured by the 48 local AI checks, GBP actions and qualified inquiries. Keep the 25 keywords for trend, add the national volume column, and stop treating local rank count as the headline number.

### 7. Third-party authority is close to zero (VERIFIED on the pages opened)

- **Listicles:** beMarketing is named in 0 of 21 "best HVAC / home services / contractor / Philadelphia agency" articles opened. Hook is in 9 of 16 national lists. Momentum is in 2 of 5 Philadelphia lists. These are the pages AI assistants cite.
- **Clutch:** profile exists with 0 reviews and the old Blue Bell address (3 Valley Square). Momentum has 18 reviews at 5.0.
- **Four different addresses are live** across profiles: Blue Bell (Clutch), Trooper (Philadelphia Ad Club), Plymouth Meeting (site, DesignRush, Birdeye), "Philadelphia" (Sprout Social). DesignRush also lists a Harrisburg office.
- **Founding year varies:** 2008 (WP Engine, Sprout), 2009 (G2), 2010 (press release).
- **No profile mentions home services or HVAC.** DesignRush has the industry set to Finance.
- **Google reviews (via a Birdeye mirror, not Google directly):** beMarketing 4.6 with about 51 Google reviews, Momentum 5.0 with 161, Hook 4.9 with 191. Three of the four reviews visible on the mirror are critical.
- **Nexstar, ServiceTitan, ACCA:** no listing found on any of the three partner directories. The Nexstar partnership is documented only by beMarketing's own July 2025 press release.
- **Awards:** the brief says 4x US Search Award winner. Public sources confirm a 2023 shortlist in three categories. I could not confirm any win from an official page. Lock the exact count and years before it goes on any page or profile.
- **Name collision:** "Always Bee Marketing" is a separate Philadelphia contractor marketing agency and was named once in the AI checks.

### 8. Site-wide technical issues (VERIFIED)

| Issue | Count | Note |
|---|---|---|
| Pages with no meta description | 585 of 1,203 | includes the hub, all 6 landing pages, 24 case studies |
| Duplicate title groups | 70 groups, 247 pages | "Services - beMarketing" x11, "Markets - beMarketing" x10 |
| Pages with no H1 | 40 | 28 are in `/who-we-help/` |
| Internal links that hit a redirect | 163 distinct targets | `/project-request/` is linked from 110 pages and redirects to `/free-consultation/` |
| Broken internal links | 3 | `/contact-us/` from 5 pages, `/our-work/case-studies/`, `/contact/%5C` |
| Orphan pages (no internal links in) | 273 | all 89 `/service-area/` pages are orphans |
| Elementor template URLs in the sitemap | 13 | `?ae_global_templates=...` all 301 to the homepage |
| Test landing pages indexable | 3 | "AI-Driven Advertising Solutions 01 / 02 / 03" |
| Canonicals pointing to http | 2 | `/careers/` and one blog post |
| JSON-LD that fails to parse | 5 | includes `/faqs/` |
| Sitemap index lists child sitemaps as http | all 18 | cosmetic, fix in Yoast or site URL setting |

Smaller verified items:
- The footer phone number is coded as `mailto:4842611149`. It should be `tel:`. Tap-to-call is broken on every page.
- In the main menu, "Franchises" and "Legal" both link to `/who-we-help/hospitality/`.
- Organization schema is bare: no address, no phone, no LocalBusiness type, logo on http, no YouTube in `sameAs`, and an Instagram handle that differs from the one in the footer. The WebSite schema description still reads "Digitally Integrated Communications".
- No `/llms.txt`. Hook and Momentum both publish one.
- `robots.txt` does not block any AI crawler. Good.
- The homepage H1 is still "Connect with your audience. Generate more leads. Produce impact." The title tag has already been updated to "Advertising Agency for Home Services & Healthcare | beMarketing", so the title and the page disagree. The homepage shows ten industries at equal weight.

### 9. Two competing service architectures (VERIFIED structure, INFERRED effect)

`/how-we-help/get-more-leads/seo/` and `/who-we-help/home-services/services/search-engine-optimization/` target overlapping intent. The generic `/how-we-help/` pages are in the main menu on every page (1,193 internal links each). The home services versions get 15 or 16. Search Console shows the generic web design page with 16,432 impressions against 20 for the home services version.

The site has 276 pages under `/who-we-help/` because every one of ten industries gets a full templated set of service pages. That spreads authority across industries beMarketing no longer leads with.

Recommendation: do not delete or redirect anything yet. Rewrite the home services service pages so they are clearly contractor pages, link the generic pages down to them, and review 16 months of Search Console data per URL before any consolidation.

### 10. The 89 service-area pages are a risk (VERIFIED they exist, INFERRED risk)

Examples: "beMarketing's Website Design Services in Williams", "Copywriting Services in Upper Darby", "Expert Social Media Management | Skippack". All about 600 words, all orphaned, all templated by town and service. Google's spam policies call this pattern doorway pages. NOT CHECKED: whether they earn any traffic. Pull Search Console for the `/service-area/` folder before deciding. If they earn nothing, noindex them and replace with a small number of real county pages backed by named local clients.

## What Hook and Momentum actually do differently

**Hook (national):** the title tag on every page says what it is ("HVAC SEO Services | Hook Agency"). Pricing is public ($3,750 per month SEO, Google Ads from $2,000). The same named case study cards appear on every trade page. They publish their own "Best HVAC Marketing Agencies" lists and rank themselves first. Visible FAQs on every page. Their weaknesses: three H1s on the homepage, review counts that contradict each other across pages (150+, 100+, 55+), the Maps and LSA pages lean on third-party stats instead of their own results, and no FAQ or review schema anywhere.

**Momentum (local):** the homepage H1 is "Digital Marketing Agency Philadelphia" and the word Philadelphia is in nearly every H2. "5.0, 161 Google reviews" is on the homepage. Hand-written LocalBusiness schema with the Market Street address. 18 Clutch reviews. No trade hub-and-spoke at all, and very little contractor content. They win locally on reviews and geographic repetition, not on home services depth.

Read: Hook is beatable on proof quality and honesty. Momentum is beatable on home services relevance. Neither is beatable without reviews and third-party mentions.

## On the 30/60/90 targets

- **National keywords ranking (5 / 10 / 15):** reachable for long-tail trade-by-service terms once spokes exist. Head terms like "hvac marketing agency" will not move to page one in 90 days against Hook, WebFX and Scorpion.
- **AI mentions (5 / 12 / 24 of 96):** 24 is a stretch I would not commit to. AI mentions follow listicles, directory reviews and Google reviews far more than on-site copy. On-site work makes beMarketing citable. Off-site work makes it cited. Without the review and listicle workstream, expect low single digits at day 90.
- **Local keywords:** see finding 6. Replace the headline metric.

## Not checked (needs access)

- Search Console: indexing status per URL, query-level data, manual actions, Core Web Vitals field data.
- GA4: organic conversions by landing page, form and call tracking integrity.
- Backlink profile and competitor link gap (needs Search Atlas, Ahrefs or Semrush).
- Google Business Profile: categories, services, review recency, calls and clicks.
- Page speed. The site runs NitroPack behind Cloudflare. Pages are 350 to 500 KB of HTML, which is heavy, but I did not run lab or field tests.
- Whether AI crawlers are blocked at the Cloudflare level. robots.txt allows them, but Cloudflare has a separate AI bot setting.
