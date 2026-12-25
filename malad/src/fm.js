// full map: open, tap, start, arrive state. usage: node fm.js w h touch
const {chromium}=require('playwright'),http=require('http'),fs=require('fs');const D='/home/user/agent-poc-project/malad',N=__dirname+'/../city/node_modules/three/';const[w,h]=process.argv.slice(2).map(Number);
(async()=>{const srv=http.createServer((q,r)=>{const f=D+(q.url=='/'?'/index.html':q.url);fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':/html$/.test(f)?'text/html':/webp$/.test(f)?'image/webp':/jpg$/.test(f)?'image/jpeg':/png$/.test(f)?'image/png':'application/json'});r.end(b)})}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:w,height:h}});p.on('pageerror',e=>console.log('PAGEERR',(e.stack||''+e).slice(0,500)));
await p.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',r=>r.fulfill({path:N+r.request().url().split('0.170.0/')[1],contentType:'text/javascript'}));
await p.goto('http://127.0.0.1:'+srv.address().port+'/');await p.waitForFunction(()=>window.__city,null,{timeout:45000});
await p.evaluate(()=>{const c=__city;c.hold=true;c.setMode('drive');c.seat(480,-250,0);document.getElementById('load').classList.add('off')});const dbg=()=>p.evaluate(()=>[document.getElementById('fmt').textContent,document.getElementById('fms').textContent,!document.getElementById('fmg').hidden,__city.FM.on,!!__city.rt(),document.getElementById('turn').textContent]);
await p.evaluate(()=>document.getElementById('m-map').click());await p.waitForTimeout(500);console.log(1,await dbg());await p.screenshot({path:`fm_${w}_1.png`});
await p.mouse.wheel(0,-300);await p.mouse.move(w/2,h/2);await p.mouse.wheel(0,-500);await p.waitForTimeout(300);await p.mouse.click(w*.4,h*.4);await p.waitForTimeout(400);console.log(2,await dbg());await p.screenshot({path:`fm_${w}_2.png`});
await p.fill('#fmi','inorbit');await p.waitForTimeout(200);await p.locator('#fmr button').first().click();await p.waitForTimeout(500);console.log(3,await dbg());await p.screenshot({path:`fm_${w}_3.png`});
await p.click('#fmg');await p.evaluate(()=>{for(let i=0;i<30;i++)__city.tick(.05);__city.compass();__city.composer.render(.05)});await p.screenshot({path:`fm_${w}_4.png`});console.log(4,await dbg());
await p.evaluate(()=>__city.FM.open());await p.waitForTimeout(300);console.log(5,await dbg());await p.click('#fme');await p.keyboard.press('Escape');console.log(6,await dbg());
await b.close();srv.close()})();
