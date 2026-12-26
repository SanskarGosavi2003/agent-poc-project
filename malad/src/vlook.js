// vlook.js out kind[:angle[:dist]] ... : close-up of a moving example of each vehicle kind
const {chromium}=require('playwright'),http=require('http'),fs=require('fs');const D=__dirname+'/..',N=__dirname+'/node_modules/three/';
(async()=>{const srv=http.createServer((q,r)=>{const f=D+(q.url=='/'?'/index.html':q.url);fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':/html$/.test(f)?'text/html':/webp$/.test(f)?'image/webp':/jpg$/.test(f)?'image/jpeg':'application/json'});r.end(b)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=metal']}),p=await b.newPage({viewport:{width:800,height:520}});p.on('pageerror',e=>console.log('PAGEERR',(e.stack||''+e).slice(0,600)));
await p.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',r=>r.fulfill({path:N+r.request().url().split('0.170.0/')[1],contentType:'text/javascript'}));
await p.goto('http://127.0.0.1:'+srv.address().port+'/');await p.waitForFunction(()=>window.__city,null,{timeout:60000});await p.addStyleTag({content:'body>*:not(canvas):not(#app){visibility:hidden!important}'});
await p.evaluate(()=>{const c=__city;c.hold=true;c.set({run:false,hour:15});document.getElementById('load').remove();for(let i=0;i<20;i++)c.step(.1);c.setMode('tour')});
const ks=process.argv.slice(3);let i=0;for(const a of ks){const[k,an,d]=a.split(':');const r=await p.evaluate(([k,an,d])=>{const c=__city,o=c.cars.find(o=>o.V.k==k&&o.x!=null&&!o.e.r[6]&&o.e.k<5&&Math.hypot(o.x,o.z)<2800);if(!o)return 0;const L=o.len*.6+(+d||3.2),A=o.ry+(+an||0);c.free=[o.x+Math.sin(A)*L,o.y+1.7,o.z+Math.cos(A)*L,o.x,o.y+.95,o.z];for(let j=0;j<5;j++)c.tick(.001);c.camera.near=.1;c.camera.fov=45;c.camera.updateProjectionMatrix();c.composer.render(.016);return[o.x|0,o.z|0]},[k,+an||0,+d||0]);if(!r)console.log('none',k);await p.screenshot({path:__dirname+'/vl'+(i++)+'.png'})}
await b.close();srv.close();require('child_process').execFileSync('python3',['-c',`
import sys
sys.path[:0]=[]
from PIL import Image
n=${ks.length};im=Image.new('RGB',(1600,520*((n+1)//2)))
for i in range(n): im.paste(Image.open('vl%d.png'%i).convert('RGB'),(i%2*800,i//2*520))
im.save('${process.argv[2]}')`],{cwd:__dirname,env:{...process.env,PATH:__dirname+'/venv/bin:'+process.env.PATH}})})().catch(e=>{console.log(e.message.slice(0,500));process.exit(1)})
