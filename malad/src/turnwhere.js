// turnwhere.js: move.js's turning test only, listing where the sharp turns are
// move.js: turning rate of vehicles, walkers over the open underpass, and driving into water
const {chromium}=require('playwright'),http=require('http'),fs=require('fs');const D=__dirname+'/..',N=__dirname+'/node_modules/three/';
(async()=>{const srv=http.createServer((q,r)=>{const f=q.url=='/'&&process.argv[2]||D+(q.url=='/'?'/index.html':q.url);fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':/html$/.test(f)?'text/html':/webp$/.test(f)?'image/webp':/jpg$/.test(f)?'image/jpeg':'application/json'});r.end(b)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=metal']}),p=await b.newPage({viewport:{width:640,height:360}});p.on('pageerror',e=>console.log('PAGEERR',(e.stack||''+e).slice(0,500)));
await p.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',r=>r.fulfill({path:N+r.request().url().split('0.170.0/')[1],contentType:'text/javascript'}));
await p.goto('http://127.0.0.1:'+srv.address().port+'/');await p.waitForFunction(()=>window.__city,null,{timeout:90000});await p.evaluate(()=>{__city.hold=true});
console.log(JSON.stringify(await p.evaluate(()=>{const c=__city,o={};c.set({run:false,hour:18});c.setMode('tour');
 const go=(x,z,n,f)=>{c.free=[x,c.ter(x,z)+25,z,x+30,c.ter(x,z),z];for(let i=0;i<n;i++){c.tick(.05);f?.(i)}};
 let mx=0,big=0,n=0,jump=0,rad=0;const L=new Map;go(1300,-160,400,i=>{for(const k of c.cars){if(k.x==null||Math.hypot(k.x-1300,k.z+160)>400)continue;const l=L.get(k);if(l&&l[3]==i-1){let q=Math.abs(k.ry-l[0])%(2*Math.PI);if(q>Math.PI)q=2*Math.PI-q;const d=Math.hypot(k.x-l[1],k.z-l[2]);if(d<8){n++;mx=Math.max(mx,q/.05);if(q/.05>2.5){big++;(o.w??={});const K=Math.round(k.x/5)*5+','+Math.round(k.z/5)*5;const w=o.w[K]??=[0,0,k.r?.[4]??k.s?.r?.[4]??'',Object.keys(k).slice(0,14).join(' ')];w[0]++;w[1]=Math.max(w[1],+(q/.05).toFixed(2))}if(d>1.6)jump++}}L.set(k,[k.ry,k.x,k.z,i])}});o.turn={samples:n,maxRadPerSec:+mx.toFixed(2),over2_5:big,jumps:jump};
return o})));
await b.close();srv.close()})().catch(e=>{console.log(e.message.slice(0,600));process.exit(1)})
