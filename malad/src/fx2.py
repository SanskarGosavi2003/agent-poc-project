s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("float open=step(.35,h);","float open=step(.35,h);vec2 gq=vec2(floor(uv.x*2.6),floor(uv.y*3.4));float gd=h21(gq+sd*13.);vec3 goods=mix(vec3(.30,.24,.18),vec3(gd,fract(gd*5.3),fract(gd*9.1))*.55+.08,.65*(1.-far));")
r("mix(rol,vec3(.16,.13,.1),open)","mix(rol,goods,open)")
r("gL=open*sh*1.5*step(uNight*.15,h2+.1);","gL=open*sh*(.35+.6*gd)*(.6+.5*f.y);")
r("gL*step(.5,uNight*2.)*p*2.","gL*step(.5,uNight*2.)*min(1.,p*1.6)")
r("diffuseColor.rgb*=1.+dn*((nn-.5)*.7+(n3-.5)*.3);","float nr=1.-smoothstep(8.,90.,length(cameraPosition-wp));diffuseColor.rgb*=1.+dn*((nn-.5)*.7+(n3-.5)*.18)+nr*((vn(wp.xz*11.)-.5)*.28+(vn(wp.zx*37.)-.5)*.3-.35*step(.86,vn(wp.xz*5.3+9.)));")
r("'#6e4a36'","'#a8764f'",5)
r("if(v&&used.some(u=>abs(u[0]-X)<130&&abs(u[1]-Y)<28))v=false;if(v)used.push([X,Y])","const hw=l.e.textContent.length*4.4+8;if(v&&used.some(u=>abs(u[0]-X)<hw+u[2]&&abs(u[1]-Y)<50))v=false;if(v)used.push([X,Y,hw])")
r("hour=16.5,run=!calm,raining=false,shot=0","hour=15.8,run=!calm,raining=false,shot=2")
# busy streets near the camera, parked vehicles
r("const rndE=()=>{","let nearE=[],nearT=0;const rndE=()=>{if(nearE.length&&R()<.9)return pick(nearE);")
r("function drawCars(dt){","""function crowdNear(dt){if((nearT-=dt)>0)return;nearT=.5;const low=camera.position.y-ter(camera.position.x,camera.position.z)<120;if(!low){nearE=[];return}
 nearE=DE.filter(e=>{const p=e.r.p,d=hypot(p[0]-foc.x,p[2]-foc.z);return d<700&&(d>90||nearN<60)&&e.k<6&&e.L>6});let c=0;nearN=0;for(const v of cars)if(v.x!=null&&hypot(v.x-foc.x,v.z-foc.z)<700)nearN++;const cap=min(650,nearE.reduce((a,e)=>a+e.L*e.ln.length,0)/(17));
 for(const v of cars){if(nearN+c>cap||c>60)break;if(v===ride||v.x==null||hypot(v.x-foc.x,v.z-foc.z)<1300)continue;const A=v.e.ln[v.l],i=A.indexOf(v);if(i>=0)A.splice(i,1);if(!place(v)){A.push(v);A.sort((a,b)=>b.s-a.s)}c++}}
let nearN=0;
const PK=[];for(const r of RD)if(r[2]>1&&r[2]<6&&!r[6])for(let d=5;d<r.L-4;d+=r[2]<5?rr(2,14):rr(5,30)){eAt({r,rev:0},d,t1);const s=R()<.5?-1:1,t=R(),k=t<.68?2:t<.84?1:t<.97?0:4;if(r[2]==5&&k!=2&&k!=1)continue;const w=WD[r[2]]/2+(k==2?.5:.55);PK.push({x:t1.x-t1.dz*w*s,z:t1.z+t1.dx*w*s,k,a:Math.atan2(t1.dx,t1.dz)+(k==2?PI/2*.8:0)+(R()<.5?PI:0)+rr(-.12,.12),c:new THREE.Color(k==1?'#fff':pick(k==2?['#1d1f22','#8c2323','#2b4a7a','#62676b','#b9bbb8']:CARC)).toArray()})}
const scoot=MG([part(box,'#fff',0,.62,-.2,.3,.36,1),part(box,'#1b1d20',0,.86,-.25,.27,.1,.75),part(box,'#fff',0,.62,.5,.26,.55,.12),part(box,'#22262a',0,1,.5,.6,.05,.07),part(Wh,'#16181a',0,.28,.62,.5,.85,.85),part(Wh,'#16181a',0,.28,-.6,.5,.85,.85)]),PM=[0,1,2,3,4].map(i=>i==3?null:dyn(i==2?scoot:VT[i].g,VT[0].mesh.material,700));let pkT=0;
function parked(dt){if((pkT-=dt)>0)return;pkT=.6;const n=[0,0,0,0,0];if(camera.position.y-ter(camera.position.x,camera.position.z)<200)for(const p of PK){if(abs(p.x-foc.x)>330||abs(p.z-foc.z)>330||n[p.k]>=700)continue;const i=n[p.k]++,m=PM[p.k];mat(p.x,ter(p.x,p.z)+.24,p.z,1,1,1,p.a);m.setMatrixAt(i,M);m.instanceColor.array.set(p.c,i*3)}PM.forEach((m,i)=>{if(m){m.count=n[i];m.instanceMatrix.needsUpdate=m.instanceColor.needsUpdate=true}})}
function drawCars(dt){""")
r("moveCam(dt);for(","moveCam(dt);crowdNear(dt);parked(dt);for(")
r("const foc=new THREE.Vector3;\n","");r("/* ---------- traffic on the real","const foc=new THREE.Vector3;\n/* ---------- traffic on the real")
open('app.html','w').write(s)
