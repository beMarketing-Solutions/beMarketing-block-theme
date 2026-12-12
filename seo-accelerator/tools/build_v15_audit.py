import sys,os,re
os.environ['B15_PID']='11362'
sys.argv=[sys.argv[0],'../mock/v15out/index.html','../handoff_zip/Assets','../wp/auth.cfg']
exec(open('v15lib.py').read())
v=view('contact')
intro=re.search(r'<div class="contact-intro">.*?</div>(?=<div class="audit-form-panel">)',v,re.S).group(0)
scope_sec=v[v.index('<section class="section audit-scope">'):]
scope_sec=re.sub(r'<p class="expanded-interior-action">.*?</p>','',scope_sec,flags=re.S)
P=PRE+' .audit-form-panel '
FORMCSS='<style>'+''.join([
 P+'.gform_wrapper .gform_fields{display:grid;grid-template-columns:1fr 1fr;gap:16px}',
 P+'.gfield{grid-column:span 2;margin:0;padding:0}',P+'.gfield--type-phone,'+P+'.gfield--type-email{grid-column:span 1}',
 P+'.gfield_label,'+P+'.ginput_complex label{font-size:11px;font-weight:600;color:var(--b15-ink);margin:0;display:block}',
 P+'.gfield_required{display:none}',P+'fieldset{border:0;padding:0;margin:0}',P+'legend{padding:0}',
 P+'.ginput_complex{display:grid;grid-template-columns:1fr 1fr;gap:16px}',P+'.ginput_complex span{display:block;padding:0;margin:0;width:auto}',
 P+'input[type=text],'+P+'input[type=tel],'+P+'input[type=email]{width:100%;font-size:13px;min-height:44px;padding:11px 12px;margin-top:7px;border:1px solid var(--b15-muted);border-radius:0;background:var(--b15-paper);color:var(--b15-ink);font-family:inherit}',
 P+'.gform_footer{margin:18px 0 0;padding:0}',
 P+'.gform_footer input[type=submit],'+P+'.gform_footer button{background:var(--b15-amber);color:var(--b15-ink);border:1px solid var(--b15-amber);border-radius:0;width:100%;min-height:54px;font-size:13px;font-weight:700;font-family:inherit;cursor:pointer}',
 P+'.gform_footer input[type=submit]:hover,'+P+'.gform_footer button:hover{background:var(--b15-ink);color:var(--b15-paper)}',
 P+'.gform_confirmation_message{font-size:15px;color:var(--b15-ink)}',P+'.validation_message,'+P+'.gform_validation_errors{color:#b42318;font-size:12px}',
 '@media(max-width:600px){'+P+'.gfield--type-phone,'+P+'.gfield--type-email{grid-column:span 2}}'])+'</style>'
def top_con(name,children,tag='div'): return con(children,'bem15 bem15-'+name,tag,'v15 '+name)
data=[top_con('header',[htmlw(top if os.environ.get('B15_FILE') else HEADER,'header')],'header'),
 top_con('audit-request',[con([con([htmlw(intro,'Intro'),
     con([htmlw(FORMCSS+'<span class="eyebrow">Start here</span><h2>Request your<br/>free marketing audit.</h2>','Form heading'),
          w('shortcode',{'shortcode':'[gravityform id="44" title="false" description="false" ajax="true" field_values="svc=Free Marketing Audit"]'},'Gravity Form 44')],'b15c audit-form-panel','div','Form panel','id|bs-form')
   ],'b15c wrap contact-conversion-grid','div','Grid')],'b15c contact-conversion','section','Audit request')]),
 top_con('audit-scope',[htmlw(scope_sec,'What the review answers')]),
 top_con('footer',[htmlw(FOOTER,'footer')],'footer'),
 top_con('dialogs-schema-js',[htmlw(DIALOGS+JS,'dialogs + script')])]
SITEHF=os.environ.get('B15_SITEHF')
PAGECSS=open('css_audit_pruned.css').read() if os.environ.get('B15_FILE') else None
if SITEHF:
    open('css_audit_full.css','w').write(NEUT+css+'@media(min-width:1025px){%s::before{content:"";display:block;height:150px;background:#161616}}'%PRE+FORMCSS[7:-8])
    st='' if PAGECSS else '<style>'+NEUT+css+'@media(min-width:1025px){%s::before{content:"";display:block;height:150px;background:#161616}}'%PRE+'</style>'
    data=data[1:3]+[top_con('script',[htmlw(st+JS,'Style and script (HTML)')])]
    print(push(data,PAGECSS or '','elementor_header_footer'))
else: print(push(data,PAGECSS))
