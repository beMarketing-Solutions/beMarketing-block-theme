# Homepage Implementation Package

Status: body copy SUPERSEDED by `15-homepage-v15-seo-layer.md`, which fits the approved v15 design. Titles, descriptions and the fixes list below are still current. Items marked [confirm] need a fact check before publishing.

| Field | Value |
|---|---|
| URL | https://bemarketing.com/ (no change) |
| Primary keyword | home services marketing agency |
| Secondary | healthcare marketing agency, marketing agency Plymouth Meeting PA, contractor marketing agency |
| Search intent | Commercial: a business owner checking whether this agency fits their industry |
| Current title | Advertising Agency for Home Services & Healthcare \| beMarketing |
| New title (57 chars) | Home Services & Healthcare Marketing Agency \| beMarketing |
| Current description | The trusted growth partner for home service and healthcare businesses. We deliver booked jobs, new patients, and measurable revenue, not vanity metrics. |
| New description (147 chars) | beMarketing is a marketing agency for home services and healthcare businesses. SEO, Google Ads, websites and media tied to booked jobs and revenue. |
| Current H1 | Connect with your audience. Generate more leads. Produce impact. |
| New H1 | Marketing Built to Grow Home Services and Healthcare Businesses |

Why change the title: "advertising agency" has less matching demand than "marketing agency" for the tracked terms, and the page already ranks #10 desktop and #2 mobile locally for "home service marketing agency". Keep that phrase in the title and add it to the H1.

## Page copy

### Hero

**H1:** Marketing Built to Grow Home Services and Healthcare Businesses

We connect strategy, digital marketing, creative and media to the outcomes that matter: more qualified leads, more booked jobs and patients, and growth you can measure.

Primary button: Get Your Growth Assessment (links to `/free-consultation/`)
Secondary button: See Client Results (links to `/case-studies/`)

Proof strip under the hero, text plus logos:
Nexstar Network Strategic Partner. ServiceTitan Marketing Partner. 3x Inc. 5000 Honoree. US Search Awards [confirm: exact number of wins and years]. In business since 2010 [confirm: profiles show 2008, 2009 and 2010].

### Section 2. Who we work with

**H2:** Two industries. Deep experience in both.

**H3:** Home Services Marketing
HVAC, plumbing, roofing and electrical contractors hire us to keep trucks on the road and the schedule full. We run search, Local Services Ads, websites, social and media as one program and report on calls, booked jobs and revenue, not clicks.

Links: [Home services marketing](/who-we-help/home-services/) · [HVAC](/who-we-help/home-services/markets/hvac/) · [Plumbing](/who-we-help/home-services/markets/plumbers/) · [Roofing](/who-we-help/home-services/markets/roofers/) · [Electrical](/who-we-help/home-services/markets/electricians/)

**H3:** Healthcare Marketing
Practices and health systems hire us to grow patient volume in specific service lines. We build campaigns that respect how patients actually choose a provider and how your front desk actually books them.

Links: [Healthcare marketing](/who-we-help/healthcare/) · [Orthopaedics](/who-we-help/healthcare/markets/orthopaedic-offices/) · [Dentists](/who-we-help/healthcare/markets/dentists/) · [Urgent Care](/who-we-help/healthcare/markets/urgent-care/)

Below, one line: We also work with select businesses in other industries. [See everyone we help](/who-we-help/).

This replaces the ten-industry grid. The other eight industries stay in the menu and on `/who-we-help/`. They come off the homepage body.

### Section 3. Results

**H2:** Results our clients can show their accountant

Four cards. Every number below is taken from a case study already published on the site.

- **$56,292 in attributed revenue from $1,787 in ad spend.** Frank's AC, Google Local Services Ads, April to June 2026. [Read the case study](/case-studies/franks-ac-case-study/)
- **280 qualified leads in one quarter, with Local Services leads at $37 each.** Connor Plumbing. [Read the case study](/case-studies/connor-plumbing/)
- **Cost per conversion cut 40%, from $429 to $259.** Porter Family Exteriors, Google Ads. [Read the case study](/case-studies/porter-family-exteriors-cutting-cost-per-conversion-by-40/)
- **[Healthcare result]** Z Urology or the orthodontic case study. [confirm: pick the headline number from the published page]

### Section 4. How we work

**H2:** One team, one plan, one set of numbers

**H3:** Get found
SEO, Google Maps, AI search visibility and content that put you in front of people who are already looking.

**H3:** Get chosen
Google Ads, Local Services Ads, paid social, creative and websites built to turn attention into calls and form fills.

**H3:** Get credit
Call tracking, CRM and field service integrations, and reporting that ties spend to booked revenue so you know what to fund next.

Links from this section: [SEO](/how-we-help/get-more-leads/seo/) · [Paid search](/how-we-help/get-more-leads/paid-search/) · [Website design](/how-we-help/build-your-brand/website-design/) · [Media buying](/how-we-help/attract-more-customers/media-buying/) · [Real-time reporting](/how-we-help/track-your-results/real-time-reporting/)

### Section 5. Why beMarketing

**H2:** Why clients stay

- **We know your business model.** We work with [confirm: 90+] home services companies. We know what a shoulder season does to call volume and what a full board does to ad budgets.
- **You talk to people.** A dedicated account manager, not a ticket queue.
- **Everything under one roof.** Digital, creative, web, media buying and PR, coordinated by one team in Plymouth Meeting, PA.
- **We report on revenue.** If we cannot tie it to calls, jobs or patients, we say so.

Keep the existing "client wins" testimonial carousel here.

### Section 6. Resources

**H2:** From the blog and the beLine podcast

Three most recent posts, filtered to the home services and healthcare categories. Link to `/blog/` and `/beline-podcast/`.

### Section 7. Closing CTA

**H2:** See where your marketing is leaking leads

Tell us about your business. We will review your search visibility, ads and website and show you what we would fix first. No cost.

Button: Get Your Growth Assessment

## Structured data

Replace the bare Organization node with this. Add it in Yoast under Site representation, or through a small schema filter. Values marked [confirm] must match the Google Business Profile exactly.

```json
{
  "@context": "https://schema.org",
  "@type": ["Organization", "ProfessionalService"],
  "@id": "https://bemarketing.com/#organization",
  "name": "beMarketing",
  "url": "https://bemarketing.com/",
  "logo": "https://bemarketing.com/wp-content/uploads/2020/01/logo.png",
  "description": "beMarketing is a full-service marketing agency in Plymouth Meeting, Pennsylvania, focused on home services and healthcare businesses.",
  "foundingDate": "2010",
  "founder": { "@type": "Person", "name": "Brandon Rost" },
  "telephone": "+1-484-261-1149",
  "email": "info@bemarketingsolutions.com",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "1000 Germantown Pike, Suite G-2",
    "addressLocality": "Plymouth Meeting",
    "addressRegion": "PA",
    "postalCode": "19462",
    "addressCountry": "US"
  },
  "areaServed": ["United States", "Greater Philadelphia", "Montgomery County, PA"],
  "knowsAbout": ["HVAC marketing", "Plumbing marketing", "Roofing marketing", "Home services marketing", "Healthcare marketing", "Local Services Ads", "Search engine optimization", "Google Ads"],
  "sameAs": [
    "https://www.facebook.com/bemarketingsolutions/",
    "https://www.instagram.com/bemarketingsolutions/",
    "https://www.linkedin.com/company/be-marketing-solutions/",
    "https://www.youtube.com/@beMarketingSolutions",
    "https://twitter.com/_BEMarketing_",
    "https://clutch.co/profile/bemarketing"
  ]
}
```

Notes: [confirm] ZIP code 19462 and founding year. Do not add `aggregateRating` for your own business. Google does not show review stars for self-serving LocalBusiness markup and it can be treated as spam. Also change the Yoast site tagline from "Digitally Integrated Communications".

## Internal links to add

| Anchor | Destination |
|---|---|
| home services marketing | /who-we-help/home-services/ |
| HVAC | /who-we-help/home-services/markets/hvac/ |
| healthcare marketing | /who-we-help/healthcare/ |
| each result card | its case study |
| See Client Results | /case-studies/ |

## Images

| Slot | Recommendation | Alt text |
|---|---|---|
| Hero | Real team photo or a client truck and crew, not stock | beMarketing team in the Plymouth Meeting office |
| Home services card | Client field photo with permission | HVAC technician from a beMarketing client servicing a rooftop unit |
| Healthcare card | Client practice photo with permission | Front desk at an orthopaedic practice that works with beMarketing |
| Proof strip | Partner and award logos | Nexstar Network Strategic Partner logo, ServiceTitan Marketing Partner logo, Inc. 5000 logo |

## Implementation steps

1. Duplicate the homepage in Elementor and work on the copy as a draft, or build on staging if one exists.
2. Update the Yoast title and description.
3. Change the hero H1. Confirm there is exactly one H1 on the page afterward.
4. Replace the ten-industry grid with Section 2.
5. Add the results cards with links.
6. Fix the footer phone link sitewide: `mailto:4842611149` becomes `tel:+14842611149`.
7. Fix the "Franchises" and "Legal" menu items. They currently point to `/who-we-help/hospitality/`.
8. Update the Organization schema.

## QA checklist

- [ ] One H1, matches the copy above
- [ ] Title 60 characters or fewer, description 155 or fewer
- [ ] Every claim in the proof strip confirmed in writing (awards, years, partner wording)
- [ ] Each result card number matches its case study page
- [ ] All new links return 200 with no redirect
- [ ] Forms submit and the conversion fires in GA4
- [ ] Tap-to-call works on a phone
- [ ] Mobile layout checked at 390 px wide
- [ ] Schema passes the Rich Results Test
- [ ] Before and after screenshots saved, change logged
