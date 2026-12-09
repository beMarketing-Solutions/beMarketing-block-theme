#!/usr/bin/env python3
"""Turn the spoke copy in a cluster markdown file into styled, self-contained HTML blocks.

Usage: python3 build_spokes.py <cluster.md> <out_dir>

Writes one <slug>.html per "(new)" page plus <slug>.json holding the page fields.
The HTML is a single line on purpose: WordPress adds paragraph tags around line breaks.
No credentials live in this file. Loading into WordPress is a separate step.
"""
import html
import json
import re
import sys

BASE = "https://bemarketing.com"
CTA_URL = "/free-consultation/"

CSS = """
#bem-spoke{font-family:var(--font-main,"Montserrat"),"Work Sans",Arial,sans-serif;color:#1f2937;line-height:1.65;font-size:17px;-webkit-font-smoothing:antialiased}
#bem-spoke *{box-sizing:border-box}
#bem-spoke .bs-wrap{max-width:1140px;margin:0 auto;padding:0 24px}
#bem-spoke .bs-narrow{max-width:820px}
#bem-spoke a{color:#161616;text-decoration:underline;text-decoration-color:#febf3b;text-decoration-thickness:2px;text-underline-offset:3px}
#bem-spoke a:hover{color:#8a6100}#bem-spoke .bs-hero a:not(.bs-btn),#bem-spoke .bs-cta a:not(.bs-btn){color:#febf3b}
#bem-spoke h1,#bem-spoke h2,#bem-spoke h3{font-family:inherit;color:#161616;line-height:1.2;margin:0}
#bem-spoke p{margin:0 0 16px}
#bem-spoke .bs-hero{background:linear-gradient(135deg,#161616 0%,#2b2b2b 100%);color:#fff;padding:150px 0 64px}
#bem-spoke .bs-crumb{font-size:14px;margin-bottom:18px;color:rgba(255,255,255,.85)}
#bem-spoke .bs-crumb a{color:#fff;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.5)}
#bem-spoke .bs-eyebrow{display:inline-block;background:rgba(254,191,59,.18);border:1px solid rgba(254,191,59,.55);color:#febf3b;padding:5px 14px;border-radius:50px;font-size:13px;font-weight:700;letter-spacing:.5px;text-transform:uppercase;margin-bottom:18px}
#bem-spoke .bs-hero h1{color:#fff;font-size:44px;font-weight:800;letter-spacing:-.5px;margin-bottom:20px;max-width:860px}
#bem-spoke .bs-hero p{font-size:19px;color:rgba(255,255,255,.92);max-width:760px}
#bem-spoke .bs-btn{display:inline-block;background:#febf3b;color:#1a1a1a!important;font-weight:700;font-size:17px;padding:15px 30px;border-radius:8px;text-decoration:none!important;margin-top:10px;transition:transform .15s ease,box-shadow .15s ease}
#bem-spoke .bs-btn:hover{transform:translateY(-1px);box-shadow:0 8px 20px rgba(0,0,0,.18)}
#bem-spoke .bs-nav{background:#fff;border-bottom:1px solid #e5e7eb}
#bem-spoke .bs-nav .bs-wrap{display:flex;flex-wrap:wrap;gap:8px;padding-top:14px;padding-bottom:14px}
#bem-spoke .bs-nav a,#bem-spoke .bs-nav span{font-size:14px;font-weight:600;padding:7px 14px;border-radius:50px;text-decoration:none;border:1px solid #d1d5db;color:#161616;background:#fff}
#bem-spoke .bs-nav a:hover{border-color:#febf3b;color:#161616;background:#fff8e6}
#bem-spoke .bs-nav span{background:#161616;border-color:#161616;color:#fff}
#bem-spoke .bs-sec{padding:64px 0}
#bem-spoke .bs-alt{background:#f5f7fa}
#bem-spoke .bs-sec h2{font-size:32px;font-weight:800;margin-bottom:18px}
#bem-spoke .bs-sec h2:after{content:"";display:block;width:56px;height:4px;background:#febf3b;border-radius:2px;margin-top:12px}
#bem-spoke .bs-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px;margin-top:28px}
#bem-spoke .bs-card{background:#fff;border:1px solid #e5e7eb;border-top:4px solid #febf3b;border-radius:10px;padding:24px}
#bem-spoke .bs-card h3{font-size:19px;font-weight:700;margin-bottom:10px}
#bem-spoke .bs-card p{font-size:16px;margin-bottom:10px}
#bem-spoke .bs-card p:last-child{margin-bottom:0}
#bem-spoke ul.bs-list{list-style:none;margin:8px 0 20px;padding:0}
#bem-spoke ul.bs-list li{position:relative;padding:0 0 0 30px;margin:0 0 12px}
#bem-spoke ul.bs-list li:before{content:"";position:absolute;left:0;top:9px;width:14px;height:8px;border-left:3px solid #febf3b;border-bottom:3px solid #febf3b;transform:rotate(-45deg)}
#bem-spoke .bs-results{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:20px;margin-top:28px}
#bem-spoke .bs-result{background:#161616;color:#fff;border-radius:10px;padding:24px;display:flex;flex-direction:column}
#bem-spoke .bs-result .bs-client{color:#febf3b;font-weight:700;font-size:14px;text-transform:uppercase;letter-spacing:.5px;margin-bottom:10px}
#bem-spoke .bs-result p{font-size:17px;font-weight:600;line-height:1.45;flex:1}
#bem-spoke .bs-result a{color:#fff;font-size:15px;font-weight:600}
#bem-spoke .bs-more{margin-top:auto}
#bem-spoke .bs-data{display:none}
#bem-spoke .bs-faq{margin-top:20px;border-top:1px solid #e5e7eb}
#bem-spoke .bs-q{border-bottom:1px solid #e5e7eb;padding:22px 0}
#bem-spoke .bs-q h3{font-size:19px;font-weight:700;margin-bottom:8px}
#bem-spoke .bs-q p{margin:0}
#bem-spoke .bs-cta{background:linear-gradient(135deg,#161616 0%,#2b2b2b 100%);text-align:center;padding:72px 0}
#bem-spoke .bs-cta h2{color:#fff;font-size:34px;font-weight:800;margin-bottom:10px}
#bem-spoke .bs-cta h2:after{display:none}
#bem-spoke .bs-cta p{color:rgba(255,255,255,.9);max-width:640px;margin:0 auto 10px}
#bem-spoke .bs-confirm{background:#fff1f2;border:2px dashed #dc2626;color:#991b1b;font-weight:700;padding:2px 8px;border-radius:4px;font-size:.9em}
#bem-spoke .bs-note{background:#fff7e0;border:2px dashed #b45309;color:#7c2d12;padding:10px 14px;border-radius:6px;font-size:15px;font-weight:600}
@media(max-width:1024px){#bem-spoke .bs-hero{padding:40px 0 56px}}@media(max-width:767px){#bem-spoke{font-size:16px}#bem-spoke .bs-hero{padding:28px 0 44px}#bem-spoke .bs-hero h1{font-size:31px}#bem-spoke .bs-hero p{font-size:17px}#bem-spoke .bs-sec{padding:44px 0}#bem-spoke .bs-sec h2{font-size:25px}#bem-spoke .bs-cta h2{font-size:26px}#bem-spoke .bs-btn{display:block;text-align:center}}
@media(prefers-reduced-motion:reduce){#bem-spoke .bs-btn{transition:none}}
"""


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


def table_rows(block):
    rows = []
    for line in block.split("\n"):
        if line.startswith("|") and not line.startswith("|---"):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows[1:]


def parse(body):
    """Return (intro, sections). A section is {h2, items}. Items are tuples."""
    intro, sections, cur, target = [], [], None, None
    lst = None
    for raw in body.split("\n"):
        line = raw.strip()
        if line.startswith("- "):
            if lst is None:
                lst = []
                target.append(("ul", lst)) if target is not None else intro.append(("ul", lst))
            lst.append(line[2:])
            continue
        lst = None
        if not line or line == "---":
            continue
        m = re.match(r"\*\*H([123]):\*\*\s*(.*)", line)
        if m:
            level, text = m.group(1), m.group(2)
            if level == "1":
                continue
            if level == "2":
                cur = {"h2": text, "items": []}
                sections.append(cur)
                target = cur["items"]
            else:
                card = []
                cur["items"].append(("h3", text, card))
                target = card
            continue
        dest = target if target is not None else intro
        if line.startswith("Button:"):
            dest.append(("btn", line[7:].strip()))
        elif re.match(r"^\[[^\]]+\]$", line) and not line.lower().startswith("[confirm"):
            dest.append(("note", line[1:-1]))
        elif re.match(r"^\*\*[^*]+\?\*\*$", line):
            qa = []
            cur["items"].append(("q", line.strip("*"), qa))
            target = qa
        else:
            dest.append(("p", line))
    return intro, sections


def render_items(items):
    out = []
    for it in items:
        if it[0] == "p":
            out.append("<p>%s</p>" % inline(it[1]))
        elif it[0] == "ul":
            out.append('<ul class="bs-list">%s</ul>' % "".join("<li>%s</li>" % inline(x) for x in it[1]))
        elif it[0] == "btn":
            out.append('<p><a class="bs-btn" href="%s">%s</a></p>' % (CTA_URL, inline(it[1])))
    return "".join(out)


def build(page, results, nav):
    f = page["fields"]
    slug = page["slug"]
    intro, sections = parse(page["body"])
    label = dict(nav)[slug]
    parts = ['<div id="bem-spoke"><style>%s</style>' % re.sub(r"\s*\n\s*", "", CSS)]

    # hero
    hero_btn = next((i[1] for i in intro if i[0] == "btn"), "Get a Free Marketing Audit")
    parts.append(
        '<div class="bs-hero"><div class="bs-wrap"><div class="bs-crumb">'
        '<a href="/who-we-help/home-services/">Home Services</a> &rsaquo; '
        '<a href="/who-we-help/home-services/markets/hvac/">HVAC Marketing</a> &rsaquo; %s</div>'
        '<div class="bs-eyebrow">HVAC Marketing</div><h1>%s</h1>%s'
        '<p><a class="bs-btn" href="%s">%s</a></p></div></div>'
        % (html.escape(label), inline(f["H1"]), "".join("<p>%s</p>" % inline(i[1]) for i in intro if i[0] == "p"), CTA_URL, inline(hero_btn))
    )

    # cluster nav
    links = []
    for s, name in nav:
        url = "/who-we-help/home-services/markets/hvac/" + (s + "/" if s else "")
        links.append("<span>%s</span>" % name if s == slug else '<a href="%s">%s</a>' % (url, name))
    parts.append('<div class="bs-nav"><div class="bs-wrap">%s</div></div>' % "".join(links))

    faqs = []
    alt = False
    for idx, sec in enumerate(sections):
        items = sec["items"]
        last = idx == len(sections) - 1
        if last and any(i[0] == "btn" for i in items):
            btn = next(i[1] for i in items if i[0] == "btn")
            parts.append(
                '<div class="bs-cta"><div class="bs-wrap"><h2>%s</h2>%s<p><a class="bs-btn" href="%s">%s</a></p></div></div>'
                % (inline(sec["h2"]), "".join("<p>%s</p>" % inline(i[1]) for i in items if i[0] == "p"), CTA_URL, inline(btn))
            )
            continue
        cards = [i for i in items if i[0] == "h3"]
        qas = [i for i in items if i[0] == "q"]
        notes = [i for i in items if i[0] == "note"]
        lead = [i for i in items if i[0] in ("p", "ul", "btn")]
        wide = bool(cards) or any("results section" in n[1].lower() for n in notes)
        inner = "<h2>%s</h2>%s" % (inline(sec["h2"]), render_items(lead))
        if cards:
            inner += '<div class="bs-grid">%s</div>' % "".join(
                '<div class="bs-card"><h3>%s</h3>%s</div>' % (inline(c[1]), render_items(c[2])) for c in cards
            )
        for n in notes:
            if "results section" in n[1].lower():
                order = sorted(results, key=lambda r: 0 if r[0].split()[0].lower() in n[1].lower() else 1)
                inner += '<div class="bs-results">%s</div>' % "".join(
                    '<div class="bs-result"><div class="bs-client">%s</div><p>%s</p><div class="bs-more"><a href="%s">Read the case study</a></div></div>'
                    % (html.escape(r[0]), html.escape(r[1]), r[2]) for r in order
                )
            elif "cluster nav" not in n[1].lower():
                inner += '<p class="bs-note">BUILD NOTE: %s</p>' % inline(n[1])
        if qas:
            rows = []
            for q in qas:
                ans = [i[1] for i in q[2] if i[0] == "p"]
                rows.append('<div class="bs-q"><h3>%s</h3>%s</div>' % (inline(q[1]), "".join("<p>%s</p>" % inline(a) for a in ans)))
                text = " ".join(plain(a) for a in ans)
                if "[confirm" not in text.lower():
                    faqs.append((q[1], text))
            inner += '<div class="bs-faq">%s</div>' % "".join(rows)
        parts.append(
            '<div class="bs-sec%s"><div class="bs-wrap%s">%s</div></div>'
            % (" bs-alt" if alt else "", "" if wide else " bs-narrow", inner)
        )
        alt = not alt

    url = BASE + f["Proposed URL"]
    graph = [{
        "@type": "Service",
        "name": f["Title"].split(" | ")[0],
        "serviceType": "%s for HVAC contractors" % label,
        "provider": {"@id": BASE + "/#organization"},
        "areaServed": "United States",
        "audience": {"@type": "BusinessAudience", "audienceType": "HVAC contractors"},
        "url": url,
    }]
    if faqs:
        graph.append({
            "@type": "FAQPage",
            "@id": url + "#faq",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs],
        })
    parts.append('<div class="bs-data"><script type="application/ld+json">%s</script></div></div>' % json.dumps({"@context": "https://schema.org", "@graph": graph}, separators=(",", ":")))
    out = "".join(parts)
    assert "\n" not in out
    return out


def main(src_path, out_dir):
    src = open(src_path).read()
    shared = src.split("## Shared components", 1)[1].split("# Page 1.", 1)[0]
    results = table_rows(shared.split("**Testimonials**", 1)[0])
    nav = [("", "HVAC Marketing"), ("seo", "SEO"), ("google-ads", "Google Ads"), ("local-services-ads", "Local Services Ads"),
           ("website-design", "Website Design"), ("ai-search", "AI Search")]
    for pg in re.split(r"\n# Page \d+\. ", src)[1:]:
        name = pg.split("\n", 1)[0]
        if "(new)" not in name:
            continue
        fields = dict((m.group(1).strip(), m.group(2).strip().replace("\\|", "|")) for m in re.finditer(r"^\| ([^|]+?) \| (.+) \|$", pg, re.M))
        slug = fields["Proposed URL"].rstrip("/").split("/")[-1]
        body = pg.split("## Copy", 1)[1].split("## Links out", 1)[0]
        page = {"fields": fields, "slug": slug, "body": body}
        out = build(page, results, nav)
        open("%s/%s.html" % (out_dir, slug), "w").write(out)
        json.dump({"slug": slug, "h1": fields["H1"], "title": fields["Title"], "description": fields["Description"],
                   "keyword": fields.get("Primary keyword", "")}, open("%s/%s.json" % (out_dir, slug), "w"))
        print(slug, len(out), "confirm flags:", out.count("bs-confirm\">"), "build notes:", out.count("bs-note\">"))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
