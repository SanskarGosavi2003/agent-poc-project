// close-ups of one moving and one parked example of each vehicle, for checking height, drivers and paint
const {chromium}=require('playwright'),http=require('http'),fs=require('fs');const D='/home/user/agent-poc-project/malad',N=__dirname+'/../city/node_modules/three/';
(async()=>{const srv=http.createServer((q,r)=>{const f=D+(q.url=='/'?'/index.html':q.url);fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':/html$/.test(f)?'text/html':/webp$/.test(f)?'image/webp':/jpg$/.test(f)?'image/jpeg':'application/json'});r.end(b)})}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:640,height:400}});p.on('pageerror',e=>console.log('PAGEERR',(e.stack||''+e).slice(0,500)));
await p.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',r=>r.fulfill({path:N+r.request().url().split('0.170.0/')[1],contentType:'text/javascript'}));
await p.goto('http://127.0.0.1:'+srv.address().port+'/');await p.waitForFunction(()=>window.__city,null,{timeout:40000});await p.addStyleTag({content:'body>*:not(canvas):not(#app){visibility:hidden!important}'});
await p.evaluate(()=>{const c=__city;c.hold=true;c.set({run:false,hour:15.5});document.getElementById('load').remove();for(let i=0;i<30;i++)c.step(.1);c.setMode('tour')});
const ks=(process.argv[2]||'swift venue nano tucson auto bike scoot bus mini lorry').split(' '),far=+process.argv[3]||1;let i=0;for(const k of ks){const r=await p.evaluate(([k,far])=>{const c=__city,o=c.cars.find(o=>o.V.k==k&&o.x!=null&&!o.e.r[6]&&o.e.k<5&&Math.hypot(o.x,o.z)<2500);if(!o)return 0;const L=o.len*.7+4.6*far,a=o.ry+.6;c.free=[o.x+Math.sin(a)*L,o.y+2.1*far+.4,o.z+Math.cos(a)*L,o.x,o.y+1,o.z];for(let j=0;j<5;j++){c.tick(.001)};c.composer.render(.016);return[o.x|0,o.z|0]},[k,far]);console.log(k,r);await p.screenshot({path:__dirname+'/vl'+(i++)+'.png',timeout:60000})}
await b.close();srv.close();require('child_process').execSync(`python3 -c "
from PIL import Image
n=${ks.length};im=Image.new('RGB',(1280,400*((n+1)//2)))
for i in range(n): im.paste(Image.open('${__dirname}/vl%d.png'%i).convert('RGB'),(i%2*640,i//2*400))
im.save('${__dirname}/vl.png')"`)})().catch(e=>{console.log(e.message);process.exit(1)})
