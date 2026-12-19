# Homepage v15 and Home Services hub: SEO layer for the Elementor build

For Cecile, Nathan and Brandon. Dec 8, 2026.

This sits on top of the approved v15 handoff (homepage design approved Nov 9). It changes words and links only on the homepage. No section was added, removed or moved. It replaces the body copy in `03-homepage-package.md` and `04-home-services-hub-package.md`, which were written before v15 existed.

Open `mockups/v15-seo/index.html` in a browser to see it. Keep the three files in that folder together. `home-services.html` is the hub. `interiors.html` is unchanged from the handoff.

Nothing here has been built in WordPress. The live homepage was not touched, per the handoff rule that Brandon approves the release.

## Homepage: what changed from approved v15

| Section | Approved v15 | SEO version | Why |
|---|---|---|---|
| Title tag | (concept title) | Home Services & Healthcare Marketing Agency \| beMarketing | Already live on the current homepage. Keep it at launch. |
| Hero label | "Connected marketing / Since 2010", outside the H1 | "Home Services & Healthcare Marketing Agency / Since 2010", inside the H1 | The approved H1 has no search term in it. Same look, same position. |
| Hero H1 | More booked jobs. More new patients. Real growth. | Unchanged | |
| Hero paragraph | For home services, healthcare, B2B and beyond. Strategy, creative and performance, connected. | A full-service marketing agency for home services, healthcare, B2B and beyond. Strategy, creative and performance, connected. | States what the company is in the first paragraph. |
| Featured work, top right card | Carolina Custom Air, 176 to 249 reported organic users, Feb to Apr 2024 | Frank's AC, $56,292 attributed revenue from $1,787 in Local Services Ads, Apr to Jun 2026 | Revenue beats traffic as proof, and it is two years newer. Needs Brandon's approval, see decisions. |
| Who We Help cards | Home Services / Healthcare / B2B | Home Services Marketing / Healthcare Marketing / B2B Marketing | Heading text now matches what people search. |
| Home Services card text | HVAC, plumbing, roofing and the trades. | Same sentence, with HVAC, plumbing, roofing and electrical linked to their pages | Crawlable links from the homepage to the four trade pages. |
| Why beMarketing paragraph | We connect your business goals... | As your marketing agency, we connect your business goals... | One natural use of "marketing agency" in body copy. |
| Three peaks, foundation line | Brand image · Website · SEO · GEO | Same, with Website, SEO and GEO linked | Links to the service pages. |
| Three peaks, Lead Generation | paid search, Local Services Ads where eligible... | Same, with paid search and Local Services Ads linked | |
| Three peaks, Awareness | ...outdoor and programmatic media | ...outdoor and programmatic media buying, linked | |
| Head | none | Organization JSON-LD | Address and founding year taken from the approved footer and hero. |

## Heading rules for the Elementor build

- One H1 per page. On the homepage the H1 widget holds the label line and the three headline lines. In Elementor, use one Heading widget set to H1 with the label in a span, or an HTML widget. Do not make the label a separate Heading widget set to H1.
- Section titles are H2. Card titles are H3. The current live homepage uses unlabelled heading widgets for section titles, which is why it has no H2s.
- Every button and text link that the concept routes through a preview view becomes a real `<a href>`.

## Home Services hub: what changed from the v15 interior draft

The interior drafts are not approved yet, so this is a proposal for the hub, not a layer on an approved page.

| Section | Draft | SEO version |
|---|---|---|
| Title tag | (concept title) | Home Services Marketing Agency for Contractors \| beMarketing (already live) |
| Hero label | "Home services marketing", outside the H1 | "Home Services Marketing Agency for Contractors", inside the H1 |
| Hero paragraph | ...Make your business easier to find and easier to choose. | ...beMarketing is the home services marketing agency that makes HVAC, plumbing, roofing and electrical contractors easier to find and easier to choose. |
| New section after "Don't stop at the click" | none | "Marketing by trade": four cards (HVAC, Plumbing, Roofing, Electrician), each with one published client number and links to the live spoke pages |
| Built for the trades paragraph | ...the work the business can actually take on. | Adds one sentence using "contractor marketing agency" |
| FAQ | starts with "How much should we invest?" | Adds "What does a home services marketing agency do?" as the first question |

The trade section is the one real addition. The launch matrix asks the hub for "trade routes, relevant proof" and the draft has neither. The 17 trade and service pages it links to went live Dec 7 and 8.

## Real URLs for the preview links

All checked Dec 8. "Missing" means no page exists at any obvious address.

| Preview destination | Production URL | Status |
|---|---|---|
| Home Services | /who-we-help/home-services/ | Live |
| Healthcare | /who-we-help/healthcare/ | Live |
| B2B | /who-we-help/business-services/ | Live |
| Other Industries | /who-we-help/ | Live |
| HVAC / Plumbing / Roofing | /who-we-help/home-services/markets/hvac/ , /plumbers/ , /roofers/ | Live, rebuilt Dec 7 |
| Dental / Cardiology / Addiction | /who-we-help/healthcare/markets/dentists/ , /cardiologists/ , /addiction-centers/ | Live |
| Carolina Custom Air story | /case-studies/carolina-custom-air/ | Live |
| Hello Pediatrics story | /case-studies/hello-pediatrics/ | Live |
| GasTec story | /case-studies/gastec-how-a-local-propane-supplier-achieved-a-20-cpl-with-targeted-search-ads/ | Live. A second GasTec case study exists at /case-studies/gastec-case-study/. Pick one. |
| Frank's AC story | /case-studies/franks-ac-case-study/ | Live |
| Five goals | /how-we-help/get-more-leads/ , /attract-more-customers/ , /build-your-brand/ , /re-engage-your-customers/ , /track-your-results/ | Live |
| Explore Marketing Services | /how-we-help/ | Live |
| SEO & Local Search | /how-we-help/get-more-leads/seo/ | Live |
| Paid Search & LSA | /how-we-help/get-more-leads/paid-search/ and /who-we-help/home-services/services/local-services-ads/ | Live |
| Websites & Conversion | /how-we-help/build-your-brand/website-design/ | Live |
| Reporting & Measurement | /how-we-help/track-your-results/real-time-reporting/ | Live |
| Media buying | /how-we-help/attract-more-customers/media-buying/ | Live |
| SEO + AI-Search Visibility | /who-we-help/home-services/services/ai-search/ | Live since Dec 7. The launch matrix proposes a second page at /how-we-help/get-more-leads/ai-search-optimization/. See decisions. |
| Case Studies | /case-studies/ | Live |
| The beLine Podcast | /beline-podcast/ | Live |
| Resources / Insights | /blog/ | Live |
| Our Company | /about/ | Live |
| FAQs | /faqs/ | Live |
| Web ticket | /web-tickets/ | Live |
| Meet the team | none | Missing. /testimonials/ redirects to /about/. |
| Client Testimonials | none | Missing |
| Awards & Recognition | none | Missing |
| Brand & Creative | none | Missing at /how-we-help/build-your-brand/branding/ |
| Free Marketing Audit / Let's Go! | /free-marketing-audit/ proposed | Missing. See next section. |

## The audit form is already built

The handoff lists "audit offer scope, recipient, confirmation and CRM routing" as open. Part of that is done. Gravity Forms 44 went live Dec 8 on the 17 trade pages: name, company, phone, email and optional website, with a hidden field for the page it came from. It emails the four lead inboxes and sends to the same two Zaps as the Project Request form. A labeled test entry went through all three.

Use form 44 for the homepage audit button and the /free-marketing-audit/ page. What is still open is the offer itself: what the audit covers, who does it and how fast.

## Decisions for Brandon

1. **Swap Carolina Custom Air for Frank's AC in Featured work. Recommend yes.** The handoff lists client proof as still needing approval, so this is inside what is open. The tradeoff: Carolina shows four channels working together, which fits "one connected plan". Frank's shows one channel and real revenue. Revenue is the stronger first impression for a contractor.
2. **Which phone number is right.** The approved footer shows (484) 246-8504. The live site footer links to 484-261-1149. The number in the schema and the Google Business Profile has to match whichever is real. I left the phone out of the schema until this is settled.
3. **One AI search page or two. Recommend one.** A home services AI search page is live. Building the proposed /how-we-help/ version as well creates two pages competing for the same search. Either make the /how-we-help/ page the cross-industry version and link down to the home services one, or skip it at launch.
4. **"B2B and beyond" in the hero.** The Dec 4 audit recommended leading with home services because that is where the search and AI visibility gap is. v15 widens the pitch to four audiences. I kept the approved wording and put home services and healthcare in the H1 label and the title so search still sees the focus. If you want the hero to say it too, the paragraph becomes "A full-service marketing agency for home services and healthcare businesses."

## Not in the mockup, still needed at launch

- Meta description for the homepage and hub. Both are already set on the live pages. Carry them over.
- The live homepage H1 and body are unchanged until the v15 build ships. The current H1 is "Connect with your audience. Generate more leads. Produce impact."
- The 13 new trade and service pages are not in the handoff's launch matrix, which lists trade and service combinations under "Later". They are live now and need to be in the URL keep list so the rebuild does not drop them.
- Redirect map, canonical and sitemap checks as listed in the handoff's launch gate.

## How the mockup was made

`tools/build_v15_seo.py` takes the three approved reference files and applies 19 exact text replacements. Each one matched exactly once in both files. Run it again on a newer reference with:

```bash
python3 tools/build_v15_seo.py <Approved-reference folder> <output folder> <Frank's AC logo file>
```

The hero video in the mockup is the file Brandon sent Dec 8. It is byte-for-byte the same loop already embedded in the approved v15 reference, 768 by 448 pixels and 10 seconds.
