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
FORM = '[gravityform id="44" title="false" description="false" ajax="true" field_values="svc=%s"]'
HS = "/who-we-help/home-services/"
MID = ["Want to see what this would look like for your business?", "Not sure where your leads are getting lost? We will show you.", "Ready to talk about your numbers?"]

CSS = BASE_CSS + """
#bem-spoke ol.bs-steps{list-style:none;counter-reset:s;margin:8px 0 20px;padding:0}
#bem-spoke ol.bs-steps li{counter-increment:s;position:relative;padding:0 0 0 46px;margin:0 0 16px}
#bem-spoke ol.bs-steps li:before{content:counter(s);position:absolute;left:0;top:0;width:32px;height:32px;border-radius:50%;background:#febf3b;color:#161616;font-weight:700;font-size:15px;display:flex;align-items:center;justify-content:center}
#bem-spoke .bs-mid{background:#febf3b;padding:24px 0}
#bem-spoke .bs-mid .bs-wrap{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px 28px}
#bem-spoke .bs-mid .bs-midtext{font-size:21px;font-weight:800;color:#161616;line-height:1.3;margin:0}
#bem-spoke .bs-mid .bs-midact{display:flex;flex-wrap:wrap;align-items:center;gap:12px 22px}
#bem-spoke .bs-mid .bs-btn{background:#161616;color:#fff!important;margin-top:0;padding:13px 26px}
#bem-spoke .bs-mid .bs-call{font-size:17px;font-weight:700;color:#161616;text-decoration:underline}
@media(max-width:700px){#bem-spoke .bs-mid .bs-wrap{display:block;text-align:center}#bem-spoke .bs-mid .bs-midact{display:block;margin-top:12px}#bem-spoke .bs-mid .bs-call{display:block;margin-top:12px}}
#bem-spoke .bs-strip{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
#bem-spoke .bs-jump{display:none}@media(max-width:900px){#bem-spoke .bs-jump{display:block;text-align:center;margin:18px 0 6px}}
#bem-spoke .bs-strip div{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.3);border-radius:6px;padding:8px 14px;font-size:14px;font-weight:600;color:#fff}
#bem-spoke .bs-tablewrap{overflow-x:auto;margin:8px 0 20px}
#bem-spoke .bs-badges{background:#161616;border-top:1px solid #2c2c2c;padding:24px 20px}
#bem-spoke .bs-badges .bs-wrap{display:flex;gap:18px 44px;align-items:center;justify-content:center;flex-wrap:wrap}
#bem-spoke .bs-badges img{height:40px;width:auto;max-width:none;filter:brightness(0) invert(1);opacity:.9;border-radius:0;box-shadow:none}
@media(max-width:700px){#bem-spoke .bs-badges{padding:18px 16px}#bem-spoke .bs-badges .bs-wrap{gap:14px 26px}#bem-spoke .bs-badges img{height:28px}}
#bem-spoke table.bs-table{width:100%;border-collapse:collapse;font-size:16px;background:#fff}
#bem-spoke table.bs-table th{background:#161616;color:#fff;text-align:left;padding:12px 14px;font-weight:700}
#bem-spoke table.bs-table td{padding:12px 14px;border-bottom:1px solid #e5e7eb}
#bem-spoke table.bs-table td:first-child{font-weight:600}
@media(max-width:700px){#bem-spoke table.bs-stack thead{display:none}
#bem-spoke table.bs-stack,#bem-spoke table.bs-stack tbody,#bem-spoke table.bs-stack tr,#bem-spoke table.bs-stack td{display:block;width:auto}
#bem-spoke table.bs-stack{background:transparent}
#bem-spoke table.bs-stack tr{background:#fff;border:1px solid #e5e7eb;border-top:4px solid #febf3b;margin:0 0 14px;padding:6px 0}
#bem-spoke table.bs-stack td{border:0;padding:8px 16px}
#bem-spoke table.bs-stack td:first-child{font-size:18px;font-weight:700;color:#161616}
#bem-spoke table.bs-stack td+td:before{content:attr(data-label);display:block;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#6b7280;margin-bottom:2px}}
#bem-spoke .bs-hero .bs-wrap{display:grid;grid-template-columns:minmax(0,1fr) 380px;gap:48px;align-items:start}
#bem-spoke .bs-form{background:#fff;border-radius:10px;padding:26px 24px 18px;box-shadow:0 10px 30px rgba(0,0,0,.25);border-top:6px solid #febf3b;scroll-margin-top:120px}
#bem-spoke .bs-formtitle{font-size:22px;font-weight:800;color:#161616;line-height:1.25;margin:0 0 4px}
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
#bem-spoke .bs-form .ginput_complex{display:grid;grid-template-columns:1fr 1fr;gap:10px}
#bem-spoke .bs-form .ginput_complex span{display:block;padding:0;margin:0;width:auto}
#bem-spoke .bs-form .ginput_complex label,#bem-spoke .bs-form legend.gfield_label{font-size:14px;font-weight:700;color:#1a1818}
#bem-spoke .bs-form fieldset{border:0;padding:0;margin:0}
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
        "nav": [("", "Plumbing Marketing"), ("seo", "SEO"), ("google-ads", "Google Ads"), ("local-services-ads", "Local Services Ads"), ("website-design", "Website Design"), ("ai-search", "AI Search")],
        "results": [],
    },
    "09-roofing-cluster.md": {
        "trade": "Roofing", "eyebrow": "Roofing Marketing", "audience": "Roofing contractors", "base": HS + "markets/roofers/", "key": "roofing",
        "nav": [("", "Roofing Marketing"), ("seo", "SEO"), ("google-ads", "Google Ads"), ("local-services-ads", "Local Services Ads"), ("website-design", "Website Design"), ("ai-search", "AI Search")],
        "results": [],
    },
    "10-electrical-cluster.md": {
        "trade": "Electrical", "eyebrow": "Electrical Marketing", "audience": "Electrical contractors", "base": HS + "markets/electricians/", "key": "electrical",
        "nav": [("", "Electrical Marketing"), ("seo", "SEO"), ("google-ads", "Google Ads"), ("local-services-ads", "Local Services Ads"), ("website-design", "Website Design"), ("ai-search", "AI Search")],
        "results": [],
    },
    "04b-home-services-hub-copy.md": {
        "trade": "Home Services", "eyebrow": "Home Services Marketing", "audience": "HVAC, plumbing, roofing and electrical contractors", "base": HS, "key": "hub",
        "nav": [("", "Home Services"), ("markets/hvac", "HVAC"), ("markets/plumbers", "Plumbing"), ("markets/roofers", "Roofing"), ("markets/electricians", "Electrical")],
        "results": [
            ("Frank's AC", "$56,292 revenue from $1,787 in Local Services Ads spend", "/case-studies/franks-ac-case-study/"),
            ("Connor Plumbing", "280 leads in a quarter, 21.71% search conversion rate", "/case-studies/connor-plumbing/"),
            ("Porter Family Exteriors", "Cost per conversion down 40%", "/case-studies/porter-family-exteriors-cutting-cost-per-conversion-by-40/"),
            ("Advanced Comfort Specialists", "512 leads from paid search and Local Services Ads", "/case-studies/advancedcomfortspecialists/"),
            ("Bachman's Roofing", "69,000+ tracked conversions over ten years", "/case-studies/bachmans-roofing-digital-growth/"),
            ("Unique Indoor Comfort", "Cooling page conversions from 14 to 140, July year over year", "/case-studies/unique-indoor-comfort/"),
        ],
    },
    "17-proof-and-resources-pages.md": {
        "trade": "beMarketing", "eyebrow": "beMarketing", "audience": "Business owners", "base": "/", "key": "site",
        "nav": [], "crumb": ("Home", "/"), "no_service": True, "more": ("/who-we-help/", "who we help"),
        "results": [
            ("Frank's AC", "$56,292 attributed revenue from $1,787 in Local Services Ads", "/case-studies/franks-ac-case-study/"),
            ("Connor Plumbing", "280 search leads in Q1 2026. Local Services leads at $37", "/case-studies/connor-plumbing/"),
            ("Porter Family Exteriors", "Cost per conversion down 40%", "/case-studies/porter-family-exteriors-cutting-cost-per-conversion-by-40/"),
            ("Raynor Services", "318 conversions at $51.14 each, Feb to May 2023", "/case-studies/raynor-services/"),
        ],
    },
    "18-healthcare-hub.md": {
        "trade": "Healthcare", "eyebrow": "Healthcare Marketing", "audience": "Medical, dental and behavioral health practices", "base": "/who-we-help/healthcare/", "key": "healthcare",
        "nav": [("", "Healthcare"), ("markets/healthcare-specialists", "Specialists"), ("markets/dentists", "Dentists"), ("markets/orthodontists", "Orthodontists"),
                ("markets/addiction-centers", "Addiction Centers"), ("markets/cardiologists", "Cardiologists")],
        "crumb": ("Who We Help", "/who-we-help/"), "more": ("/who-we-help/", "everyone we help"),
        "results": [
            ("Z Urology", "4,078 patient conversions at a $7.36 cost per lead over 11 months, across five clinics", "/case-studies/z-urology-scaling-paid-search-for-multi-location-urology-clinics/"),
            ("Guide to Wellness", "Weekly referrals from 10 to between 19 and 25, at about $53 per lead", "/case-studies/guide-to-wellness-casestudy-2/"),
            ("Orthodontic practice", "1,096 leads from paid social at about $51.33 each", "/case-studies/scaling-patient-volume-for-a-premier-orthodontic-practice/"),
            ("Hello Pediatrics", "Organic visits from 135 to 470 and conversions from 3 to 30, July 2023", "/case-studies/hello-pediatrics/"),
        ],
    },
    "19-healthcare-service-pages.md": {
        "trade": "Healthcare", "eyebrow": "Healthcare Marketing", "audience": "Medical, dental and behavioral health practices", "base": "/who-we-help/healthcare/services/", "key": "hcsvc",
        "nav": [], "only_new": True, "crumb": ("Healthcare", "/who-we-help/healthcare/"), "more": ("/who-we-help/healthcare/", "all healthcare marketing"),
        "results": [],
    },
    "20-orthodontist-dentist-market-pages.md": {
        "trade": "Healthcare", "eyebrow": "Healthcare Marketing", "audience": "Orthodontic and dental practices", "base": "/who-we-help/healthcare/markets/", "key": "hcmkt",
        "nav": [], "only_new": True, "crumb": ("Healthcare", "/who-we-help/healthcare/"), "more": ("/who-we-help/healthcare/", "all healthcare marketing"),
        "results": [],
    },
    "21-addiction-behavioral-health-page.md": {
        "trade": "Healthcare", "eyebrow": "Healthcare Marketing", "audience": "Addiction treatment and behavioral health centers", "base": "/who-we-help/healthcare/markets/", "key": "hcmkt",
        "nav": [], "only_new": True, "crumb": ("Healthcare", "/who-we-help/healthcare/"), "more": ("/who-we-help/healthcare/", "all healthcare marketing"),
        "results": [],
    },
    "25-home-services-more-trades.md": {
        "trade": "Home Services", "eyebrow": "Home Services Marketing", "audience": "Home services contractors", "base": HS + "markets/", "key": "hsmkt",
        "nav": [], "only_new": True, "results": [],
    },
    "26-home-services-more-services.md": {
        "trade": "Home Services", "eyebrow": "Home Services Marketing", "audience": "Home services contractors", "base": HS + "services/", "key": "services",
        "nav": [], "only_new": True, "results": [],
    },
    "32-home-services-remaining-services.md": {
        "trade": "Home Services", "eyebrow": "Home Services Marketing", "audience": "Home services contractors", "base": HS + "services/", "key": "services",
        "nav": [], "only_new": True, "results": [],
    },
    "31-home-services-reporting-and-technology-fold-in.md": {
        "trade": "Home Services", "eyebrow": "Home Services Marketing", "audience": "Home services contractors", "base": HS + "services/", "key": "services",
        "nav": [], "only_new": True, "results": [],
    },
    "28-healthcare-more-market-pages.md": {
        "trade": "Healthcare", "eyebrow": "Healthcare Marketing", "audience": "Medical, dental and behavioral health practices", "base": "/who-we-help/healthcare/markets/", "key": "hcmkt",
        "nav": [], "only_new": True, "crumb": ("Healthcare", "/who-we-help/healthcare/"), "more": ("/who-we-help/healthcare/", "all healthcare marketing"),
        "results": [],
    },
    "29-healthcare-more-services.md": {
        "trade": "Healthcare", "eyebrow": "Healthcare Marketing", "audience": "Medical, dental and behavioral health practices", "base": "/who-we-help/healthcare/services/", "key": "hcsvc",
        "nav": [], "only_new": True, "crumb": ("Healthcare", "/who-we-help/healthcare/"), "more": ("/who-we-help/healthcare/", "all healthcare marketing"),
        "results": [],
    },
    "30-healthcare-remaining-services.md": {
        "trade": "Healthcare", "eyebrow": "Healthcare Marketing", "audience": "Medical, dental and behavioral health practices", "base": "/who-we-help/healthcare/services/", "key": "hcsvc",
        "nav": [], "only_new": True, "crumb": ("Healthcare", "/who-we-help/healthcare/"), "more": ("/who-we-help/healthcare/", "all healthcare marketing"),
        "results": [],
    },
    "23-home-services-video-marketing.md": {
        "trade": "Home Services", "eyebrow": "Home Services Marketing", "audience": "Home services contractors", "base": HS + "services/", "key": "services",
        "nav": [], "only_new": True, "results": [],
    },
    "24-healthcare-video-marketing.md": {
        "trade": "Healthcare", "eyebrow": "Healthcare Marketing", "audience": "Medical, dental and behavioral health practices", "base": "/who-we-help/healthcare/services/", "key": "hcsvc",
        "nav": [], "only_new": True, "crumb": ("Healthcare", "/who-we-help/healthcare/"), "more": ("/who-we-help/healthcare/", "all healthcare marketing"),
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
    "35-b2b-hub.md": {
        "trade": "B2B", "eyebrow": "B2B Marketing", "audience": "Industrial and commercial service companies", "base": "/who-we-help/business-services/", "key": "b2b",
        "nav": [("", "B2B Marketing"), ("services/search-engine-optimization", "SEO"), ("services/pay-per-click", "Search Ads"),
                ("services/website-design-development", "Websites"), ("services/reporting-analytics", "Reporting")],
        "crumb": ("Who We Help", "/who-we-help/"), "more": ("/who-we-help/", "everyone we help"),
        "results": [
            ("Med-Tex Services", "Organic search leads up 599% over 26 months of SEO", "/case-studies/med-tex-services-case-study/"),
            ("CCI Consulting", "Organic users up 93.5%. Service page conversions from 10 to 24", "/case-studies/cci-consulting/"),
        ],
    },
    "36-hospitality-hub.md": {
        "trade": "Hospitality", "eyebrow": "Hospitality Marketing", "audience": "Restaurant groups, bars and hospitality brands", "base": "/who-we-help/hospitality/", "key": "hospitality",
        "nav": [("", "Hospitality"), ("markets/restaurants-bars", "Restaurants and Bars"), ("markets/caterers", "Caterers"),
                ("markets/hotels", "Hotels"), ("markets/casinos", "Casinos")],
        "crumb": ("Who We Help", "/who-we-help/"), "more": ("/who-we-help/", "everyone we help"),
        "results": [
            ("Chickie's & Pete's", "Website rebuilt with geolocation and a location system for 35+ locations", "/case-studies/chickies-petes/"),
            ("Snap Custom Pizza", "Reach and video views up 52.9% while posting 45% less. Engagement rate from 2% to 3.3%", "/case-studies/snap-custom-pizza/"),
            ("Trinity Flavors", "Organic users up 159% and new users up 191%, Q2 2021", "/case-studies/trinity-flavors/"),
        ],
    },
    "37-sports-hub.md": {
        "trade": "Sports", "eyebrow": "Sports Marketing", "audience": "Youth sports clubs, leagues, facilities and sports associations", "base": "/who-we-help/sports/", "key": "sports",
        "nav": [],
        "crumb": ("Who We Help", "/who-we-help/"), "more": ("/who-we-help/", "everyone we help"),
        "results": [
            ("MLB Clubhouse Managers Association", "Instagram followers from 164 to 1,014, up 518%. Views up 886% to 225,000", "/case-studies/mlbcma/"),
            ("FC Delco", "90 posts audited across Instagram and Facebook. Top post: 670 engagements and about 8,850 views", "/case-studies/fc-delco-case-study/"),
        ],
    },
    "38-b2b-market-pages.md": {
        "trade": "B2B", "eyebrow": "B2B Marketing", "audience": "Industrial and commercial service companies", "base": "/who-we-help/business-services/markets/", "key": "b2bmkt",
        "nav": [], "only_new": True, "crumb": ("B2B Marketing", "/who-we-help/business-services/"), "more": ("/who-we-help/business-services/", "all B2B marketing"),
        "results": [
            ("Med-Tex Services", "Organic search leads up 599% over 26 months of SEO", "/case-studies/med-tex-services-case-study/"),
            ("CCI Consulting", "Organic users up 93.5%. Service page conversions from 10 to 24", "/case-studies/cci-consulting/"),
        ],
    },
    "39-hospitality-restaurants-bars.md": {
        "trade": "Hospitality", "eyebrow": "Hospitality Marketing", "audience": "Restaurants and bars", "base": "/who-we-help/hospitality/markets/", "key": "hospmkt",
        "nav": [], "only_new": True, "crumb": ("Hospitality", "/who-we-help/hospitality/"), "more": ("/who-we-help/hospitality/", "all hospitality marketing"),
        "results": [
            ("Chickie's & Pete's", "Website rebuilt with geolocation and a location system for 35+ locations", "/case-studies/chickies-petes/"),
            ("Snap Custom Pizza", "Reach and video views up 52.9% while posting 45% less. Engagement rate from 2% to 3.3%", "/case-studies/snap-custom-pizza/"),
        ],
    },
    "40-sports-pages.md": {
        "trade": "Sports", "eyebrow": "Sports Marketing", "audience": "Youth sports clubs, leagues and sports facilities", "base": "/who-we-help/sports/", "key": "sportsmkt",
        "nav": [], "only_new": True, "crumb": ("Sports", "/who-we-help/sports/"), "more": ("/who-we-help/sports/", "all sports marketing"),
        "results": [
            ("FC Delco", "90 posts audited across Instagram and Facebook. Top post: 670 engagements and about 8,850 views", "/case-studies/fc-delco-case-study/"),
            ("MLB Clubhouse Managers Association", "Instagram followers from 164 to 1,014, up 518%. Views up 886% to 225,000", "/case-studies/mlbcma/"),
        ],
    },
}

# Search wording per page: eyebrow, title override, H1 override, form service tag, About paragraph, agency FAQ (question, answer).
# Title and H1 overrides replace the rows in the cluster files. About and FAQ copy is unique per page.
KW = {
    'b2bmkt-facilities-management': {"eyebrow": 'Facilities Management Marketing Agency', "title": None, "h1": None, "svc": 'B2B: Facilities management',
        "about": 'beMarketing is a full-service B2B marketing agency based in Plymouth Meeting, Pennsylvania. Since 2010 one team has handled strategy, SEO, search and LinkedIn advertising, websites, creative and media for companies that sell to multi-site operators, so coverage, services and proof are presented the way a facilities buyer checks them.',
        "faq": ('What should a facilities management company ask a marketing agency?', 'Ask how they keep residential traffic out, how they separate customer, vendor and job inquiries in reporting, and whether they have built coverage and service pages for a multi-region company before.')},
    'b2bmkt-industrial-distributors': {"eyebrow": 'Industrial Distributor Marketing Agency', "title": None, "h1": None, "svc": 'B2B: Industrial distributors',
        "about": "beMarketing is a full-service B2B marketing agency based in Plymouth Meeting, Pennsylvania. Since 2010 one team has handled strategy, SEO, search and LinkedIn advertising, websites, creative and media for distributors and manufacturers' reps, so every line, application and branch can be found by the buyers in your territory.",
        "faq": ('What should a distributor ask a marketing agency?', 'Ask how they would build pages for your lines without copying manufacturer text, how they keep ads inside your territory, and how quote, parts and service requests are tracked separately.')},
    'b2bmkt-logistics-packaging': {"eyebrow": 'Contract Packaging and Logistics Marketing Agency', "title": None, "h1": None, "svc": 'B2B: Logistics and packaging',
        "about": 'beMarketing is a full-service B2B marketing agency based in Plymouth Meeting, Pennsylvania. Since 2010 one team has handled strategy, SEO, search and LinkedIn advertising, websites, creative and media for contract packagers, fulfillment and logistics companies, so each capability and certification can be found by the brands looking for it.',
        "faq": ('What should a contract packager ask a marketing agency?', 'Ask how they would turn your capability list into pages that rank, how they filter consumer and job-seeker traffic, and whether they can shoot your facility themselves.')},
    'hospmkt-restaurants-bars': {"eyebrow": 'Restaurant and Bar Marketing Agency', "title": None, "h1": None, "svc": 'Hospitality: Restaurants and bars',
        "about": 'beMarketing is a full-service restaurant marketing agency based in Plymouth Meeting, Pennsylvania. Since 2010 one team has handled social content, local search, websites, creative and media for restaurants and bars, from single neighborhood locations to groups with dozens of addresses.',
        "faq": ('What should a restaurant ask a marketing agency?', 'Ask whether they shoot content in your restaurant or use stock, how they decide what to post, who replies to reviews, and what they report each month besides likes.')},
    'sportsmkt-youth-sports-marketing': {"eyebrow": 'Youth Sports Marketing Agency', "title": None, "h1": None, "svc": 'Sports: Youth sports',
        "about": 'beMarketing is a full-service marketing agency based in Plymouth Meeting, Pennsylvania, founded in 2010 by a former Philadelphia 76ers marketer. One team handles social content, registration campaigns, websites, creative and video for youth clubs, academies and leagues.',
        "faq": ('What should a youth sports club ask a marketing agency?', 'Ask how they decide what to post, how they handle media consent for minors, whether they can work with volunteers, and what a sponsor report looks like.')},
    'sportsmkt-sports-facility-marketing': {"eyebrow": 'Sports Facility Marketing Agency', "title": None, "h1": None, "svc": 'Sports: Facilities',
        "about": 'beMarketing is a full-service marketing agency based in Plymouth Meeting, Pennsylvania, founded in 2010 by a former Philadelphia 76ers marketer. One team handles local search, paid campaigns, websites, creative and video for sports complexes, fieldhouses and training centers.',
        "faq": ('What should a sports facility ask a marketing agency?', 'Ask how they would market each revenue line separately, how campaigns connect to your booking software, and how they plan to fill off-peak hours.')},
    "b2b-pillar": {"eyebrow": "B2B Marketing Agency for Industrial and Commercial Companies", "title": None, "h1": None, "svc": "B2B: Full marketing review",
        "about": 'beMarketing is a full-service B2B marketing agency based in Plymouth Meeting, Pennsylvania. Since 2010 one team has handled strategy, SEO, search and LinkedIn advertising, websites, creative and media, so an industrial or commercial service company gets one plan and one report instead of a vendor for each channel.',
        "faq": ('What does a B2B marketing agency do?', 'It makes sure the people who buy from companies like yours can find you, trust you and reach you: search visibility for the terms buyers use, advertising aimed at the right titles and companies, a website built around proof, and tracking that follows a lead through to a quote and a won job.')},
    "hospitality-pillar": {"eyebrow": "Restaurant and Hospitality Marketing Agency", "title": None, "h1": None, "svc": "Hospitality: Full marketing review",
        "about": 'beMarketing is a full-service restaurant and hospitality marketing agency based in Plymouth Meeting, Pennsylvania. Since 2010 one team has handled strategy, social content, local search, websites, creative and media, so a restaurant group gets one brand plan with local attention for every location.',
        "faq": ('What does a restaurant marketing agency do?', 'It keeps a restaurant in front of nearby guests and gives them a reason to come in: social content, Google listings and reviews for every location, a website that leads to an order or a table, paid campaigns around each address, and reporting by location.')},
    "sports-pillar": {"eyebrow": "Sports Marketing Agency for Clubs, Leagues and Associations", "title": None, "h1": None, "svc": "Sports: Full marketing review",
        "about": 'beMarketing is a full-service marketing agency based in Plymouth Meeting, Pennsylvania, founded in 2010 by a former Philadelphia 76ers marketer. One team handles strategy, social content, advertising, websites, creative and video for sports organizations, from youth clubs to professional associations.',
        "faq": ('What does a sports marketing agency do for a club or league?', 'It builds the audience and fills the programs: a content plan based on what your followers respond to, campaigns timed to tryouts and registration, a website families can use, and reporting that shows sponsors what they received.')},
    "hub-pillar": {"eyebrow": "Home Services Marketing Agency for Contractors", "title": None, "h1": None, "svc": "Home Services: Full marketing review",
        "about": 'beMarketing is a home services marketing agency and contractor marketing agency based in Plymouth Meeting, Pennsylvania. Since 2010 one team has handled strategy, SEO, Google Ads, Local Services Ads, websites, creative and media for HVAC, plumbing, roofing and electrical companies, so the plan matches the work the business can actually take on.',
        "faq": ('What does a home services marketing agency do?', 'It plans and runs the marketing that brings a contractor calls and booked jobs: search and Google Maps visibility, Google Ads and Local Services Ads, the website, social and creative, and the tracking that shows which of those produced revenue. A good one also knows how seasons, capacity and ticket size change the plan.')},
    "site-testimonials": {"eyebrow": "Client Testimonials", "title": None, "h1": None, "svc": "Testimonials page", "about": 'beMarketing is a full-service marketing agency in Plymouth Meeting, Pennsylvania. Since 2010 one team has handled strategy, digital, media and creative for home services, healthcare and B2B companies.', "faq": ("", "")},
    "site-awards": {"eyebrow": "Awards and Recognition", "title": None, "h1": None, "svc": "Awards page", "about": 'beMarketing is a full-service marketing agency in Plymouth Meeting, Pennsylvania. Since 2010 one team has handled strategy, digital, media and creative for home services, healthcare and B2B companies.', "faq": ("", "")},
    "site-resources": {"eyebrow": "Resources", "title": None, "h1": None, "svc": "Resources page", "about": 'beMarketing is a full-service marketing agency in Plymouth Meeting, Pennsylvania. Since 2010 one team has handled strategy, digital, media and creative for home services, healthcare and B2B companies.', "faq": ("", "")},
    "healthcare-pillar": {"eyebrow": "Healthcare Marketing Agency", "title": None, "h1": None, "svc": "Healthcare: Full marketing review",
        "about": 'beMarketing is a full-service healthcare marketing agency based in Plymouth Meeting, Pennsylvania. Since 2010 one team has handled strategy, paid search, SEO, social, websites, creative and media, so a practice gets one plan across every location instead of a vendor for each channel.',
        "faq": ('What does a healthcare marketing agency do?', 'It plans and runs the marketing that brings a practice new patients: search ads, local search and SEO, the website, social and creative, and the tracking that shows which of those produced patient leads. A good one also knows the advertising and privacy rules that apply to healthcare.')},
    "hcsvc-pay-per-click": {"eyebrow": "Healthcare PPC Agency", "title": None, "h1": None, "svc": "Healthcare: Google Ads",
        "about": 'beMarketing runs Google Ads for healthcare practices as part of a full-service healthcare marketing agency. The same team handles SEO, websites, social and creative, so campaigns, landing pages and tracking are planned together and reported by location.',
        "faq": ('What should I ask a healthcare PPC agency before hiring one?', 'Ask how they structure campaigns for more than one location, how they handle Google healthcare ad policies and disapprovals, how they track calls and forms back to campaigns, and whether they can show a named healthcare result with cost per lead.')},
    "hcsvc-search-engine-optimization": {"eyebrow": "Healthcare SEO Agency", "title": None, "h1": None, "svc": "Healthcare: SEO",
        "about": 'beMarketing is a healthcare SEO agency inside a full-service healthcare marketing company. SEO sits with the same team that runs your ads and builds your website, so condition pages, location pages and Google Business Profiles all support the same services and offices.',
        "faq": ('What should a healthcare SEO agency report on?', 'Organic visits, calls and appointment requests from search and from Google Maps, split by location and by service where tracking allows. Rankings are a supporting number. If the report stops at rankings, you cannot tell whether the work is producing patients.')},
    'plumbing-seo': {"eyebrow": 'Plumbing SEO Agency', "title": None, "h1": None, "svc": 'Plumbing: SEO',
        "about": 'beMarketing is a plumbing SEO agency inside a full-service home services marketing company. The same team runs your ads and builds your website, so service pages, town pages and your Google Business Profile all push toward the same jobs.',
        "faq": ('What should a plumbing SEO company report on?', 'Calls, forms and booked jobs from organic search and Google Maps, by service and town where tracking allows. If the report stops at rankings, you cannot tell whether the work paid for itself.')},
    'plumbing-website-design': {"eyebrow": 'Plumbing Website Design Company', "title": None, "h1": None, "svc": 'Plumbing: Website design',
        "about": 'beMarketing designs and builds plumbing websites as part of a full-service home services marketing company. The people who run your SEO and ads plan the site with the designers, so it is built to rank and to convert from launch.',
        "faq": ('What should I ask a plumbing web design company before hiring one?', 'Ask who owns the site, how old URLs will be redirected, how calls and forms are tracked, and whether the same team will handle SEO after launch. A site handed over with no plan for traffic is half a job.')},
    'plumbing-ai-search': {"eyebrow": 'AI Search Agency for Plumbers', "title": None, "h1": None, "svc": 'Plumbing: AI search',
        "about": 'beMarketing tests how AI assistants answer plumbing questions in your market and does the SEO, review and listing work that gets a plumbing company named. It is run by the same team that handles your search and ads.',
        "faq": ('Is AI search optimization worth it for a plumbing company yet?', 'If your SEO, reviews and listings are already solid, yes, because the extra work is small. If they are not, fix those first. They are what assistants read.')},
    'roofing-local-services-ads': {"eyebrow": 'Roofing Local Services Ads Agency', "title": None, "h1": None, "svc": 'Roofing: Local Services Ads',
        "about": 'beMarketing manages Local Services Ads for roofing companies as part of a full-service home services marketing company. Job types, service area, budget, reviews and disputes are handled by the team that also runs your Google Ads.',
        "faq": ('How is Local Services Ads different from Google Ads for a roofer?', 'Local Services Ads charge per lead and show a badge and reviews at the very top. Google Ads charges per click and lets you control keywords, ad copy and landing pages. Most roofers do best running both.')},
    'roofing-ai-search': {"eyebrow": 'AI Search Agency for Roofers', "title": None, "h1": None, "svc": 'Roofing: AI search',
        "about": 'beMarketing tests how AI assistants answer roofing questions in your market and does the content, review and listing work that gets a roofing company named, on top of the SEO program run by the same team.',
        "faq": ('Is AI search optimization worth it for a roofer yet?', 'Roofing is a researched purchase, so the questions homeowners ask assistants are long and specific. A roofer with strong reviews and clear content has a real chance to be named. Without those, start with SEO.')},
    'electrical-seo': {"eyebrow": 'Electrician SEO Agency', "title": None, "h1": None, "svc": 'Electrical: SEO',
        "about": 'beMarketing is an electrician SEO agency inside a full-service home services marketing company. The same team runs your ads and builds your website, so job type pages, town pages and your Google Business Profile support the work you want most.',
        "faq": ('What should an electrician SEO company report on?', 'Calls, forms and booked jobs from organic search and Maps, split by job type where tracking allows. Rankings for panel upgrades or EV chargers are useful, but only next to the leads they produced.')},
    'electrical-local-services-ads': {"eyebrow": 'Electrician Local Services Ads Agency', "title": None, "h1": None, "svc": 'Electrical: Local Services Ads',
        "about": 'beMarketing manages Local Services Ads for electricians as part of a full-service home services marketing company. Verification, job types, service area, reviews and disputes are handled by the team that also runs your Google Ads.',
        "faq": ('Should an electrician run Local Services Ads or Google Ads?', 'Both if the budget allows. Local Services Ads usually bring the lowest cost calls. Google Ads lets you run a separate campaign for each high-value job type. Start with LSA if you have to pick one.')},
    'electrical-website-design': {"eyebrow": 'Electrician Website Design Company', "title": None, "h1": None, "svc": 'Electrical: Website design',
        "about": 'beMarketing designs and builds websites for electrical contractors as part of a full-service home services marketing company. SEO and ads people plan the site with the designers, so it is built to rank and convert from launch.',
        "faq": ('What should I ask an electrician web design company before hiring one?', 'Ask who owns the site, how old URLs will be redirected, how leads are tracked, and how residential and commercial visitors will be separated. Then ask who handles SEO after launch.')},
    'electrical-ai-search': {"eyebrow": 'AI Search Agency for Electricians', "title": None, "h1": None, "svc": 'Electrical: AI search',
        "about": 'beMarketing tests how AI assistants answer electrical questions in your market and does the content, review and listing work that gets an electrical contractor named, on top of SEO run by the same team.',
        "faq": ('Is AI search optimization worth it for an electrician yet?', 'For newer services like EV chargers and battery backup, few companies are established in the answers, so early work can count. It still depends on solid SEO, reviews and listings.')},
    'services-video-marketing': {"eyebrow": 'Home Services Video Marketing Agency', "title": None, "h1": None, "svc": 'Home Services: Video marketing',
        "about": 'beMarketing produces video for home services companies with an in-house team, inside a full-service contractor marketing agency. The people who run your ads and website plan the shot list, so every video has a place to work.',
        "faq": ('What should a contractor ask a video marketing company?', 'Ask where each video will be used, who owns the footage, how many versions you get from one shoot, and how results will be measured. A video with no plan for distribution is an expense, not marketing.')},
    'hcsvc-video-marketing': {"eyebrow": 'Healthcare Video Marketing Agency', "title": None, "h1": None, "svc": 'Healthcare: Video marketing',
        "about": 'beMarketing produces video for healthcare practices with an in-house team, inside a full-service healthcare marketing agency. Scripts are planned with the people who run your ads and website and reviewed by your providers.',
        "faq": ('What should a practice ask a healthcare video marketing agency?', 'Ask how patient consent is documented, who reviews clinical statements, how the videos fit platform health advertising rules, and who owns the footage.')},
    'hsmkt-restoration-businesses': {"eyebrow": 'Restoration Marketing Agency', "title": None, "h1": None, "svc": 'Restoration: Full marketing review',
        "about": 'beMarketing is a restoration marketing agency inside a full-service home services marketing company based in Plymouth Meeting, Pennsylvania. One team handles search, ads, websites, creative and media, so the plan matches how emergency and referral work really comes in.',
        "faq": ('What should a restoration company ask a marketing agency?', 'Ask how they keep expensive water damage clicks from being wasted, how calls are tracked to booked jobs, and what they do for referral partners. If the plan is only ads, half your lead sources are being ignored.')},
    'hsmkt-painters': {"eyebrow": 'Painting Contractor Marketing Agency', "title": None, "h1": None, "svc": 'Painting: Full marketing review',
        "about": 'beMarketing is a painting contractor marketing agency inside a full-service home services marketing company based in Plymouth Meeting, Pennsylvania. One team handles search, ads, websites, creative and media, so the plan matches your season and the kind of jobs you want.',
        "faq": ('What should a painting contractor ask a marketing agency?', 'Ask how they will use your project photos, how early they start before exterior season, and how they track estimate requests back to each channel.')},
    'hsmkt-pest-control': {"eyebrow": 'Pest Control Marketing Agency', "title": None, "h1": None, "svc": 'Pest Control: Full marketing review',
        "about": 'beMarketing is a pest control marketing agency inside a full-service home services marketing company based in Plymouth Meeting, Pennsylvania. One team handles search, ads, websites, creative and media, so the plan matches the season and the plan customers you want to keep.',
        "faq": ('What should a pest control company ask a marketing agency?', 'Ask how budgets move by season and pest, how they compete with national brands locally, and whether they report on plan sign-ups or only on leads.')},
    'hsmkt-landscapers': {"eyebrow": 'Landscaping Marketing Agency', "title": None, "h1": None, "svc": 'Landscaping: Full marketing review',
        "about": 'beMarketing is a landscaping and hardscaping marketing agency inside a full-service home services marketing company based in Plymouth Meeting, Pennsylvania. One team handles search, ads, websites, creative and media, so the plan matches both your maintenance routes and your project work.',
        "faq": ('What should a landscaper ask a marketing agency?', 'Ask how they separate maintenance marketing from design-build marketing, how they will show your finished projects, and when they start campaigns for spring.')},
    'hsmkt-movers': {"eyebrow": 'Moving Company Marketing Agency', "title": None, "h1": None, "svc": 'Movers: Full marketing review',
        "about": 'beMarketing is a moving company marketing agency inside a full-service home services marketing company based in Plymouth Meeting, Pennsylvania. One team handles search, ads, websites, creative and media, so the plan matches your peak season and the moves you want.',
        "faq": ('What should a moving company ask a marketing agency?', 'Ask how they will reduce your dependence on shared leads, how quote requests and calls are tracked, and how they prepare for summer.')},
    'hsmkt-tree-service': {"eyebrow": 'Tree Service Marketing Agency', "title": None, "h1": None, "svc": 'Tree Service: Full marketing review',
        "about": 'beMarketing is a tree service marketing agency inside a full-service home services marketing company based in Plymouth Meeting, Pennsylvania. One team handles search, ads, websites, creative and media, so the plan matches storm work, removals and the towns your crews cover.',
        "faq": ('What should a tree service ask a marketing agency?', 'Ask what their storm plan is, how they steer leads toward removals, and how they show your insurance and credentials online.')},
    'services-email-marketing': {"eyebrow": 'Home Services Email Marketing Agency', "title": None, "h1": None, "svc": 'Home Services: Email marketing',
        "about": 'beMarketing runs email and text marketing for home services companies inside a full-service contractor marketing agency. The same team runs your ads and website, so follow-up is planned with the campaigns that create the leads.',
        "faq": ('What should a contractor ask an email marketing agency?', 'Ask how it connects to your field service software, how text consent is handled, and whether results are reported as booked jobs or only as opens and clicks.')},
    'services-media-buying': {"eyebrow": 'Home Services Media Buying Agency', "title": None, "h1": None, "svc": 'Home Services: Media buying',
        "about": 'beMarketing plans and buys TV, streaming, radio, outdoor and mail for home services companies inside a full-service contractor marketing agency. Media is planned alongside your search campaigns and measured against calls and branded search.',
        "faq": ('What should a contractor ask a media buying agency?', 'Ask how each placement will be tracked, whether they audit what ran against what was bought, and whether they will tell you when your money belongs in search instead.')},
    'services-reputation-management': {"eyebrow": 'Home Services Reputation Management Agency', "title": None, "h1": None, "svc": 'Home Services: Reputation management',
        "about": 'beMarketing manages reviews and reputation for home services companies inside a full-service contractor marketing agency. Review requests, responses and monitoring are run by the team that also manages your local SEO and Local Services Ads.',
        "faq": ('What should a contractor ask a reputation management company?', 'Ask whether every customer gets a review request, whether they pay for or filter reviews, and who writes the responses. Filtering and paying both break platform rules and put your profile at risk.')},
    'services-digital-advertising': {"eyebrow": 'Home Services Digital Advertising', "title": None, "h1": None, "svc": 'Home Services: Digital advertising',
        "about": 'beMarketing plans and runs display, video, streaming and audio advertising for home services companies inside a full-service contractor marketing agency based in Plymouth Meeting, Pennsylvania. The same team runs your search campaigns, so every channel is in one plan and one report.',
        "faq": ('What should a contractor ask a digital advertising agency?', 'Ask how awareness campaigns are measured beyond impressions, whether targeting is by zip code, and whether search and Local Services Ads are already producing before money goes to display or streaming.')},
    'services-direct-mail': {"eyebrow": 'Home Services Direct Mail', "title": None, "h1": None, "svc": 'Home Services: Direct mail',
        "about": 'beMarketing plans, designs, prints and tracks direct mail for home services companies inside a full-service contractor marketing agency based in Plymouth Meeting, Pennsylvania. Mail is timed with your search, social and email campaigns in the same neighborhoods.',
        "faq": ('What should a contractor ask about direct mail?', 'Ask how the list is selected, whether every piece carries a tracking number or code, and how many times each home will be mailed. A single untracked mailing tells you nothing.')},
    'services-branding': {"eyebrow": 'Home Services Branding Agency', "title": None, "h1": None, "svc": 'Home Services: Branding',
        "about": 'beMarketing is a branding agency for home services companies inside a full-service contractor marketing agency based in Plymouth Meeting, Pennsylvania. The team that designs the brand also builds the website and runs the advertising, so the rollout is one plan.',
        "faq": ('What should a contractor ask a branding agency?', 'Ask whether they design for trucks and uniforms as well as screens, how a name change is handled on Google and listings, and what the brand guidelines will include.')},
    'services-reporting-analytics': {"eyebrow": 'Home Services Marketing Reporting', "title": None, "h1": None, "svc": 'Home Services: Reporting',
        "about": 'beMarketing sets up call tracking and marketing reporting for home services companies inside a full-service contractor marketing agency based in Plymouth Meeting, Pennsylvania. The team that reports the numbers is the team that runs the campaigns.',
        "faq": ('What should a contractor ask about marketing reporting?', 'Ask whether calls are tracked by channel, whether the report shows cost per lead instead of clicks, and whether leads can be compared with booked jobs in your field service software.')},
    'hcmkt-healthcare-specialists': {"eyebrow": 'Specialty Practice Marketing Agency', "title": None, "h1": None, "svc": 'Healthcare: Specialists',
        "about": 'beMarketing is a specialty practice marketing agency inside a full-service healthcare marketing company based in Plymouth Meeting, Pennsylvania. One team handles paid search, SEO, websites, social, video and media, so every clinic and service line has one plan and one report.',
        "faq": ('What should a specialty practice ask a marketing agency?', 'Ask how campaigns are split by location and condition, how tracking avoids passing patient information to ad platforms, and whether they can show a named specialty result with a cost per lead.')},
    'hcmkt-cardiologists': {"eyebrow": 'Cardiology Marketing Agency', "title": None, "h1": None, "svc": 'Healthcare: Cardiologists',
        "about": 'beMarketing is a cardiology marketing agency inside a full-service healthcare marketing company based in Plymouth Meeting, Pennsylvania. One team handles paid search, SEO, websites, social, video and media, so patient search and referring physician outreach are planned together.',
        "faq": ('What should a cardiology practice ask a marketing agency?', 'Ask how they support referrals as well as search, who reviews clinical content, and how they report by office. Cardiology patients often arrive by referral and still research the practice first.')},
    'hcmkt-orthopaedic-offices': {"eyebrow": 'Orthopedic Marketing Agency', "title": None, "h1": None, "svc": 'Healthcare: Orthopaedics',
        "about": 'beMarketing is a orthopaedic marketing agency inside a full-service healthcare marketing company based in Plymouth Meeting, Pennsylvania. One team handles paid search, SEO, websites, social, video and media, so each service line and office has its own budget and numbers.',
        "faq": ('What should an orthopaedic practice ask a marketing agency?', 'Ask how they separate service lines such as joint replacement, spine and sports medicine, how they market walk-in care, and what they report beyond clicks.')},
    'hcmkt-urgent-care': {"eyebrow": 'Urgent Care Marketing Agency', "title": None, "h1": None, "svc": 'Healthcare: Urgent care',
        "about": 'beMarketing is a urgent care marketing agency inside a full-service healthcare marketing company based in Plymouth Meeting, Pennsylvania. One team handles paid search, SEO, websites, social, video and media, so every location is managed in one plan with its own numbers.',
        "faq": ('What should an urgent care operator ask a marketing agency?', 'Ask how they manage Google Business Profiles across locations, how budgets move by season and by site, and how they market occupational health to employers.')},
    'hcmkt-family-doctors': {"eyebrow": 'Primary Care Marketing Agency', "title": None, "h1": None, "svc": 'Healthcare: Primary care',
        "about": 'beMarketing is a primary care and family practice marketing agency inside a full-service healthcare marketing company based in Plymouth Meeting, Pennsylvania. One team handles paid search, SEO, websites, social, video and media, so search, reviews and the website all answer the questions a new patient asks first.',
        "faq": ('What should a family practice ask a marketing agency?', 'Ask how they will show new patient availability and insurance in search, who reviews medical content, and how marketing can flex when the schedule is full.')},
    'hcmkt-chiropractors': {"eyebrow": 'Chiropractic Marketing Agency', "title": None, "h1": None, "svc": 'Healthcare: Chiropractors',
        "about": 'beMarketing is a chiropractic marketing agency inside a full-service healthcare marketing company based in Plymouth Meeting, Pennsylvania. One team handles paid search, SEO, websites, social, video and media, so local search, ads and reviews work toward the same new patient number.',
        "faq": ('What should a chiropractor ask a marketing agency?', 'Ask how they handle new patient offers within state and payer rules, how they write ads inside platform health policies, and whether they report new patient calls or only clicks.')},
    'hcsvc-email-marketing': {"eyebrow": 'Healthcare Email Marketing Agency', "title": None, "h1": None, "svc": 'Healthcare: Email marketing',
        "about": 'beMarketing plans and sends email for healthcare practices inside a full-service healthcare marketing agency. It is set up with your compliance lead and planned with the team that runs your search, ads and website.',
        "faq": ('What should a practice ask a healthcare email marketing agency?', 'Ask which platform they use and whether it signs a business associate agreement, how consent is handled, and how they keep health details out of messages.')},
    'hcsvc-media-buying': {"eyebrow": 'Healthcare Media Buying Agency', "title": None, "h1": None, "svc": 'Healthcare: Media buying',
        "about": 'beMarketing plans and buys TV, streaming, radio, outdoor and mail for healthcare practices inside a full-service healthcare marketing agency. Media is planned by location and measured against calls and searches for the practice name.',
        "faq": ('What should a practice ask a healthcare media buying agency?', 'Ask how audiences are built without health targeting, how each placement is tracked, and whether they will tell you when the money belongs in search instead.')},
    'hcsvc-reputation-management': {"eyebrow": 'Healthcare Reputation Management Agency', "title": None, "h1": None, "svc": 'Healthcare: Reputation management',
        "about": 'beMarketing manages reviews and provider profiles for healthcare practices inside a full-service healthcare marketing agency. Requests, privacy-safe responses and monitoring are run by the team that also manages your local search.',
        "faq": ('What should a practice ask a healthcare reputation management company?', 'Ask how they respond to reviews without confirming a patient relationship, whether they filter or pay for reviews, and whether they manage individual provider profiles.')},
    'hcsvc-website-design-development': {"eyebrow": 'Healthcare Website Design Agency', "title": None, "h1": None, "svc": 'Healthcare: Website design',
        "about": 'beMarketing designs and builds websites for healthcare practices inside a full-service healthcare marketing agency based in Plymouth Meeting, Pennsylvania. The people who run your SEO and ads plan the site with the designers, so it is built to rank and to convert from launch.',
        "faq": ('What should a practice ask a healthcare web design agency?', 'Ask how forms and tracking are kept privacy-safe, how accessibility is handled, how old URLs are redirected, and who manages SEO after launch.')},
    'hcsvc-social-advertising': {"eyebrow": 'Healthcare Paid Social Agency', "title": None, "h1": None, "svc": 'Healthcare: Paid social',
        "about": 'beMarketing runs Facebook and Instagram advertising for healthcare practices inside a full-service healthcare marketing agency based in Plymouth Meeting, Pennsylvania. Campaigns are planned with the team that handles your search ads, website and video, and reported by office.',
        "faq": ('What should a practice ask a healthcare paid social agency?', 'Ask how they stay inside platform health advertising rules, whether they track calls as well as forms, and whether they can show a healthcare result with a cost per lead.')},
    'hcsvc-content-marketing-social-media': {"eyebrow": 'Healthcare Content Marketing Agency', "title": None, "h1": None, "svc": 'Healthcare: Content and social',
        "about": 'beMarketing writes content and manages social media for healthcare practices inside a full-service healthcare marketing agency based in Plymouth Meeting, Pennsylvania. Content is planned with the team that runs your SEO and reviewed by your providers before it is published.',
        "faq": ('What should a practice ask a healthcare content marketing agency?', 'Ask who reviews clinical content, how they handle patient privacy in posts and replies, and whether they report appointment requests or only traffic.')},
    'hcsvc-digital-advertising': {"eyebrow": 'Healthcare Digital Advertising Agency', "title": None, "h1": None, "svc": 'Healthcare: Digital advertising',
        "about": 'beMarketing runs display, video and streaming advertising for healthcare practices inside a full-service healthcare marketing agency based in Plymouth Meeting, Pennsylvania. It is planned alongside your search and social campaigns and measured against calls and searches for the practice name.',
        "faq": ('What should a practice ask a healthcare digital advertising agency?', 'Ask how audiences are built without health targeting, what their position is on remarketing, and how results are measured beyond impressions.')},
    'hcsvc-direct-mail': {"eyebrow": 'Healthcare Direct Mail Agency', "title": None, "h1": None, "svc": 'Healthcare: Direct mail',
        "about": 'beMarketing designs, prints and mails direct mail for healthcare practices inside a full-service healthcare marketing agency based in Plymouth Meeting, Pennsylvania. Mail is planned with your digital campaigns so the same neighborhoods hear from you more than one way.',
        "faq": ('What should a practice ask a healthcare direct mail company?', 'Ask how lists are selected, how responses are tracked, and how patient privacy is protected in anything sent to existing patients.')},
    'hcsvc-branding': {"eyebrow": 'Healthcare Branding Agency', "title": None, "h1": None, "svc": 'Healthcare: Branding',
        "about": 'beMarketing builds brands for healthcare practices inside a full-service healthcare marketing agency based in Plymouth Meeting, Pennsylvania. Strategy, design and rollout are handled by one team, so the new brand reaches the website, listings and signage in a planned order.',
        "faq": ('What should a practice ask a healthcare branding agency?', 'Ask how they handle a name change in search and listings, how provider input is managed, and whether rollout is included or left to you.')},
    'hcsvc-reporting-analytics': {"eyebrow": 'Healthcare Marketing Analytics', "title": None, "h1": None, "svc": 'Healthcare: Reporting',
        "about": 'beMarketing sets up tracking and reporting for healthcare practices inside a full-service healthcare marketing agency based in Plymouth Meeting, Pennsylvania. Reporting covers every channel we manage and is reviewed with you each month.',
        "faq": ('What should a practice ask about marketing reporting?', 'Ask whether you will see leads and cost per lead by location and service, how calls are tracked, and how tracking is kept from sharing patient details with ad platforms.')},
    "hcmkt-orthodontists": {"eyebrow": "Orthodontic Marketing Agency", "title": None, "h1": None, "svc": "Healthcare: Orthodontists",
        "about": 'beMarketing is an orthodontic marketing agency inside a full-service healthcare marketing company. One team handles paid social, Google Ads, SEO, websites and creative, so every office has one plan and one report.',
        "faq": ('What should I ask an orthodontic marketing agency before hiring one?', 'Ask how they build campaigns for more than one office, whether they track phone calls as well as forms, and whether they can show an orthodontic result with a cost per lead. If the answer is impressions and likes, keep looking.')},
    "hcmkt-dentists": {"eyebrow": "Dental Marketing Agency", "title": None, "h1": None, "svc": "Healthcare: Dentists",
        "about": 'beMarketing is a dental marketing agency inside a full-service healthcare marketing company. One team handles local SEO, Google Ads, paid social, websites and creative, so every office has one plan and one report.',
        "faq": ('What should I ask a dental marketing agency before hiring one?', 'Ask how they track calls and appointment requests back to each campaign, whether they report by office and by treatment, and how they handle reviews. If the report stops at rankings and clicks, you cannot tell whether the work is producing patients.')},
    "hcmkt-addiction-centers": {"eyebrow": "Addiction Treatment Marketing", "title": None, "h1": None, "svc": "Healthcare: Addiction treatment and behavioral health",
        "about": 'beMarketing works as a marketing agency for addiction treatment and behavioral health programs inside a full-service healthcare marketing company. One team handles paid search, SEO, websites and creative, so compliance, campaigns and tracking are planned together.',
        "faq": ('What should I ask an addiction treatment marketing agency before hiring one?', 'Ask how they handle ad certification and disapprovals, how they separate qualified inquiries from other calls, and whether campaigns run in accounts you can see. Ask for a result in a restricted health category with a cost per lead.')},
    "hvac-pillar": {"eyebrow": "HVAC Marketing Agency", "title": None, "h1": "The HVAC Marketing Agency That Fills the Schedule, Not Just the Inbox", "svc": "HVAC: Full marketing review",
        "about": 'beMarketing is an HVAC marketing agency inside a full-service home services marketing company. Since 2010 one team has handled strategy, SEO, paid search, Local Services Ads, websites and creative for contractors, so the plan for your shoulder months and your peak-season capacity sits in one place.',
        "faq": ('How do I choose an HVAC marketing agency?', 'Ask three things. Do they report on booked jobs and revenue, or only clicks and impressions? Can they show named HVAC clients with numbers? Do they adjust spend to your schedule and the season? Any HVAC marketing company worth hiring can answer all three with examples. Ours are on this page.')},
    "hvac-seo": {"eyebrow": "HVAC SEO Agency", "title": "HVAC SEO Agency | SEO for HVAC Contractors | beMarketing", "h1": None, "svc": "HVAC: SEO",
        "about": 'beMarketing works as the HVAC SEO agency for contractors who want calls from Google Search and Maps without managing a separate vendor for each piece. SEO sits with the same team that runs your ads and website, so the service pages, city pages and Google Business Profile all push the same jobs.',
        "faq": ('What should an HVAC SEO agency report on?', 'Calls, form leads and booked jobs from organic search and Maps, split by service and by town. Rankings and traffic are supporting numbers. If an HVAC SEO company only sends a ranking report, you cannot tell whether the work is producing jobs.')},
    "hvac-google-ads": {"eyebrow": "HVAC Google Ads Agency", "title": "HVAC Google Ads Agency | PPC Management | beMarketing", "h1": None, "svc": "HVAC: Google Ads",
        "about": 'As an HVAC Google Ads agency, beMarketing builds accounts around what you want to sell this month: repair calls when the board is empty, replacement leads when there is install capacity. The same team runs Local Services Ads and SEO, so the channels are planned together.',
        "faq": ('Should I hire an HVAC PPC agency or run Google Ads in house?', 'In house works if someone checks search terms, budgets and call quality every week. Most HVAC companies do not have that person. A PPC agency that knows the trade earns its fee by cutting wasted spend, such as clicks from job seekers, DIY searches and towns you do not serve.')},
    "hvac-local-services-ads": {"eyebrow": "HVAC Local Services Ads Agency", "title": "HVAC Local Services Ads Agency | beMarketing", "h1": None, "svc": "HVAC: Local Services Ads",
        "about": 'beMarketing manages HVAC Local Services Ads as part of a full-service home services marketing agency. That matters because LSA results depend on reviews, response time and budget pacing, which touch your Google Business Profile and your office as much as the ad account.',
        "faq": ('Do I need an agency to manage Local Services Ads?', "You can run LSA yourself. An agency helps when leads need disputing, when the budget needs to shift by job type and season, and when someone has to watch ranking factors like reviews and response time every week. The Frank's AC numbers on this page came from managed LSA.")},
    "hvac-website-design": {"eyebrow": "HVAC Website Design Company", "title": "HVAC Website Design Company | beMarketing", "h1": None, "svc": "HVAC: Website Design",
        "about": 'beMarketing is an HVAC website design company with SEO, ads and creative under the same roof. The people who build the site are the same marketing agency that has to make it produce calls afterward, so it is built for service pages, city pages and tracking from day one.',
        "faq": ('What should I ask an HVAC web design company before hiring?', 'Ask to see HVAC sites they built, how the site handles service and city pages, how calls and forms are tracked, and who updates it after launch. A design company that cannot show trade examples will be learning on your budget.')},
    "hvac-ai-search": {"eyebrow": "HVAC AI Search Agency", "title": None, "h1": None, "svc": "HVAC: AI Search",
        "about": 'beMarketing treats AI search as part of the job of an HVAC marketing agency, not a separate product. What gets a company recommended by an AI assistant is largely reviews, consistent listings, clear service pages and third-party mentions, and those are already part of our SEO work.',
        "faq": ('Do I need a separate agency for AI search optimization?', 'Usually not. AI search draws on many of the same sources as local SEO, so your SEO agency should be covering it. Ask them which assistants they test, how often, and what they changed based on the results.')},
    "plumbing-pillar": {"eyebrow": "Plumbing Marketing Agency", "title": None, "h1": "The Plumbing Marketing Agency That Keeps the Phones Ringing and the Trucks Out", "svc": "Plumbing: Full marketing review",
        "about": 'beMarketing is a plumbing marketing agency within a full-service home services marketing company founded in 2010. Emergency calls and planned work like water heaters and repipes need different campaigns, and one team runs both alongside your website, SEO and Local Services Ads.',
        "faq": ('What does a plumbing marketing agency do?', 'It runs the channels that bring in plumbing leads, usually SEO, Google Ads, Local Services Ads and the website, and tracks which ones turn into booked jobs. A good plumbing marketing company also tells you which job types are worth advertising and which are not.')},
    "plumbing-google-ads": {"eyebrow": "Plumbing Google Ads Agency", "title": "Plumbing Google Ads Agency | PPC Management | beMarketing", "h1": None, "svc": "Plumbing: Google Ads",
        "about": 'As a plumbing Google Ads agency, beMarketing separates emergency searches from planned work so each gets its own budget, ads and landing page. Call tracking is set up first, because a plumbing PPC account cannot be managed on clicks alone.',
        "faq": ('How do I know if my plumbing PPC agency is doing a good job?', 'You should see cost per lead by service type, the search terms your budget went to, and notes on lead quality from call tracking. If your agency reports clicks and impressions only, ask for those three things.')},
    "plumbing-local-services-ads": {"eyebrow": "Plumbing Local Services Ads Agency", "title": "Local Services Ads Agency for Plumbers | beMarketing", "h1": None, "svc": "Plumbing: Local Services Ads",
        "about": 'beMarketing manages Local Services Ads for plumbers as a home services marketing agency that also runs search ads and SEO. Plumbing LSA rewards fast answers and strong reviews, so the work covers both, not only the budget.',
        "faq": ('Is a Local Services Ads agency worth it for a plumber?', "It is when the account has enough volume to need weekly attention: disputing bad leads, shifting budget between job types and watching reviews and response time. Connor Plumbing's Local Services leads came in at $37 each under management.")},
    "roofing-pillar": {"eyebrow": "Roofing Marketing Agency", "title": None, "h1": "The Roofing Marketing Agency That Books Qualified Estimates", "svc": "Roofing: Full marketing review",
        "about": 'beMarketing is a roofing marketing agency inside a full-service home services marketing company. Roofing is a high-ticket sale with a long decision, so one team handles the search ads, SEO, website and lead tracking that carry a homeowner from first search to estimate.',
        "faq": ('What should a roofing marketing company be able to show me?', 'Named roofing clients, what a qualified estimate costs them, and how they keep spend on replacement and repair work you want. Three roofing case studies are linked on this page.')},
    "roofing-seo": {"eyebrow": "Roofing SEO Agency", "title": "Roofing SEO Agency for Roofing Contractors | beMarketing", "h1": None, "svc": "Roofing: SEO",
        "about": 'As a roofing SEO agency, beMarketing builds for the searches homeowners make before they know any roofer by name: replacement cost, materials, and roofers in their town. SEO runs alongside your ads and website with one team, so the estimate form and tracking match across all three.',
        "faq": ('What does a roofing SEO agency do each month?', "Publish and improve service and city pages, manage the Google Business Profile, work on local links and reviews, fix technical problems, and report leads from organic search. If your roofing SEO company cannot list last month's work, ask why.")},
    "roofing-google-ads": {"eyebrow": "Roofing Google Ads Agency", "title": "Roofing Google Ads Agency | PPC Management | beMarketing", "h1": None, "svc": "Roofing: Google Ads",
        "about": 'beMarketing is a roofing Google Ads agency that starts with where the budget is leaking. Roofing clicks are expensive, so the account is built to keep spend on replacement and repair searches in your service area and off everything else.',
        "faq": ('How do I audit my roofing Google Ads agency?', 'Pull the search terms report and the location report. Look for clicks on job listings, DIY questions, materials suppliers and towns outside your area. Then compare cost per conversion before and after they took over. Porter Family Exteriors cut cost per conversion 40% after a rebuild.')},
    "roofing-website-design": {"eyebrow": "Roofing Website Design Company", "title": "Roofing Website Design Company | beMarketing", "h1": None, "svc": "Roofing: Website Design",
        "about": 'beMarketing is a roofing website design company and a full marketing agency, so the site is built by the people who will later run traffic to it. Project photos, reviews and the estimate form are planned around how roofing buyers decide.',
        "faq": ('What makes a good roofing web design company?', "They show roofing sites they have built, plan for project galleries and city pages, track calls and estimate requests, and stay involved after launch. Our redesign for Bachman's Roofing won Silver at the 2024 MUSE Creative Awards.")},
    "electrical-pillar": {"eyebrow": "Electrician Marketing Agency", "title": None, "h1": "The Electrician Marketing Agency That Brings In the Jobs You Want", "svc": "Electrical: Full marketing review",
        "about": 'beMarketing is an electrician marketing agency within a full-service home services marketing company. Electrical work ranges from small service calls to panel upgrades, EV chargers and generators, and the marketing is built around the job types you want more of.',
        "faq": ('Do electricians need a marketing agency?', 'Not always. If referrals keep you booked with the work you want, you may not. An electrician marketing company earns its place when you want more of a specific job type, are entering a new area, or are a multi-trade company adding electrical.')},
    "electrical-google-ads": {"eyebrow": "Google Ads Agency for Electricians", "title": "Google Ads Agency for Electricians | beMarketing", "h1": None, "svc": "Electrical: Google Ads",
        "about": 'As a Google Ads agency for electricians, beMarketing structures campaigns by job type so a panel upgrade search and a flickering light search are not sharing one budget and one ad. Local Services Ads and SEO are run by the same team.',
        "faq": ('What should a Google Ads agency for electricians track?', 'Calls and form leads by job type, cost per lead for each, and conversion rate. Raynor Services recorded 318 conversions at $51.14 each from February to May 2023.')},
    "services-local-services-ads": {"eyebrow": "Local Services Ads Agency", "title": "Local Services Ads Agency for Contractors | beMarketing", "h1": None, "svc": "Home Services: Local Services Ads",
        "about": 'beMarketing is a Local Services Ads agency for HVAC, plumbing, roofing and electrical companies, and a full-service home services marketing company for everything around it. LSA is managed next to Google Ads and SEO so the three are planned as one budget.',
        "faq": ('What does a Local Services Ads agency do?', 'It sets up and verifies the profile, manages budget and job types, disputes invalid leads, and works on the ranking factors Google uses, including reviews and how quickly calls are answered.')},
    "services-search-engine-optimization": {"eyebrow": "Home Services SEO Agency", "title": None, "h1": None, "svc": "Home Services: SEO",
        "about": 'beMarketing is a home services SEO agency inside a full-service marketing company. Since 2010 the same team has handled SEO, Google Ads, Local Services Ads, websites and creative for contractors, so your service pages, city pages and Google Business Profile are planned alongside the ads that run next to them.',
        "faq": ('What should I look for in a home services SEO agency?', 'Named contractor clients with numbers you can check, reporting on calls and booked jobs instead of rankings alone, and a plan that covers your service pages, your towns and your Google Business Profile together. Ask who does the work and how often you will hear from them.')},
    "services-website-design-development": {"eyebrow": "Contractor Website Design Agency", "title": None, "h1": None, "svc": "Home Services: Website Design",
        "about": 'beMarketing designs and builds contractor websites as part of a full-service home services marketing company. The team that builds the site also runs SEO and ads for contractors, so pages are planned around the services and towns you want jobs from and the calls are tracked from day one.',
        "faq": ('How do I choose a website design agency for a home services company?', 'Look at contractor sites they have built and try them on your phone. Check that the phone number and booking button are always one tap away, that each service has its own page, and that they can show what happened to calls and form leads after launch.')},
    "services-social-advertising": {"eyebrow": "Paid Social Agency for Contractors", "title": None, "h1": None, "svc": "Home Services: Paid Social",
        "about": 'beMarketing runs Facebook and Instagram ads for home services companies as part of a full-service marketing agency. Paid social is planned with your search ads, website and creative by one team, so offers, audiences and budgets line up with the season and with what your crews can take on.',
        "faq": ('What should a paid social agency report on for a contractor?', 'Leads, cost per lead and which of those leads booked. Reach and clicks are supporting numbers. If the report stops at impressions, you cannot tell whether the ads are producing jobs.')},
    "services-pay-per-click": {"eyebrow": "Home Services Google Ads Agency", "title": "Google Ads Management for Home Services | beMarketing", "h1": "Google Ads Management for Home Service Businesses", "svc": "Home Services: Google Ads",
        "about": 'beMarketing manages Google Ads and Local Services Ads for home services companies as part of a full-service marketing agency. The same team handles your SEO, website and creative, so budgets, landing pages and tracking are planned together and reported against booked jobs.',
        "faq": ('What should I ask a Google Ads agency before I hire one?', 'Ask who owns the account, how they track calls back to booked jobs, how they handle Local Services Ads disputes, and whether they can show named home services clients with numbers. A good agency answers all four without hedging.')},
    "services-organic-social-media": {"eyebrow": "Social Media Marketing for Contractors", "title": None, "h1": None, "svc": "Home Services: Organic Social",
        "about": 'beMarketing handles social media marketing for contractors as part of a full-service home services marketing agency. Content, design, photo and video are in-house, and the social team plans with the people running your ads, SEO and website, so every channel is pushing the same services and the same season.',
        "faq": ('How often should a contractor post on social media?', 'Often enough that a homeowner checking your page sees recent work. For most home services companies that is several posts a week plus stories, kept up through the busy season when it is hardest to do yourself.')},
    "services-ai-search": {"eyebrow": "AI Search Optimization Agency", "title": None, "h1": None, "svc": "Home Services: AI Search",
        "about": 'beMarketing is a home services marketing agency that added AI search optimization to its SEO work once assistants like ChatGPT started answering questions about which contractor to call. We test what the assistants say about contractors and work on the sources they draw from.',
        "faq": ('What does an AI search optimization agency do?', 'It checks how AI assistants describe and recommend your company, then improves the inputs: reviews, listings, service pages, structured data and mentions on sites the assistants cite. It should show you the test prompts and the before and after answers.')},
}

# Site examples already published in the beMarketing portfolio: (client, image, portfolio URL, caption)
SHOTS = {
    "hvac-website-design": [
        ("Keath HVAC", "/wp-content/uploads/2025/09/Mockup-Keath-website.jpg", "/portfolio/karl-keath/", "HVAC website design"),
        ("Advanced Comfort Specialists", "/wp-content/uploads/2024/05/advanced-comfort.jpg", "/website-example/advanced-comfort-specialists/", "HVAC website design"),
        ("Pullman Plumbing", "/wp-content/uploads/2025/12/beMarketing_Pullman-Plumbing_Website_2025.jpg", "/portfolio/pullman-plumbing/", "Plumbing website design"),
    ],
}

UP = "https://bemarketing.com/wp-content/uploads/2026/12/bem-v15-"
BADGES = [("Nexstar Network Strategic Partner", "nexstar-network-strategic-partner-e0db212d39", 129, 70), ("ServiceTitan", "servicetitan-0c5ccbeb54", 210, 37),
          ("Google Partner", "google-google-partner-9f77bd3ed9", 160, 60), ("Meta Business Partner", "meta-business-partner-ebf28d7eb5", 124, 70),
          ("CallRail Agency Partner", "callrail-agency-partner-39606f4de4", 160, 60), ("US Search Awards", "us-search-awards-ebf54f1815", 274, 82),
          ("Inc. 5000", "inc-5000-471eab77fb", 154, 102)]
# Podcast episodes linked from the About section of a page: key -> sentence (HTML).
def _ep(slug, text):
    return '<a href="/beline-podcast/%s/">%s</a>' % (slug, text)


_POD = "From The beLine podcast: %s."
_BUDGET = _ep("audit-your-marketing-budget-2027", "How to Audit Your Marketing Budget to Scale in 2027")
# The four trade Google Ads pages link the Google Ads update episode from their body copy (cluster files 05, 08, 09, 10).
EPISODES = {
    "hub-pillar": _POD % (_BUDGET + " and " + _ep("marketing-vs-sales", "Marketing vs. Sales: Why You Can't Have One Without the Other")),
    "services-reporting-analytics": _POD % _BUDGET,
    "services-video-marketing": _POD % (_ep("video-strategy-to-grow", "The Only Video Strategy You Need to Grow") + " and " + _ep("hot-honey-video-marketing-shooting-brake-productions", "Video Marketing for Contractors, with Shooting Brake Productions")),
}
# Podcast episode embedded on a trade pillar, placed before its "Why ... choose beMarketing" section:
# key -> (YouTube id, episode slug, heading, intro sentence, episode title)
VIDEOS = {
    "hvac-pillar": ("yZUr-sD-7P0", "mechanical-one-wasted-marketing-budget", "Hear from Mechanical One on The beLine podcast",
                    "Brittney Baker of Mechanical One, an HVAC, plumbing and electrical company, joined The beLine podcast to talk about where marketing budgets get wasted.",
                    "Why 50% of Your Marketing Budget Is Wasted, with Mechanical One"),
    "plumbing-pillar": ("mvebMZooYik", "pullman-plumbing-family-owned-business", "Hear from Pullman Plumbing on The beLine podcast",
                        "Steve Sr. and Steve Jr. of Pullman Plumbing joined The beLine podcast to talk about building a family owned plumbing business.",
                        "Building a Family Owned Business, with Pullman Plumbing"),
    "roofing-pillar": ("MmDUCgiADqo", "porter-family-exteriors-customer-lifetime-value", "Hear from Porter Family Exteriors on The beLine podcast",
                       "Justin Porter of Porter Family Exteriors, a roofing and siding company, joined The beLine podcast to talk about customer lifetime value.",
                       "The Truth About Customer Lifetime Value, with Porter Family Exteriors"),
    "electrical-pillar": ("E6GTeUx4_8U", "kerri-raynor-scaling-trades-business", "Hear from Raynor Services on The beLine podcast",
                          "Kerri Raynor of Raynor Services, which started as an electrical company, joined The beLine podcast to talk about scaling a trades business.",
                          "The Hard Truth About Scaling a Trades Business, with Kerri Raynor"),
}


def video_block(where):
    vid, slug, h2, intro, title = VIDEOS[where]
    return ('<div class="bs-pod" style="background:#161616;color:#fff;padding:56px 0"><div class="bs-wrap bs-narrow">'
            '<h2 style="color:#fff">%s</h2><p style="color:#e5e7eb">%s</p>'
            '<div style="position:relative;width:100%%;aspect-ratio:16/9;background:#000;border-radius:10px;overflow:hidden;margin:24px 0">'
            '<iframe src="https://www.youtube.com/embed/%s?rel=0" title="%s" loading="lazy" style="position:absolute;inset:0;width:100%%;height:100%%;border:0" '
            'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>'
            '<p style="color:#e5e7eb;margin:0">Read the notes and takeaways: <a style="color:#febf3b" href="/beline-podcast/%s/">%s</a>.</p></div></div>'
            % (html.escape(h2), html.escape(intro), vid, html.escape(title), slug, html.escape(title)))


BADGE_KEYS = ("hub-pillar", "hvac-pillar", "plumbing-pillar", "roofing-pillar", "electrical-pillar", "hsmkt-")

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
        if line.startswith("After cards:") and cur is not None:
            cur["items"].append(("after", line[12:].strip()))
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
            stack = len(head) > 2
            out.append('<div class="bs-tablewrap"><table class="bs-table%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                " bs-stack" if stack else "",
                "".join("<th>%s</th>" % inline(c) for c in head),
                "".join("<tr>%s</tr>" % "".join(
                    "<td%s>%s</td>" % (' data-label="%s"' % html.escape(plain(head[i]), quote=True) if stack and i and i < len(head) else "", inline(c))
                    for i, c in enumerate(r)) for r in rows)))
    return "".join(out)


def build(page, cfg):
    f, slug, where = page["fields"], page["slug"], page["key"]
    kw = KW[where]
    eyebrow, svc = kw["eyebrow"], kw["svc"]
    intro, sections, strip = parse(page["body"])
    nav = cfg["nav"]
    label = dict(nav).get(slug) or f["h1"]
    parts = ['<div id="bem-spoke"><style>%s</style>' % re.sub(r"\s*\n\s*", "", CSS)]

    crumb = '<a href="%s">%s</a>' % (cfg.get("crumb", ("Home Services", HS))[1], cfg.get("crumb", ("Home Services", HS))[0])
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
        '%s</div><div class="bs-form" id="bs-form"><div class="bs-formtitle">%s</div><div class="bs-formsub">Takes under a minute. No obligation.</div>%s</div></div></div>'
        % (crumb, eyebrow, inline(f["h1"]),
           "".join("<p>%s</p>" % inline(i[1]) for i in intro if i[0] == "p" and keep(i[1], where)),
           '<a class="bs-btn bs-jump" href="#bs-form">Get My Free Audit</a><div class="bs-strip">%s</div>' % "".join("<div>%s</div>" % inline(s) for s in strip) if strip else "",
           inline(hero_btn), FORM % svc))

    if where.startswith(BADGE_KEYS):
        parts.append('<div class="bs-badges"><div class="bs-wrap">%s</div></div>' % "".join(
            '<img src="%s%s.webp" alt="%s" width="%d" height="%d" loading="lazy">' % (UP, f_, html.escape(n_), w_, h_) for n_, f_, w_, h_ in BADGES))
    if nav:
        links = ["<span>%s</span>" % n if s == slug else '<a href="%s">%s</a>' % (cfg["base"] + (s + "/" if s else ""), n) for s, n in nav]
        parts.append('<div class="bs-nav"><div class="bs-wrap">%s</div></div>' % "".join(links))

    faqs, alt, shown = [], False, 0
    for idx, sec in enumerate(sections):
        items = sec["items"]
        if idx == len(sections) - 1 and any(i[0] == "btn" for i in items):
            btn = next(i[1] for i in items if i[0] == "btn")
            parts.append('<div class="bs-sec%s"><div class="bs-wrap bs-narrow"><h2>About beMarketing</h2><p>%s</p><p>See <a href="/case-studies/">our case studies</a> or <a href="%s">%s</a>.</p>%s</div></div>'
                         % (" bs-alt" if alt else "", inline(kw["about"]), cfg.get("more", ("/who-we-help/home-services/", "all home services marketing"))[0], cfg.get("more", ("/who-we-help/home-services/", "all home services marketing"))[1],
                            "<p>" + EPISODES[where] + "</p>" if where in EPISODES else ""))
            parts.append('<div class="bs-cta"><div class="bs-wrap"><h2>%s</h2>%s<p><a class="bs-btn" href="%s">%s</a></p></div></div>' % (
                inline(sec["h2"]), "".join("<p>%s</p>" % inline(i[1]) for i in items if i[0] == "p" and keep(i[1], where)), CTA_URL, inline(btn)))
            continue
        if where in VIDEOS and re.match(r"^Why .* choose beMarketing", sec["h2"]):
            parts.append(video_block(where))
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
        for n in items:
            if n[0] == "after":
                inner += '<p class="bs-after" style="margin:28px 0 0;max-width:820px">%s</p>' % inline(n[1])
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
        if qas:
            rows.append('<div class="bs-q"><h3>%s</h3><p>%s</p></div>' % (inline(kw["faq"][0]), inline(kw["faq"][1])))
            faqs.append(kw["faq"])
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
        shown += 1
        step = 3 if len(sections) > 11 else 2
        if shown % step == 0 and idx < len(sections) - 2:
            parts.append('<div class="bs-mid"><div class="bs-wrap"><p class="bs-midtext">%s</p><div class="bs-midact"><a class="bs-btn" href="%s">%s</a>'
                         '<a class="bs-call" href="tel:+14842468504">or call (484) 246-8504</a></div></div></div>'
                         % (MID[(shown // step - 1) % len(MID)], CTA_URL, inline(hero_btn)))

    url = BASE + f["url"]
    graph = [{"@type": "Service", "name": f["title"].split(" | ")[0], "provider": {"@id": BASE + "/#organization"},
              "areaServed": "United States", "audience": {"@type": "BusinessAudience", "audienceType": cfg["audience"]}, "url": url}]
    if cfg.get("no_service"):
        graph = [{"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": f["title"].split(" | ")[0], "publisher": {"@id": BASE + "/#organization"}}]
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
            fields = dict((m.group(1).strip(), m.group(2).strip().replace("\\|", "|")) for m in re.finditer(r"^\| ([^|]+?) \| (.+) \|$", pg, re.M))
            url = field(fields, "proposed url", "url").split(" ")[0]
            f = {"url": url, "title": field(fields, "title", "new title"), "description": field(fields, "description", "new description"),
                 "h1": field(fields, "h1", "new h1"), "keyword": field(fields, "primary keyword")}
            slug = url.rstrip("/").split("/")[-1] if (is_new or cfg.get("only_new")) else ""
            key = cfg["key"] + ("-" + slug if slug else "-pillar")
            if KW[key]["title"]:
                f["title"] = KW[key]["title"]
            if KW[key]["h1"]:
                f["h1"] = KW[key]["h1"]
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
