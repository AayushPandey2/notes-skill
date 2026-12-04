#!/usr/bin/env node
// Actual isolated Obsidian preview inspection over its local Electron CDP endpoint.
// Screenshots are evaluation evidence, never authored educational illustrations.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const [evidence,condition,filter]=process.argv.slice(2);
if(!evidence||!condition) throw Error('Usage: render_bundles.mjs EVIDENCE_DIR CONDITION [TOPIC]');
const source=path.join(evidence,'artifacts',condition),vault=path.join(evidence,'render-vault');
const out=path.join(evidence,'rendering',condition);fs.mkdirSync(out,{recursive:true});
const files=[],assets=[];
function collect(dir){for(const x of fs.readdirSync(dir,{withFileTypes:true})){const p=path.join(dir,x.name);if(x.isDirectory())collect(p);else if(p.endsWith('.md')&&(!filter||p.includes(filter)))files.push(p);else if(/\.(png|jpe?g|webp)$/i.test(p))assets.push(p);}}
collect(source);
for(const p of [...files,...assets]){const dest=path.join(vault,condition,path.relative(source,p));fs.mkdirSync(path.dirname(dest),{recursive:true});fs.copyFileSync(p,dest);}
const target=(await(await fetch('http://127.0.0.1:19324/json')).json()).find(x=>x.type==='page'&&x.url.startsWith('app://obsidian.md'));
if(!target)throw Error('No isolated Obsidian target');
const ws=new WebSocket(target.webSocketDebuggerUrl);await new Promise((r,j)=>{ws.onopen=r;ws.onerror=j;});
let id=0;const pending=new Map();ws.onclose=()=>{for(const p of pending.values())p.reject(Error('Isolated Obsidian renderer disconnected; incomplete traversal'));pending.clear();};ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pending.has(m.id)){const {resolve,reject}=pending.get(m.id);pending.delete(m.id);m.error?reject(Error(m.error.message)):resolve(m.result);}};
function send(method,params={}){return new Promise((resolve,reject)=>{const n=++id;pending.set(n,{resolve,reject});ws.send(JSON.stringify({id:n,method,params}));});}
async function evaluate(expression){const r=await send('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));return r.result.value;}
const pause=ms=>new Promise(r=>setTimeout(r,ms));
await evaluate("app.workspace.leftSplit.collapse();app.workspace.rightSplit.collapse();true");
await pause(1000);
const results=[];
for(const p of files){
 const file=path.posix.join(condition,path.relative(source,p).split(path.sep).join('/'));
 const present=await evaluate(`Boolean(app.vault.getAbstractFileByPath(${JSON.stringify(file)}))`);
 if(!present){results.push({file,error:'Vault watcher has not indexed file'});continue;}
 for(const theme of ['theme-light','theme-dark'])for(const width of [430,1200]){
  await send('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});
  await evaluate(`(async()=>{document.body.classList.remove('theme-light','theme-dark');document.body.classList.add(${JSON.stringify(theme)});const leaf=app.workspace.getLeaf(false);await leaf.setViewState({type:'markdown',state:{file:${JSON.stringify(file)},mode:'preview'}});return true})()`);
  await pause(600);
  const inspect=await evaluate(`(async()=>{
   const root=document.querySelector('.workspace-leaf.mod-active .markdown-preview-view');
   if(!root)return {error:'No reading preview'};
   const errors=new Set(),brokenImages=new Set(),answers=new Set(),mermaids=new Set(),math=new Set();
   let samples=0,expanded=0,overflow=false,transientOverflow=0;const overflowEvidence=new Set();
   for(let y=0;y<root.scrollHeight;y+=600){
    root.scrollTop=y; await new Promise(r=>setTimeout(r,45));
    for(const c of root.querySelectorAll('.callout.is-collapsed')){c.querySelector('.callout-title')?.click();expanded++;}
    await new Promise(r=>setTimeout(r,35));
    for(const c of root.querySelectorAll('.callout'))answers.add(c.textContent.trim());
    for(const m of root.querySelectorAll('.mermaid'))mermaids.add(m.textContent.trim());
    for(const m of root.querySelectorAll('.math,.math-block'))math.add(m.textContent.trim());
    for(const e of root.querySelectorAll('.math-error,.mermaid-error,mjx-merror,.mermaid .error-text'))errors.add(e.textContent.trim());
    for(const i of root.querySelectorAll('img'))if(i.complete&&i.naturalWidth===0)brokenImages.add(i.getAttribute('src'));
    if(root.scrollWidth>root.clientWidth+2){await new Promise(r=>setTimeout(r,250));if(root.scrollWidth<=root.clientWidth+2)transientOverflow++;} overflow ||= root.scrollWidth>root.clientWidth+2; if(root.scrollWidth>root.clientWidth+2){for(const e of root.querySelectorAll('table,.math-block,pre,.mermaid,p,img,svg,mjx-container,a')){if(e.getBoundingClientRect().right>root.getBoundingClientRect().right+2 || e.scrollWidth>e.clientWidth+2)overflowEvidence.add(e.tagName+': '+(e.textContent.trim()||e.getAttribute('src')||e.getAttribute('href')||'').slice(0,240));}}samples++;
    if(samples>1500){errors.add('Traversal exceeded bounded 1500 viewport samples');break;}
   }
   root.scrollTop=0;await new Promise(r=>setTimeout(r,100));
   return {title:document.title,themeApplied:document.body.classList.contains(${JSON.stringify(theme)}),previewWidth:root.clientWidth,scrollHeight:root.scrollHeight,viewportSamples:samples,uniqueMath:math.size,uniqueMermaid:mermaids.size,uniqueCallouts:answers.size,expansionEvents:expanded,errors:[...errors],brokenImages:[...brokenImages],horizontalOverflow:overflow,transientOverflow,overflowEvidence:[...overflowEvidence],textLengthAtTop:root.innerText.length};
  })()`);
  const name=path.relative(source,p).replaceAll(path.sep,'--').replace(/\.md$/,'')+`--${theme}--${width}.png`;
  const shot=await send('Page.captureScreenshot',{format:'png',captureBeyondViewport:false});fs.writeFileSync(path.join(out,name),Buffer.from(shot.data,'base64'));
  let representativeVisual=null;
  if(theme==='theme-light'&&width===1200){
   representativeVisual=await evaluate(`(async()=>{const r=document.querySelector('.workspace-leaf.mod-active .markdown-preview-view');for(let y=0;y<r.scrollHeight;y+=600){r.scrollTop=y;await new Promise(x=>setTimeout(x,35));const v=r.querySelector('.mermaid, img, .math-block, .callout[data-callout="success"]');if(v){v.scrollIntoView({block:'center'});await new Promise(x=>setTimeout(x,120));return {type:v.className||v.tagName,text:v.textContent.trim().slice(0,200)};}}return null;})()`);
   if(representativeVisual){const s=await send('Page.captureScreenshot',{format:'png',captureBeyondViewport:false});const vn=name.replace('.png','--representative.png');fs.writeFileSync(path.join(out,vn),Buffer.from(s.data,'base64'));representativeVisual.screenshot=vn;}
  }
  results.push({file,source_sha256:crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex'),theme,width,...inspect,screenshot:name,representativeVisual});
  fs.writeFileSync(path.join(out,'in-progress.json'),JSON.stringify({complete:false,results},null,2)+'\n');
 }
}
ws.close();
fs.writeFileSync(path.join(out,filter?`render-${filter.replaceAll(' ','-')}.json`:'render-results.json'),JSON.stringify({complete:true,application:'Obsidian 1.15.1',checks:'Actual reading-mode DOM and viewport screenshots; no claim all screenshots were visually inspected',results},null,2)+'\n');
console.log(JSON.stringify({files:files.length,views:results.length,errors:results.filter(r=>r.error||r.errors?.length||r.brokenImages?.length),overflow:results.filter(r=>r.horizontalOverflow).map(r=>({file:r.file,width:r.width,theme:r.theme}))},null,2));
