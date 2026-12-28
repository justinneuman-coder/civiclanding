const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const root='/home/claude/civiclanding/site';
const srv=http.createServer((q,s)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';const f=path.join(root,p);fs.readFile(f,(e,d)=>{if(e){s.writeHead(404);s.end();return}const x=path.extname(f);s.writeHead(200,{'Content-Type':{'.html':'text/html','.css':'text/css','.js':'text/javascript','.svg':'image/svg+xml','.json':'application/json','.xml':'application/xml','.jpg':'image/jpeg','.png':'image/png'}[x]||'application/octet-stream'});s.end(d)})}).listen(8123);
(async()=>{const b=await chromium.launch();const pages=['/','/record/new-haven.html','/record/press.html','/record/towns/index.html','/record/towns/ct-new-haven.html','/record/towns/state-ct.html','/record/towns/me-jay.html','/record/contents.html','/record/data-workshop.html','/record/index.html','/record/worked.html','/record/watts.html','/record/roundup.html','/record/roundup-2026-12-14.html','/record/towns/ri-north-smithfield.html','/record/towns/ny-lansing.html'];
for(const w of [1280,390]){const c=await b.newContext({viewport:{width:w,height:900}});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400&&r.url().includes('8123'))errs.push('404 '+r.url())});
for(const u of pages){errs.length=0;await p.goto('http://localhost:8123'+u,{waitUntil:'load'});await p.waitForTimeout(400);const o=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);console.log(w,u,'overflow',o,errs.join(' | '));
 if(u==='/'){const el=await p.$('.week');await el.screenshot({path:`/home/claude/check1228/week_${w}.png`})}
 if(u==='/record/new-haven.html')await p.screenshot({path:`/home/claude/check1228/nh_${w}.png`,fullPage:w===390?false:true});
 if(u==='/record/index.html'){const el=await p.$('#clock');await el.screenshot({path:`/home/claude/check1228/clock_${w}.png`});console.log(await p.$eval('#takeaway',e=>e.textContent))}
 if(u==='/record/towns/me-jay.html'&&w===1280)await p.screenshot({path:'/home/claude/check1228/jay.png',fullPage:true});
}await c.close()}
// link check
const c=await b.newContext();const p=await c.newPage();let bad=new Set();
for(const u of ['/','/record/new-haven.html','/record/press.html','/record/contents.html','/record/towns/index.html','/record/towns/ct-cromwell.html','/record/towns/state-ny.html','/record/roundup.html','/record/roundup-2026-12-14.html','/record/towns/ri-north-smithfield.html','/record/towns/ny-lansing.html']){await p.goto('http://localhost:8123'+u);const hs=await p.$$eval('a[href]',as=>as.map(a=>a.href).filter(h=>h.startsWith('http://localhost')));for(const h of new Set(hs)){const f=path.join(root,decodeURIComponent(new URL(h).pathname));const ff=f.endsWith('/')?f+'index.html':f;if(!fs.existsSync(ff))bad.add(u+' -> '+h)}}
console.log('broken',[...bad]);await b.close();srv.close()})();
