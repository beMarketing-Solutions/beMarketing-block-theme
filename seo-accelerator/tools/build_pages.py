#!/usr/bin/env python3
"""Build styled, self-contained HTML blocks for every page in the cluster packages.

Usage: python3 build_pages.py <seo-accelerator dir> <out_dir> [--draft]

Default is publish mode: any paragraph, list item, card or FAQ that still carries a
[confirm] flag, and any build note, is left out and listed in <out_dir>/dropped.txt.
--draft keeps them as visible red flags.

Writes <key>.html and <key>.json per page. HTML is one line on purpose: WordPress adds
paragraph tags around line breaks. No credentials live in this file.
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_spokes import CSS as BASE_CSS  # noqa: E402

BASE = "https://bemarketing.com"
CTA_URL = "#bs-form"
FORM = '[gravityform id="44" title="false" description="false" ajax="true"]'
HS = "/who-we-help/home-services/"

CSS = BASE_CSS + """
#bem-spoke ol.bs-steps{list-style:none;counter-reset:s;margin:8px 0 20px;padding:0}
#bem-spoke ol.bs-steps li{counter-increment:s;position:relative;padding:0 0 0 46px;margin:0 0 16px}
#bem-spoke ol.bs-steps li:before{content:counter(s);position:absolute;left:0;top:0;width:32px;height:32px;border-radius:50%;background:#00497C;color:#fff;font-weight:700;font-size:15px;display:flex;align-items:center;justify-content:center}
#bem-spoke .bs-strip{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
#bem-spoke .bs-strip div{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.3);border-radius:6px;padding:8px 14px;font-size:14px;font-weight:600;color:#fff}
#bem-spoke .bs-tablewrap{overflow-x:auto;margin:8px 0 20px}
#bem-spoke table.bs-table{width:100%;border-collapse:collapse;font-size:16px;background:#fff}
#bem-spoke table.bs-table th{background:#00497C;color:#fff;text-align:left;padding:12px 14px;font-weight:700}
#bem-spoke table.bs-table td{padding:12px 14px;border-bottom:1px solid #e5e7eb}
#bem-spoke table.bs-table td:first-child{font-weight:600}
#bem-spoke .bs-hero .bs-wrap{display:grid;grid-template-columns:minmax(0,1fr) 380px;gap:48px;align-items:start}
#bem-spoke .bs-form{background:#fff;border-radius:10px;padding:26px 24px 18px;box-shadow:0 10px 30px rgba(0,0,0,.25);border-top:6px solid #febf3b;scroll-margin-top:120px}
#bem-spoke .bs-formtitle{font-size:22px;font-weight:800;color:#00497C;line-height:1.25;margin:0 0 4px}
#bem-spoke .bs-formsub{font-size:14px;color:#4b5563;margin:0 0 14px}
#bem-spoke .bs-form .gform_wrapper .gform_fields{display:grid;grid-template-columns:1fr;gap:12px}
#bem-spoke .bs-form .gfield_label{font-size:14px;font-weight:700;color:#1a1818;margin:0 0 4px}
#bem-spoke .bs-form .gfield_required{display:none}
#bem-spoke .bs-form input[type=text],#bem-spoke .bs-form input[type=tel],#bem-spoke .bs-form input[type=email]{width:100%;border:1px solid #c7ccd3;border-radius:6px;padding:11px 12px;font-size:16px;color:#1a1818;background:#fff;box-sizing:border-box}
#bem-spoke .bs-form .gform_footer{margin:14px 0 0;padding:0}
#bem-spoke .bs-form .gform_footer input[type=submit],#bem-spoke .bs-form .gform_footer button{width:100%;background:#febf3b;color:#1a1818;border:0;border-radius:6px;padding:14px 16px;font-size:17px;font-weight:800;cursor:pointer}
#bem-spoke .bs-form .gform_confirmation_message{color:#1a1818;font-size:17px}
#bem-spoke .bs-form .validation_message,#bem-spoke .bs-form .gform_validation_errors{color:#b42318;font-size:13px}
#bem-spoke .bs-form p{color:#1a1818}
#bem-spoke .bs-shots{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:22px;margin:18px 0 26px}
#bem-spoke .bs-shot{background:#fff;border:1px solid #e5e7eb;border-radius:8px;overflow:hidden}
#bem-spoke .bs-shotimg{aspect-ratio:4/3;overflow:hidden;background:#eef1f4}
#bem-spoke .bs-shotimg img{display:block;width:100%;height:100%;object-fit:cover;object-position:top}
#bem-spoke .bs-cap{padding:14px 16px;font-weight:700}
#bem-spoke .bs-cap span{display:block;font-weight:400;font-size:14px;color:#4b5563}
@media(max-width:900px){#bem-spoke .bs-hero .bs-wrap{grid-template-columns:1fr;gap:28px}}
"""

CLUSTERS = {
    "05-hvac-cluster.md": {
        "trade": "HVAC", "eyebrow": "HVAC Marketing", "audience": "HVAC contractors", "base": HS + "markets/hvac/", "key": "hvac",
        "nav": [("", "HVAC Marketing"), ("seo", "SEO"), ("google-ads", "Google Ads"), ("local-services-ads", "Local Services Ads"),
                ("website-design", "Website Design"), ("ai-search", "AI Search")],
        "results": [
            ("Frank's AC", "$56,292 in attributed revenue from $1,787 in Local Services Ads, April to June 2026", "/case-studies/franks-ac-case-study/"),
            ("Advanced Comfort Specialists", "512 leads from Google Ads and Local Services Ads. Form submissions up 66.7%", "/case-studies/advancedcomfortspecialists/"),
            ("Unique Indoor Comfort", "Cooling service page conversions from 14 to 140, July year over year", "/case-studies/unique-indoor-comfort/"),
            ("PCG Mechanical", "Google Business Profile calls up 12% year over year, 182 organic lead actions in 2025", "/case-studies/pcg-mechanical/"),
        ],
    },
    "08-plumbing-cluster.md": {
        "trade": "Plumbing", "eyebrow": "Plumbing Marketing", "audience": "Plumbing contractors", "base": HS + "markets/plumbers/", "key": "plumbing",
        "nav": [("", "Plumbing Marketing"), ("google-ads", "Google Ads"), ("local-services-ads", "Local Services Ads")],
        "results": [],
    },
    "09-roofing-cluster.md": {
        "trade": "Roofing", "eyebrow": "Roofing Marketing", "audience": "Roofing contractors", "base": HS + "markets/roofers/", "key": "roofing",
        "nav": [("", "Roofing Marketing"), ("seo", "SEO"), ("google-ads", "Google Ads"), ("website-design", "Website Design")],
        "results": [],
    },
    "10-electrical-cluster.md": {
        "trade": "Electrical", "eyebrow": "Electrical Marketing", "audience": "Electrical contractors", "base": HS + "markets/electricians/", "key": "electrical",
        "nav": [("", "Electrical Marketing"), ("google-ads", "Google Ads")],
        "results": [],
    },
    "07-home-services-service-pages.md": {
        "trade": "Home Services", "eyebrow": "Home Services Marketing", "audience": "Home services contractors", "base": HS + "services/", "key": "services",
        "nav": [], "only_new": True,
        "results": [
            ("Frank's AC", "$56,292 attributed revenue from $1,787 in Local Services Ads", "/case-studies/franks-ac-case-study/"),
            ("Connor Plumbing", "280 search leads in Q1 2026. Local Services leads at $37", "/case-studies/connor-plumbing/"),
            ("Porter Family Exteriors", "Cost per conversion down 40%", "/case-studies/porter-family-exteriors-cutting-cost-per-conversion-by-40/"),
            ("Raynor Services", "318 conversions at $51.14 each, Feb to May 2023", "/case-studies/raynor-services/"),
        ],
    },
}

# Search wording per page: (eyebrow, title override or None, H1 override or None, phrase used in the About block)
KW = {
    "hvac-pillar": ("HVAC Marketing Agency", None, "The HVAC Marketing Agency That Fills the Schedule, Not Just the Inbox", "an HVAC marketing agency"),
    "hvac-seo": ("HVAC SEO Agency", "HVAC SEO Agency | SEO for HVAC Contractors | beMarketing", None, "an HVAC SEO agency"),
    "hvac-google-ads": ("HVAC Google Ads Agency", "HVAC Google Ads Agency | PPC Management | beMarketing", None, "an HVAC Google Ads agency"),
    "hvac-local-services-ads": ("HVAC Local Services Ads Agency", "HVAC Local Services Ads Agency | beMarketing", None, "an agency to manage HVAC Local Services Ads"),
    "hvac-website-design": ("HVAC Website Design Company", "HVAC Website Design Company | beMarketing", None, "an HVAC website design company"),
    "hvac-ai-search": ("HVAC AI Search Agency", None, None, "an agency for HVAC AI search optimization"),
    "plumbing-pillar": ("Plumbing Marketing Agency", None, "The Plumbing Marketing Agency That Keeps the Phones Ringing and the Trucks Out", "a plumbing marketing agency"),
    "plumbing-google-ads": ("Plumbing Google Ads Agency", "Plumbing Google Ads Agency | PPC Management | beMarketing", None, "a plumbing Google Ads agency"),
    "plumbing-local-services-ads": ("Plumbing Local Services Ads Agency", "Local Services Ads Agency for Plumbers | beMarketing", None, "an agency to manage plumbing Local Services Ads"),
    "roofing-pillar": ("Roofing Marketing Agency", None, "The Roofing Marketing Agency That Books Qualified Estimates", "a roofing marketing agency"),
    "roofing-seo": ("Roofing SEO Agency", "Roofing SEO Agency for Roofing Contractors | beMarketing", None, "a roofing SEO agency"),
    "roofing-google-ads": ("Roofing Google Ads Agency", "Roofing Google Ads Agency | PPC Management | beMarketing", None, "a roofing Google Ads agency"),
    "roofing-website-design": ("Roofing Website Design Company", "Roofing Website Design Company | beMarketing", None, "a roofing website design company"),
    "electrical-pillar": ("Electrician Marketing Agency", None, "The Electrician Marketing Agency That Brings In the Jobs You Want", "an electrician marketing agency"),
    "electrical-google-ads": ("Google Ads Agency for Electricians", "Google Ads Agency for Electricians | beMarketing", None, "a Google Ads agency for electricians"),
    "services-local-services-ads": ("Local Services Ads Agency", "Local Services Ads Agency for Contractors | beMarketing", None, "a Local Services Ads agency"),
    "services-ai-search": ("AI Search Optimization Agency", None, None, "an AI search optimization agency"),
}

# Site examples already published in the beMarketing portfolio: (client, image, portfolio URL, caption)
SHOTS = {
    "hvac-website-design": [
        ("Keath HVAC", "/wp-content/uploads/2025/09/Mockup-Keath-website.jpg", "/portfolio/karl-keath/", "HVAC website design"),
        ("Advanced Comfort Specialists", "/wp-content/uploads/2024/05/advanced-comfort.jpg", "/website-example/advanced-comfort-specialists/", "HVAC website design"),
        ("Pullman Plumbing", "/wp-content/uploads/2025/12/beMarketing_Pullman-Plumbing_Website_2025.jpg", "/portfolio/pullman-plumbing/", "Plumbing website design"),
    ],
}

DRAFT = False
DROPPED = []


def has_flag(text):
    return "[confirm" in text.lower()


def is_note(text):
    """A bracketed instruction to the builder, not a markdown link."""
    return bool(re.match(r"^\[[^\]]+\](?!\()", text))


def soften(text, where):
    """Publish mode: keep what is published fact, cut only the unconfirmed part where that is clean."""
    if DRAFT or not has_flag(text) or is_note(text):
        return text
    pm = re.search(r"\s*\[confirm[^\]]*period[^\]]*\]", text, re.I)
    if pm:
        DROPPED.append("%s: flag removed, numbers are from the published case study: %s" % (where, pm.group(0).strip()))
        return soften(text[:pm.start()] + text[pm.end():], where)
    m = re.search(r"\s*\[confirm[^\]]*\]\s*$", text, re.I)
    if not m:
        return text
    flag, rest = m.group(0), text[:m.start()].rstrip()
    if "period" in flag.lower():
        DROPPED.append("%s: flag removed, numbers are from the published case study: %s" % (where, flag.strip()))
        return rest
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z*\[])", rest)
    if '"' not in rest and len(sentences) > 1:
        DROPPED.append("%s: sentence removed: %s %s" % (where, sentences[-1][:140], flag.strip()))
        return " ".join(sentences[:-1])
    return text


def keep(text, where):
    if DRAFT:
        return True
    if has_flag(text) or is_note(text):
        DROPPED.append("%s: %s" % (where, text[:160]))
        return False
    return True


def inline(text):
    t = html.escape(text, quote=False)
    t = re.sub(r"\[([^\]]+)\]\((/[^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[(confirm[^\]]*)\]", r'<span class="bs-confirm">CONFIRM BEFORE PUBLISH: \1</span>', t)
    t = re.sub(r"^\[([^\]]+)\](?!\()", r'<span class="bs-confirm">BUILD NOTE: \1</span>', t)
    return t


def plain(text):
    t = re.sub(r"\[([^\]]+)\]\((/[^)]+)\)", r"\1", text)
    return re.sub(r"\*\*(.+?)\*\*", r"\1", t)


def parse(body):
    intro, sections, strip = [], [], []
    cur, target, lst, tbl = None, None, None, None
    for raw in body.split("\n"):
        line = raw.strip()
        dest = target if target is not None else intro
        if line.startswith("|"):
            if tbl is None:
                tbl = []
                dest.append(("table", tbl))
            if not line.startswith("|---"):
                tbl.append([c.strip() for c in line.strip("|").split("|")])
            continue
        tbl = None
        m = re.match(r"^(- |\d+\. )(.*)", line)
        if m:
            kind = "ul" if m.group(1) == "- " else "ol"
            if lst is None or lst[0] != kind:
                lst = (kind, [])
                dest.append(lst)
            lst[1].append(m.group(2))
            continue
        lst = None
        if not line or line == "---":
            continue
        m = re.match(r"\*\*H([123]):\*\*\s*(.*)", line)
        if m:
            level, text = m.group(1), m.group(2)
            if level == "2":
                cur = {"h2": text, "items": []}
                sections.append(cur)
                target = cur["items"]
            elif level == "3":
                card = []
                cur["items"].append(("h3", text, card))
                target = card
            continue
        if line.startswith("Cluster nav"):
            continue
        if line.startswith("Proof strip:"):
            strip = [s.strip().rstrip(".") for s in re.split(r"\.\s+", line[12:].strip()) if s.strip()]
            continue
        if line.startswith("Button:"):
            dest.append(("btn", re.sub(r"\s*\(`[^)]*\)", "", re.split(r"\s+·\s+|\.\s+Secondary", line[7:].strip())[0]).strip()))
            continue
        if re.match(r"^(Schema|Image|Images|Alt text|Video|Note):", line):
            DROPPED.append("build instruction: " + line[:140])
            continue
        m = re.match(r"^\*\*([^*]+\?)\*\*\s*(.*)$", line)
        if m and cur is not None:
            qa = []
            cur["items"].append(("q", m.group(1), qa))
            target = qa
            if m.group(2):
                qa.append(("p", m.group(2)))
            continue
        if re.match(r"^\[[^\]]+\]$", line) and not has_flag(line):
            dest.append(("note", line[1:-1]))
        else:
            dest.append(("p", line))
    return intro, sections, strip


def render_items(items, where):
    out = []
    for it in items:
        if it[0] == "p":
            t = soften(it[1], where)
            if keep(t, where):
                out.append("<p>%s</p>" % inline(t))
        elif it[0] in ("ul", "ol"):
            lis = ["<li>%s</li>" % inline(x) for x in (soften(y, where) for y in it[1]) if keep(x, where)]
            if lis:
                out.append('<%s class="%s">%s</%s>' % (it[0], "bs-list" if it[0] == "ul" else "bs-steps", "".join(lis), it[0]))
        elif it[0] == "btn":
            out.append('<p><a class="bs-btn" href="%s">%s</a></p>' % (CTA_URL, inline(it[1])))
        elif it[0] == "table" and it[1]:
            head, rows = it[1][0], it[1][1:]
            out.append('<div class="bs-tablewrap"><table class="bs-table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                "".join("<th>%s</th>" % inline(c) for c in head),
                "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r) for r in rows)))
    return "".join(out)


def build(page, cfg):
    f, slug, where = page["fields"], page["slug"], page["key"]
    eyebrow, _, _, phrase = KW.get(where, (cfg["eyebrow"], None, None, "a home services marketing agency"))
    intro, sections, strip = parse(page["body"])
    nav = cfg["nav"]
    label = dict(nav).get(slug) or f["h1"]
    parts = ['<div id="bem-spoke"><style>%s</style>' % re.sub(r"\s*\n\s*", "", CSS)]

    crumb = '<a href="%s">Home Services</a>' % HS
    if nav and slug:
        crumb += ' &rsaquo; <a href="%s">%s</a> &rsaquo; %s' % (cfg["base"], nav[0][1], html.escape(label))
    elif nav:
        crumb += " &rsaquo; %s" % nav[0][1]
    else:
        crumb += " &rsaquo; %s" % html.escape(f["title"].split(" | ")[0])
    hero_btn = next((i[1] for i in intro if i[0] == "btn"), "Get a Free Marketing Audit")
    strip = [s for s in strip if keep(s, where + " proof strip")]
    parts.append(
        '<div class="bs-hero"><div class="bs-wrap"><div class="bs-herotext"><div class="bs-crumb">%s</div><div class="bs-eyebrow">%s</div><h1>%s</h1>%s'
        '%s</div><div class="bs-form" id="bs-form"><div class="bs-formtitle">%s</div><div class="bs-formsub">Four fields. No obligation.</div>%s</div></div></div>'
        % (crumb, eyebrow, inline(f["h1"]),
           "".join("<p>%s</p>" % inline(i[1]) for i in intro if i[0] == "p" and keep(i[1], where)),
           '<div class="bs-strip">%s</div>' % "".join("<div>%s</div>" % inline(s) for s in strip) if strip else "",
           inline(hero_btn), FORM))

    if nav:
        links = ["<span>%s</span>" % n if s == slug else '<a href="%s">%s</a>' % (cfg["base"] + (s + "/" if s else ""), n) for s, n in nav]
        parts.append('<div class="bs-nav"><div class="bs-wrap">%s</div></div>' % "".join(links))

    faqs, alt = [], False
    for idx, sec in enumerate(sections):
        items = sec["items"]
        if idx == len(sections) - 1 and any(i[0] == "btn" for i in items):
            btn = next(i[1] for i in items if i[0] == "btn")
            parts.append('<div class="bs-sec%s"><div class="bs-wrap bs-narrow"><h2>About beMarketing</h2><p>beMarketing is a full-service marketing agency for home services companies. '
                         'Since 2010 we have been the marketing company behind HVAC, plumbing, roofing and electrical contractors, with strategy, ads, SEO, websites and creative handled by one team. '
                         'If you are looking for %s, start with <a href="/case-studies/">our case studies</a>.</p></div></div>' % (" bs-alt" if alt else "", phrase))
            parts.append('<div class="bs-cta"><div class="bs-wrap"><h2>%s</h2>%s<p><a class="bs-btn" href="%s">%s</a></p></div></div>' % (
                inline(sec["h2"]), "".join("<p>%s</p>" % inline(i[1]) for i in items if i[0] == "p" and keep(i[1], where)), CTA_URL, inline(btn)))
            continue
        cards = [i for i in items if i[0] == "h3"]
        qas = [i for i in items if i[0] == "q"]
        notes = [i for i in items if i[0] == "note"]
        lead = render_items([i for i in items if i[0] in ("p", "ul", "ol", "btn", "table")], where)
        inner = ""
        card_html = []
        for c in cards:
            body = render_items(c[2], where)
            if body or not c[2]:
                card_html.append('<div class="bs-card"><h3>%s</h3>%s</div>' % (inline(c[1]), body))
            else:
                DROPPED.append("%s: card with nothing left: %s" % (where, c[1]))
        if card_html:
            inner += '<div class="bs-grid">%s</div>' % "".join(card_html)
        wide = bool(card_html)
        for n in notes:
            low = n[1].lower()
            if "results section" in low and cfg["results"]:
                order = sorted(cfg["results"], key=lambda r: 0 if r[0].split()[0].lower() in low else 1)
                inner += '<div class="bs-results">%s</div>' % "".join(
                    '<div class="bs-result"><div class="bs-client">%s</div><p>%s</p><div class="bs-more"><a href="%s">Read the case study</a></div></div>'
                    % (html.escape(r[0]), html.escape(r[1]), r[2]) for r in order)
                wide = True
            elif "cluster nav" in low:
                pass
            elif DRAFT:
                inner += '<p class="bs-note">BUILD NOTE: %s</p>' % inline(n[1])
            else:
                DROPPED.append("%s: build note: %s" % (where, n[1][:160]))
        rows = []
        for q in qas:
            ans = [t for t in (soften(i[1], where) for i in q[2] if i[0] == "p") if keep(t, where + " FAQ '" + q[1] + "'")]
            if not ans:
                DROPPED.append("%s: FAQ with no confirmed answer: %s" % (where, q[1]))
                continue
            rows.append('<div class="bs-q"><h3>%s</h3>%s</div>' % (inline(q[1]), "".join("<p>%s</p>" % inline(a) for a in ans)))
            if not any(has_flag(a) for a in ans):
                faqs.append((q[1], " ".join(plain(a) for a in ans)))
        if rows:
            inner += '<div class="bs-faq">%s</div>' % "".join(rows)
        if "recent work" in sec["h2"].lower() and SHOTS.get(where):
            lead += '<div class="bs-shots">%s</div>' % "".join(
                '<div class="bs-shot"><div class="bs-shotimg"><a href="%s"><img src="%s" alt="%s website built by beMarketing" loading="lazy"></a></div><div class="bs-cap"><a href="%s">%s</a><span>%s</span></div></div>'
                % (u, img, html.escape(n), u, html.escape(n), c) for n, img, u, c in SHOTS[where])
            wide = True
        if not (lead or inner):
            DROPPED.append("%s: whole section empty: %s" % (where, sec["h2"]))
            continue
        parts.append('<div class="bs-sec%s"><div class="bs-wrap%s"><h2>%s</h2>%s%s</div></div>' % (
            " bs-alt" if alt else "", "" if wide else " bs-narrow", inline(sec["h2"]), lead, inner))
        alt = not alt

    url = BASE + f["url"]
    graph = [{"@type": "Service", "name": f["title"].split(" | ")[0], "provider": {"@id": BASE + "/#organization"},
              "areaServed": "United States", "audience": {"@type": "BusinessAudience", "audienceType": cfg["audience"]}, "url": url}]
    if faqs:
        graph.append({"@type": "FAQPage", "@id": url + "#faq",
                      "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    parts.append('<div class="bs-data"><script type="application/ld+json">%s</script></div></div>'
                 % json.dumps({"@context": "https://schema.org", "@graph": graph}, separators=(",", ":")))
    out = "".join(parts)
    assert "\n" not in out
    return out


def field(fields, *names):
    for k, v in fields.items():
        base = re.sub(r"\s*\(.*\)$", "", k).strip().lower()
        if base in names:
            return v
    return ""


def main(src_dir, out_dir):
    index = []
    for fname, cfg in CLUSTERS.items():
        src = open(os.path.join(src_dir, fname)).read()
        for pg in re.split(r"\n# ", src)[1:]:
            name = pg.split("\n", 1)[0]
            if "## Copy" not in pg:
                continue
            is_new = "(new)" in name
            if cfg.get("only_new") and not is_new:
                continue
            fields = dict((m.group(1).strip(), m.group(2).strip().replace("\\|", "|")) for m in re.finditer(r"^\| ([^|]+?) \| (.+) \|$", pg, re.M))
            url = field(fields, "proposed url", "url").split(" ")[0]
            f = {"url": url, "title": field(fields, "title", "new title"), "description": field(fields, "description", "new description"),
                 "h1": field(fields, "h1", "new h1"), "keyword": field(fields, "primary keyword")}
            slug = url.rstrip("/").split("/")[-1] if is_new else ""
            key = cfg["key"] + ("-" + slug if slug else "-pillar")
            if KW.get(key, (0, None))[1]:
                f["title"] = KW[key][1]
            if KW.get(key, (0, 0, None))[2]:
                f["h1"] = KW[key][2]
            body = re.split(r"\n## ", pg.split("## Copy", 1)[1])[0]
            out = build({"fields": f, "slug": slug, "body": body, "key": key}, cfg)
            open(os.path.join(out_dir, key + ".html"), "w").write(out)
            f.update({"key": key, "new": is_new, "slug": slug, "parent_url": cfg["base"] if is_new else ""})
            json.dump(f, open(os.path.join(out_dir, key + ".json"), "w"))
            index.append(f)
            print("%-28s %6d  title %2d  desc %3d  %s" % (key, len(out), len(f["title"]), len(f["description"]), url))
    json.dump(index, open(os.path.join(out_dir, "index.json"), "w"), indent=1)
    open(os.path.join(out_dir, "dropped.txt"), "w").write("\n".join(DROPPED) + "\n")
    print(len(index), "pages.", len(DROPPED), "items left out, listed in dropped.txt")


if __name__ == "__main__":
    DRAFT = "--draft" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    main(args[0], args[1])
