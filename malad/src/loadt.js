// loadt.js file.html ... : seconds until the page is ready, each file in a fresh browser
const {chromium}=require('playwright'),http=require('http'),fs=require('fs');const D=__dirname+'/..',N=__dirname+'/node_modules/three/';
(async()=>{for(const F of process.argv.slice(2)){const srv=http.createServer((q,r)=>{const f=q.url=='/'?F:D+q.url;fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':/html$/.test(f)?'text/html':/webp$/.test(f)?'image/webp':/jpg$/.test(f)?'image/jpeg':'application/json'});r.end(b)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=metal']}),p=await b.newPage({viewport:{width:600,height:350}});
await p.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',r=>r.fulfill({path:N+r.request().url().split('0.170.0/')[1],contentType:'text/javascript'}));
const c=await p.context().newCDPSession(p);await c.send('Profiler.enable');await c.send('Profiler.setSamplingInterval',{interval:5000});await c.send('Profiler.start');
const t=Date.now();await p.goto('http://127.0.0.1:'+srv.address().port+'/');await p.waitForFunction(()=>window.__city,null,{timeout:80000});const s=(Date.now()-t)/1e3;
const {profile:P}=await c.send('Profiler.stop');const m={},id={};P.nodes.forEach(n=>id[n.id]=n);P.samples.forEach((n,i)=>{const f=id[n].callFrame,k=(f.functionName||'?')+' '+f.url.split('/').pop()+':'+f.lineNumber;m[k]=(m[k]||0)+P.timeDeltas[i]/1e6});
console.log(F.split('/').pop(),s.toFixed(1)+' s',Object.entries(m).sort((a,b)=>b[1]-a[1]).slice(0,12).map(e=>e[0]+' '+e[1].toFixed(1)).join(' | '));await b.close();srv.close()}process.exit()})();
