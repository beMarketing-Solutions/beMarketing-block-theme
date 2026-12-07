# Website Access and Implementation Plan

## What the site runs on (VERIFIED from the live HTML)

| Item | Finding |
|---|---|
| CMS | WordPress |
| Page builder | Elementor 4.4.2, plus AnyWhere Elementor templates |
| SEO plugin | Yoast SEO |
| Performance | NitroPack, behind Cloudflare |
| Forms | Gravity Forms style multi-step forms on landing pages |
| Custom post types | case-studies, lp, service-area (location_page), portfolio, team, career, downloads, website-example |
| Staging | NOT CHECKED. Ask Cecile. |
| Hosting | NOT CHECKED. A WP Engine agency listing exists, so likely WP Engine. |

The `beMarketing-block-theme` repository is an early block theme starter (two templates, header and footer). It is not the theme running the live site, so nothing can be shipped to bemarketing.com from that repo today.

## What I could not do this session, and what unlocks it

| To do this | I need | How to grant it safely |
|---|---|---|
| Create the new pages as WordPress drafts and update titles and descriptions | A WordPress user with the Editor role and an application password | Create the user in WP Admin, then add the application password as a network secret on this environment for bemarketing.com. Do not paste it in chat. |
| Write Yoast titles and descriptions through the API | Yoast fields exposed to the REST API | Yoast meta is read-only over REST by default. Cecile either registers the `_yoast_wpseo_title` and `_yoast_wpseo_metadesc` fields for REST, or pastes from the workbook. Pasting is about an hour for the priority pages. |
| Verify indexing, queries and manual actions | Search Console | Connect the Search Console connector in Windsor (only a LinkedIn account is connected now), or add a read-only user. |
| Verify conversions by landing page | GA4 | Same Windsor connection. |
| Backlink gap, keyword volume and difficulty | Search Atlas or Semrush export | CSV export dropped in Drive is enough. |
| GBP audit | Google Business Profile | Windsor `google_my_business` connector, or manager access. |

Elementor caveat: Elementor stores layouts in its own data field, not in normal page content. Drafts I create over the API would hold the right copy, headings, links and schema, but would not have the Elementor layout. The fast path is: Cecile builds one spoke template in Elementor, I create the drafts with copy, and she applies the template to each. Five spokes should take her about half a day once the template exists.

## What can be done today without me (under an hour, all low risk)

1. Yoast, Advanced tab on the ten `/who-we-help/{industry}/` hub pages: set follow links to Yes.
2. Hub page: set title and description from 04-home-services-hub-package.md, change the heading to an H1.
3. HVAC page: fix the two dead links (`/contact-us/` to `/contact/`, `/our-work/case-studies/` to `/case-studies/`).
4. Footer template: `mailto:4842611149` to `tel:+14842611149`.
5. Menu: fix "Franchises" and "Legal" targets.
6. Clays Climate Control case study: delete "(insert stat about attention spans)".
7. Yoast, Search Appearance: remove `ae_global_templates` from the sitemap.
8. Set the three "AI-Driven Advertising Solutions 0x" landing pages to noindex.

## Guardrails

- Back up before any change. Elementor keeps revisions, and the host should have a restore point. Confirm both.
- New pages are saved as drafts. Nothing publishes without sign-off.
- No URL is deleted or redirected during the sprint. Consolidation decisions wait for Search Console data.
- Every published claim is checked against a source. The [confirm] list is in the workbook.
- After each publish: check the live page, check the sitemap, request indexing, log the change.
- Rollback: restore the Elementor revision and revert the Yoast fields. Both are recorded in the change log before the edit.

## Ten-day sprint, as it stands after day 1

| Day | Work | Owner | Status |
|---|---|---|---|
| 1 | Crawl, inventory, competitor analysis, baseline | Claude | Done |
| 2 | Architecture, keyword map, technical backlog | Claude | Done (volume and difficulty pending a tool export) |
| 3 | Quick fixes listed above. Homepage and hub copy into Elementor | Cecile | Ready to start |
| 4 | Cross-trade home services service pages, plus two new: LSA, AI search | Claude | Copy drafted |
| 5 | HVAC pillar and five spokes into Elementor | Cecile, copy is ready | Copy drafted |
| 6 | Plumbing pillar and two spokes (SEO spoke held for lack of proof) | Claude | Copy drafted |
| 7 | Roofing pillar and three spokes | Claude drafts | Not started |
| 8 | Electrical pillar and Google Ads spoke. Decide on the regional page | Claude drafts | Not started |
| 9 | Internal links from 30 existing posts, metadata for case studies, schema, QA | Claude drafts, Cecile applies | Matrix ready |
| 10 | Publish approved pages, verify, request indexing, log | Cecile, Jordyn signs off | Not started |

The team's load in this plan is implementation and fact checking only. No one is asked to research or write.

## Decisions needed (one list)

1. Award and credential wording: exact US Search Awards wins and years, founding year, client count, ServiceTitan partner wording.
2. Contract terms: is "no long-term contracts" true?
3. Account ownership policy for Google Ads, and market exclusivity policy. Both are FAQ answers.
4. Which HVAC websites can be shown on the web design page.
5. Whether `/lp/home-services/` can be set to noindex.
6. Who grants WordPress, Search Console and GBP access, and by when.
