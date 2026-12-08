# What is left after the admin upgrade

`claude-seo` was upgraded to Administrator on Dec 8. Most of the old list is done. What remains needs the Elementor editor or a decision.

## Done Dec 8 with the admin login

- Caches cleared (WP Engine and Elementor). NitroPack is rebuilding pages.
- Nine case study SEO titles set.
- Footer phone link changed from `mailto:` to `tel:`.
- Header tiles for Franchises and Legal now point to their own pages.
- /lp/home-services/ set to noindex, follow.
- Connor Plumbing duplicate redirected to /case-studies/connor-plumbing/.
- Short lead form (Gravity Forms 44) added to all 17 pillar and spoke pages, feeding email and the Project Request Zaps. Tested end to end.
- Agency and company wording added to titles, H1s, a unique About paragraph and one FAQ per page.
- Three site examples added to the HVAC website design page.

## 1. Case study links to the new pages (20 minutes, Elementor editor)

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

## 2. Check what the Zaps did with the test lead (5 minutes)

Form 44 now sends to the four inboxes and to the same two Zaps as the Project Request form. One test entry went through on Dec 8 from the HVAC SEO page, named "TEST Form Check", company "TEST ENTRY, please ignore". The email and both Zapier sends reported success. Whoever owns the Zaps should confirm the record landed where it should, check the service field mapped ("HVAC: SEO"), then delete the test record.

## 3. Duplicate case studies, one decision per pair

Bachman's, GasTec, Guide to Wellness, Med-Tex, Snap and MLB CMA each have two live case study URLs. Name the one to keep in each pair and the redirect takes a minute.

## 4. Schema and body copy still waiting on facts

- Organization and LocalBusiness JSON-LD from `03-homepage-package.md` needs the confirmed address.
- Homepage and Home Services hub body copy (`03` and `04`) have open confirm items and are designed Elementor layouts.

## 5. Rotate the application password

The password in use was pasted in chat, and the login is now Administrator. Revoke it under Users > claude-seo > Application Passwords and issue a new one through the secure form.
