# 22. Internal links into the healthcare pages (Dec 9, 2026)

Seven blog posts now link to the five healthcare pages launched Dec 9. Each link was checked on the live page.

## Live blog links

| Post | Links to | How |
|---|---|---|
| /top-5-advantages-of-online-marketing-for-dentists/ | /who-we-help/healthcare/markets/dentists/ | in a sentence |
| /top-5-advantages-to-online-marketing-for-dentists/ | /who-we-help/healthcare/markets/dentists/ | in a sentence |
| /social-media-advertising-tips-for-dental-practices/ | /who-we-help/healthcare/markets/dentists/ | in a sentence |
| /grow-your-practice-and-retain-clients-with-the-right-healthcare-seo-strategy/ | /who-we-help/healthcare/services/search-engine-optimization/ | in a sentence |
| /5-strategies-to-acquire-new-patient-leads/ | /who-we-help/healthcare/services/pay-per-click/ | in a sentence |
| /navigating-the-digital-landscape-essential-marketing-tips-for-healthcare-practices/ | /who-we-help/healthcare/services/search-engine-optimization/ | in a sentence |
| /beyond-the-stethoscope-the-crucial-role-of-marketing-in-modern-healthcare/ | /who-we-help/healthcare/services/pay-per-click/ | line at the end |

## Case study links: saved but NOT showing

Case studies are built in Elementor. The page renders the Elementor layout and ignores the plain content field, which is the only part the REST login can edit (`_elementor_data` is not exposed for case studies). The link is stored on each case study below but a visitor does not see it. This also applies to the 14 home services case study links logged earlier: they are saved and not visible.

Fix: add each link inside the Elementor editor, or expose `_elementor_data` for the case-studies post type so it can be done through the API.

| Case study | Link to add | Anchor |
|---|---|---|
| /case-studies/z-urology-scaling-paid-search-for-multi-location-urology-clinics/ | /who-we-help/healthcare/services/pay-per-click/ | Google Ads for healthcare practices |
| /case-studies/guide-to-wellness-casestudy-2/ | /who-we-help/healthcare/markets/addiction-centers/ | marketing for behavioral health and addiction treatment centers |
| /case-studies/guide-to-wellness/ | /who-we-help/healthcare/services/pay-per-click/ | Google Ads for healthcare practices |
| /case-studies/scaling-patient-volume-for-a-premier-orthodontic-practice/ | /who-we-help/healthcare/markets/orthodontists/ | orthodontic marketing |
| /case-studies/hello-pediatrics/ | /who-we-help/healthcare/services/search-engine-optimization/ | healthcare SEO |
| /case-studies/tlc-drain-sewer/ | /who-we-help/home-services/markets/plumbers/ | (home services, see workbook) |
| /case-studies/rutter-roofing/ | /who-we-help/home-services/markets/roofers/website-design/ | (home services, see workbook) |
| /case-studies/clays-climate-control/ | /who-we-help/home-services/markets/hvac/seo/ | (home services, see workbook) |
| /case-studies/detmer-sons/ | /who-we-help/home-services/markets/hvac/ | (home services, see workbook) |
| /case-studies/raynor-services/ | /who-we-help/home-services/markets/electricians/google-ads/ | (home services, see workbook) |
| /case-studies/unique-indoor-comfort/ | /who-we-help/home-services/markets/hvac/seo/ | (home services, see workbook) |
| /case-studies/carolina-custom-air/ | /who-we-help/home-services/markets/hvac/ | (home services, see workbook) |
| /case-studies/bachmans-roofing-digital-growth/ | /who-we-help/home-services/markets/roofers/ | (home services, see workbook) |
| /case-studies/advancedcomfortspecialists/ | /who-we-help/home-services/markets/hvac/google-ads/ | (home services, see workbook) |
| /case-studies/pcg-mechanical/ | /who-we-help/home-services/markets/hvac/seo/ | (home services, see workbook) |
| /case-studies/franks-ac-case-study/ | /who-we-help/home-services/markets/hvac/local-services-ads/ | (home services, see workbook) |
| /case-studies/glicks-exterior-case-study/ | /who-we-help/home-services/markets/roofers/google-ads/ | (home services, see workbook) |
| /case-studies/connor-plumbing/ | /who-we-help/home-services/markets/plumbers/ | (home services, see workbook) |
| /case-studies/porter-family-exteriors-cutting-cost-per-conversion-by-40/ | /who-we-help/home-services/markets/roofers/google-ads/ | (home services, see workbook) |

## Rollback

Blog posts: restore content from the backups taken before the change (scratchpad `wp/before/hc_links/`), or remove the one link in the editor.
