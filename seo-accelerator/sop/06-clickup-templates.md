# ClickUp Task and Implementation Templates

Three templates. Build each once in ClickUp as a task or list template, then apply it per client or per page. The CSV next to this file (`clickup-import.csv`) imports the same tasks if you would rather load them than build them.

## Custom fields to create once

| Field | Type | Options |
|---|---|---|
| Framework Step | Dropdown | Research, Architect, Build, Connect, Amplify, Measure, Improve |
| Page Type | Dropdown | Hub, Spoke, Supporting article, Case study, Location page |
| Page Action | Dropdown | New, Refresh, Merge, Noindex |
| Target URL | URL | |
| Primary Keyword | Text | |
| Parent Hub | URL | |
| Proof Status | Dropdown | Approved, Needs approval, None |
| Content Status | Dropdown | Brief, Drafted, Edited, QA passed, Published, Indexed |
| Publish Date | Date | |
| 90-Day Review | Date | |

Statuses for the list: To Do, In Progress, Client Review, QA, Ready to Publish, Published, Done.

Track time on every task. The SOP time budgets get set from these actuals.

---

## Template 1. Client rollout (list template)

Apply once per client at onboarding or at the next quarterly planning. Assign roles, not names, in the template.

### Research

| Task | Role | Done when |
|---|---|---|
| Confirm access: Search Console, GA4, GBP, CMS, rank tracker | Account Manager | All five confirmed or escalated |
| Crawl the site and export the URL inventory | SEO Strategist | Every URL has a row |
| Pull 16 months of Search Console by page and query | SEO Strategist | Export saved to client folder |
| Flag pages with high impressions and low clicks | SEO Strategist | Top 10 listed |
| Service and revenue interview with the client | Account Manager | Notes saved. Jobs they want more of are listed |
| Collect approved proof: case results, reviews, credentials | Account Manager | Each item marked Approved or Needs approval |
| Competitor structure review (top 3) | SEO Strategist | Hub and spoke counts and gaps noted |
| AI visibility baseline: lock prompts, run on 4 platforms | SEO Strategist | Baseline saved with date |

### Architect

| Task | Role | Done when |
|---|---|---|
| Draft the architecture map from the trade template | SEO Strategist | Every page marked Exists, Refresh, New or Hold |
| Build the keyword-to-page map | SEO Strategist | One primary keyword per URL |
| Run the five gate questions on every New page | SEO Strategist | Each New page passes or moves to Hold |
| Prioritize the build list | SEO Strategist | Ranked by opportunity and proof |
| Internal review | Digital Team Lead | Approved |
| Client review of the map | Account Manager | Approved in writing |

### Build, Connect (per page)

Use Template 2 for each page on the build list.

### Amplify (recurring monthly)

| Task | Role | Done when |
|---|---|---|
| Review request process running | Account Manager | Requests sent for last month's completed jobs |
| GBP: posts, photos, services, Q&A | SEO Strategist | Updated |
| One third-party placement requested or completed | SEO Strategist | Logged in the authority log |
| Repurpose new case study or page | Content Writer | GBP post and social post live |

### Measure (recurring)

| Task | Cadence | Role |
|---|---|---|
| Rankings and AI checks | Weekly | SEO Strategist |
| Scorecard updated | Weekly | SEO Strategist |
| Organic conversions by landing page | Monthly | SEO Strategist |
| Client report | Monthly | Account Manager |

### Improve (recurring quarterly)

| Task | Role |
|---|---|
| Review pages with impressions and no clicks. Rewrite titles and descriptions | SEO Strategist |
| Review pages ranking 5 to 20. Add depth, proof, links | SEO Strategist |
| Check for two pages competing on one keyword | SEO Strategist |
| Update architecture and keyword maps | SEO Strategist |
| Next quarter roadmap approved | Digital Team Lead |

---

## Template 2. Page build (task template with subtasks)

Task name: `[Client] | [Page name] | [New or Refresh]`

Fields to fill: Page Type, Page Action, Target URL, Primary Keyword, Parent Hub, Proof Status.

| # | Subtask | Role | Done when |
|---|---|---|---|
| 1 | Write the brief | SEO Strategist | All sections complete. Gate questions answered |
| 2 | Confirm proof is approved | Account Manager | Proof Status = Approved |
| 3 | Client interview or notes pulled | Content Writer | Notes attached |
| 4 | Draft from the brief (AI playbook) | Content Writer | Draft attached |
| 5 | Human edit and fact check | Content Writer | No invented facts. Open `[confirm]` items listed |
| 6 | Resolve `[confirm]` items | Account Manager | None remain |
| 7 | Client review, if required | Account Manager | Approved |
| 8 | Build in CMS as draft, add metadata and schema | Web Developer | Draft URL attached |
| 9 | Add internal links to and from the page | Web Developer | Three or more links in |
| 10 | QA checklist | Someone other than the writer | All boxes checked |
| 11 | Publish | Web Developer | Live URL attached |
| 12 | Request indexing, update link matrix and change log | SEO Strategist | Done |
| 13 | 30-day check: indexed, impressions | SEO Strategist | Noted on task |
| 14 | 90-day review against target | SEO Strategist | Outcome noted. Next action set |

Dependencies: 2 blocks 4. 6 blocks 8. 10 blocks 11.

---

## Template 3. Weekly visibility report (recurring task, Mondays)

Task name: `[Client] | Weekly Visibility Report | [date]`

Checklist:
- [ ] Rankings pulled, same tool, location and device as last week
- [ ] AI prompt checks run on the locked list. Rolling four-week average updated
- [ ] Competitor movement noted
- [ ] Pages published or refreshed listed
- [ ] Technical fixes listed
- [ ] Internal links added counted
- [ ] Reviews gained counted
- [ ] Third-party mentions and links logged
- [ ] Qualified inquiries pulled
- [ ] Blockers and owners listed
- [ ] Report posted using the weekly template

For beMarketing's own site, this report feeds the Rock and the L10 scorecard. Issues go on the IDS list, not into a side conversation.

---

## Importing the CSV

In ClickUp: the target Space, then Import, then CSV. Map `Task Name`, `Description`, `List`, `Status`, `Priority`, and the custom fields `Framework Step` and `Role`. Import into a template Space first, check it, then save as a list template.
