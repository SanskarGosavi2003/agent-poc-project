// veh.cjs out.png kind…: close-up of vehicle kinds from behind and in front (city page 0_-7), plus counts
const M=__dirname+'/../../malad/work/',{chromium}=require(M+'node_modules/playwright'),http=require('http'),fs=require('fs');const D=__dirname+'/../work/page',N=M+'node_modules/three/';
(async()=>{const srv=http.createServer((q,r)=>{const f=D+decodeURI(q.url.split('?')[0]);fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':/html$/.test(f)?'text/html':/webp$/.test(f)?'image/webp':/jpg$/.test(f)?'image/jpeg':/png$/.test(f)?'image/png':'application/json'});r.end(b)})}).listen(0);
const[out,...K]=process.argv.slice(2),b=await chromium.launch({args:['--use-angle=metal']}),p=await b.newPage({viewport:{width:960,height:560}});p.on('pageerror',e=>console.log('PAGEERR',(''+e).slice(0,300)));
await p.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',r=>r.fulfill({path:N+r.request().url().split('0.170.0/')[1],contentType:'text/javascript'}));
await p.goto('http://127.0.0.1:'+srv.address().port+'/city.html#s=0_-7');await p.waitForFunction(()=>window.__city,null,{timeout:50000});await p.addStyleTag({content:'body>*:not(canvas):not(#app){visibility:hidden!important}'});
await p.evaluate(()=>{const c=__city;c.hold=true;c.set({run:false,hour:11});document.getElementById('load').remove();for(let i=0;i<10;i++)c.step(.1);c.setMode('tour')});
let i=0;for(const k of K)for(const s of[1,-1]){console.log(JSON.stringify(await p.evaluate(([k,s])=>{const c=__city,q=c.PK.filter(q=>q.V.k==k&&Math.hypot(q.x,q.z)<2500).sort((a,b)=>Math.hypot(a.x+1288,a.z+954)-Math.hypot(b.x+1288,b.z+954))[0];const g=c.VL.map(v=>[v.k,v.hi.geometry.index?.count,v.hi.geometry.attributes.position.count]).filter(a=>a[0]==k);if(!q)return[k,'none',g];const a=q.a+.6,d=6*s;c.free=[q.x+Math.sin(a)*d,q.y0+2,q.z+Math.cos(a)*d,q.x,q.y0+.7,q.z];for(let j=0;j<25;j++)c.tick(.03);c.nr?.();c.composer.render(.016);return[k,s,g,q.x|0,q.z|0]},[k,s])));await p.screenshot({path:M+'cs'+(i++)+'.png'})}
await b.close();srv.close();require('child_process').execFileSync('python3',['-c',`
from PIL import Image
n=${i};im=Image.new('RGB',(1920,560*((n+1)//2)))
for i in range(n): im.paste(Image.open('cs%d.png'%i).convert('RGB'),(i%2*960,i//2*560))
im.save('${out}')`],{cwd:M,env:{...process.env,PATH:M+'venv/bin:'+process.env.PATH}})})().catch(e=>{console.log(e.message.slice(0,500));process.exit(1)})
