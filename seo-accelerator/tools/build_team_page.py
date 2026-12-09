import json,html,subprocess,sys
T={t['title']['raw']:t for t in json.load(open('team_raw.json'))}
TITLE={'Brandon Rost':'CEO & Founder','Alex Marella':'Digital Account Manager','Ashley Wilkinson':'Creative Team Lead & Sr. Graphic Designer','Erin Haughey':'Account Manager','Jamie Klejna':'Finance Manager','Jason Lubar':'Paid Advertising Manager','Jeff Cartago':'WordPress Web Developer','Jordyn Slocum':'Digital Team Lead','Marc Caparros':'SEO Specialist','Mariana Gabriel':'Paid Ad Specialist','Melissa Rodier':'Sr. Account Manager','Nadia Fajardo':'Video Editor','Nathan Weikel':'Brand Manager','Nicole Sarzaba':'Social Media Specialist','Renee Ebersole':'Accounting','Scott Vautrin':'Sr. Account Manager / Growth Specialist, Home Services Division','Shane Suniga':'SEO Specialist','Sofia Ivanko':'Social Media Coordinator','Traci Fisher':'Director of Client Services','Cecile Trusa':'Head of Web and SEO','Jed Bartolome':'Website Developer','Kevin Ambs':'Marketing Intern'}
NOPHOTO=['Traci Fisher','Cecile Trusa','Jed Bartolome','Kevin Ambs']
LEAD=['Brandon Rost','Traci Fisher','Cecile Trusa','Jordyn Slocum','Ashley Wilkinson','Jason Lubar','Nathan Weikel','Jamie Klejna']
GROUPS=[('Client Services','Your day-to-day contacts. They own the plan, the reporting and the results.',['Melissa Rodier','Scott Vautrin','Erin Haughey','Alex Marella']),
 ('Search and Paid Media','SEO, Google Ads, Local Services Ads and paid social.',['Marc Caparros','Shane Suniga','Mariana Gabriel']),
 ('Creative, Content and Social','Design, video, social content and the words on the page.',['Nadia Fajardo','Nicole Sarzaba','Sofia Ivanko','Kevin Ambs']),
 ('Web and Operations','The people who build the site and keep the agency running.',['Jeff Cartago','Jed Bartolome','Renee Ebersole'])]
used=LEAD+[n for g in GROUPS for n in g[2]]; assert sorted(used)==sorted(list(T)+NOPHOTO), set(T)^set(used)
def card(n,big=False):
    if n in NOPHOTO:
        e=html.escape
        return '<span class="tm-card tm-np%s"><span class="tm-photo tm-init" role="img" aria-label="%s"><span>%s</span></span><span class="tm-name">%s</span><span class="tm-role">%s</span></span>'%(' tm-lead' if big else '',e(n+', '+TITLE[n]),n[0],e(n),e(TITLE[n]))
    t=T[n]; fm=t['_embedded']['wp:featuredmedia'][0]; e=html.escape
    return ('<a class="tm-card%s" href="%s"><span class="tm-photo"><img src="%s" alt="%s" width="600" height="770" loading="lazy"></span>'
            '<span class="tm-name">%s</span><span class="tm-role">%s</span></a>')%(' tm-lead' if big else '',t['link'].replace('https://bemarketing.com',''),fm['source_url'],e(n+', '+TITLE[n]),e(n),e(TITLE[n]))
S='#bem-team'
CSS=(S+'{font-family:Montserrat,"Work Sans",Arial,sans-serif;color:#1a1818;font-size:17px;line-height:1.6}'+S+' *{box-sizing:border-box}'
+S+' .tm-wrap{max-width:1180px;margin:0 auto;padding:0 24px}'
+S+' .tm-hero{background:linear-gradient(135deg,#161616 0%,#2b2b2b 100%);color:#fff;padding:170px 0 70px}'
+S+' .tm-eyebrow{display:inline-block;color:#febf3b;font-size:13px;font-weight:700;letter-spacing:2px;text-transform:uppercase;margin-bottom:14px}'
+S+' h1{color:#fff;font-size:48px;font-weight:800;letter-spacing:-.5px;line-height:1.1;margin:0 0 18px;max-width:820px}'
+S+' .tm-hero p{font-size:19px;color:rgba(255,255,255,.9);max-width:720px;margin:0}'
+S+' .tm-sec{padding:64px 0}'+S+' .tm-sec.tm-dark{background:#161616;color:#fff}'+S+' .tm-sec.tm-alt{background:#f6f6f6}'
+S+' h2{font-size:32px;font-weight:800;margin:0 0 8px;color:inherit}'+S+' h2:after{content:"";display:block;width:56px;height:4px;background:#febf3b;margin-top:12px}'
+S+' .tm-sub{margin:14px 0 30px;max-width:720px;opacity:.85}'
+S+' h3{font-size:21px;font-weight:800;margin:0 0 4px;color:#1a1818}'+S+' .tm-group{margin-top:44px}'+S+' .tm-group:first-of-type{margin-top:26px}'+S+' .tm-gsub{margin:0 0 18px;color:#555;font-size:16px}'
+S+' .tm-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}'+S+' .tm-grid.tm-leads{grid-template-columns:repeat(4,1fr);gap:22px}'
+S+' .tm-card{display:block;text-decoration:none;color:inherit;background:#fff;border-radius:10px;overflow:hidden;border:1px solid #e6e6e6;transition:transform .15s ease,box-shadow .15s ease}'
+S+' .tm-card:hover{transform:translateY(-3px);box-shadow:0 10px 26px rgba(0,0,0,.14)}'
+S+' .tm-dark .tm-card{background:#222;border-color:#333}'
+S+' .tm-photo{display:block;background:#febf3b;aspect-ratio:1/1;overflow:hidden}'+S+' .tm-photo img{display:block;width:100%;height:100%;object-fit:cover;object-position:top center}'
+S+' .tm-init{display:flex;align-items:center;justify-content:center}'+S+' .tm-init span{display:flex;align-items:center;justify-content:center;width:46%;aspect-ratio:1/1.12;background:#161616;color:#febf3b;font-size:64px;font-weight:800;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%)}'+S+' .tm-np:hover{transform:none;box-shadow:none}'
+S+' .tm-name{display:block;font-weight:800;font-size:18px;padding:14px 16px 2px;color:#1a1818}'+S+' .tm-dark .tm-name{color:#fff;font-size:20px}'
+S+' .tm-role{display:block;font-size:14px;line-height:1.4;padding:0 16px 16px;color:#555}'+S+' .tm-dark .tm-role{color:#febf3b}'
+S+' .tm-cta{background:#161616;color:#fff;text-align:center;padding:64px 0}'+S+' .tm-cta h2{color:#fff}'+S+' .tm-cta h2:after{margin-left:auto;margin-right:auto}'+S+' .tm-cta p{max-width:620px;margin:16px auto 24px;opacity:.9}'
+S+' .tm-btn{display:inline-block;background:#febf3b;color:#1a1a1a!important;font-weight:700;padding:15px 30px;border-radius:8px;text-decoration:none!important;margin:6px}'
+S+' .tm-btn.tm-ghost{background:transparent;color:#fff!important;border:2px solid #febf3b}'
+'@media(max-width:1024px){'+S+' .tm-hero{padding:44px 0 54px}'+S+' .tm-grid{grid-template-columns:repeat(3,1fr)}}'
+'@media(max-width:1024px){'+S+' .tm-grid.tm-leads{grid-template-columns:repeat(3,1fr)}}'+'@media(max-width:767px){'+S+' .tm-init span{font-size:42px}'+S+' .tm-hero{padding:30px 0 44px}'+S+' h1{font-size:33px}'+S+' h2{font-size:26px}'+S+' .tm-sec{padding:44px 0}'+S+' .tm-grid,'+S+' .tm-grid.tm-leads{grid-template-columns:repeat(2,1fr);gap:14px}'+S+' .tm-name{font-size:16px;padding:12px 12px 2px}'+S+' .tm-role{font-size:13px;padding:0 12px 14px}'+S+' .tm-btn{display:block;margin:10px 0}}'
+'@media(prefers-reduced-motion:reduce){'+S+' .tm-card{transition:none}}')
H=['<div id="bem-team"><style>'+CSS+'</style>',
 '<div class="tm-hero"><div class="tm-wrap"><span class="tm-eyebrow">The beHive</span><h1>Meet the Team Behind Your Marketing</h1><p>One team handles your strategy, search, advertising, creative and website. These are the people who plan the work, do the work and report on what it produced.</p></div></div>',
 '<div class="tm-sec tm-dark"><div class="tm-wrap"><h2>Leadership</h2><p class="tm-sub">The people who set the direction and lead each department.</p><div class="tm-grid tm-leads">'+''.join(card(n,True) for n in LEAD)+'</div></div></div>',
 '<div class="tm-sec tm-alt"><div class="tm-wrap"><h2>The team on your account</h2><p class="tm-sub">Every client works with specialists from each of these groups, not one generalist.</p>']
for g,sub,ns in GROUPS:
    H.append('<div class="tm-group"><h3>%s</h3><p class="tm-gsub">%s</p><div class="tm-grid">%s</div></div>'%(html.escape(g),html.escape(sub),''.join(card(n) for n in ns)))
H.append('</div></div>')
H.append('<div class="tm-cta"><div class="tm-wrap"><h2>Want this team on your marketing?</h2><p>We will review your search visibility, ads and website and show you what we would fix first.</p><a class="tm-btn" href="/free-marketing-audit/">Get a Free Marketing Audit</a><a class="tm-btn tm-ghost" href="/careers/">Join the team</a></div></div></div>')
out=''.join(H); open('team_new.html','w').write(out); print(len(out),'people',len(used))
if '--stage' in sys.argv:
    pp=json.load(open('proof_pages.json'))
    body={'title':'Meet Our Team (review draft)','slug':'meet-our-team-draft','status':'publish','password':'beHive-fe45b6','template':'elementor_header_footer','content':out,'meta':{'_yoast_wpseo_meta-robots-noindex':'1','_yoast_wpseo_meta-robots-nofollow':'1'}}
    json.dump(body,open('_p.json','w'))
    url='https://bemarketing.com/wp-json/wp/v2/pages'+('/%d'%pp['team_draft'] if 'team_draft' in pp else '')+'?_fields=id,link,status'
    r=json.loads(subprocess.run(['curl','-s','-K','auth.cfg','-X','POST','-H','Content-Type: application/json','--data-binary','@_p.json',url],capture_output=True,text=True).stdout)
    print(r); pp['team_draft']=r['id']; json.dump(pp,open('proof_pages.json','w'))
