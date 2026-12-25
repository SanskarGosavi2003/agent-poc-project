// same-spot comparison with the drive video. args: "t1,t2,.." outname   (southbound, m2a.mp4)
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),{execFileSync}=require('child_process');
const D='/home/user/agent-poc-project/malad',N=__dirname+'/../city/node_modules/three/',V=__dirname+'/../vid/';
const AN=[[17,-1035],[96,-280],[165,240],[204,515],[240,741],[281,985],[331,1375],[345,1440]];
const zt=t=>{let i=0;while(i<AN.length-2&&t>AN[i+1][0])i++;const[a,b]=AN[i],[c,d]=AN[i+1];return b+(d-b)*(t-a)/(c-a)};
(async()=>{const ts=process.argv[2].split(',').map(Number),out=process.argv[3];
const srv=http.createServer((q,r)=>{const f=D+(q.url=='/'?'/index.html':q.url);fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':/html$/.test(f)?'text/html':/webp$/.test(f)?'image/webp':/jpg$/.test(f)?'image/jpeg':'application/json'});if(f.endsWith('index.html'))b=(''+b).replace('window.__city={','window.__city={RD,');r.end(b)})}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:640,height:360}});p.on('pageerror',e=>console.log('PAGEERR',(e.stack||''+e).slice(0,600)));
await p.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',r=>r.fulfill({path:N+r.request().url().split('0.170.0/')[1],contentType:'text/javascript'}));
await p.goto('http://127.0.0.1:'+srv.address().port+'/');await p.waitForFunction(()=>window.__city,null,{timeout:50000});
console.log(await p.evaluate(()=>__city.RD.filter(r=>/Link Road/.test(r[4])&&r[2]==1&&r.p[2]>100&&r.p[2]<1000).map(r=>[r.p[2]|0,r.p.at(-1)|0,!!r.opp,r.kerb,r.L|0,(r.sh||[]).length,!!r.fp].join(' ')).join('\n')));await b.close();srv.close()})()
