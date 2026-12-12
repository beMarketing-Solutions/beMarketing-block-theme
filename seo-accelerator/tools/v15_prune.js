// usage: node prune.js <url> <selectors.json> <out.json>  -> which selectors match the live DOM (state bits relaxed)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,url,inp,out]=process.argv;const sels=JSON.parse(fs.readFileSync(inp,'utf8'));const b=await chromium.launch();const res={};
for(const w of [1440,390]){const c=await b.newContext({storageState:'state.json',viewport:{width:w,height:900}});const p=await c.newPage();await p.goto(url+'?nc='+Date.now(),{waitUntil:'load'});await p.waitForTimeout(2500);
const r=await p.evaluate((sels)=>{const o={};for(const s of sels){let t=s.replace(/::?(after|before|marker|placeholder|selection|backdrop|first-letter|first-line)/g,'').replace(/:(hover|focus-visible|focus-within|focus|active|visited|checked|disabled|target|open)/g,'')
 .replace(/\.(open|scrolled|active|show|is-playing|map-ready|journey-complete|current)(?![\w-])/g,'').replace(/\[(open|hidden|inert|data-paused|aria-expanded|aria-pressed|data-motion)[^\]]*\]/g,'').replace(/:not\(\s*\)/g,'').replace(/\s+/g,' ').trim();
 try{o[s]=!t||!!document.querySelector(t)}catch(e){o[s]=true}}return o},sels);for(const k in r)res[k]=res[k]||r[k];await c.close()}
fs.writeFileSync(out,JSON.stringify(res));console.log(Object.values(res).filter(Boolean).length,'of',sels.length,'selectors match');await b.close()})();
