# up89: the city is made of squares this size. Driving off an edge opens the next square where the road goes on; other areas are found by name in the search box
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("/* ---------- data ---------- */\n","/* ---------- data ---------- */\nconst SQA=new URLSearchParams(location.hash.slice(1)),SQ=(SQA.get('s')??'0_0').split('_').map(Number),SQP='';\n")
r("pc.z=clamp(pc.z+pc.vz*dt,-HZ+6,HZ-6);pc.spin+=v*dt;","pc.z=clamp(pc.z+pc.vz*dt,-HZ+6,HZ-6);pc.spin+=v*dt;edge();")
r("function seat(x,z,h","""let SQL=[],sqGo=0;
function openSq(c,r,q=''){if(sqGo)return;sqGo=1;const L=$('load'),n=SQL.find(s=>s[0]==c&&s[1]==r);L.querySelector('b').textContent=n?.[2]??'Mumbai';$('msg').textContent='Opening the next part of the city';L.classList.remove('off');
 const p=!c&&!r?'index.html':'city.html',h=`#s=${c}_${r}&o=${hour.toFixed(2)}&car=${pc.car}`+q,same=(!c&&!r)==(!SQ[0]&&!SQ[1]);setTimeout(()=>{if(same){location.hash=h;location.reload()}else location.href=p+h},60)}
function edge(){const a=pc.x>HX-9?1:pc.x<9-HX?-1:0,b=pc.z>HZ-9?1:pc.z<9-HZ?-1:0;if(!a&&!b||sqGo)return;const o=a&&pc.vx*a>.4?[a,0]:b&&pc.vz*b>.4?[0,b]:null;if(!o)return;const c=SQ[0]+o[0],r=SQ[1]-o[1];
 if(!SQL.some(s=>s[0]==c&&s[1]==r)){say('The next area is not built yet');return}const k=26/max(.35,abs(o[0]?sin(pc.h):cos(pc.h)))*Math.sign(pc.v||1);openSq(c,r,`&x=${(pc.x-o[0]*2*HX+sin(pc.h)*k).toFixed(1)}&z=${(pc.z-o[1]*2*HZ+cos(pc.h)*k).toFixed(1)}&h=${pc.h.toFixed(3)}&v=${clamp(pc.v,0,14).toFixed(1)}`)}
function seat(x,z,h""")
r("function goTo(h){","function goTo(h){if(h.sq){openSq(...h.sq,mode=='drive'?'&d=1':'');return}")
r("renderer.setAnimationLoop(t=>{if(Z.hold","""if(SQA.has('o')){hour=+SQA.get('o');baked=-9;const e=$('hour');if(e)e.value=hour}
if(SQA.has('x')||SQA.has('d')){setMode('drive');const k=+(SQA.get('car')??0);if(GAR[k]&&k!=pc.car){pc.car=k;fit()}const x=+SQA.get('x'),z=+SQA.get('z'),h=+SQA.get('h');seat(x,z,SQA.has('h')?h:undefined,6);if(SQA.has('x')&&hypot(pc.x-x,pc.z-z)<60){const v=+SQA.get('v');if(!inside(x,z)&&nearSeg(x,z,r=>r[2]<7)?.d<9){pc.x=x;pc.z=z;pc.h=h;pc.y=surf(x,z,ter(x,z)+9).y;pc.dry=[x,z]}pc.v=v;pc.vx=sin(pc.h)*v;pc.vz=cos(pc.h)*v;snap=true}}
fetch('squares.json').then(r=>r.ok?r.json():[]).catch(()=>[]).then(L=>{SQL=L;for(const[c,r,n]of L)if(c!=SQ[0]||r!=SQ[1])for(const w of n.split(', ')){const h=[w,'Area of Mumbai',(c-SQ[0])*2*HX,(SQ[1]-r)*2*HZ];h.sq=[c,r];h.k=w.toLowerCase();IDX.push(h)}});
renderer.setAnimationLoop(t=>{if(Z.hold""")
open(f,'w').write(t)
