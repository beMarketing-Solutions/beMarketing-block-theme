import sys,os,re,json
os.environ['B15_PID']=PID0=os.environ.get('B15_PID','11360'); os.environ['B15_HOME']='1'
sys.argv=[sys.argv[0],'../mock/v15out/index.html','../handoff_zip/Assets','../wp/auth.cfg']
exec(open('v15lib.py').read())
N=json.load(open('native_secs.json')); MOVED=set(N['moved'])
INNER=':where(.b15i,.elementor-heading-title,.elementor-button,.elementor-widget-image img)'
TOK=re.compile(r'\.[\w-]+|#[\w-]+|\[[^\]]*\]|::?[\w-]+(?:\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\))?')
STRUCT=('first-child','last-child','nth-child','nth-last-child','only-child','first-of-type','last-of-type','nth-of-type','empty')
FUNC=('not','is','where','has')
def split_sel(x):
    parts=[];cur='';dep=0;i=0
    while i<len(x):
        ch=x[i]
        if ch in '([':dep+=1
        elif ch in ')]':dep-=1
        if dep==0 and ch in ' >+~':
            j=i;comb=''
            while j<len(x) and x[j] in ' >+~': comb+=x[j];j+=1
            if cur: parts.append(cur)
            parts.append(('C',comb.strip() or ' '));cur='';i=j;continue
        cur+=ch;i+=1
    if cur: parts.append(cur)
    return parts
def parse(c):
    m=re.match(r'[a-zA-Z][\w-]*|\*',c);tag=m.group(0) if m else '';rest=c[len(tag):]
    toks=TOK.findall(rest)
    if ''.join(toks)!=rest: return None
    return tag,toks
def alt_compound(c):
    pr=parse(c)
    if not pr: return None
    tag,toks=pr
    if tag=='*': return None
    wr=':where(.b15w%s)'%('.t-'+tag if tag else '');inner=''
    for t in toks:
        if t.startswith('.'): wr+='.m-'+t[1:]
        elif t.startswith('#') or t.startswith('['): wr+=t
        elif t.startswith('::'): inner+=t
        else:
            name=re.match(r':([\w-]+)',t).group(1)
            if name in STRUCT: wr+=t
            elif name in FUNC: wr+=re.sub(r'\.([\w-]+)',r'.m-\1',t) if name!='has' else t
            else: inner+=t
    return wr+' '+tag+INNER+inner
def is_cand(parts,i):
    c=parts[i];pr=parse(c)
    if not pr or pr[0]=='*': return False
    prev=parts[i-1][1] if i>0 else '';nxt=parts[i+1][1] if i+1<len(parts) else ''
    if prev in ('>','+','~') or nxt in ('+','~'): return True
    for t in pr[1]:
        if t.startswith('.') and t[1:] in MOVED: return True
        if t.startswith(':') and not t.startswith('::'):
            nm=re.match(r':([\w-]+)',t).group(1)
            if nm in STRUCT: return True
            if nm in FUNC and any(c2 in MOVED for c2 in re.findall(r'\.([\w-]+)',t)): return True
    return False
def alts(selector):
    if not selector.startswith(PRE+' '): return []
    rest=selector[len(PRE)+1:];parts=split_sel(rest)
    idx=[i for i,p in enumerate(parts) if isinstance(p,str) and is_cand(parts,i)]
    out=[]
    def render(which):
        o=PRE
        for i,p in enumerate(parts):
            if isinstance(p,tuple): o+=(' ' if p[1]==' ' else p[1]);continue
            if i==0: o+=' '
            a=alt_compound(p) if i in which else p
            if a is None: return None
            o+=a
        return o
    for i in idx:
        r=render({i})
        if r: out.append(r)
    if len(idx)>1:
        r=render(set(idx))
        if r: out.append(r)
    if ':has(' in rest:
        h=re.sub(r':has\(([^()]*)\)',lambda m:':has('+re.sub(r'\.([\w-]+)',lambda c:'.m-'+c.group(1) if c.group(1) in MOVED else c.group(0),m.group(1))+')',selector)
        if h!=selector: out.append(h)
    return out
def addalts(c):
    out=[];i=0;n=len(c)
    while i<n:
        j=c.find('{',i)
        if j<0: out.append(c[i:]);break
        head=c[i:j];d=1;k=j+1
        while k<n and d:
            if c[k]=='{':d+=1
            elif c[k]=='}':d-=1
            k+=1
        body=c[j+1:k-1]
        if head.strip().startswith('@'):
            out.append(head+'{'+(addalts(body) if re.match(r'\s*@(media|supports|layer|container)',head) else body)+'}')
        else:
            ps=[];dep=0;cur=''
            for ch in head:
                if ch in '([':dep+=1
                elif ch in ')]':dep-=1
                if ch==',' and dep==0: ps.append(cur);cur=''
                else: cur+=ch
            ps.append(cur);extra=[]
            for s_ in ps:
                extra+=alts(s_.strip())
            out.append(','.join(ps+extra)+'{'+body+'}')
        i=k
    return ''.join(out)
css2=addalts(css)
NEUT2=("html .b15w .elementor-heading-title{color:inherit;font-family:inherit;line-height:inherit;font-weight:inherit}html .b15w :is(h1,h2,h3,h4,h5,h6).elementor-heading-title{font-weight:bold}"
 "html .elementor-widget-text-editor.b15w{color:inherit;font-family:inherit;font-size:inherit;font-weight:inherit;line-height:inherit;letter-spacing:inherit;text-transform:inherit;columns:auto}"
 "html .b15w .elementor-button,html .b15w .elementor-button:hover,html .b15w .elementor-button:focus,html .b15w .elementor-button:visited{background:none;color:inherit;font:inherit;padding:1px 6px;border:0;border-radius:0;box-shadow:none;text-decoration:none;display:inline-block;text-align:center;letter-spacing:inherit;text-transform:none;fill:currentColor;width:auto;transition:none}"
 "html .b15w .elementor-heading-title span{color:inherit}html .elementor-widget-text-editor.b15w a{font-weight:inherit;color:inherit}"
 "html .b15w .elementor-button-content-wrapper,html .b15w .elementor-button-text{display:contents}")
print('css',len(css),'->',len(css2))
STY=('@media(min-width:1025px){%s .video-led-hero{padding-top:96px}}@media(min-width:1025px) and (prefers-reduced-motion:reduce){%s .video-led-hero{padding-top:185px}}'%(PRE,PRE) if os.environ.get('B15_SITEHF') else '')+''.join('%s .%s img{%s}'%(PRE,k,v) for k,v in N.get('styles',{}).items())
PAGECSS=open('css_home_pruned.css').read() if os.environ.get('B15_FILE') else None
SITEHF=os.environ.get('B15_SITEHF')
STYLE='' if PAGECSS else '<style>'+NEUT+NEUT2+css2+STY+'</style>'
open('css_home_full.css','w').write(NEUT+NEUT2+css2+STY)
HEADER2=STYLE+top
def strip(e):
    e['settings'].pop('_b15',None)
    for c in e.get('elements',[]): strip(c)
for sct in N['secs']: strip(sct)
if SITEHF:
    data=N['secs']+[con([htmlw(STYLE+ld+JS,'Schema and script (HTML)')],'bem15 bem15-script','div','v15 schema + script')]
else:
    data=[con([htmlw(HEADER2,'Header (HTML)')],'bem15 bem15-header','header','v15 header')]+N['secs']+[
     con([htmlw(FOOTER,'Footer (HTML)')],'bem15 bem15-footer','footer','v15 footer'),
     con([htmlw(DIALOGS+ld+JS,'Dialogs, schema, script (HTML)')],'bem15 bem15-dialogs','div','v15 dialogs + script')]
json.dump(N['alts'],open('alts.json','w'))
if os.environ.get('B15_LOCAL'): json.dump(fix(data),open('native_data.json','w'));print('local only')
else: print(push(data,PAGECSS or '','elementor_header_footer' if SITEHF else 'elementor_canvas'))
