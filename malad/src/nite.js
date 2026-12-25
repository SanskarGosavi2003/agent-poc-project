// nite.js [hour]: own car at night from behind and from the driver's seat -> n0.png n1.png
const {chromium}=require('playwright'),http=require('http'),fs=require('fs');const D=__dirname+'/..',N=__dirname+'/node_modules/three/';
(async()=>{const srv=http.createServer((q,r)=>{const f=D+(q.url=='/'?'/index.html':q.url);fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':/html$/.test(f)?'text/html':/webp$/.test(f)?'image/webp':/jpg$/.test(f)?'image/jpeg':'application/json'});r.end(b)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=metal']}),p=await b.newPage({viewport:{width:800,height:500}});p.on('pageerror',e=>console.log('PAGEERR',(e.stack||''+e).slice(0,500)));
await p.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',r=>r.fulfill({path:N+r.request().url().split('0.170.0/')[1],contentType:'text/javascript'}));
await p.goto('http://127.0.0.1:'+srv.address().port+'/');await p.waitForFunction(()=>window.__city,null,{timeout:90000});
await p.evaluate(()=>{const c=__city;c.hold=true;document.getElementById('load')?.remove();c.set({run:false,hour:21});c.setMode('drive');c.pc.car=0;c.seat(1300,-160)});
for(const v of[0,1,2]){await p.evaluate(v=>{const c=__city;c.pc.view=v;for(let i=0;i<25;i++)c.tick(.04);c.composer.render(.016)},v);await p.screenshot({path:'n'+v+'.png'})}
await b.close();srv.close()})().catch(e=>{console.log(e.message.slice(0,600));process.exit(1)})
