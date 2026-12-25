// ppl.js: close pictures of a moving bike, a scooter, an auto and walkers -> p1..p4.png
const {chromium}=require('playwright'),http=require('http'),fs=require('fs');const D=__dirname+'/..',N=__dirname+'/node_modules/three/';
(async()=>{const srv=http.createServer((q,r)=>{const f=D+(q.url=='/'?'/index.html':q.url);fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':/html$/.test(f)?'text/html':/webp$/.test(f)?'image/webp':/jpg$/.test(f)?'image/jpeg':'application/json'});r.end(b)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=metal']}),p=await b.newPage({viewport:{width:800,height:600}});p.on('pageerror',e=>console.log('PAGEERR',(e.stack||''+e).slice(0,600)));
await p.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',r=>r.fulfill({path:N+r.request().url().split('0.170.0/')[1],contentType:'text/javascript'}));
const t0=Date.now();await p.goto('http://127.0.0.1:'+srv.address().port+'/');await p.waitForFunction(()=>window.__city,null,{timeout:90000});console.log('ready',Date.now()-t0);
await p.addStyleTag({content:'body>*:not(canvas):not(#app){visibility:hidden!important}'});await p.evaluate(()=>{__city.hold=true;document.getElementById('load').remove()});await p.waitForTimeout(500);
for(const[n,k]of[['p1','bike'],['p2','scoot'],['p3','rx'],['p4','auto'],['p5','walk']]){const i=await p.evaluate(k=>{const c=__city;c.set({run:false,hour:12});c.setMode('tour');const aim=(x,y,z,a,d=3.6)=>{c.free=[x+Math.sin(a+.9)*d,y+1.3,z+Math.cos(a+.9)*d,x,y+1,z]};c.free=[1300,c.ter(1300,-160)+3,-160,1330,c.ter(1330,-160)+2,-160];for(let i=0;i<8;i++)c.tick(.12);
 let t;if(k=='walk'){t=c.ppl.filter(p=>p.x!=null&&Math.hypot(p.x-1300,p.z+160)<80)[2];if(!t)return'none';for(let i=0;i<3;i++){aim(t.x,c.ter(t.x,t.z)+.4,t.z,t.a);c.tick(.03)}}
 else{t=c.cars.filter(q=>q.V.k==k&&q.x!=null).sort((a,b)=>Math.hypot(a.x-1300,a.z+160)-Math.hypot(b.x-1300,b.z+160))[0];for(let i=0;i<3;i++){aim(t.x,t.y??c.ter(t.x,t.z)+.3,t.z,t.ry);c.tick(.03)}}
 c.camera.near=.2;c.camera.updateProjectionMatrix();c.composer.render(.016);return k+' '+(t.x|0)+','+(t.z|0)},k);await p.screenshot({path:n+'.png'});console.log(i)}
await b.close();srv.close()})().catch(e=>{console.log(e.message.slice(0,600));process.exit(1)})
