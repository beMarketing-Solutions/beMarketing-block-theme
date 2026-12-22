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
| 7 | Roofing pillar and three spokes | Claude | Copy drafted |
| 8 | Electrical pillar and Google Ads spoke | Claude | Copy drafted. Regional page still undecided |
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


## WordPress access: verified Dec 7, 2026

Login `claude-seo` works over the REST API. Role: Editor. Checked with read-only calls first.

| Finding | What it means |
|---|---|
| Editor can create, edit and publish pages and posts. Cannot change plugins, settings, menus or the theme | Enough for page copy and metadata. Menu fixes, the footer phone link, redirects and site-wide schema still need an admin |
| Yoast title, description, focus keyword, noindex and nofollow fields are readable and writable over the API. Tested on a draft | Metadata for all 37 pages in the workbook can be loaded without anyone opening Yoast. The hub nofollow fix can be made the same way. This corrects the earlier note that Yoast fields are read-only |
| The live HVAC page is not built in Elementor. It is one hand-coded HTML block with inline styles, on the Elementor header and footer template | Its copy can be replaced directly. The new spokes can reuse the same block pattern, so the Elementor layout concern mostly goes away for this cluster |
| That block uses Inter and orange #F5A623, not brand fonts or the brand yellow #febf3b | Fix when the page is rebuilt |
| Its hero shows "200+ Home Service Clients" and "4.8 star Avg Client Rating" | Two more unsourced claims to add to the confirm list. The Google rating found was 4.6 |
| The future URL /who-we-help/home-services/markets/hvac/seo/ currently redirects to /how-we-help/get-more-leads/seo/ | That is WordPress guessing. It stops when the real page is published |

### What has been written to WordPress

| Date | Item | State |
|---|---|---|
| Dec 7 | Page 11158, HVAC SEO spoke, child of the HVAC page | Draft. Copy, Yoast title, description and focus keyword. No layout. Returns 404 logged out and is not in the sitemap |
| Dec 7 | Pages 11172 (Google Ads), 11173 (Local Services Ads), 11174 (Website Design), 11175 (AI Search), children of the HVAC page | Drafts. Same as above |

### Live changes, Dec 7 (approved by Brandon in session)

| Change | Pages | Verified | Rollback |
|---|---|---|---|
| Removed nofollow | The 10 industry hubs under /who-we-help/ that had it | Yes | Set the Yoast nofollow field back to 1 |
| New title and description | Homepage, Home Services hub, HVAC page | Yes | Old values are in the workbook Change Log |
| Two dead links repointed | HVAC page: /our-work/case-studies/ to /case-studies/, /contact-us/ to /free-consultation/ | Yes | WordPress revision on the page |
| Placeholder text | Clays Climate Control case study | Not fixed. The visible body is Elementor data the API does not expose for case studies. Needs a one-minute edit in the Elementor editor | n/a |

The HVAC description was published without "Nexstar Strategic Partner" because that wording is still on the confirm list.

**Cache, checked 40 minutes after the changes:** NitroPack is still serving old copies of the homepage, the HVAC page, nine of the ten hubs and the Home Services hub title. Every change is correct when the cache is bypassed. Re-saving the pages did not clear it and the Editor login cannot purge it. Someone with admin access needs to purge the NitroPack cache once. Until then visitors and Google see the old versions.

Full before-and-after values are in the workbook Change Log tab.

### Credential handling

The application password was sent in chat. It is stored only in the session scratch folder, which is wiped when the session ends, and is not in this repository. Because it has been in a chat transcript, revoke it and issue a new one through the secure form when convenient: Users, claude-seo, Application Passwords, Revoke.


### HVAC spoke layout, Dec 7

The five HVAC spoke drafts (11158, 11172 to 11175) now carry a styled layout: hero with breadcrumb, cluster nav, card grids, results cards, FAQ rows, closing call to action, plus Service and FAQPage schema. Built by `tools/build_spokes.py` from the copy in `05-hvac-cluster.md`, so a copy change is a rebuild, not a redesign.

- Brand colors #00497C, #007cc4 and #febf3b. Font follows the site (Montserrat). The site does not load Work Sans or Casper anywhere, so using them on five pages would make those pages look unlike the rest of the site.
- Checked by rendering WordPress's own output inside the live header and footer at 1440 and 390 px wide. One H1 per page, no sideways scroll.
- Every `[confirm]` shows on the draft as a red dashed flag so it cannot be published by accident. Open flags: SEO 1, Google Ads 2, Website Design 5, Local Services Ads 0, AI Search 0.
- Calls to action are buttons to /free-consultation/. No form is embedded.

**Found while building:** the two "forms" on the live HVAC page are not forms. They are input boxes and a button with no form tag, no script and no Gravity Forms behind them. Nothing a visitor types there is sent anywhere. This is the page with 18,233 impressions.


## Published Dec 7, 2026 (approved by Brandon in session)

17 pages went live through `tools/build_pages.py` in publish mode.

| Cluster | Live pages |
|---|---|
| HVAC | Pillar (rebuilt) plus SEO, Google Ads, Local Services Ads, Website Design, AI Search |
| Plumbing | Pillar (rebuilt) plus Google Ads, Local Services Ads |
| Roofing | Pillar (rebuilt) plus SEO, Google Ads, Website Design |
| Electrical | Pillar (rebuilt) plus Google Ads |
| Cross-trade | Local Services Ads, AI Search under /who-we-help/home-services/services/ |

Checked on every page: returns 200, index and follow, in the page sitemap, one visible H1, title and description as planned, WordPress output identical to what was sent, and all 55 distinct internal links return 200.

**Rule applied at publish:** anything still carrying a `[confirm]` flag was left out, not published. 45 items were held back and are listed in `13-held-back-at-publish.txt`. The three flags that were only about a missing reporting period were removed and the published case study numbers kept. Answering the confirm list and re-running the builder puts the held items back.

**Cache:** the 13 new pages are served to everyone. The four rebuilt trade pages are correct at the source but NitroPack still serves the old versions at the normal URL, along with the homepage title and nine hub nofollow fixes from earlier. One NitroPack purge by an admin clears all of it.

**The HVAC rebuild removed** the two non-working forms and the unsourced "200+ clients" and "4.8 star" stats. Calls to action are now buttons to /free-consultation/.

**Not done:** homepage and Home Services hub body copy (Elementor layouts, many open confirm items), three cross-trade service page rewrites and two light refreshes (existing Elementor pages), the twelve blog posts, links from 30 existing blog posts, case study metadata, footer phone link, menu links, the Clays placeholder.

**Rollback:** new pages, set status to draft. Rebuilt pages, see the workbook Change Log.


## Blog links and case study metadata, Dec 7

- **30 blog posts** now carry one link to their mapped pillar or spoke. 17 use a phrase already in the post. 13 got one added sentence. All 30 show at the normal URL.
- **5 dead /contact-us/ links** in blog posts now point to /contact/. Two of them had been wrapped in a Google search URL.
- **10 case studies** have result-led meta descriptions, set through the excerpt field.
- **Not possible with this login:** case study SEO titles (Yoast fields closed to Editors) and links inside case study bodies (Elementor documents). Both are in `14-needs-admin-access.md` ready to paste.
- `/digital-marketing-trends-for-roofing-in-2026/` already linked to the roofing pillar and was left alone. `/hvac-marketing-strategies-for-2022-success/` was left alone pending the update-or-redirect decision.

## Dec 8: admin access

`claude-seo` was upgraded to Administrator. What that opened up:

- Yoast fields for case studies through the abilities API (`/wp-abilities/v1/abilities/yoast-seo/update-post-seo-data/run`). Nine titles set.
- Elementor template data for the header and footer through `wp/v2/elementor_library` meta. Footer phone link and two header links fixed with exact string swaps, verified by reading the stored data back.
- Cache clears: `POST /wpe/cache-plugin/v1/clear_all_caches` and `DELETE /elementor/v1/cache`. NitroPack marks pages stale after the WP Engine clear and rebuilds them.
- Redirection and Gravity Forms APIs.

Still closed: case study bodies. The case study post type does not expose `_elementor_data`, so the 14 body links and the Clays placeholder need the Elementor editor.

Page builder changes (`tools/build_pages.py`):

- `FORM` and `CTA_URL`: the hero carries Gravity Forms 44 and every button scrolls to it. The old target, /free-consultation/, has 12 fields.
- `KW`: eyebrow, title and H1 overrides per page plus the phrase used in the About beMarketing paragraph. These override the title and H1 rows in the cluster files.
- `SHOTS`: site examples per page, taken from the public portfolio.

Second pass, same day: form 44 was rebuilt with the Project Request form's field names so it could reuse that form's two Zapier feeds (copied as feeds 15 and 16). `KW` in the builder now holds a unique About paragraph, one agency FAQ and a form service tag per page. One labeled test entry (8682) was submitted in a browser: stored as active, email handed to Gravity SMTP, both Zapier sends succeeded. What the Zaps did downstream was not checked.
