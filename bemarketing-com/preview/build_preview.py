import re, pathlib
R=pathlib.Path('/home/user/beMarketing-block-theme/bemarketing-com')
rd=lambda p:(R/p).read_text()
def clean(s):
    s=re.sub(r'<!--.*?-->','',s,flags=re.S)
    s=re.sub(r'<script>.*?</script>','',s,flags=re.S)
    return s
css=''.join(rd(f'section-{i}/section-{i}.css') for i in range(1,6))

home_hero=clean(rd('section-1/home-hero-and-fit.html'))
hero, fit = home_hero.split('<div class="wp-block-group be-s1 be-fit">',1)
fit='<div class="wp-block-group be-s1 be-fit">'+fit
proof=rd('section-3/proof-blocks.html')
blocks=re.split(r'<!-- ===== \d\. .*?-->',proof,flags=re.S)
stat=clean(blocks[1]); cases=clean(blocks[2]); vids=clean(blocks[3]); awards=clean(blocks[4])
ladder=clean(rd('section-2/blueprint-ladder.html'))
conv=clean(rd('section-4/conversion-block.html'))
geo=clean(rd('section-5/geo-strip.html'))
guide=clean(rd('section-5/guide-block.html'))
fhome=clean(rd('section-5/founder-home.html'))
fabout=clean(rd('section-5/founder-about.html'))
hc=clean(rd('section-1/healthcare-hero.html'))
other=clean(rd('section-1/other-industries.html'))
trade=clean(rd('section-5/trade-hero-template.html'))
fill={'{EYEBROW}':'HVAC marketing','{H1_LINE_1}':'Fill the schedule.','{H1_LINE_2}':'Not just the inbox.',
 '{SUBHEAD}':'Marketing for independent HVAC companies that keeps techs busy past the heat wave and the first cold snap, with every replacement lead tracked to the job.',
 '{TRADE_SLUG}':'hvac','{TRADE}':'HVAC','{METRIC_TYPE}':'Attributed revenue','{STAT}':'$56,292',
 '{CLIENT_LINE}':"Frank's AC, April to June 2026",'{CASE_SENTENCE}':'Revenue attributed to managed Local Services Ads on $1,787 in ad spend.',
 '{CASE_URL}':'/case-studies/franks-ac-case-study/'}
for k,v in fill.items(): trade=trade.replace(k,v)

beline_eps=[('The 1% Mindset (ft. Rutter Roofing)','Full episode','iQBdQ5L77W8'),
 ('Rebranding and Scaling a 40-Year Trades Business (ft. KJ Doors)','29:45','hfii-yfjV6s'),
 ('The Truth About Customer Lifetime Value (ft. Porter Family Exteriors)','32:04','MmDUCgiADqo')]
honey_eps=[('Surviving The Spiciest Sauce Ever | Hot Honey Ep. 6','36:10','siwm-Ew2vIw'),
 ('Can Sales Survive Without Marketing? | Hot Honey Ep. 5','23:01','SyuCIj680OY'),
 ('How to Reach Your Marketing Audience While Eating Spicy Tenders','21:27','EzXIwuPOgQk')]
def series(eyebrow,name,tag,btn,btnhref,eps,more,dark):
    cards=''.join(f'<a class="ep" href="https://www.youtube.com/watch?v={i}"><span class="ep__thumb"><span class="ep__len">{l}</span></span><b>{t}</b><span class="ep__go">Watch on YouTube ↗</span></a>' for t,l,i in eps)
    m=''.join(f'<a href="{h}">{t}</a>' for t,h in more)
    return f'''<section class="be-s1 be-sec {'be-sec--dark' if dark else ''} series"><div class="be-sec__inner">
<div class="series__head"><div><p class="be-eyebrow"{'' if dark else ' style="color:#00497c"'}>{eyebrow}</p><h2>{name}</h2><p class="series__tag">{tag}</p></div><a class="series__btn" href="{btnhref}">{btn}</a></div>
<div class="eps">{cards}</div>{f'<p class="series__more">{m}</p>' if m else ''}</div></section>'''
beline=series('The beLine Podcast','The beLine','Owners on what actually grew the business.','All episodes','https://bemarketing.com/beline-podcast/',beline_eps,
 [('Turn Dormant Leads Into Booked Appointments With AI (ft. Hatch)','https://www.youtube.com/watch?v=131xGpaIVYA'),('The Secret to Trust in Healthcare Marketing (ft. Sobriety Solutions)','https://www.youtube.com/watch?v=OZ6RQkf1TjM'),('All episodes on YouTube ↗','https://www.youtube.com/playlist?list=PLBPTbPgkVGD_Kxu6liPPG7Sn6x1KgxxEs')],False)
honey=series('Fresh from the Hive','Hot Honey','Big marketing conversations. A little extra heat.','Visit our YouTube channel','https://www.youtube.com/channel/UCuW-PoxSLBwv8GovcJkfacw/videos',honey_eps,[],True)

hc_results='''<section class="be-s1 be-sec be-sec--grey" id="results"><div class="be-sec__inner"><p class="be-eyebrow" style="color:#00497c">Results</p><h2>Healthcare marketing results</h2><div class="be-cases">
<article class="be-case"><span class="be-tag">Patient conversions</span><p class="be-case__stat">4,078</p><p>Z Urology. Five clinics, about 50 condition-specific ad groups, 11 months, $7.36 cost per lead.</p><a href="/case-studies/z-urology-scaling-paid-search-for-multi-location-urology-clinics/">Read the case study →</a></article>
<article class="be-case"><span class="be-tag">Weekly referrals</span><p class="be-case__stat">10 → 19 to 25</p><p>Guide to Wellness. Behavioral health referrals at about $53 per lead.</p><a href="/case-studies/guide-to-wellness-casestudy-2/">Read the case study →</a></article>
<article class="be-case"><span class="be-tag">Leads</span><p class="be-case__stat">1,096</p><p>A multi-location orthodontic practice. Meta ads built for calls and forms, about $51.33 per lead.</p><a href="/case-studies/scaling-patient-volume-for-a-premier-orthodontic-practice/">Read the case study →</a></article>
</div><p class="be-policy"><strong>How we report results:</strong> we report what your marketing booked, not just what it clicked. When a result is leads or calls, we label it that way.</p></div></section>'''
hvac_body='''<section class="be-s1 be-sec"><div class="be-sec__inner"><h2>HVAC marketing is a capacity problem as much as a lead problem.</h2>
<p style="max-width:42rem">The rest of the live HVAC page stays as it is: what we manage, results with names and numbers, how we tie HVAC marketing to revenue, the first 90 days, and FAQs. More HVAC results already on that page:</p>
<div class="be-cases"><article class="be-case"><span class="be-tag">Leads</span><p class="be-case__stat">512</p><p>Advanced Comfort Specialists. Leads from Google Ads and Local Services Ads.</p><a href="/case-studies/advancedcomfortspecialists/">Read the case study →</a></article>
<article class="be-case"><span class="be-tag">Page conversions</span><p class="be-case__stat">14 → 140</p><p>Unique Indoor Comfort. Cooling service page conversions, July year over year.</p><a href="/case-studies/unique-indoor-comfort/">Read the case study →</a></article>
<article class="be-case"><span class="be-tag">Organic lead actions</span><p class="be-case__stat">182</p><p>PCG Mechanical. Organic lead actions in 2025, Google Business Profile calls up 12% year over year.</p><a href="/case-studies/pcg-mechanical/">Read the case study →</a></article></div></div></section>'''
pricing_rows=[('Blueprint Essential','$2,750/mo'),('Blueprint Deluxe','$4,000/mo'),('Blueprint Premium','$6,500/mo'),('Paid Search (Google Ads + Microsoft Ads)','$1,500/mo flat, ad spend separate'),('Local SEO','$1,000 to $3,000/mo'),('Google Business Profile','$500 setup, then $500/mo'),('Website design','$5,000 to $15,000+, one time'),('Direct mail','$0.60 to $0.75 per piece')]
pricing_list='<section class="be-s1 be-sec be-sec--grey"><div class="be-sec__inner"><p class="be-eyebrow" style="color:#00497c">Pricing</p><h2>What home services marketing costs.</h2><ul class="plist">'+''.join(f'<li><span>{a}</span><b>{b}</b></li>' for a,b in pricing_rows)+'</ul><p style="font-size:.9rem;color:#5c5c5c">Ad spend is never included. You control it.</p></div></section>'

views={
 'home':hero+stat+geo+fit+ladder+cases+vids+awards+fhome+beline+honey+guide+conv,
 'healthcare':hc+hc_results+conv,
 'pricing':ladder+pricing_list+conv,
 'hvac':trade+ladder+hvac_body+conv,
 'other-industries':other,
 'about':fabout,
}
# link rewriting
route={'/':'#home','/who-we-help/healthcare/':'#healthcare','/how-we-help/pricing-estimates/':'#pricing','/who-we-help/home-services/markets/hvac/':'#hvac','/who-we-help/other-industries/':'#other-industries','/about/':'#about','/about/#founder':'#about'}
def relink(s):
    def f(m):
        h=m.group(1)
        if h.startswith('/free-marketing-audit/'): return 'href="#get-started"'
        if h=='#bs-form': return 'href="#get-started"'
        if h.startswith('/how-we-help/pricing-estimates/#'): return 'href="#pricing"'
        if h in route: return f'href="{route[h]}"'
        if h.startswith('/'): return f'href="https://bemarketing.com{h}" data-ext'
        return m.group(0)
    return re.sub(r'href="([^"]*)"',f,s)
def todo(s):
    return re.sub(r'\[CONFIRM: ([^\]]+)\]',r'<mark class="todo" title="Still open">Needs: \1</mark>',s)
body=''.join(f'<main class="view" id="v-{k}" data-view="{k}" hidden>{todo(relink(v)).replace(" id=\"blueprint\""," data-anchor=\"blueprint\"").replace(" id=\"get-started\""," data-anchor=\"get-started\"").replace(" id=\"guide\""," data-anchor=\"guide\"").replace(" id=\"results\""," data-anchor=\"results\"").replace(" id=\"founder\""," data-anchor=\"founder\"")}</main>' for k,v in views.items())

nav=[('Home Services','#hvac'),('Healthcare','#healthcare'),('Pricing','#pricing'),('Our Work','https://bemarketing.com/case-studies/'),('About','#about'),('Other industries','#other-industries')]
navhtml=''.join(f'<a href="{h}">{t}</a>' for t,h in nav)
footer='''<footer class="ft"><div class="ft__in"><div><b class="logo">be<span>Marketing</span></b><p>1000 Germantown Pike, Suite G-2<br>Plymouth Meeting, PA 19462</p><p>(484) 261-1149</p></div>
<div><h4>Who we help</h4><a href="#hvac">Home services</a><a href="#healthcare">Healthcare</a><a href="#other-industries">Other industries</a></div>
<div><h4>Company</h4><a href="#about">About</a><a href="#pricing">Pricing</a><a href="https://bemarketing.com/case-studies/">Case studies</a><a href="https://bemarketing.com/web-tickets/">Submit a Web Ticket</a></div></div></footer>'''
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>bemarketing.com redesign preview</title>
<meta name="claude:search" content="A clickable preview of a redesigned marketing agency website for home services contractors, with homepage, healthcare, pricing, HVAC and other industries pages. Black and yellow brand bands, program ladder with prices, case study cards, awards and a lead form. Like a staging site or website mockup.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Work+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light}}*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:#fff;color:#000;font:16px/1.55 "Work Sans",Calibri,Arial,sans-serif;overflow-x:clip}}
{css}
:root{{--be-head:"Work Sans","Calibri",Arial,sans-serif}}
.be-s1 h1,.be-s1 h2,.be-s1 h3{{font-weight:700;letter-spacing:-.01em}}
.pv{{margin:0;background:#febf3b;color:#000;font-size:13px;padding:8px 16px;text-align:center}}
.pv b{{font-weight:700}}
.hd{{position:sticky;top:0;z-index:50;background:#000;color:#fff;border-bottom:1px solid #222}}
.hd__in{{max-width:1240px;margin:0 auto;display:flex;align-items:center;gap:12px;padding:6px 16px;min-height:60px}}
.logo{{font-size:1.35rem;font-weight:700;color:#fff;text-decoration:none;margin-right:auto}}.logo span{{color:#febf3b}}
.nav{{display:none;gap:4px}}.nav a{{color:#fff;text-decoration:none;font-weight:600;font-size:.92rem;padding:10px}}.nav a:hover,.nav a[aria-current]{{color:#febf3b}}
.hd__cta{{display:none;background:#febf3b;color:#000;font-weight:700;text-decoration:none;padding:10px 16px;border-radius:6px}}
.burger{{background:none;border:1px solid #444;color:#fff;border-radius:6px;min-width:44px;min-height:44px;font-size:1.2rem;cursor:pointer}}
.drawer{{display:grid;background:#000;border-top:1px solid #222;padding:8px 16px 16px}}.drawer a{{color:#fff;text-decoration:none;font-weight:600;padding:12px 0;border-bottom:1px solid #1d1d1d}}
.drawer[hidden]{{display:none}}
@media(min-width:1000px){{.nav,.hd__cta{{display:flex}}.burger,.drawer{{display:none!important}}}}
mark.todo{{background:#fff3c4;color:#7a4b00;border:1px dashed #c98a00;border-radius:3px;padding:0 4px;font-size:.85em;font-weight:600;font-family:"Work Sans",sans-serif;line-height:1.4}}
.series__head{{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:12px;margin-bottom:20px}}
.series__head h2{{margin:0}}.series__tag{{margin:6px 0 0;color:inherit;opacity:.8}}
.series__btn{{font-weight:700;color:#007cc4;text-decoration:none;padding:10px 0}}.be-sec--dark .series__btn{{color:#febf3b}}
.eps{{display:grid;grid-auto-flow:column;grid-auto-columns:80%;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px}}
.ep{{scroll-snap-align:start;display:flex;flex-direction:column;gap:8px;text-decoration:none;color:inherit}}
.ep__thumb{{position:relative;aspect-ratio:16/9;border-radius:6px;background:linear-gradient(135deg,#00497c,#007cc4)}}.be-sec--dark .ep__thumb{{background:linear-gradient(135deg,#3a2a00,#febf3b)}}
.ep__thumb:after{{content:"▶";position:absolute;left:12px;bottom:12px;width:40px;height:40px;border-radius:50%;background:#febf3b;color:#000;display:flex;align-items:center;justify-content:center}}
.ep__len{{position:absolute;right:8px;bottom:8px;background:#000;color:#fff;font-size:.75rem;padding:2px 6px;border-radius:3px}}
.ep b{{font-size:1rem;line-height:1.3}}.ep__go{{font-size:.85rem;font-weight:600;color:#007cc4}}.be-sec--dark .ep__go{{color:#febf3b}}
.series__more{{display:flex;flex-wrap:wrap;gap:6px 20px;margin:16px 0 0}}.series__more a{{color:#007cc4;font-weight:600;text-decoration:none;padding:6px 0}}
@media(min-width:800px){{.eps{{grid-auto-flow:row;grid-template-columns:repeat(3,minmax(0,1fr))}}}}
.be-vid__frame{{background:linear-gradient(160deg,#1a1a1a,#00497c)}}
.plist{{list-style:none;padding:0;margin:20px 0;display:grid;gap:8px}}.plist li{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 16px;background:#fff;border-radius:4px;padding:14px 16px}}.plist b{{color:#00497c}}
.ft{{background:#000;color:#bdbdbd;padding:40px 16px 96px}}.ft__in{{max-width:1240px;margin:0 auto;display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}}
.ft h4{{color:#fff;margin:0 0 8px}}.ft a{{display:block;color:#fff;text-decoration:none;padding:6px 0}}.ft p{{margin:8px 0}}
.toast{{position:fixed;left:50%;bottom:72px;transform:translateX(-50%);background:#00497c;color:#fff;padding:12px 16px;border-radius:6px;font-weight:600;z-index:1000;max-width:90vw}}
.be-hdr-phone span{{position:static;width:auto;height:auto;clip:auto}}
@media(max-width:999px){{.be-hdr-phone span{{display:none}}}}
@media(prefers-reduced-motion:reduce){{*{{scroll-behavior:auto!important}}}}
</style></head><body>
<p class="pv"><b>Preview.</b> Not the live site. Dashed yellow tags are the items still open.</p>
<header class="hd"><div class="hd__in"><a class="logo" href="#home">be<span>Marketing</span></a><nav class="nav" aria-label="Main">{navhtml}</nav>
<a class="be-hdr-phone" href="tel:+14846144066" aria-label="Call 484-614-4066"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg><span>484-614-4066</span></a>
<a class="hd__cta" href="#get-started">Get my plan</a><button class="burger" id="burger" aria-expanded="false" aria-controls="drawer" aria-label="Menu">☰</button></div>
<nav class="drawer" id="drawer" hidden aria-label="Mobile">{navhtml}<a href="https://bemarketing.com/web-tickets/">Clients: Submit a Web Ticket</a></nav></header>
{body}
{footer}
<nav class="be-callbar" aria-label="Quick contact"><a href="tel:+14846144066">Call 484-614-4066</a><a href="#get-started" class="be-callbar__cta">Get my plan</a></nav>
<script>{{
const views=[...document.querySelectorAll('.view')];const names=views.map(v=>v.dataset.view);
const drawer=document.getElementById('drawer'),burger=document.getElementById('burger');
const anchors={{'get-started':'get-started',blueprint:'blueprint',guide:'guide',results:'results',founder:'founder'}};
let cur='home';
function show(n){{cur=n;views.forEach(v=>v.hidden=v.dataset.view!==n);document.querySelectorAll('.nav a,.drawer a').forEach(a=>{{a.toggleAttribute('aria-current',a.getAttribute('href')==='#'+n)}});window.scrollTo(0,0);}}
function jump(a){{const v=document.getElementById('v-'+cur);let el=v.querySelector('[data-anchor="'+a+'"]');if(!el&&a==='get-started'){{show('home');el=document.querySelector('#v-home [data-anchor="get-started"]');}}if(!el&&a==='blueprint'){{show('pricing');el=document.querySelector('#v-pricing [data-anchor="blueprint"]');}}if(el)el.scrollIntoView({{behavior:'smooth'}});}}
function route(){{const h=location.hash.slice(1);if(names.includes(h))show(h);else if(!h)show('home');}}
document.addEventListener('click',e=>{{const a=e.target.closest('a');if(!a)return;const h=a.getAttribute('href')||'';
 if(h.startsWith('#')&&anchors[h.slice(1)]){{e.preventDefault();jump(h.slice(1));drawer.hidden=true;return;}}
 if(h.startsWith('#')){{drawer.hidden=true;burger.setAttribute('aria-expanded','false');}}
 if(h.startsWith('tel:')){{e.preventDefault();toast('Calls 484-614-4066 on the live site.');}}}});
burger.addEventListener('click',()=>{{drawer.hidden=!drawer.hidden;burger.setAttribute('aria-expanded',String(!drawer.hidden));}});
function toast(t){{const d=document.createElement('div');d.className='toast';d.textContent=t;document.body.appendChild(d);setTimeout(()=>d.remove(),2600);}}
document.querySelectorAll('form').forEach(f=>f.addEventListener('submit',e=>{{e.preventDefault();toast('Preview only. On the live site this goes to step 2 of the form.');}}));
document.querySelectorAll('.be-book').forEach(b=>b.addEventListener('click',()=>toast('The HighLevel calendar loads here on the live site.')));
document.querySelectorAll('.be-vid__frame').forEach(b=>{{const id=b.dataset.yt||'';b.addEventListener('click',()=>{{if(/^[\\w-]{{11}}$/.test(id))window.open('https://www.youtube.com/watch?v='+id,'_blank');else toast('Video link still needed.');}});}});
window.addEventListener('hashchange',route);route();
}}</script></body></html>'''

s=html
s=re.sub(r'<button class="be-vid__frame" data-yt="([\w-]{11})" aria-label="([^"]*)"></button>',r'<a class="be-vid__frame" href="https://www.youtube.com/watch?v=\1" aria-label="\2"></a>',s)
s=re.sub(r'<button class="be-vid__frame" data-yt="<mark.*?</button>','<span class="be-vid__frame" role="img" aria-label="Pullman Plumbing video, link still needed"></span>',s,flags=re.S)
s=re.sub(r'<img src="/wp-content/uploads/\{path\}/brandon-new.png" alt="([^"]*)"[^>]*>',r'<div class="headshot" role="img" aria-label="\1">Brandon headshot<br><small>brandon-new.png on the live site</small></div>',s)
s=s.replace('</style>','.headshot{width:100%;max-width:320px;aspect-ratio:1;border-radius:6px;border-bottom:6px solid #febf3b;background:#1a1a1a;color:#bdbdbd;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font-weight:600}.headshot small{font-weight:400;color:#8a8a8a}</style>',1)
s=re.sub(r"document.querySelectorAll\('.be-vid__frame'\).*?\}\);\}\);\n?","",s,flags=re.S)
html=s

out=R/'preview/index.html'; out.write_text(html); print(len(html))
