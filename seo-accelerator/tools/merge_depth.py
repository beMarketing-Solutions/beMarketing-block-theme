"""Insert the depth blocks from 33a/33b/33c into their source files.

Usage: python3 tools/merge_depth.py .   (safe to run again: a block already in the page is skipped)
"""
import os, re, sys

PRICING = """We publish our ranges. These are management fees for home service companies. Ad spend is separate and you control it.

| Service | Typical range |
|---|---|
| Local SEO | $1,000 to $3,000 per month |
| Google Ads management | $750 to $2,500 per month, ad spend not included |
| Website design | $5,000 to $15,000+, one time |
| Google Business Profile setup and optimization | $500 to $1,500, one time |
| Content and reputation management | $400 to $1,500 per month |
| Direct mail | $0.60 to $0.75 per piece, varies with volume, printing and postage |

Most home service businesses invest between $1,500 and $10,000+ per month in total. See the full [pricing estimates](/how-we-help/pricing-estimates/)."""

TARGETS = {
    "Home Services hub": "04b-home-services-hub-copy.md",
    "HVAC Marketing pillar": "05-hvac-cluster.md",
    "Plumbing Marketing pillar": "08-plumbing-cluster.md",
    "Roofing Marketing pillar": "09-roofing-cluster.md",
    "Electrical Contractor Marketing pillar": "10-electrical-cluster.md",
}


def blocks(root):
    out = {}
    for f in ("33a-depth-additions-core-trades.md", "33b-depth-additions-more-trades.md", "33c-depth-additions-hub.md", "33d-depth-additions-choosing-and-terms.md"):
        parts = re.split(r"^@@ (.+?) @@ (sections|faqs|more)\s*$", open(os.path.join(root, f)).read(), flags=re.M)
        for i in range(1, len(parts), 3):
            out.setdefault(parts[i], {})[parts[i + 1]] = parts[i + 2].strip().replace("{{PRICING}}", PRICING)
    return out


def main(root):
    for name, b in blocks(root).items():
        fname = TARGETS.get(name, "25-home-services-more-trades.md")
        path = os.path.join(root, fname)
        src = open(path).read()
        pages = re.split(r"(?m)^(?=# )", src)
        hit = [i for i, p in enumerate(pages) if p.startswith("# ") and name in p.split("\n", 1)[0] and "## Copy" in p]
        assert len(hit) == 1, (name, fname, len(hit))
        pg = pages[hit[0]]
        head, copy = pg.split("## Copy", 1)
        m = re.search(r"\n## ", copy)
        body, tail = (copy[:m.start()], copy[m.start():]) if m else (copy, "")
        for kind in ("sections", "more", "faqs"):
            if kind not in b or b[kind].split("\n", 1)[0] in body:
                continue
            h2s = list(re.finditer(r"(?m)^\*\*H2:\*\* .*$", body))
            faq = [h for h in h2s if "FAQ" in h.group(0)][-1]
            last = h2s[-1]
            assert faq.start() < last.start(), name
            at = last.start() if kind == "faqs" else faq.start()
            body = body[:at].rstrip() + "\n\n" + b[kind] + "\n\n" + body[at:]
            print("merged", kind, name, "->", fname)
        pages[hit[0]] = head + "## Copy" + body + tail
        open(path, "w").write("".join(pages))


if __name__ == "__main__":
    main(sys.argv[1])
