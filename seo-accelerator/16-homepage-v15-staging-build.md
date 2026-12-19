# 16. Homepage v15 staging build (Dec 8, 2026)

The approved v15 homepage with the SEO layer from file 15 is built in WordPress with native Elementor widgets, plus a new Free Marketing Audit page. The live homepage (page 6) and the front-page setting were not touched.

## Launched Dec 8, 2026 (Brandon: "Launch")

- Page 11360 is the front page. Its slug is now `homepage`, password and noindex are off, and it carries the same Yoast title, description and focus keyword the old homepage had. Canonical is https://bemarketing.com/.
- Old homepage (page 6) is a draft, kept for rollback. /home/ redirects to /.
- Audit page 11362 is public and indexable at /free-marketing-audit/.
- The Let's Go button's hide rule was removed, so it shows in the header sitewide on desktop.
- Right after the switch Yoast still printed the staging URL as the canonical. Re-saving the page with a new slug fixed it.
- Open: NitroPack serves older copies of inner pages (no button yet) until it refreshes or someone purges it. A third-party script (OTTO, class `otto-missing-headings-module`) injects a zero-size second H1 "BeMarketing: Your Partner in Growth" on the homepage; that is set in the OTTO / Search Atlas account, not in WordPress.
- Rollback: publish page 6, set it as the front page in Settings > Reading, set 11360 to draft.

## Updates Dec 9, 2026 (Brandon)

- Moving rows (partner ribbon, client logos, services): the loop now translates by -50% of the belt, which holds two identical groups in the page HTML. The script no longer clones a third group or sets distance and duration variables. Speeds are fixed in the page Custom CSS (45s logos, 62s services, 51s partners). Hover and focus no longer pause the rows; the pause buttons still do.
- Team row: the two "Portrait needed" tiles (Traci, Cecile) are now Melissa Rodier and Scott Vautrin, using their team library headshots (media 9967, 10788). Swap back when the new portraits exist.
- Trophy case: US Search Awards reads "4x winner", Web Excellence reads "Multi-year winner" with "5+ awards". The /awards/ page still lists the dated wins it can source (2024, 2026 and three in 2023) and needs the full list from Brandon to match.
- Hero video: still the 768x448 handoff file. A sharper version needs the original brand film file.
- Rollback: restore the page meta from `before/page_11360_meta_pre_updates.json` and clear the Elementor cache.

The table and steps below describe the staging state before launch.

## Where things are

| Page | URL | ID | State |
|---|---|---|---|
| Homepage v15 staging | https://bemarketing.com/home-v15-staging/ | 11360 | Password-protected, noindex + nofollow, site header and footer (Elementor Full Width) |
| Free Marketing Audit | https://bemarketing.com/free-marketing-audit/ | 11362 | Same password, noindex + nofollow, site header and footer (Elementor Full Width) |

The password is in the session chat, not in this repo. Neither page is linked from the live site.

## Header and footer (changed Dec 8, Brandon: "keep the current nav and footer, add the Let's Go button")

- Both pages now use the site's own Theme Builder header (template 9813, Header 2025) and footer (8446). The v15 header, mega menu, footer and dialogs are no longer on either page.
- The site header sits transparent over the top of a page with white text. The homepage hero has extra top padding on desktop so its text clears the menu (96px, 185px when the visitor has reduced motion on). The audit page has a 150px dark band behind the header on desktop. Mobile needs neither: the mobile header is solid white and in the flow.
- "Let's Go" button: one Button widget (id `b15lg001`, class `bem-letsgo`) added to the end of the header's top row, after the social icons, in template 9813. It links to /free-marketing-audit/. Its own Custom CSS hides it everywhere except pages 11360 and 11362, so the live site header looks exactly as before. At launch, delete that Custom CSS on the widget and it shows sitewide.
- First try put the button in the menu row. Six menu items plus a button do not fit: "Contact us" dropped to a second row at every desktop width. That was rolled back from `before/el_9813_pre_letsgo.json` and the top row used instead. The menu itself was not changed.
- Desktop only. The mobile header (logo and hamburger) has no button.

## How the homepage is built

- 164 containers named after the approved design's own class names (hero, case showcase, audience four and so on).
- Native widgets: 98 Heading, 71 Text Editor, 23 Button, 26 Image. Text, links and images are edited in the normal Elementor panel.
- 18 HTML widgets remain for things Elementor has no widget for: the header and mega menu, the footer, the two moving logo rows, the partner ribbon, the hero video and its pause button, one SVG line, the "More Hot Honey episodes" toggle, and the block that holds the page CSS, schema and script.
- Styling is the approved CSS, not Elementor style controls. It lives in the page's Custom CSS (Page Settings > Advanced > Custom CSS), scoped to `body.page-id-11360`. Widget wrappers carry `m-` classes so the approved CSS reaches the widget inside. Changing a colour or size in Elementor's Style tab will often be overridden by that CSS; change the CSS instead.
- Images are media library attachments (prefix `bem-v15-`) with alt text set on the attachment.

## Free Marketing Audit page

- Follows the "contact" view inside the approved v15 file: intro, three review points, short form.
- The form is Gravity Form 44 (name, company, phone, email, optional website) through a Shortcode widget, tagged `svc=Free Marketing Audit`. Same notifications and Zapier feeds as the service pages. No new test lead was sent.
- All eight audit buttons on the staging homepage ("Let's Go!", "Get a Free Marketing Audit", "Let's build your plan", "Let's build your growth plan") point here.
- Yoast title: "Free Marketing Audit | beMarketing".

## Verified

- With the approved v15 header and footer (before the Dec 8 switch) homepage height equalled the approved reference: 9,210px at 1440 wide. With the site header and footer it is 9,269px. Every section height matches at 1440 and 390 wide except trophy case and podcast, which are 1px taller.
- Pixel diff at 1440: cookie banner, the moving logo row and a few 1px shifts. Nothing else.
- 132 links, all 200. One H1. No image without alt text. Robots tag `noindex, nofollow` on both pages.
- The header "Let's Go" button shows on both staging pages, is hidden on the live homepage and /about/, and the menu stays on one row (checked at 1440 wide). It lands on the audit page. The form shows its five fields and carries the hidden service tag.

## Found along the way

- The site kit CSS forces its own Montserrat on every `a` and `h1` to `h6`, and has a custom rule `.elementor-heading-title span { color: orange; }`. Both are neutralised on these two pages only. They will bite any future native build.
- Elementor uses a CSS variable named `--display` on containers. The design's variables are prefixed `--b15-` to avoid it.

## Not verified or not done

| Item | State |
|---|---|
| Opening the page in the Elementor editor | Not verified. This login has no browser session, only the API. The front end renders from the saved data, so the structure is valid, but Cecile should open it once and confirm the Navigator looks right before editing. |
| Text Editor widgets on small tags | 18 widgets hold a `small` or `strong` tag. If one is edited in the visual tab Elementor may wrap it in a paragraph. Edit those in the Text tab. |
| Header and footer as Theme Builder templates | Done Dec 8. Both pages use the site's existing header and footer templates. |
| Page CSS weight | Done Dec 8. Unused rules removed and the CSS moved from an inline block into each page's Elementor Custom CSS (Page Settings > Advanced), so it is served as a cached stylesheet. Homepage: 335KB inline down to a 67KB compressed file. Renders checked identical before and after, including mega menu and mobile menu. |
| Team, testimonials, awards, resource guides | Team goes to /meet-our-team/. Testimonials and awards go to /about/, guides to /blog/, until those pages exist. |
| Scroll reveal animations | Left out. |
| Phone number | Done Dec 8. Both pages use (484) 261-1149, the number on the live site. The approved file had (484) 246-8504. |
| Hero video | Same 768x448 file as the handoff. |
| Homepage switch | Not done. Brandon approves the release. |

## Rebuild

From a folder holding `auth.cfg`, the v15 SEO build (`tools/build_v15_seo.py` output) and the handoff Assets folder, with paths adjusted at the top of each script:

1. `python3 tools/v15_dump_home.py` writes the scoped source page.
2. `node tools/v15_convert.js` maps it to Elementor elements (needs `media_ids.json` from `wp/v2/media?search=bem-v15`).
3. `python3 tools/build_v15_native.py` adds the widget-aware CSS and saves to page 11360. Run once without `B15_FILE`, then `tools/v15_prunelib.py` against the live page, then again with `B15_FILE=1` to move the pruned CSS into the page stylesheet.
4. `python3 tools/build_v15_audit.py` saves the audit page to 11362.

## Release steps when approved

1. Phone number is already set to the live number.
2. Unlock the audit page first (step 3), then delete the Custom CSS on header widget `b15lg001` so the Let's Go button shows sitewide.
3. Remove the password and noindex from the audit page first, so the homepage buttons never point at a locked page.
4. Remove the password and noindex from the homepage, set the Yoast title and description from file 15, set it as the front page. Keep page 6 as a draft for rollback.
5. Purge NitroPack, WP Engine and Cloudflare. Check in an incognito window.

Rollback: set page 6 back as the front page. Remove widget `b15lg001` from header template 9813 to drop the button. To remove everything, trash pages 11360 and 11362 and the `bem-v15-` media files.
