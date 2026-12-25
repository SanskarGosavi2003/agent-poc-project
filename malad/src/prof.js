// prof.js: which code takes the time while the page loads
const {chromium}=require('playwright'),http=require('http'),fs=require('fs');const D=__dirname+'/..',N=__dirname+'/node_modules/three/';
(async()=>{const srv=http.createServer((q,r)=>{const f=D+(q.url=='/'?'/index.html':q.url);fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':/html$/.test(f)?'text/html':/webp$/.test(f)?'image/webp':/jpg$/.test(f)?'image/jpeg':'application/json'});r.end(b)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=metal']}),p=await b.newPage({viewport:{width:640,height:360}});const s=await p.context().newCDPSession(p);
await p.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',r=>r.fulfill({path:N+r.request().url().split('0.170.0/')[1],contentType:'text/javascript'}));
await s.send('Profiler.enable');await s.send('Profiler.setSamplingInterval',{interval:2000});await s.send('Profiler.start');const t0=Date.now();await p.goto('http://127.0.0.1:'+srv.address().port+'/');await p.waitForFunction(()=>window.__city,null,{timeout:90000});console.log('ready',Date.now()-t0);
const{profile:P}=await s.send('Profiler.stop');const by={},line={};const id=new Map(P.nodes.map(n=>[n.id,n]));const par=new Map;for(const n of P.nodes)for(const c of n.children??[])par.set(c,n.id);
P.samples.forEach((k,i)=>{const n=id.get(k),f=n.callFrame,d=P.timeDeltas[i]/1e3;const a=f.functionName+':'+(f.lineNumber+1);by[a]=(by[a]||0)+d});
for(const n of P.nodes)for(const q of n.positionTicks??[]){const k=n.callFrame.functionName+' L'+q.line;line[k]=(line[k]||0)+q.ticks*2}
console.log(Object.entries(by).sort((a,b)=>b[1]-a[1]).slice(0,14).map(a=>a[0]+' '+(a[1]|0)).join('\n'));await b.close();srv.close()})().catch(e=>{console.log(e.message.slice(0,600));process.exit(1)})
