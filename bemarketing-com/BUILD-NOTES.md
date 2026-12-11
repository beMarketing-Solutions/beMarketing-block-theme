# How to install all five sections on bemarketing.com

The live site runs WordPress + **Elementor** (pages and the global header/footer are Elementor templates), hosted on WP Engine and cached by **NitroPack**. The files in section-1 to section-5 are plain HTML + CSS that drop into Elementor. No theme change is required.

1. **CSS, once.** Elementor > Site Settings > Custom CSS (or the child theme's style.css). Paste, in order: section-1.css, section-2.css, section-3.css, section-4.css, section-5.css.
2. **Fonts.** Work Sans and Calibri fallback work as is. Casper needs the webfont file and a web license (open item; headings fall back to Calibri until then); load it in Elementor > Custom Fonts, family name "Casper".
3. **Blocks.** For each block: add a full-width Container > HTML widget > paste the file. The `<!-- wp:... -->` comments in sections 1 and 2 are harmless HTML comments; strip them if you like.
4. **Forms.** Anything marked LAYOUT REFERENCE is built in Gravity Forms (spec in section-4/form-spec.md and section-5/guide-block.html), then placed with the Gravity Forms widget.
5. **Scripts.** section-3/lite-video.js and the booking script in section-4 go in an HTML widget at the bottom of the page inside `<script></script>`, or in Elementor > Custom Code (footer).
6. **Header, footer, menus.** Elementor > Templates > Theme Builder > Header and Footer. Menu edits in Appearance > Menus (section-1, section-4/header-snippet.html).
7. **Redirects.** Every section's redirects.csv into WP Engine redirect rules or the Redirection plugin.
8. **Cache.** Purge NitroPack after every publish, or the old page keeps serving.
9. **Check on a phone** before you call it done: hero badges visible without scrolling, call bar showing, no sideways scroll.

## Homepage, final order (top to bottom)
1. Header: logo, Home Services ▾, Healthcare, Services ▾, Pricing, Our Work, About, Clients ▾, phone, "Get my plan"
2. Hero with Nexstar + ServiceTitan badges (S1, S3)
3. Stat strip (S3)
4. GEO strip (S5)
5. Who we're built for (S1)
6. Blueprint ladder (S2)
7. Case studies, flagship first, with the reporting policy line (S3)
8. Video testimonials + retention stat (S3)
9. Awards (S3)
10. Founder, short (S5)
11. beLine, compact (S5)
12. Hot Honey (existing)
13. Lead magnet: AI Search Cheat Sheet now, 2027 guide when written (S5)
14. Form + booking (S4)
15. Footer with "Other industries" (S1)

Off the homepage: B2B and Other Industries cards, the 13-item capabilities strip, Three peaks, the "One team" steps block, the full team grid, the big beLine feature.
