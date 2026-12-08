# 16. Homepage v15 staging build (Dec 8, 2026)

The approved v15 homepage with the SEO layer from file 15 now exists in WordPress as a staging page. The live homepage (page 6) and the front-page setting were not touched.

## Where it is

- URL: https://bemarketing.com/home-v15-staging/ (page ID 11360)
- Status: password-protected, Yoast noindex + nofollow, Elementor Canvas template, not linked from anywhere. The password is in the session chat, not in this repo.
- Edit: WP admin > Pages > "Homepage v15 Staging (not live)" > Edit with Elementor.

## How it is built

- 17 Elementor containers, each holding one HTML widget: header (with the page CSS), 13 homepage sections, final CTA, footer, and one widget for the client-login dialog, Organization schema and the page script.
- 56 images plus the hero video and poster were uploaded to the media library with a `bem-v15-` prefix. The two fonts (Montserrat, Aleo) stay embedded in the CSS as `MontserratV15` and `AleoV15` so the site kit's Montserrat cannot override them.
- All CSS is scoped to `body.page-id-11360` and its variables are prefixed `--b15-`. Elementor uses `--display` on containers, which broke the concept's `--display` font variable before the prefix.
- Every preview button and preview link is now a real `<a href>`: 132 links, all returning 200. The search icon goes to `/?s=`.
- Rebuild: `python3 tools/build_v15_staging.py <v15 index.html from tools/build_v15_seo.py> <handoff Assets folder> <auth.cfg> 11360`, then POST `elementor_data.json` to `meta._elementor_data` and clear the Elementor cache.

## Verified

- Same page height as the approved reference: 9,174px at 1440 wide and 16,120px at 390 wide with motion on; 9,210px with reduced motion. Section-by-section heights match on mobile.
- Pixel diff against the reference at 1440: only the cookie banner and the moving logo rows differ.
- One H1, hero video plays, mega menu opens, marquee and video pause buttons work, client-login dialog opens, robots tag reads `noindex, nofollow`.
- Screenshots: `mockups/v15-staging/`.

## Not done, on purpose or blocked

| Item | State |
|---|---|
| Native Elementor widgets | Not done. The handoff says build native, not HTML widgets. This is section-level HTML, so Cecile can reorder sections and edit copy in the HTML, but not with Elementor's heading, image or button controls. |
| Header and footer as Theme Builder templates | Not done. They sit on the page. Live header 9813 and footer 8446 are unchanged. |
| Audit buttons | Point to /contact/. /free-marketing-audit/ does not exist yet. |
| Team, testimonials, awards links | Team goes to /meet-our-team/. Testimonials and awards go to /about/ until those pages exist. |
| Resource guide links | Three nav guide links go to /blog/. The guides do not exist. |
| GSAP scroll reveals | Left out. Sections appear without the reveal animation. Layout is identical. |
| Phone number | Footer still shows (484) 246-8504 from the approved file. Live site uses 484-261-1149. Needs Brandon's answer before release. |
| Hero video | Same 768x448 file as the handoff. Soft on large screens. |
| Homepage switch | Not done. Brandon approves the release. |

## Release steps when approved

1. Answer the phone number question and swap it in the footer widget.
2. Move the header and footer widgets into Theme Builder templates, or keep Canvas and accept page-level header and footer.
3. Remove the password and the noindex, set the Yoast title and description from file 15, change the slug.
4. Settings > Reading > set as front page. Keep page 6 as a draft for rollback.
5. Purge NitroPack, WP Engine and Cloudflare. Check the homepage in an incognito window.

Rollback at any point: set page 6 back as the front page. To remove the staging build entirely, trash page 11360 and the `bem-v15-` media files.
