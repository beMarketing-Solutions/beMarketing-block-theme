# AI-Assisted Content Production Playbook

How the team uses AI to produce briefs and drafts faster without publishing thin or false content. This is the method used to draft the beMarketing HVAC, plumbing, roofing and electrical pages.

## What AI is for, and what it is not for

| AI does | A person does |
|---|---|
| Crawl summaries and URL inventories | Decides what gets built |
| First-pass keyword-to-page maps | Approves the map |
| Briefs from a template | The client interview |
| First drafts from a completed brief | Editing every draft |
| Metadata options within length limits | Choosing proof and getting it approved |
| Internal link suggestions | QA and sign-off |
| QA pre-checks (lengths, one H1, missing fields) | Anything the client's license or regulator cares about |

AI never supplies facts about the client. Every number, name, date, credential and quote comes from a source a person has seen.

## The workflow

1. **Collect the source pack.** Before any prompt: the crawl export, Search Console export, the client's service list, approved case studies with numbers and dates, the interview notes, and the brand voice notes. If the pack is thin, the output will be generic. Fix the pack, not the prompt.
2. **Map.** Generate the keyword-to-page map from the source pack. A strategist corrects it.
3. **Brief.** Generate one brief per page from the map and the template. A strategist completes the gate questions and the proof section by hand.
4. **Draft.** Generate the draft from the brief and the source pack only.
5. **Edit.** A writer edits every draft: cut filler, add what the client said in the interview, check every fact against the pack.
6. **Pre-check.** Run the QA pre-check prompt.
7. **QA.** A different person runs the publication checklist.

## Rules for every prompt

- Paste the source pack. Tell the model to use only what is in it.
- Tell it to mark anything it cannot support as `[confirm]` and never to invent a number, client, quote or credential.
- Give length limits for titles (60) and descriptions (155).
- Give the house style: plain words, short sentences, no em dashes, no hype, no guarantees.
- Ask for one page at a time. Batches drift.

## Client data rules

- Use only the approved company AI tools. Do not paste client data into personal accounts.
- Do not paste anything covered by a client NDA, patient information, or customer lists.
- Healthcare clients: no patient-identifiable information in any prompt, ever. Claims about treatments need the client's written approval.
- Performance numbers go in a prompt only if they are already approved for publication.

## Reusable prompts

Replace the bracketed parts. Paste the source pack where shown.

### Prompt 1. Keyword-to-page map

```
You are helping build a keyword-to-page map for [client], a [trade] company serving [area].

Use only the data below. Do not invent search volumes or rankings. If a value is not in the data, write "needs data".

Rules:
- One primary keyword cluster per URL. No two URLs share a primary keyword.
- Prefer existing URLs. Propose a new URL only when no existing page fits.
- For each proposed new page, state what proof or local content exists for it in the data. If none, mark it "hold".

Output a table: cluster, primary keyword, secondary keywords, existing URL, proposed URL, action (keep, refresh, new, merge, hold), parent hub, reason.

DATA:
[crawl export]
[Search Console export]
[service list]
[list of approved case studies]
```

### Prompt 2. Page brief

```
Fill in the brief template below for this page: [page name, URL, primary keyword].

Use only the source pack. Where the pack does not contain the answer, write [confirm] and say what is needed. Do not write the page.

For "Original expertise", pull only from the interview notes. For "Supporting evidence", list only case studies in the pack, with their numbers and dates exactly as written.

TEMPLATE:
[brief template]

SOURCE PACK:
[keyword map row] [interview notes] [approved proof] [existing page text if a refresh] [two or three competitor URLs with their headings]
```

### Prompt 3. Draft

```
Write the page described in this brief.

Hard rules:
- Use only facts in the brief and source pack. Never invent a number, client, quote, credential or statistic. If you need a fact that is not there, write [confirm: what is needed].
- No industry statistics unless a source is given in the pack.
- No guarantees. No "best" or "#1".
- Plain words and short sentences. No em dashes. No filler openers. Do not repeat the same sentence shape down the page.
- One H1. Follow the outline in the brief.
- Title 60 characters or fewer. Description 155 or fewer.
- Include the internal links listed in the brief with the given anchors.
- End with the FAQs in the brief, answered directly in two to three sentences each.

Write for [audience]. They have [situation]. They want to [next step].

BRIEF:
[completed brief]

SOURCE PACK:
[interview notes] [approved proof] [voice notes]
```

### Prompt 4. Refresh an existing page

```
Below is an existing page and its Search Console data. Rewrite it to the brief.

Keep: the URL, any sentence that contains a verified fact, and anything the brief says to keep.
Remove: unsourced statistics, guarantees, puns, and generic filler.
List separately every claim on the old page that you could not verify from the source pack, so a person can check it.

EXISTING PAGE: [text]
SEARCH CONSOLE: [queries, impressions, clicks, position]
BRIEF: [brief]
SOURCE PACK: [...]
```

### Prompt 5. Metadata options

```
Give five title tags (60 characters or fewer, count them) and five meta descriptions (155 or fewer, count them) for this page. Primary keyword near the front of the title. Each description states what the page offers and one specific proof point from the pack. No hype.

PAGE: [H1, summary, primary keyword]
PROOF: [approved numbers]
```

### Prompt 6. Internal link suggestions

```
Here is a new page and a list of existing pages with their titles and first 150 words.

List up to ten existing pages that should link to the new page. For each, quote the sentence where the link fits and suggest natural anchor text. Do not suggest a link where the topic does not match.

NEW PAGE: [URL, H1, summary]
EXISTING PAGES: [export]
```

### Prompt 7. QA pre-check

```
Check this draft against the list. Report only failures, with the line.

- More or fewer than one H1
- Title over 60 characters or description over 155
- Any number, client name, quote, award or statistic not found in the source pack
- Any remaining [confirm]
- Guarantee language
- Em dashes
- A link in the brief that is missing from the draft
- FAQ answers longer than four sentences
- Sentences that repeat the same structure three or more times in a row

DRAFT: [...]
BRIEF: [...]
SOURCE PACK: [...]
```

### Prompt 8. Case study from raw results

```
Write a case study using the template sections: client background, challenge, baseline, strategy, implementation, reporting period, results, attribution method, testimonial, related services.

Use only the data below. State the reporting period and the comparison period for every number. Do not describe a change as an improvement unless the data shows the direction clearly. Do not add industry benchmarks.

If a section has no data, write [confirm: what is needed] and leave it.

DATA: [dashboard export, account notes, client quote if approved]
```

## What a good edit looks like

The editor's job is to make the draft true and specific. Check for these:

- Does the first paragraph say something only this client could say?
- Is there a sentence a competitor could paste onto their own site unchanged? Cut it or make it specific.
- Does every number have a period and a source?
- Did the interview make it onto the page? If not, the page is generic.
- Read it aloud. Anything that sounds like a brochure goes.

## Review cadence

Monthly, the Digital Team Lead samples three published pages against their source packs. Any invented fact is a process failure and gets traced to the step that let it through.
