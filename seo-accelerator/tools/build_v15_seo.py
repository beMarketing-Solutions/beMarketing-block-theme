# Applies the SEO layer to the approved v15 reference. Words and links only; no layout or section changes on the homepage.
import sys,base64,json
src_dir,out_dir,logo=sys.argv[1],sys.argv[2],sys.argv[3]
L='https://bemarketing.com'; HS=L+'/who-we-help/home-services/'
LOGO='data:image/png;base64,'+base64.b64encode(open(logo,'rb').read()).decode()
CSS='''<style>
.hero h1 .eyebrow.h1-kicker,.subhero h1 .eyebrow.h1-kicker{font-family:var(--font);font-size:11px;letter-spacing:.15em;font-weight:700;line-height:1.5;margin-bottom:28px}
.seo-inline a,.audience-card p a,.service-panel p a,.peaks-foundation p a{color:inherit;text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px}
.seo-trades{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px;margin-top:46px}
.seo-trades article{border:1px solid var(--line);padding:30px;background:var(--paper)}
.seo-trades h3{font-size:24px;margin:0 0 12px}.seo-trades h3 a{color:inherit;text-decoration:none}
.seo-trades .stat{display:block;font-family:var(--font);font-weight:800;letter-spacing:-.03em;font-size:36px;line-height:1.1;margin:18px 0 6px}
.seo-trades small{display:block;color:var(--muted);font-size:13px;margin-bottom:6px}
.seo-links{display:flex;flex-wrap:wrap;gap:8px 10px;margin-top:18px}
.seo-links a{font-size:12px;font-weight:700;text-decoration:none;color:inherit;border:1px solid currentColor;border-radius:999px;padding:7px 14px}
.seo-links a:hover{background:var(--amber);border-color:var(--amber);color:var(--ink)}
.seo-note{margin-top:34px;font-size:15px}.seo-note a{color:inherit;font-weight:700}
@media(max-width:800px){.seo-trades{grid-template-columns:1fr}}
</style>'''
LD={"@context":"https://schema.org","@type":["Organization","ProfessionalService"],"@id":L+"/#organization","name":"beMarketing","url":L+"/",
 "description":"beMarketing is a full-service marketing agency in Plymouth Meeting, Pennsylvania, for home services, healthcare and B2B businesses.",
 "foundingDate":"2010","founder":{"@type":"Person","name":"Brandon Rost"},
 "address":{"@type":"PostalAddress","streetAddress":"1000 Germantown Pike, Suite G-2","addressLocality":"Plymouth Meeting","addressRegion":"PA","postalCode":"19462","addressCountry":"US"},
 "email":"info@bemarketingsolutions.com","areaServed":"United States",
 "knowsAbout":["Home services marketing","HVAC marketing","Plumbing marketing","Roofing marketing","Healthcare marketing","Search engine optimization","Google Ads","Local Services Ads","AI search optimization"],
 "sameAs":["https://www.linkedin.com/company/be-marketing-solutions/","https://www.facebook.com/bemarketingsolutions/","https://www.instagram.com/bemarketingsolutions/","https://www.youtube.com/channel/UCuW-PoxSLBwv8GovcJkfacw"]}
TRADES='''<section class="section" data-homeonly="" style="border-top:1px solid var(--line)"><div class="wrap"><span class="eyebrow">Marketing by trade</span><h2>The trade changes the plan.</h2><div class="seo-trades">
<article><h3><a href="'''+HS+'''markets/hvac/">HVAC marketing</a></h3><p>Seasonal demand, emergency repair versus planned replacement, and financing offers all change where the budget should go.</p><span class="stat">$1,787 → $56,292</span><small>Frank's AC. Local Services Ads spend to attributed revenue, April to June 2026.</small><div class="seo-links"><a href="'''+HS+'''markets/hvac/seo/">HVAC SEO</a><a href="'''+HS+'''markets/hvac/google-ads/">Google Ads</a><a href="'''+HS+'''markets/hvac/local-services-ads/">Local Services Ads</a><a href="'''+HS+'''markets/hvac/website-design/">Website design</a></div></article>
<article><h3><a href="'''+HS+'''markets/plumbers/">Plumbing marketing</a></h3><p>Plumbing search is urgent and local. Emergency calls and planned work like water heaters and repipes need separate campaigns.</p><span class="stat">280 leads</span><small>Connor Plumbing. Search leads in Q1 2026, with Local Services leads at $37 each.</small><div class="seo-links"><a href="'''+HS+'''markets/plumbers/google-ads/">Google Ads</a><a href="'''+HS+'''markets/plumbers/local-services-ads/">Local Services Ads</a></div></article>
<article><h3><a href="'''+HS+'''markets/roofers/">Roofing marketing</a></h3><p>A high-ticket sale with a long decision. Lead quality matters more than lead volume.</p><span class="stat">40% lower</span><small>Porter Family Exteriors. Google Ads cost per conversion, $429 to $259.</small><div class="seo-links"><a href="'''+HS+'''markets/roofers/seo/">Roofing SEO</a><a href="'''+HS+'''markets/roofers/google-ads/">Google Ads</a><a href="'''+HS+'''markets/roofers/website-design/">Website design</a></div></article>
<article><h3><a href="'''+HS+'''markets/electricians/">Electrician marketing</a></h3><p>Panel upgrades, EV chargers and generators each need their own campaigns and pages.</p><span class="stat">318 at $51.14</span><small>Raynor Services. Conversions and cost per conversion, February to May 2023.</small><div class="seo-links"><a href="'''+HS+'''markets/electricians/google-ads/">Google Ads</a></div></article>
</div><p class="seo-note muted">Published case-study figures for individual clients and periods. Not a projection for another business. We also work with <a href="'''+HS+'''markets/landscapers/">landscapers</a>, <a href="'''+HS+'''markets/painters/">painters</a>, <a href="'''+HS+'''markets/pest-control/">pest control</a>, <a href="'''+HS+'''markets/restoration-businesses/">restoration</a> and <a href="'''+HS+'''markets/movers/">moving</a> companies.</p></div></section>'''
HUBCOPY="When the AC stops working, a homeowner doesn't need another ad. They need someone they can trust. beMarketing is the home services marketing agency that makes HVAC, plumbing, roofing and electrical contractors easier to find and easier to choose."
EDITS=[
# --- homepage ---
('home hero: keyword kicker inside the H1','''<span class="eyebrow">Connected marketing / Since 2010</span><h1><span>More booked jobs.</span>''','''<h1><span class="eyebrow h1-kicker">Home Services &amp; Healthcare Marketing Agency / Since 2010</span><span>More booked jobs.</span>'''),
('home hero: paragraph','<p>For home services, healthcare, B2B and beyond. Strategy, creative and performance, connected.</p>','<p>A full-service marketing agency for home services, healthcare, B2B and beyond. Strategy, creative and performance, connected.</p>'),
('home cases: Carolina card becomes Frank\'s AC','''<img alt="Carolina Custom Air co-branded client mark" src="''',None),
('home cases: support card text','''<h3>One HVAC business.<br/>Four connected channels.</h3><p>Carolina Custom Air: SEO, paid advertising, social and email working from one plan.</p>
<div class="case-support-result"><strong>176 → 249</strong><span>Reported organic users<br/>February to April 2024</span></div>
<button class="textlink" data-go="carolina">Inside the Carolina Custom Air story</button></article>''','''<h3>One HVAC company.<br/>One quarter of managed LSA.</h3><p>Frank's AC: Local Services Ads managed week to week and tracked through to revenue.</p>
<div class="case-support-result"><strong>$56,292</strong><span>Attributed revenue from $1,787 in ad spend<br/>April to June 2026</span></div>
<a class="textlink" href="'''+L+'''/case-studies/franks-ac-case-study/">Inside the Frank's AC story</a>
<small>Attributed revenue for one client and one quarter. Not a projection.</small></article>'''),
('home who we help: H3s and trade links','''<h3>Home Services</h3><p>HVAC, plumbing, roofing and the trades. Turn local demand into the next enquiry.</p>''','''<h3>Home Services Marketing</h3><p><a href="'''+HS+'''markets/hvac/">HVAC</a>, <a href="'''+HS+'''markets/plumbers/">plumbing</a>, <a href="'''+HS+'''markets/roofers/">roofing</a>, <a href="'''+HS+'''markets/electricians/">electrical</a> and the trades. Turn local demand into the next enquiry.</p>'''),
('home who we help: healthcare','''<h3>Healthcare</h3><p>Practices, providers and specialties. Make the path to care clearer.</p>''','''<h3>Healthcare Marketing</h3><p>Practices, providers and specialties. Make the path to care clearer.</p>'''),
('home who we help: B2B','''<h3>B2B</h3><p>Business services and considered purchases.''','''<h3>B2B Marketing</h3><p>Business services and considered purchases.'''),
('home why: agency wording','''We connect your business goals to the plan, the work and the results, online and offline.</p></div>''','''As your marketing agency, we connect your business goals to the plan, the work and the results, online and offline.</p></div>'''),
('home peaks: foundation links','''<p>Brand image <span>·</span> Website <span>·</span> SEO <span>·</span> GEO</p>''','''<p>Brand image <span>·</span> <a href="'''+L+'''/how-we-help/build-your-brand/website-design/">Website</a> <span>·</span> <a href="'''+L+'''/how-we-help/get-more-leads/seo/">SEO</a> <span>·</span> <a href="'''+HS+'''services/ai-search/">GEO</a></p>'''),
('home peaks: lead generation links','''<p>Capture relevant demand through paid search, Local Services Ads where eligible, maps and social campaigns.</p>''','''<p>Capture relevant demand through <a href="'''+L+'''/how-we-help/get-more-leads/paid-search/">paid search</a>, <a href="'''+HS+'''services/local-services-ads/">Local Services Ads</a> where eligible, maps and social campaigns.</p>'''),
('home peaks: awareness link','''radio, TV, outdoor and programmatic media, selected for your audience.</p>''','''radio, TV, outdoor and programmatic <a href="'''+L+'''/how-we-help/attract-more-customers/media-buying/">media buying</a>, selected for your audience.</p>'''),
# --- home services interior draft ---
('hub hero: keyword kicker inside the H1','''<span class="eyebrow" id="sector-label">Home services marketing</span><h1 id="sector-title">The next search<br/>could be your<br/><span class="accent">next booked job.</span></h1>''','''<h1><span class="eyebrow h1-kicker" id="sector-label">Home Services Marketing Agency for Contractors</span><span id="sector-title">The next search<br/>could be your<br/><span class="accent">next booked job.</span></span></h1>'''),
('hub hero: paragraph','''id="sector-copy">When the AC stops working, a homeowner doesn't need another ad. They need someone they can trust. Make your business easier to find and easier to choose.</p>''','id="sector-copy">'+HUBCOPY+'</p>'),
('hub hero: script label',"home:{label:'Home services marketing',","home:{label:'Home Services Marketing Agency for Contractors',"),
('hub hero: script copy','''copy:"When the AC stops working, a homeowner doesn't need another ad. They need someone they can trust. Make your business easier to find and easier to choose.",''','copy:"'+HUBCOPY+'",'),
('hub hero: healthcare label',"health:{label:'Healthcare marketing',","health:{label:'Healthcare Marketing Agency',"),
('hub: marketing by trade section','<section class="section industry-fit">',TRADES+'<section class="section industry-fit">'),
('hub: contractor agency sentence','''A contractor's plan needs to reflect the work the business can actually take on.</p>''','''A contractor's plan needs to reflect the work the business can actually take on, and a contractor marketing agency should know the difference between a full board in July and an empty one in October.</p>'''),
('hub: agency FAQ','<details><summary>How much should we invest?</summary>','<details data-homeonly=""><summary>What does a home services marketing agency do?</summary><p class="muted">It runs the channels that bring a contractor work, usually SEO and Google Maps, Google Ads, Local Services Ads, the website and creative, as one plan. A good home services marketing company reports enquiries separately from confirmed bookings and revenue, and tells you which job types are worth advertising.</p></details><details><summary>How much should we invest?</summary>'),
]
import re
log=[]
for fn,title in (('index.html','Home Services &amp; Healthcare Marketing Agency | beMarketing'),('home-services.html','Home Services Marketing Agency for Contractors | beMarketing')):
    s=open(src_dir+'/'+fn,encoding='utf-8',errors='replace').read()
    s,n=re.subn(r'<title>.*?</title>','<title>'+title+'</title>',s,count=1,flags=re.S); assert n==1
    i=s.index('</head>'); s=s[:i]+CSS+'<script type="application/ld+json">'+json.dumps(LD)+'</script>'+s[i:]
    for name,a,b in EDITS:
        c=s.count(a)
        if b is None:  # swap the logo image that follows this marker
            if c==1:
                j=s.index(a)+len(a); k=s.index('"',j); s=s[:s.index(a)]+'<img alt="Frank\'s AC" style="background:#fff;padding:6px 10px;border-radius:4px" src="'+LOGO+s[k:]
            log.append((fn,name,c)); continue
        if c==1: s=s.replace(a,b)
        log.append((fn,name,c))
    open(out_dir+'/'+fn,'w',encoding='utf-8').write(s)
import shutil; shutil.copy(src_dir+'/interiors.html',out_dir+'/interiors.html')
for l in log: print(l)
