# Needs admin access: one list

Everything below is blocked for the `claude-seo` Editor login. Ordered by value. Total is about 90 minutes for someone with WordPress admin, or zero for the team if the login is upgraded (see the last section).

## 1. Purge the NitroPack cache (2 minutes, do this first)

Until this is done, visitors and Google still get the old version of the four trade pillar pages (HVAC, Plumbing, Roofing, Electrical), the homepage title and nine of the ten hub nofollow fixes. Everything is correct at the source.

## 2. Case study links to the new pages (20 minutes)

Case study bodies are Elementor documents. The API can change the stored text but not what Elementor displays, so these 14 links were saved and do not show. Add one link in each, in the Elementor editor. Any natural phrase works as the anchor.

| Case study | Link to |
|---|---|
| /case-studies/advancedcomfortspecialists/ | /who-we-help/home-services/markets/hvac/google-ads/ |
| /case-studies/bachmans-roofing-digital-growth/ | /who-we-help/home-services/markets/roofers/ |
| /case-studies/carolina-custom-air/ | /who-we-help/home-services/markets/hvac/ |
| /case-studies/clays-climate-control/ | /who-we-help/home-services/markets/hvac/seo/ |
| /case-studies/connor-plumbing/ | /who-we-help/home-services/markets/plumbers/ |
| /case-studies/detmer-sons/ | /who-we-help/home-services/markets/hvac/ |
| /case-studies/franks-ac-case-study/ | /who-we-help/home-services/markets/hvac/local-services-ads/ |
| /case-studies/glicks-exterior-case-study/ | /who-we-help/home-services/markets/roofers/google-ads/ |
| /case-studies/pcg-mechanical/ | /who-we-help/home-services/markets/hvac/seo/ |
| /case-studies/porter-family-exteriors-cutting-cost-per-conversion-by-40/ | /who-we-help/home-services/markets/roofers/google-ads/ |
| /case-studies/raynor-services/ | /who-we-help/home-services/markets/electricians/google-ads/ |
| /case-studies/rutter-roofing/ | /who-we-help/home-services/markets/roofers/website-design/ |
| /case-studies/tlc-drain-sewer/ | /who-we-help/home-services/markets/plumbers/ |
| /case-studies/unique-indoor-comfort/ | /who-we-help/home-services/markets/hvac/seo/ |

Also in the Elementor editor: delete "(insert stat about attention spans)" from the Clays Climate Control case study.

## 3. Case study titles (10 minutes)

Search titles today are "Client - beMarketing". Yoast title fields for case studies are not open to an Editor. Paste these into the Yoast SEO title field.

| Case study | New SEO title |
|---|---|
| /case-studies/franks-ac-case-study/ | Frank's AC: $56,292 From $1,787 in LSA \| beMarketing |
| /case-studies/advancedcomfortspecialists/ | Advanced Comfort: 416 HVAC Search Leads \| beMarketing |
| /case-studies/unique-indoor-comfort/ | Unique Indoor Comfort: 10x Cooling Conversions \| beMarketing |
| /case-studies/pcg-mechanical/ | PCG Mechanical: HVAC SEO Case Study \| beMarketing |
| /case-studies/connor-plumbing/ | Connor Plumbing: 280 Leads in One Quarter \| beMarketing |
| /case-studies/porter-family-exteriors-cutting-cost-per-conversion-by-40/ | Porter Exteriors: Cost Per Conversion Down 40% \| beMarketing |
| /case-studies/glicks-exterior-case-study/ | Glick's Exteriors: 30 Booked Leads a Week \| beMarketing |
| /case-studies/bachmans-roofing-digital-growth/ | Bachman's Roofing: 69,000+ Conversions \| beMarketing |
| /case-studies/raynor-services/ | Raynor Services: 318 Conversions at $51.14 \| beMarketing |

Descriptions are already done for ten case studies (see the change log). They went in through the excerpt field, which this site uses for the meta description.

## 4. Site-wide fixes (15 minutes)

- Footer phone link is coded `mailto:4842611149`. Change to `tel:`.
- Menu items "Franchises" and "Legal" both point to /who-we-help/hospitality/. Point them at /who-we-help/franchises/ and /who-we-help/legal/.
- Add the Organization and LocalBusiness JSON-LD from `03-homepage-package.md` once the address and founding year are confirmed.
- Set /lp/home-services/ to noindex, follow.

## 5. Redirects for duplicate case studies (15 minutes, needs a decision per pair)

Connor Plumbing, Bachman's, GasTec, Guide to Wellness, Med-Tex, Snap and MLB CMA each have two live case study URLs. Pick one per pair and 301 the other in the Redirection plugin. For Connor keep /case-studies/connor-plumbing/, which carries the award.

## 6. Homepage and Home Services hub body copy (Elementor)

Copy is in `03-homepage-package.md` and `04-home-services-hub-package.md`. Both pages are designed Elementor layouts and both have open confirm items, so they were not replaced with the generic page block. Titles and descriptions are already live.

## The shortcut: upgrade the login

Change `claude-seo` from Editor to Administrator, or at least to Yoast's SEO Manager role. With Administrator, items 1, 3, 4 and 5 can be done through the API in one session, and Elementor cache clears become possible. Items 2 and 6 still need the Elementor editor unless the Elementor data can be reached with the higher role, which I would test first.

Tradeoff: Administrator can change plugins and settings. If that is more access than you want to hand out, SEO Manager covers the Yoast work only.

Also still open: the application password in use was pasted in chat. Revoke and reissue it when the role is changed.
