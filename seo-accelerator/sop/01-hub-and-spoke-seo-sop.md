# Search Authority Framework: Hub-and-Spoke SEO SOP

Version 1.0, Dec 2026. Owner: Digital Team Lead. Piloted on bemarketing.com.

Applies to every SEO retainer client. New clients start at Step 1. Existing clients enter at Step 1 at their next quarterly planning.

## The standard in one paragraph

Every client site is organized around commercial hubs (what they sell), spokes (each distinct service or sub-service), and supporting content (articles, case studies, videos) that links to the spoke it supports. Nothing gets published without a page it belongs to, a search intent it answers, and a number we will measure. We do not publish disconnected blog posts to hit a monthly count.

## Definitions

| Term | Meaning |
|---|---|
| Hub | The main page for a broad commercial topic. Example: Air Conditioning |
| Spoke | A page for one distinct service under the hub. Example: AC Repair |
| Supporting content | Article, case study, video or FAQ that answers a question and links to a spoke or hub |
| Keyword-to-page map | One row per keyword cluster, one destination URL per row. No two URLs share a primary keyword |
| Proof | A named client, a number and a date, approved for use |
| Distinct intent | A searcher would be unhappy landing on the other page instead |

## Who does what

| Role | Owns |
|---|---|
| SEO Strategist | Research, architecture map, keyword map, briefs, QA sign-off |
| Content Writer | Drafts from the brief, using the AI playbook, with a client interview |
| Web Developer | Templates, publishing, schema, redirects, technical fixes |
| Account Manager | Client facts, proof approvals, client sign-off |
| Digital Team Lead | Approves the architecture map, reviews the scorecard weekly |

One named person per role per account. If one person holds two roles, the QA sign-off must come from someone who did not write the page.

## The seven steps

### 1. Research

Inputs: Search Console (16 months), GA4, rank tracker, a full crawl, the client's job and revenue mix, top three competitors.

Do:
- Crawl the site. Export every URL with title, description, H1, robots, canonical, word count, internal links in.
- Pull Search Console by page and by query. Flag pages with high impressions and low clicks. Those are the first wins.
- List the client's services by revenue and margin. Ask which jobs they want more of.
- Pull competitor URL structures. Count their hubs and spokes.
- Run the AI visibility baseline: a locked list of 12 to 24 prompts on four platforms.

Output: URL inventory, opportunity list, competitor structure summary, AI baseline.

Done when: every existing URL has a row and a decision (keep, refresh, merge, noindex, leave).

### 2. Architect

Do:
- Draw the hub-and-spoke map. Start from a client architecture template (see 05).
- Build the keyword-to-page map. One primary keyword cluster per URL.
- For every proposed new page, answer the five gate questions below.
- Preserve existing URLs unless there is a measured reason to move.

**The five gate questions for a new page**
1. Is the intent distinct from every existing page?
2. Does the client actually offer this, here?
3. Is there proof or real local content to put on it?
4. Will it link to and from at least three other pages?
5. What will we measure, and by when?

If any answer is no, the page is not built. It becomes a section of an existing page or it waits.

Output: architecture map, keyword-to-page map, prioritized build list.

Done when: the Digital Team Lead and the client have approved the map.

### 3. Build

Do:
- Write a brief for every page (see 02).
- Draft using the AI playbook (see 04). A human interviews the client and edits every draft.
- Use only approved proof. Mark anything unverified `[confirm]`. A page with an open `[confirm]` does not publish.
- Build on the site's templates. New pages are saved as drafts.

Output: draft pages in the CMS, metadata, schema.

Done when: the page passes the QA checklist (see 03).

### 4. Connect

Do:
- Add the links in the brief: up to the hub, across to siblings, out to proof.
- Add links from existing pages and posts to the new page. A new page needs at least three internal links in on the day it publishes.
- Update navigation if the page is a hub or a priority spoke.
- Replace any internal link that hits a redirect.

Output: updated link matrix.

Done when: the new page is in the sitemap, has three or more internal links in, and no link on it redirects or 404s.

### 5. Amplify

Do, every month:
- Review requests after completed jobs. Honest, not incentivized, not filtered.
- Google Business Profile: posts, photos, services, Q&A.
- One or two third-party placements: a directory profile completed, a local list requested, a partner listing, a piece of local press.
- Turn each new case study into a GBP post, a social post and a link from the relevant spoke.

Never: buy links or reviews, mass-submit to low-quality directories, or publish a claim the client has not approved.

Output: authority log (what was requested, what went live).

### 6. Measure

Weekly: rankings for the mapped keywords, AI prompt checks (rolling four-week average), pages published, links added, reviews gained.

Monthly: organic calls, forms and bookings by landing page, and booked jobs and revenue where tracking allows.

Use the weekly report template (see 08). Report outcomes first, activity second.

### 7. Improve

Quarterly:
- Pages with impressions and no clicks: rewrite title and description.
- Pages ranking 5 to 20: add depth, proof and links.
- Pages with no impressions after 90 days: check indexing, then merge or rework.
- Two pages competing for one keyword: merge into the stronger URL and redirect.
- Add the next spokes from the build list, only where the gate questions pass.

Output: updated maps and next quarter's roadmap.

## Mandatory deliverables per client

| Deliverable | When | Where it lives |
|---|---|---|
| URL inventory | Onboarding, refreshed yearly | Client folder |
| Architecture map | Onboarding, reviewed quarterly | Client folder |
| Keyword-to-page map | Onboarding, reviewed quarterly | Client folder |
| Internal link matrix | Onboarding, updated with each publish | Client folder |
| Competitor gap summary | Onboarding, refreshed twice a year | Client folder |
| AI visibility baseline | Onboarding, tracked weekly | Scorecard |
| Quarterly content roadmap | Each quarter | ClickUp |
| Change log | Every change | Client folder |
| Conversion and revenue review | Quarterly | Client report |

## Rules that do not bend

1. No page without a brief.
2. No brief without a destination in the keyword map.
3. No claim without a source.
4. No publish without QA by someone other than the writer.
5. No deletion or redirect without checking traffic, links and campaign use first.
6. No location pages that are the same page with the city swapped.
7. Every change goes in the change log before it goes live.

## Time budgets

Set these from ClickUp actuals after the first three client rollouts. Do not estimate from instinct. Track time against each step as its own task so the numbers exist.

| Step | Budget (hours) | Actual, client 1 | Actual, client 2 | Actual, client 3 |
|---|---|---|---|---|
| Research | [set from actuals] | | | |
| Architect | [set from actuals] | | | |
| Brief, per page | [set from actuals] | | | |
| Draft and edit, per page | [set from actuals] | | | |
| Build and QA, per page | [set from actuals] | | | |
| Connect, per page | [set from actuals] | | | |

This matters for more than scheduling. Estimates built on actuals are how scope creep stops, and every hour here is billable client work.
