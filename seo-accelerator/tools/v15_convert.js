// Convert homepage sections into an Elementor element tree (native widgets where possible).
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.cwd()+'/home_src.html');
const ids=JSON.parse(fs.readFileSync('media_ids.json','utf8'));
const out=await p.evaluate((ids)=>{
const INL=new Set(['SPAN','STRONG','EM','B','I','SMALL','BR','A','SUP','SUB','MARK','ABBR','TIME','CITE','Q','U']);
const CON=new Set(['DIV','SECTION','ARTICLE','ASIDE','HEADER','FOOTER','NAV','MAIN','A']);
const ATOM=new Set(['SVG','VIDEO','BUTTON','DETAILS','IFRAME','FORM','PICTURE','TABLE','DIALOG']);
const FORCE=['partner-ribbon','motion-marquee'];
const moved=new Set(),alts={},styles={};let sn=0;
const rid=()=>Math.random().toString(16).slice(2,9).padEnd(7,'0');
const zero={unit:'px',top:'0',right:'0',bottom:'0',left:'0',isLinked:true};
function kind(e){const t=e.tagName.toUpperCase();if(FORCE.some(c=>e.classList.contains(c)))return 'html';if(ATOM.has(t))return 'html';if(t==='IMG')return ids[e.getAttribute('src')]?'image':'html';
 const kids=[...e.children];const txt=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
 const allInl=kids.every(k=>INL.has(k.tagName)&&!k.querySelector('div,p,img,svg,h1,h2,h3,h4,ul,article,section'));
 if(/^H[1-6]$/.test(t))return allInl?'heading':'html';
 if(t==='A'&&kids.length===0&&txt)return 'button';
 if(!kids.length&&!txt&&CON.has(t)&&t!=='A')return 'container';
 if((t==='SPAN'||t==='DIV')&&txt&&allInl)return 'heading';
 if(txt||!kids.length||allInl)return 'text';
 if(CON.has(t))return 'container';return 'html'}
function attrs(e,skip){const a=[];for(const x of e.attributes){if(['class','id','href','target','rel','src','alt','width','height','loading','decoding','type'].includes(x.name)||(skip||[]).includes(x.name))continue;a.push(x.name+'|'+x.value)}return a.join('\n')}
function wcls(e,isMoved){const t=e.tagName.toLowerCase();const cs=[...e.classList].filter(c=>c!=='b15i');if(isMoved)cs.forEach(c=>moved.add(c));return ['b15w','t-'+t,...cs.map(c=>'m-'+c)].join(' ')}
function link(e){const l={url:e.getAttribute('href')||'',is_external:e.getAttribute('target')==='_blank'?'on':'',nofollow:'',custom_attributes:''};const ca=[];for(const n of ['aria-label','title'])if(e.hasAttribute(n))ca.push(n+'|'+e.getAttribute(n));l.custom_attributes=ca.join(',');return l}
function label(e){return (e.classList[0]||e.tagName.toLowerCase()).replace(/-/g,' ')}
function ent(html){return html.replace(/>([^<]+)</g,(m,t)=>'>'+t.replace(/'/g,'&#39;').replace(/"/g,'&#34;')+'<')}
function conv(e,top){const k=kind(e),t=e.tagName.toLowerCase();const base={id:rid(),elType:'widget',isInner:!top,elements:[]};
 if(k==='container'){const s={content_width:'full',flex_direction:'column',css_classes:['b15c',...e.classList].join(' '),html_tag:t,padding:zero,flex_gap:{unit:'px',size:0,column:'0',row:'0',isLinked:true},_title:label(e)};
  if(e.id)s._element_id=e.id;const a=attrs(e);if(a)s._attributes=a;if(t==='a')s.link=link(e);
  return {id:rid(),elType:'container',isInner:!top,settings:s,elements:[...e.children].map(c=>conv(c,false))}}
 if(k==='heading'){const s={title:e.innerHTML.trim(),header_size:t,_css_classes:wcls(e,true),_title:e.textContent.trim().slice(0,40)};if(e.id)s._element_id=e.id;const a=attrs(e);if(a)s._attributes=a;return {...base,widgetType:'heading',settings:s}}
 if(k==='button'){const s={text:e.textContent.trim(),link:link(e),_css_classes:wcls(e,true),_title:'Link: '+e.textContent.trim().slice(0,30)};return {...base,widgetType:'button',settings:s}}
 if(k==='image'){const src=e.getAttribute('src');alts[ids[src]]=alts[ids[src]]||e.getAttribute('alt')||'';const s={image:{url:src,id:ids[src],size:'',alt:e.getAttribute('alt')||'',source:'library'},image_size:'full',_css_classes:wcls(e,true),_title:'Image: '+(e.getAttribute('alt')||src.split('/').pop()).slice(0,30)};
  if(e.getAttribute('style')){const k='b15s-'+(++sn);styles[k]=e.getAttribute('style');s._css_classes+=' '+k}return {...base,widgetType:'image',settings:s}}
 const c=e.cloneNode(true);c.classList.add('b15i');
 if(k==='text')return {...base,widgetType:'text-editor',settings:{editor:ent(c.outerHTML),_css_classes:wcls(e,false),_title:e.textContent.trim().slice(0,40)||label(e)}};
 return {...base,widgetType:'html',settings:{html:c.outerHTML,_css_classes:wcls(e,false),_title:label(e)+' (HTML)'}}}
const secs=[...document.querySelectorAll('#b15home>section')].map(s=>{const k=kind(s);if(k==='html'){return {id:rid(),elType:'container',isInner:false,settings:{content_width:'full',css_classes:'bem15 bem15-'+s.classList[s.classList.length-1],_title:label(s)+' (HTML)',padding:zero},elements:[{id:rid(),elType:'widget',widgetType:'html',isInner:true,elements:[],settings:{html:s.outerHTML,_title:label(s)}}]}}
 const c=conv(s,true);c.settings._title='v15 '+s.classList[s.classList.length-1];return c});
return {secs,moved:[...moved],alts,styles}},ids);
fs.writeFileSync('native_secs.json',JSON.stringify(out));
const cnt={};(function walk(a){for(const e of a){const k=e.widgetType||e.elType;cnt[k]=(cnt[k]||0)+1;walk(e.elements||[])}})(out.secs);console.log(JSON.stringify(cnt),out.moved.length,'moved classes');await b.close()})();
