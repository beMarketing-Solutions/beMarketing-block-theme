# 42. Schema comparison

Measured 2026-12-14 from live page source. For each agency: homepage plus up to 13 sampled pages (a trade page, a service page, a blog post, a case study, about, team, a team member, careers, a job, contact, a location page, reviews, podcast, pricing), picked from its sitemap. This shows which schema types are in the code. It does not show which rich results Google awards, which needs Search Console or a rank tracker.

Not measured: Scorpion (blocks the crawler), Plumbing & HVAC SEO (rate-limited). Ad Leverage has no schema beyond the basics on any sampled page.

| Schema type | Agencies using it (of 17 measured) | Where they use it | beMarketing |
|---|---|---|---|
| Service | 9 | Trade and service pages, some on the homepage | Yes, on all new hub, trade and sub-pages |
| FAQPage | 9 | Service and trade pages | Yes, on all new pages and /faqs/ (fixed today) |
| Article or BlogPosting | 12 | Blog posts, some case studies | Yes, blog posts; case studies added today |
| LocalBusiness or ProfessionalService | 11 | Homepage and contact, often sitewide | Yes, homepage only |
| VideoObject | 8 | Homepage, trade pages, reviews pages | No |
| AggregateRating or Review | 4 (Built-Right, Elevated Audience, SEO Locale, WebFX) | Homepage and reviews pages | No |
| PodcastSeries | 2 (Thrive, Elevated Audience) | Podcast page | Yes, added today |
| PodcastEpisode | 1 (Thrive) | Podcast page | No |
| JobPosting | 2 (WebFX, Thrive) | Job pages | No. Our job pages are marked as not current |
| Person | several, through Yoast author data | Team and author pages | Yes, team pages added today with job titles |
| HowTo, Dataset, Product | 1 (WebFX) | Trade page, pricing page, location page | No |
| Pricing (PriceSpecification) | 1 (Workbench SEO) | Pricing page | No |
| Event | 1 (Elevated Audience) | Webinar page | No |

Gaps that matter, in order:
1. VideoObject. Eight agencies have it and it is tied to having video on trade pages, which we do not.
2. LocalBusiness on the contact page and location pages, not only the homepage.
3. PodcastEpisode for each beLine and Hot Honey episode.

Gaps to leave alone:
- AggregateRating and Review on your own business pages. Google stopped showing review stars for self-published reviews of your own business in 2019, and marking them up is against its guidelines.
- HowTo. Google retired the rich result.
- JobPosting, until the openings on the site are current.
