# Google Business Profile Improvement Plan

Status: DRAFTED from public data. The profile itself has NOT been checked from the inside. Section 2 lists exactly what has to be read once access exists.

## The read

Local share of voice was 0 of 48. Momentum Digital had 17, Elevated Audience 10, SEO Locale 9. Jordyn's baseline shows AI answers citing Google Business Profiles directly for local questions (Social Fire Media, Momentum, Navitas).

The structural cause is not the profile settings. It is three things that settings cannot fix:

1. **Review count and recency.** About 51 Google reviews at 4.6, against Momentum at 161 and 5.0. Three of the four reviews visible on the public mirror are critical. There is no standing process that asks clients for reviews.
2. **Nothing on the profile or the web says "home services."** No directory profile mentions HVAC or contractors. A machine has no reason to connect beMarketing to "HVAC marketing agency near Philadelphia."
3. **The business details do not agree with each other.** Four addresses and three founding years are live across the web.

So the order of work is: fix the facts, start the review flow, then tune the profile. Tuning first would be polishing a profile the market has no reason to trust yet.

## 1. What is verified today

| Item | Finding | Source |
|---|---|---|
| Rating and count | 4.6, about 51 Google reviews | Birdeye mirror, not Google directly |
| Visible review mix | 3 of 4 visible on the mirror are critical | Birdeye mirror |
| Address on site | Plymouth Meeting | bemarketing.com |
| Other addresses live | Blue Bell (Clutch), Trooper (Philadelphia Ad Club), "Philadelphia" (Sprout Social), Harrisburg office (DesignRush) | Each profile |
| Founding year | 2008, 2009 and 2010 depending on the profile | WP Engine, Sprout, G2, press release |
| Footer phone link | Coded as `mailto:4842611149` | Live crawl |
| Schema | Organization only. No address, phone or LocalBusiness type | Live crawl |
| Local keywords | 21 of 25 tracked local keywords have 10 or fewer searches a month | Jordyn's rank tracker |

## 2. What must be read from inside the profile (NOT CHECKED)

One 20-minute pass by whoever has manager access, or through a Windsor.ai connection (see section 9).

- Business name exactly as shown, and whether it carries extra keywords.
- Primary and secondary categories.
- Address, service areas, and whether the address is shown or hidden.
- Phone number and whether it is a tracking number.
- Website link and whether it has UTM tags.
- Hours, including holiday hours.
- Description text.
- Services list and whether each has a description.
- Products section: used or empty.
- Photo count, date of the newest photo, logo and cover.
- Date of the last post.
- Exact review count, rating, date of the newest review, how many have owner replies.
- Appointment link.
- Who the owners and managers are. Remove anyone who has left.
- Whether a second or duplicate profile exists (Blue Bell, Trooper, Harrisburg). Duplicates split reviews and confuse the address.
- 12 months of Performance data: calls, website clicks, direction requests, searches by query.

## 3. Fix the facts first (week 1)

1. **Lock one name, address, phone, founding year and description.** This is one of the open decisions. Everything below copies from it. [confirm: current office address and founding year]
2. **Find and close duplicate profiles.** Search Google Maps for the business name plus each old address. Any duplicate gets marked as moved or merged through Google support, not deleted, so its reviews carry over.
3. **Fix the footer phone link** on the site to `tel:`.
4. **Add LocalBusiness details to the site schema.** The homepage package already has the JSON-LD. It needs the confirmed address.
5. **Correct the four off-site profiles** with the wrong address. These are in the authority matrix.

## 4. Reviews (starts week 1, never stops)

This is the lever. Everything else is secondary.

### The math

- Today: about 51. Momentum: 161. The gap is 110.
- beMarketing has about 90 retainer clients. That is the largest pool of legitimate reviewers either competitor could wish for.
- A realistic steady pace is 8 to 10 a month. At that pace: about 80 by day 90, and parity with Momentum in roughly a year.
- Do not try to close it in a month. A burst of 60 reviews in two weeks looks unnatural, can get filtered, and then stops. Steady and recent beats big and stale.

### The rules (Google's, and ours)

- Ask every client. Not only the happy ones.
- No gifts, discounts, credits or contest entries for a review.
- No review station in the office, no staff reviews, no reviews written for the client.
- Do not hold the ask back from clients who gave a low satisfaction score. That is review gating and it is against policy.

### The process

| Trigger | Who asks | How |
|---|---|---|
| A client says something good in a meeting or email | The account manager, same day | Reply with the short link |
| Quarterly business review with a good result | The account manager | One line at the end of the review, link in the follow-up |
| A launch: new site live, campaign win, award | The account manager | Link in the launch email |
| 90 days after onboarding | Automated task in ClickUp | Account manager sends the ask |
| Annually on the client anniversary | Automated task in ClickUp | Account manager sends the ask |

Every account manager carries a target of two asks a week. With around 90 clients that covers the whole book in a quarter without anyone being asked twice.

### The ask (account manager sends, their own words are better)

> Glad that landed well. Would you be up for leaving us a quick Google review? Even two sentences helps. If you can mention what we do for you and your trade, that helps other contractors find us. [short link]

Mentioning the trade and the service matters. A review that says "they run our HVAC company's Google Ads and Local Services Ads" does more for "HVAC marketing agency" than a five-star with no text. You cannot script it. You can ask the question.

### Replies

- Reply to every review within two business days.
- Reply to the existing critical reviews now, once, calmly, with no argument and no client details. A prospect reads the reply more closely than the review.
- Old reviews with no reply still get one.

### Tracking

One number on the weekly report: reviews added this week, total, rating, and asks sent. Asks sent is the lead measure. If asks are zero, reviews will be zero.

## 5. Profile settings (week 2, after access)

Recommendations, to be checked against what is there now.

| Field | Recommendation |
|---|---|
| Name | "beMarketing" only. No added keywords. Adding them breaks Google's rules and risks suspension |
| Primary category | Marketing agency |
| Secondary categories | Advertising agency, Internet marketing service, Website designer. Add Marketing consultant only if it is offered as a service |
| Address | The one confirmed address, shown |
| Service area | Leave to the address unless the team travels to clients |
| Phone | Main line. If call tracking is used, make the tracking number primary and the main line additional |
| Website link | Homepage with `?utm_source=google&utm_medium=organic&utm_campaign=gbp` |
| Appointment link | /free-consultation/ with the same tags and `utm_content=appointment` |
| Hours | Real hours, with holidays set ahead |
| Opening date | The confirmed founding year |

### Description (750 characters allowed, about 530 with the two blanks filled)

> beMarketing is a full-service marketing agency in [confirm: town], Pennsylvania, serving home services and healthcare businesses since [confirm: year]. We help HVAC, plumbing, roofing and electrical contractors grow with SEO, Google Ads, Local Services Ads, website design, social media and traditional media, all planned by one team and reported against leads and booked jobs. Our work for Connor Plumbing won Best Integrated Campaign at the 2026 US Search Awards. We work with contractors across Greater Philadelphia and nationwide.

### Services

Add each as its own service with a two-sentence description, matched to a page on the site.

| Service | Links to |
|---|---|
| HVAC marketing | /who-we-help/home-services/markets/hvac/ |
| Plumbing marketing | /who-we-help/home-services/markets/plumbers/ |
| Roofing marketing | /who-we-help/home-services/markets/roofers/ |
| Electrician marketing | /who-we-help/home-services/markets/electricians/ |
| SEO for contractors | /who-we-help/home-services/services/seo/ |
| Google Ads management | /who-we-help/home-services/services/pay-per-click/ |
| Local Services Ads management | /who-we-help/home-services/services/local-services-ads/ |
| Website design | /who-we-help/home-services/services/web-design/ |
| AI search optimization | /who-we-help/home-services/services/ai-search/ |
| Healthcare marketing | /who-we-help/healthcare/ |
| Traditional media buying | [confirm: page] |

### Products

Use the Products section for four cards: Home Services Marketing, HVAC Marketing, Free Marketing Audit, Healthcare Marketing. Each has a photo, three lines and a button. Products show high on the mobile profile and most agencies leave them empty.

### Photos

- Replace logo and cover if either is out of date.
- Add 15 to 20 real photos: the office exterior with signage, the team, people at work, award hardware, events. No stock.
- Then 3 or 4 new ones a month.

## 6. Posts (from week 2)

One a week. Thirty minutes. Rotate four types so nobody has to think about what to post.

| Week | Type | Example |
|---|---|---|
| 1 | Client result | "Connor Plumbing: 280 leads in one quarter. Here is how." Links to the case study |
| 2 | New article | The week's blog post |
| 3 | Team or local | A hire, an event, a community thing |
| 4 | Offer | Free marketing audit for contractors |

Every post names a trade or a service in the first line and carries a tagged link. The twelve blog drafts and the case studies are four months of posts already written.

## 7. Messaging and questions

- If chat or messaging is on, someone owns answering within a business day. If nobody does, turn it off.
- Google has been changing how questions and answers appear on profiles. [verify in the profile whether the Q&A feature is still shown.] If it is, seed five real questions from sales calls and answer them. If it is not, the same five go in the FAQ on the contact page.

## 8. Measures

| Measure | Baseline | Day 30 | Day 60 | Day 90 |
|---|---|---|---|---|
| Google reviews | about 51 | 60 | 70 | 80 |
| Rating | 4.6 | 4.6 or better | 4.7 | 4.7 |
| Reviews with an owner reply | NOT CHECKED | 100% | 100% | 100% |
| Review asks sent per week | 0 tracked | 10 | 10 | 10 |
| Posts in the last 30 days | NOT CHECKED | 4 | 4 | 4 |
| Calls and website clicks from the profile | NOT CHECKED | baseline set | up | up |
| Local AI mentions (of 48) | 0 | 0 to 1 | 2 | 4 |

The rating target is deliberately modest. It moves slowly at this count and promising 4.9 would be making it up.

The local AI mention targets are my estimate, not a forecast from data. They depend more on reviews and the authority matrix than on anything in this file.

## 9. Access

Checked Dec 7: Windsor.ai is connected to this workspace and has connectors for Google Business Profile, Search Console and GA4, which would give read access through Google's own sign-in with no password shared. But the Windsor account is on the Free plan, which allows one connected account, and LinkedIn is using it. A new connection will not save until the plan is upgraded or the LinkedIn account is removed.

So there are two routes:

1. **Someone on the team reads section 2 and fills it in.** 20 minutes, no cost. This is enough for the profile work.
2. **Upgrade Windsor or swap the slot.** Worth it only if Search Console and GA4 are wanted through the same route, because those two unlock the bigger NOT CHECKED items in the audit. [confirm with whoever owns the Windsor account what the paid tier costs before deciding.]

My call: route 1 for the profile now. Search Console and GA4 access is the more valuable ask and should be decided separately.

Edits to the profile itself stay with a person on the team. This plan does not need me to have write access to it.

## 10. Who does what

No step here belongs to Brandon except confirming the address and founding year, which is already on the decisions list.

| Work | Owner | Time |
|---|---|---|
| Read the profile, fill in section 2 | SEO lead [confirm: Jordyn] | 20 minutes, once |
| Duplicates, settings, description, services, products | SEO lead | 3 hours, once |
| Photos | Creative | 2 hours, then 15 minutes a month |
| Weekly post | Content | 30 minutes a week |
| Review asks | Each account manager, tracked by Traci | 10 minutes a week each |
| Review replies | Traci or the account manager on that client | As they arrive |
| Weekly numbers | SEO lead | Part of the weekly report |
| Accountability for the review pace | Marty | Looks at one number a week |

## Honest limits

- A marketing agency is not a business people find on the map the way they find a plumber. Most local agency searches have tiny volume. The profile matters here mainly as a trust check and as a source AI assistants read, not as a lead channel. Do not expect the phone to ring from it.
- The review numbers came from a mirror site. The first job is to read the real ones.
- Everything in section 5 is a recommendation against an unseen profile. Some of it may already be done.
