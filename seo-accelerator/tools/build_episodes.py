#!/usr/bin/env python3
"""Build podcast episode pages from 44-episode-pages.json.

Usage: python3 build_episodes.py <seo-accelerator dir> <out_dir>
Writes <slug>.html (one line) and <slug>.json (title, description, url) per episode.
Upload dates come from <out_dir>/../eps.json if present (YouTube feed), else are left out.
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pages import CSS as PAGE_CSS  # noqa: E402

BASE = "https://bemarketing.com"
CSS = PAGE_CSS + """
#bem-spoke .bs-hero.ep .bs-wrap{display:block}
#bem-spoke .ep-video{position:relative;width:100%;max-width:960px;margin:0 auto;aspect-ratio:16/9;background:#000;border-radius:10px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.25)}
#bem-spoke .ep-video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
#bem-spoke .ep-player{background:#161616;padding:0 20px 56px}
#bem-spoke .ep-meta{font-size:15px;color:rgba(255,255,255,.75);margin-top:14px}
#bem-spoke .ep-quote{border-left:5px solid #febf3b;background:#fff;margin:0 0 22px;padding:20px 24px;border-radius:0 8px 8px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
#bem-spoke .ep-quote p{font-size:20px;line-height:1.5;font-weight:600;color:#161616;margin:0 0 8px}
#bem-spoke .ep-quote cite{font-size:15px;font-style:normal;color:#6b7280}
#bem-spoke .ep-take h3{margin-top:26px}
"""


def e(t):
    return html.escape(t, quote=True)


def build(ep, dates, tx=None):
    tx = tx or {}
    url = "%s/beline-podcast/%s/" % (BASE, ep["slug"])
    vid = ep["id"]
    hot = ep["show"] == "Hot Honey"
    date = dates.get(vid, {}).get("date", "")
    p = ['<div id="bem-spoke"><style>' + re.sub(r"\s*\n\s*", "", CSS) + "</style>"]
    p.append('<div class="bs-hero ep"><div class="bs-wrap"><div class="bs-crumb"><a href="/beline-podcast/">beLine Podcast</a> &rsaquo; Episode</div>'
             '<div class="bs-eyebrow">' + e(ep["show"]) + "</div><h1>" + e(ep["h1"]) + "</h1><p>" + e(ep["intro"]) + "</p>"
             '<div class="ep-meta">' + ("With: " if ep.get("team") else "Guest: ") + e(ep["guest"]) + "</div></div></div>")
    p.append('<div class="ep-player"><div class="ep-video"><iframe src="https://www.youtube.com/embed/' + vid + '?rel=0" title="' + e(ep["h1"])
             + '" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div></div>')
    p.append('<div class="bs-sec"><div class="bs-wrap bs-narrow"><h2>About this episode</h2>' + "".join("<p>" + e(s) + "</p>" for s in ep["summary"]) + "</div></div>")
    alt = True
    if tx.get("takeaways"):
        p.append('<div class="bs-sec bs-alt"><div class="bs-wrap bs-narrow ep-take"><h2>Key takeaways</h2>'
                 + "".join("<h3>" + e(t["h"]) + "</h3><p>" + e(t["p"]) + "</p>" for t in tx["takeaways"]) + "</div></div>")
        alt = False
    if tx.get("quotes"):
        p.append('<div class="bs-sec' + (" bs-alt" if alt else "") + '"><div class="bs-wrap bs-narrow"><h2>In their words</h2>'
                 + "".join('<blockquote class="ep-quote"><p>&ldquo;' + e(q["q"]) + '&rdquo;</p><cite>' + e(q["who"]) + "</cite></blockquote>" for q in tx["quotes"]) + "</div></div>")
        alt = not alt
    if ep["learn"]:
        p.append('<div class="bs-sec' + (" bs-alt" if alt else "") + '"><div class="bs-wrap bs-narrow"><h2>What this episode covers</h2><ul>' + "".join("<li>" + e(s) + "</li>" for s in ep["learn"]) + "</ul></div></div>")
        alt = not alt
    guest = "<p>" + e(tx["background"]) + "</p>" if tx.get("background") else "<p>" + e(ep["guest"]) + ".</p>"
    if ep["site"]:
        guest += '<p><a href="' + e(ep["site"]) + '" target="_blank" rel="noopener">Visit ' + e(ep["company"]) + "</a></p>"
    p.append('<div class="bs-sec' + (" bs-alt" if alt else "") + '"><div class="bs-wrap bs-narrow"><h2>' + ("Who you are hearing from" if ep.get("team") else "About the guest") + "</h2>" + guest + "</div></div>")
    alt = not alt
    if tx.get("faq"):
        p.append('<div class="bs-sec' + (" bs-alt" if alt else "") + '"><div class="bs-wrap bs-narrow"><h2>Questions this episode answers</h2><div class="bs-faq">'
                 + "".join('<div class="bs-q"><h3>' + e(q["q"]) + "</h3><p>" + e(q["a"]) + "</p></div>" for q in tx["faq"]) + "</div></div></div>")
        alt = not alt
    links = [("/beline-podcast/", "All beLine and Hot Honey episodes")] + [tuple(r) for r in ep["related"]]
    p.append('<div class="bs-sec' + (" bs-alt" if alt else "") + '"><div class="bs-wrap bs-narrow"><h2>Keep going</h2><ul>'
             + "".join('<li><a href="' + u + '">' + e(t) + "</a></li>" for u, t in links) + "</ul></div></div>")
    p.append('<div class="bs-cta"><div class="bs-wrap"><h2>Want to be a guest on The beLine?</h2><p>We talk with owners and operators in home services, healthcare and beyond.</p>'
             '<p><a class="bs-btn" href="/beline-podcast/#podcastform">Apply to Be a Guest</a></p></div></div>')
    video = {"@type": "VideoObject", "@id": url + "#video", "name": ep["h1"], "description": ep["desc"],
             "thumbnailUrl": "https://img.youtube.com/vi/" + vid + "/hqdefault.jpg",
             "embedUrl": "https://www.youtube.com/embed/" + vid, "contentUrl": "https://www.youtube.com/watch?v=" + vid,
             "publisher": {"@id": BASE + "/#organization"}}
    graph = [video]
    if date:
        video["uploadDate"] = date
    if not hot:
        epi = {"@type": "PodcastEpisode", "@id": url + "#episode", "name": ep["h1"], "url": url, "description": ep["desc"],
               "partOfSeries": {"@id": BASE + "/beline-podcast/#podcast"}, "video": {"@id": url + "#video"}}
        if date:
            epi["datePublished"] = date
        graph.append(epi)
    if tx.get("faq"):
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": q["q"], "acceptedAnswer": {"@type": "Answer", "text": q["a"]}} for q in tx["faq"]]})
    p.append('<div class="bs-data"><script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, separators=(",", ":")) + "</script></div></div>")
    out = "".join(p)
    assert "\n" not in out and "—" not in out
    title = ep["title"] + " | beMarketing"
    if len(title) > 60:
        title = ep["title"]
    return out, {"slug": ep["slug"], "title": title, "page_title": ep["h1"], "desc": ep["desc"], "url": url}


def main(src, out):
    data = json.load(open(os.path.join(src, "44-episode-pages.json")))
    dp = os.path.join(out, "..", "eps.json")
    dates = json.load(open(dp)) if os.path.exists(dp) else {}
    os.makedirs(out, exist_ok=True)
    for ep in data["episodes"]:
        tp = os.path.join(src, "episode-notes", ep.get("tx", "") + ".json")
        tx = json.load(open(tp)) if ep.get("tx") and os.path.exists(tp) else None
        h, meta = build(ep, dates, tx)
        meta["words"] = len(re.sub(r"<style.*?</style>|<script.*?</script>|<[^>]+>", " ", h, flags=re.S).split())
        open(os.path.join(out, ep["slug"] + ".html"), "w").write(h)
        json.dump(meta, open(os.path.join(out, ep["slug"] + ".json"), "w"))
        print(ep["slug"], meta["words"], "words", "tx" if tx else "NO TX", "date" if ep["id"] in dates else "NO DATE")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
