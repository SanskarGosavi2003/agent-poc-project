// how rough is the ride? walks every road's lane line every .5 m and measures vertical kinks and steps
const {chromium}=require('playwright'),http=require('http'),fs=require('fs');const D='/home/user/agent-poc-project/malad',N=__dirname+'/../city/node_modules/three/';
(async()=>{const srv=http.createServer((q,r)=>{const f=D+(q.url=='/'?'/index.html':q.url);fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':/html$/.test(f)?'text/html':'application/json'});if(f.endsWith('index.html'))b=(''+b).replace('window.__city={','window.__city={ter,DE,RD,nodes,eAt,');r.end(b)})}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:320,height:240}});p.on('pageerror',e=>console.log('PAGEERR',(e.stack||''+e).slice(0,400)));
await p.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',r=>r.fulfill({path:N+r.request().url().split('0.170.0/')[1],contentType:'text/javascript'}));
await p.goto('http://127.0.0.1:'+srv.address().port+'/');await p.waitForFunction(()=>window.__city,null,{timeout:40000});
console.log(JSON.stringify(await p.evaluate(L=>L.map(q=>+__city.ter(...q).toFixed(1)),JSON.parse(fs.readFileSync('fly_l.json')))));await b.close();srv.close()})()
