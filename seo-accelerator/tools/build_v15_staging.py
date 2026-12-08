"""Build the v15 homepage as an Elementor staging page (one HTML widget per section).
usage: build_home.py <v15 index.html> <Assets dir> <auth.cfg> <page id> [--dry]"""
import re,sys,json,hashlib,base64,os,subprocess,secrets
SRC,ASSETS,AUTH,PID=sys.argv[1:5]; DRY='--dry' in sys.argv
B='https://bemarketing.com'
API=B+'/wp-json/wp/v2/'
PRE='body.page-id-%s'%PID
s=open(SRC,encoding='utf-8',errors='replace').read()

# ---------- assets ----------
CACHE='assets.json'; cache=json.load(open(CACHE)) if os.path.exists(CACHE) else {}
names={hashlib.md5(open(os.path.join(ASSETS,f),'rb').read()).hexdigest():f for f in os.listdir(ASSETS) if os.path.isfile(os.path.join(ASSETS,f))}
EXT={'image/webp':'webp','image/png':'png','image/jpeg':'jpg','video/mp4':'mp4'}
def up(m):
    mime,b64=m.group(1),m.group(2)
    if mime not in EXT: return m.group(0)          # fonts stay inline
    raw=base64.b64decode(b64); h=hashlib.md5(raw).hexdigest()
    if h not in cache:
        base=re.sub(r'[^a-z0-9.-]+','-',names.get(h,'asset-%s.%s'%(h[:8],EXT[mime])).lower())
        fn='bem-v15-'+base
        if not fn.endswith('.'+EXT[mime]): fn=fn.rsplit('.',1)[0]+'.'+EXT[mime]
        os.makedirs('up',exist_ok=True); p=os.path.join('up',fn); open(p,'wb').write(raw)
        if DRY: cache[h]=B+'/DRY/'+fn
        else:
            r=subprocess.run(['curl','-s','-K',AUTH,'-X','POST',API+'media','-H','Content-Disposition: attachment; filename="%s"'%fn,'-H','Content-Type: '+mime,'--data-binary','@'+p],capture_output=True,text=True)
            d=json.loads(r.stdout); cache[h]=d['source_url'].replace('http://','https://'); print('uploaded',d['id'],cache[h],file=sys.stderr)
            json.dump(cache,open(CACHE,'w'),indent=1)
    return cache[h]
s=re.sub(r'data:([a-z]+/[a-z0-9.+-]+);base64,([A-Za-z0-9+/=]{80,})',up,s)

# ---------- css ----------
css='\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
css=css.replace('body:has([data-page="home"].current) ','')
ANC=re.compile(r'(?<![\w.#\-\[="\':])a(?![\w\-])')
BTN=re.compile(r'(?<![\w.#\-\[="\'])button(?![\w\-])')
def sel(x):
    x=x.strip()
    if not x: return x
    if x.startswith(':root') or x.startswith('html'): return x
    if re.match(r'body(?![\w-])',x): out=PRE+x[4:]
    else: out=PRE+' '+x
    out=ANC.sub('a:not(:where(.bx))',out)
    if BTN.search(x): out+=','+BTN.sub('a:where(.bx)',out)
    return out
def scope(c):
    out=[];i=0;n=len(c)
    while i<n:
        j=c.find('{',i)
        if j<0: out.append(c[i:]);break
        head=c[i:j].strip()
        # find matching brace
        d=1;k=j+1
        while k<n and d:
            if c[k]=='{':d+=1
            elif c[k]=='}':d-=1
            k+=1
        body=c[j+1:k-1]
        if head.startswith('@'):
            if re.match(r'@(media|supports|layer|container)',head): out.append(head+'{'+scope(body)+'}')
            else: out.append(head+'{'+body+'}')
        else:
            # split selectors on top-level commas
            parts=[];dep=0;cur=''
            for ch in head:
                if ch in '([':dep+=1
                elif ch in ')]':dep-=1
                if ch==',' and dep==0: parts.append(cur);cur=''
                else: cur+=ch
            parts.append(cur)
            out.append(','.join(sel(p) for p in parts)+'{'+body+'}')
        i=k
    return ''.join(out)
_f=[]
def _tok(m): _f.append(m.group(0)); return '@@F%d@@'%(len(_f)-1)
css=re.sub(r'data:font/[^\'")]+',_tok,css)
css=re.sub(r'(?<![\w-])Montserrat(?![\w-])','MontserratV15',css); css=re.sub(r'(?<![\w-])Aleo(?![\w-])','AleoV15',css)
css=re.sub(r'(?<![\w-])--(?=[a-zA-Z])','--b15-',css)
css=scope(css)
css=re.sub(r'@@F(\d+)@@',lambda m:_f[int(m.group(1))],css)
css+=(':where(%(p)s) a:where(.bx){display:inline-block;padding:1px 6px;color:inherit;font:inherit;;text-decoration:none;text-align:center;box-sizing:border-box;cursor:pointer}'
      '%(p)s{overflow-x:clip}%(p)s .e-con.bem15{--padding-top:0px;--padding-bottom:0px;--padding-left:0px;--padding-right:0px;--gap:0px;padding:0;display:block;max-width:none;width:100%%}'
      '%(p)s .e-con.bem15>.e-con-inner{max-width:none;padding:0;display:block}'
      '%(p)s .elementor-widget-html{width:100%%;max-width:none}'
      '%(p)s .page{display:block}')%{'p':PRE}

# ---------- body ----------
b=s[s.index('<body>')+6:s.rindex('</body>')]
b=re.sub(r'<script.*?</script>','',b,flags=re.S)
m=b.index('<main'); h0=b.index('<div class="page',m); h1=b.index('<div class="page',h0+10); f=b.index('<section class="cta')
top=b[:m]; home=b[h0:h1]; tail=b[f:]
home=home[home.index('>')+1:home.rindex('</div>')]

GO={'home':'/','carolina':'/case-studies/franks-ac-case-study/','pediatrics':'/case-studies/hello-pediatrics/','work':'/case-studies/gastec-case-study/',
    'stories':'/case-studies/','ai-search':'/who-we-help/home-services/services/ai-search/','services':'/how-we-help/','resources':'/blog/',
    'contact':'/contact/','team':'/meet-our-team/','reviews':'/about/','awards':'/about/','podcast':'/beline-podcast/'}
JUMP={'services-found':'/how-we-help/get-more-leads/','services-connected':'/how-we-help/re-engage-your-customers/','services-attract':'/how-we-help/attract-more-customers/'}
INT={'b2b':'/who-we-help/business-services/','other-industries':'/who-we-help/','hvac':'/who-we-help/home-services/markets/hvac/','plumbing':'/who-we-help/home-services/markets/plumbers/',
     'roofing':'/who-we-help/home-services/markets/roofers/','dental':'/who-we-help/healthcare/markets/dentists/','cardiology':'/who-we-help/healthcare/markets/cardiologists/',
     'addiction':'/who-we-help/healthcare/markets/addiction-centers/','goal-leads':'/how-we-help/get-more-leads/','goal-attract':'/how-we-help/attract-more-customers/',
     'goal-brand':'/how-we-help/build-your-brand/','goal-retain':'/how-we-help/re-engage-your-customers/','goal-measure':'/how-we-help/track-your-results/',
     'seo':'/how-we-help/get-more-leads/seo/','paid-search':'/how-we-help/get-more-leads/paid-search/','websites':'/how-we-help/build-your-brand/website-design/',
     'branding':'/how-we-help/build-your-brand/','social-email':'/how-we-help/attract-more-customers/social-media/','reporting':'/how-we-help/track-your-results/real-time-reporting/',
     'audit':'/contact/'}
used=set()
def btn(mm):
    attrs,inner=mm.group(1),mm.group(2)
    go=re.search(r'data-go="([^"]+)"',attrs).group(1)
    sec=re.search(r'data-sector="([^"]+)"',attrs); jp=re.search(r'data-jump="([^"]+)"',attrs)
    if go=='industries': url='/who-we-help/healthcare/' if sec and sec.group(1)=='health' else '/who-we-help/home-services/'
    elif jp: url=JUMP[jp.group(1)]
    else: url=GO[go]
    used.add(url)
    attrs=re.sub(r'\s*(data-go|data-sector|data-jump|data-interest|type)="[^"]*"','',attrs)
    if 'class="' in attrs: attrs=attrs.replace('class="','class="bx ',1)
    else: attrs+=' class="bx"'
    return '<a href="%s%s"%s>%s</a>'%(B,url,attrs,inner)
def links(x):
    x=re.sub(r'<button((?:(?!>)[^<])*data-go="[^"]+"[^>]*)>(.*?)</button>',btn,x,flags=re.S)
    def a(mm):
        k=mm.group(1); used.add(INT[k]); return 'href="%s%s"'%(B,INT[k])
    x=re.sub(r'<button((?:(?!>)[^<])*)\sdata-guide="[^"]+"([^>]*)>(.*?)</button>',lambda mm:'<a href="%s/blog/" class="bx"%s%s>%s</a>'%(B,mm.group(1).replace(' type="button"',''),mm.group(2).replace(' type="button"',''),mm.group(3)),x,flags=re.S)
    x=re.sub(r'href="interiors\.html#([^"]+)"',a,x)
    x=re.sub(r'(<a[^>]*?)\s*data-go="home"([^>]*?)href="#home"',r'\1\2href="%s/"'%B,x)
    x=x.replace('href="#home"','href="%s/"'%B)
    return x
top,home,tail=links(top),links(home),links(tail)
assert 'data-go' not in top+home+tail, re.findall(r'<[^>]*data-go[^>]*>',top+home+tail)[:5]
assert 'interiors.html' not in top+home+tail
# search button -> site search link
top=re.sub(r'<button([^>]*class="header-search"[^>]*)>(.*?)</button>',lambda mm:'<a href="%s/?s="%s>%s</a>'%(B,mm.group(1).replace('class="header-search"','class="bx header-search"').replace(' type="button"',''),mm.group(2)),top,flags=re.S)
tail=re.sub(r'<dialog class="concept-search".*?</dialog>','',tail,flags=re.S)

JS=r"""<script>(function(){var d=document,nav=d.querySelector('.navlinks'),menu=d.querySelector('.menu');
if(menu)menu.addEventListener('click',function(){var o=nav.classList.toggle('open');menu.setAttribute('aria-expanded',o)});
function pos(){if(innerWidth>800)d.documentElement.style.setProperty('--b15-mega-top',Math.ceil(nav.getBoundingClientRect().bottom+16)+'px')}
d.querySelectorAll('.nav-group').forEach(function(g){g.addEventListener('toggle',function(){if(g.open){pos();d.querySelectorAll('.nav-group').forEach(function(o){if(o!==g)o.open=false})}})});
d.addEventListener('keydown',function(e){if(e.key==='Escape')d.querySelectorAll('.nav-group[open]').forEach(function(g){g.open=false;g.querySelector('summary').focus()})});
d.addEventListener('click',function(e){if(!e.target.closest('.navlinks'))d.querySelectorAll('.nav-group[open]').forEach(function(g){g.open=false})});
d.querySelectorAll('.nav-group>summary').forEach(function(s){s.addEventListener('click',pos)});addEventListener('resize',pos);
var h=d.querySelector('.retained-header');function sync(){h.classList.toggle('scrolled',scrollY>20)}addEventListener('scroll',sync,{passive:true});sync();
var dlg=d.querySelector('.client-access-dialog');if(dlg){d.querySelectorAll('.client-login-button,.footer-client-login').forEach(function(b){b.addEventListener('click',function(){dlg.showModal()})});dlg.querySelector('.close-client-access').onclick=function(){dlg.close()}}
var film=d.getElementById('hero-film'),ft=d.querySelector('.film-toggle');if(film&&ft){var sf=function(){ft.textContent=film.paused?'Enable motion':'Pause motion';ft.setAttribute('aria-label',film.paused?'Play background video':'Pause background video')};ft.addEventListener('click',function(){if(film.paused)film.play().catch(function(){});else film.pause()});film.addEventListener('play',sf);film.addEventListener('pause',sf);if(!matchMedia('(prefers-reduced-motion: reduce)').matches)film.play().catch(function(){});sf()}
d.querySelectorAll('.motion-marquee').forEach(function(root){var button=root.querySelector('.marquee-toggle');root.querySelectorAll('.marquee-belt').forEach(function(belt){var group=belt.querySelector('.marquee-group'),copy=group.cloneNode(true);copy.setAttribute('aria-hidden','true');copy.inert=true;copy.querySelectorAll('img').forEach(function(i){i.alt=''});belt.appendChild(copy);function measure(){var w=group.getBoundingClientRect().width;if(w){belt.style.setProperty('--b15-marquee-distance',w+'px');belt.style.setProperty('--b15-marquee-duration',(w/(root.classList.contains('client-marquee')?32:46))+'s')}}new ResizeObserver(measure).observe(group);d.fonts.ready.then(measure);measure()});if(button)button.addEventListener('click',function(){var p=root.dataset.paused!=='true';root.dataset.paused=String(p);button.setAttribute('aria-pressed',String(p));button.textContent=(p?'Resume ':'Pause ')+(root.classList.contains('client-marquee')?'client logos':'services')})});
var pr=d.querySelector('.partner-ribbon');if(pr){var belt=pr.querySelector('.partner-marquee-belt'),group=belt.firstElementChild,pb=pr.querySelector('button'),copy=group.cloneNode(true);copy.setAttribute('aria-hidden','true');copy.inert=true;copy.querySelectorAll('img').forEach(function(e){e.alt=''});belt.append(copy);var ms=function(){var w=group.getBoundingClientRect().width;if(w){belt.style.setProperty('--b15-partner-distance',w+'px');belt.style.setProperty('--b15-partner-duration',w/35+'s')}};new ResizeObserver(ms).observe(group);d.fonts.ready.then(ms);ms();if(pb)pb.addEventListener('click',function(){var p=pr.dataset.paused!=='true';pr.dataset.paused=String(p);pb.setAttribute('aria-pressed',String(p));pb.setAttribute('aria-label',p?'Resume partnership logos':'Pause partnership logos');pb.textContent=p?'▶':'Ⅱ'})}
})();</script>"""

# ---------- split into sections ----------
secs=[]
pos=[mm.start() for mm in re.finditer(r'<section\b',home)]
depth_ok=[]
# keep only top-level sections
d=0;starts=[]
for mm in re.finditer(r'<(/?)section\b',home):
    if mm.group(1)=='':
        if d==0: starts.append(mm.start())
        d+=1
    else: d-=1
assert d==0
for i,st in enumerate(starts):
    en=starts[i+1] if i+1<len(starts) else len(home)
    chunk=home[st:en].strip()
    name=re.search(r'class="([^"]+)"',chunk).group(1).split()[-1]
    secs.append((name,chunk))
ld=re.search(r'<script type="application/ld\+json">.*?</script>',s,re.S).group(0)
ft_i=tail.index('<footer'); dl_i=tail.index('<dialog')
widgets=[('header','<style>'+css+'</style>'+top)]+secs+[('final-cta',tail[:ft_i]),('footer',tail[ft_i:dl_i]),('dialogs-schema-js',tail[dl_i:]+ld+JS)]
def rid(): return secrets.token_hex(4)[:7]
data=[]
for name,html in widgets:
    tag='header' if name=='header' else 'footer' if name=='footer' else 'div'
    data.append({'id':rid(),'elType':'container','isInner':False,
      'settings':{'content_width':'full','flex_direction':'column','css_classes':'bem15 bem15-'+name,'_title':'v15 '+name,'html_tag':tag,
                  'padding':{'unit':'px','top':'0','right':'0','bottom':'0','left':'0','isLinked':True},
                  'flex_gap':{'unit':'px','size':0,'column':'0','row':'0','isLinked':True}},
      'elements':[{'id':rid(),'elType':'widget','widgetType':'html','isInner':False,'settings':{'html':html,'_title':name},'elements':[]}]})
data=json.loads(json.dumps(data).replace('var(--line)','var(--b15-line)'))
json.dump(data,open('elementor_data.json','w'))
open('preview_local.html','w').write('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body class="page-id-%s">'%PID+''.join(e['elements'][0]['settings']['html'] for e in data)+'</body></html>')
print('widgets',[(n,len(h)) for n,h in widgets]); print('urls',sorted(used)); print('total',sum(len(h) for _,h in widgets))
