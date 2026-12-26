// ray.js x,z ... : what lies under each point, top down (height above local ground, object, material)
const {chromium}=require('playwright'),http=require('http'),fs=require('fs');const D=__dirname+'/..',N=__dirname+'/node_modules/three/';
(async()=>{const srv=http.createServer((q,r)=>{const f=D+(q.url=='/'?'/index.html':q.url);fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':/html$/.test(f)?'text/html':/webp$/.test(f)?'image/webp':/jpg$/.test(f)?'image/jpeg':'application/json'});r.end(b)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=metal']}),p=await b.newPage({viewport:{width:600,height:350}});p.on('pageerror',e=>console.log('PAGEERR',(''+e).slice(0,300)));
await p.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',r=>r.fulfill({path:N+r.request().url().split('0.170.0/')[1],contentType:'text/javascript'}));
await p.goto('http://127.0.0.1:'+srv.address().port+'/');await p.waitForFunction(()=>window.__city,null,{timeout:180000});
const pts=process.argv.slice(2).map(a=>a.split(',').map(Number));
console.log(JSON.stringify(await p.evaluate(async pts=>{const c=__city;c.hold=true;c.set({run:false,hour:13});c.setMode('tour');c.free=[pts[0][0]+10,c.ter(...pts[0])+3,pts[0][1],pts[0][0],c.ter(...pts[0])+1,pts[0][1]];for(let i=0;i<12;i++)c.tick(.13);
 const T=await import('https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js').catch(()=>null);let s=c.scene;if(!s){s=c.camera;while(s.parent)s=s.parent}if(!T||!s?.traverse)return{keys:Object.keys(c),T:!!T};
 return pts.map(([x,z])=>{const g=c.ter(x,z),r=new T.Raycaster(new T.Vector3(x,g+4,z),new T.Vector3(0,-1,0),0,8);const o=[];s.traverse(m=>{if(m.isMesh&&!m.isInstancedMesh&&!m.isSkinnedMesh&&m.visible)try{r.intersectObject(m,false).slice(0,1).forEach(h=>o.push([+(h.point.y-g).toFixed(3),m.name||'',m.material?.type||'',m.material?.color?.getHexString?.()||'']))}catch(e){}});return{x,z,g:+g.toFixed(2),o:o.sort((a,b)=>b[0]-a[0]).slice(0,7)}})},pts),null,0).replace(/\},\{/g,'},\n{'));
await b.close();srv.close()})().catch(e=>{console.log(e.message.slice(0,600));process.exit(1)})
