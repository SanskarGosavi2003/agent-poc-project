# up53: collisions with weight. Hits pass on momentum and spin; struck vehicles slide, bikes topple, then drivers return to their lane. Lamp posts, trees, columns and stalls are solid. Traffic brakes for vehicles across its path. Masses are typical kerb weights, not measured.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]);t=t.replace(a,b)
# solid posts: remember where they are really drawn
r("const lampP=new Pool,lampH=new Pool,pool=new Pool;","const POSTS=[],lampP=new Pool,lampH=new Pool,pool=new Pool;")
r("const s=k<4?1:.8;mat(x,y,z,s,s,s,a);lampP.put('#fff');","const s=k<4?1:.8;mat(x,y,z,s,s,s,a);lampP.put('#fff');POSTS.push([x,z,.1,y,8]);")
r("mat(x,y,z,s,s,s,R()*6);D.put('#fff')}else{","mat(x,y,z,s,s,s,R()*6);D.put('#fff');POSTS.push([x,z,.15*s,y,8])}else{")
r("mat(x,y,z,m==2?.3:.24,s*.9,.24);A.put('#544e47');","mat(x,y,z,m==2?.3:.24,s*.9,.24);A.put('#544e47');POSTS.push([x,z,.22,y,4]);")
r("let bumpT=0;function bump(v){",r"""const MASS={swift:900,venue:1180,tucson:1600,nano:620,auto:400,bus:12000,lorry:9000,mini:2200,bike:170,scoot:150},PKEY=['swift','venue','tucson','auto','bike'],inert=(m,l,w)=>m*(l*l+w*w)/12;
const PG=new Map,SG=new Map;for(const[x,z,y,k]of PILS)if(k!='none')POSTS.push([x,z,k=='s'?.4:.95,ter(x,z),y-ter(x,z)]);
for(const p of POSTS){const n=nearSeg(p[0],p[1],q=>q[2]<7&&(!q[6]||p[3]-ter(p[0],p[1])>2));if(n&&n.d<p[2]*.5+.05&&abs(n.y-p[3])<2)continue;const k=floor(p[0]/6)+','+floor(p[1]/6);(PG.get(k)??PG.set(k,[]).get(k)).push(p)}
for(const s of STL){const k=floor(s.x/6)+','+floor(s.z/6);(SG.get(k)??SG.set(k,[]).get(k)).push(s)}
/* one contact: n points at your vehicle, p is the point touched, B the other body or null for something fixed. Returns the speed change you felt */
function impact(nx,nz,px,pz,B){const G=GAR[pc.car],m=MASS[PKEY[pc.car]]+70,I=inert(m,G.len,G.w*2),ax=px-pc.x,az=pz-pc.z,w=pc.w||0,bx=B?px-B.x:0,bz=B?pz-B.z:0;const rel=()=>[pc.vx+w*az-(B?B.vx+B.w*bz:0),pc.vz-w*ax-(B?B.vz-B.w*bx:0)],K=(x,z)=>1/m+(az*x-ax*z)**2/I+(B?1/B.m+(bz*x-bx*z)**2/B.I:0);
 let[x,z]=rel();const vn=x*nx+z*nz;if(vn>=0)return 0;const j=-(1+(vn<-2?.18:0))*vn/K(nx,nz),tx=-nz,tz=nx,jt=clamp(-(x*tx+z*tz)/K(tx,tz),-.3*j,.3*j),jx=nx*j+tx*jt,jz=nz*j+tz*jt;pc.vx+=jx/m;pc.vz+=jz/m;pc.w=clamp(w+(jx*az-jz*ax)/I,-3.5,3.5);if(B){B.vx-=jx/B.m;B.vz-=jz/B.m;B.w=clamp(B.w-(jx*bz-jz*bx)/B.I,-4,4)}const d=j/m;if(d>1.2)pc.gl=min(1,max(pc.gl||0,d/6));bump(-vn);return d}
/* loose bodies slide on their tyres until friction stops them; walls hold them */
const loose=new Set;
function slide(b,x,z,dt,y,R0){const v=hypot(b.vx,b.vz),k=max(0,1-6*dt/max(v,.01));b.vx*=k;b.vz*=k;b.w*=Math.exp(-dt*(v<.3?9:2.2));let X=x+b.vx*dt,Z=z+b.vz*dt;const o={x:X,z:Z};if(push(o,R0,y+.5)){const dx=o.x-X,dz=o.z-Z,l=hypot(dx,dz)||1,n=(b.vx*dx+b.vz*dz)/l;if(n<0){b.vx-=dx/l*n*1.25;b.vz-=dz/l*n*1.25;b.w*=.6}X=o.x;Z=o.z}return[X,Z]}
function stepLoose(dt){for(const p of loose){const b=p.b,v=hypot(b.vx,b.vz);if(v<.05&&abs(b.w)<.05){if(hypot(p.x-foc.x,p.z-foc.z)>170){[p.x,p.z,p.a]=b.home;p.y0=b.y0;p.b=null;p.fall=0;loose.delete(p)}continue}
  [p.x,p.z]=slide(b,p.x,p.z,dt,p.y0,.7);p.a+=b.w*dt;p.y0=ter(p.x,p.z)+max(.05,(nearSeg(p.x,p.z,q=>!q[6])?.d??1)<0?.34:p.y);if(p.k==2)p.fall=min(1.35,(p.fall||0)+dt*4);pkT=0;
  for(const q of pkN){if(q===p)continue;const dx=q.x-p.x,dz=q.z-p.z,d=hypot(dx,dz)||1,D=(p.k==2?.36:.95)+(q.k==2?.36:.95);if(d>D)continue;const n=(b.vx*dx+b.vz*dz)/d,B=body2(q),m=MASS[p.V.k];if(n<=.1)continue;const j=1.1*n/(1/m+1/B.m);b.vx-=dx/d*j/m;b.vz-=dz/d*j/m;B.vx+=dx/d*j/B.m;B.vz+=dz/d*j/B.m;B.w+=rr(-.4,.4)}}}
function body2(p){if(!p.b){const m=MASS[p.V.k]??900;p.b={m,I:inert(m,p.V.len,1.6),vx:0,vz:0,w:0,home:[p.x,p.z,p.a],y0:p.y0};loose.add(p)}p.b.x=p.x;p.b.z=p.z;return p.b}
/* a struck vehicle in traffic: how far it was pushed off its lane, and how fast it is still sliding */
function knock(c,B,d){const o=c.o??={x:0,z:0,h:0,r:0};o.vx=B.vx;o.vz=B.vz;o.w=B.w;o.m=B.m;o.I=B.I;c.v=0;c.kn=max(c.kn||0,d>1.5?rr(2.2,3.6):1);if(c.t==2&&d>2.2)o.f=1}
function stepKnock(c,dt){const o=c.o,lx=c.x,lz=c.z;if(c.kn>0){const[X,Z]=slide(o,lx+o.x,lz+o.z,dt,c.y+.35,c.t==2?.4:.9);o.x=X-lx;o.z=Z-lz;o.h+=o.w*dt;if(o.f)o.r=min(1.35,o.r+dt*4.5)}else{o.f=0;o.r=max(0,o.r-dt*2);const k=Math.exp(-c.v*dt/5);o.x*=k;o.z*=k;const g=Math.atan2(-(o.x*cos(c.ry)-o.z*sin(c.ry))/5,1);let q=(g-o.h)%(2*PI);if(q>PI)q-=2*PI;if(q<-PI)q+=2*PI;o.h=g-q+q*(1-Math.exp(-c.v*dt/2.5));if(hypot(o.x,o.z)<.05&&abs(q)<.04){c.o=null;return}}
 c.x=lx+o.x;c.z=lz+o.z;c.ry+=o.h}
/* free road ahead of each nearby vehicle, counting anything that lies across it */
let seeT=0;function lookOut(dt){if((seeT-=dt)>0)return;seeT=.12;const G=new Map,L=[];for(const c of cars){if(c.ag!=null)c.ag=null;if(c.x==null||abs(c.x-foc.x)>170||abs(c.z-foc.z)>170)continue;L.push(c)}const all=[...L];for(const p of loose)all.push({x:p.x,z:p.z,ry:p.a,V:p.V,len:p.V.len,v:0,y:p.y0-.35,fix:1});all.forEach((c,i)=>{c.id=i;const k=floor(c.x/16)+','+floor(c.z/16);(G.get(k)??G.set(k,[]).get(k)).push(c)});
 const see=(c,o)=>{const ax=sin(c.ry),az=cos(c.ry),X=o.x-c.x,Z=o.z-c.z,f=X*ax+Z*az;if(f<=0||abs(o.y-c.y)>2)return 1e9;const al=abs(sin(o.ry)*ax+cos(o.ry)*az),W=HWT[c.t],w=(o.fix?.8:HWT[o.t])*al+o.len/2*(1-al),l=abs(-X*az+Z*ax);if(l>W+w+.1)return 1e9;return f-c.len/2-(o.len/2*al+.8*(1-al))};
 for(const c of L){if((c.ig||0)>T||c.kn>0)continue;if(c.q>7){c.ig=T+4;continue}const X=floor(c.x/16),Z=floor(c.z/16),R0=2.5+c.v*1.5;let g=1e9;for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)for(const o of G.get((X+a)+','+(Z+b))??[]){if(o===c||o.e===c.e&&o.l===c.l&&!o.o)continue;const d=see(c,o);if(d>R0||d<-1.5)continue;if(!o.fix&&!o.o){if(sin(o.ry)*sin(c.ry)+cos(o.ry)*cos(c.ry)<-.6)continue;if(o.id>c.id&&see(o,c)<1e8)continue}g=min(g,d)}if(g<1e9)c.ag=max(.1,g)}}
let bumpT=0;function bump(v){""")
# traffic: hold while knocked, brake for what is ahead
r("if(pc.on){const g=yieldTo(c);","if(c.ag!=null&&c.ag<gap){gap=c.ag;vl=0}if(pc.on){const g=yieldTo(c);")
r("c.s+=c.v*dt;c.q=","if(c.kn>0){c.kn-=dt;c.v=0;c.q=0}c.s+=c.v*dt;c.q=")
r("ridersBegin();const CX","ridersBegin();lookOut(dt);const CX")
r("let x,z,a,cy;if(nr){","let x,z,a,cy;if(c.x==null)c.o=null;if(c.o){c.x-=c.o.x;c.z-=c.o.z;c.ry-=c.o.h}if(nr){")
r("c.ry+=clamp(q*ka,-mr,mr)}","c.ry+=clamp(q*ka,-mr,mr)}if(c.o){if(far0)c.o=null;else stepKnock(c,dt)}")
r("if(c.x==null||hypot(c.x-x,c.z-z)>25){c.x=x;","const far0=c.x==null||hypot(c.x-x,c.z-z)>25;if(far0){c.x=x;")
r("c.ry,-Math.atan(t1.g));m.setMatrixAt(i,M);m.instanceColor.array.set(c.c,i*3);","c.ry,-Math.atan(t1.g));if(c.o?.r)M.multiply(tipM.makeRotationZ(c.o.r));m.setMatrixAt(i,M);m.instanceColor.array.set(c.c,i*3);")
r("function drawCars(dt){","const tipM=new THREE.Matrix4;function drawCars(dt){")
r("mat(p.x,p.y0,p.z,q[0],q[1],q[2],p.a,-p.g);","mat(p.x,p.y0,p.z,q[0],q[1],q[2],p.a,-p.g);if(p.fall)M.multiply(tipM.makeRotationZ(p.fall));")
# your own vehicle
r("s*=Math.exp(-dt*(hb&&abs(v)>4?1.1:rainAmt>.4?6:10));","pc.gl=max(0,(pc.gl||0)-dt*1.1);s*=Math.exp(-dt*lerp(hb&&abs(v)>4?1.1:rainAmt>.4?6:10,1.4,pc.gl));")
r("pc.h-=yr*dt;if(hb","pc.h-=yr*(1-pc.gl*.7)*dt;pc.h+=(pc.w||0)*dt;pc.w=(pc.w||0)*Math.exp(-dt*lerp(9,2.2,pc.gl));if(hb")
r("const vn=pc.vx*ux+pc.vz*uz;if(vn<0){pc.vx-=ux*vn*1.15;","const vn=pc.vx*ux+pc.vz*uz;if(vn<-1.6)impact(ux,uz,o.x-ux*G.w,o.z-uz*G.w,null);else if(vn<0){pc.vx-=ux*vn*1.15;")
i=t.index("  const box2=(ox,oz,a,hw,hl,vx,vz,c)=>{");j=t.index("  // a scrape can hand back a push into a wall",i)
t=t[:i]+r"""  const box2=(ox,oz,a,hw,hl,get,put,why)=>{const ax=sin(a),az=cos(a);for(const k of cs){const X=pc.x+fx*k-ox,Zz=pc.z+fz*k-oz,lf=X*ax+Zz*az,ls=-X*az+Zz*ax,cx=clamp(lf,-hl,hl),cy=clamp(ls,-hw,hw);let nx=lf-cx,ny=ls-cy,d=hypot(nx,ny);if(d>G.w)continue;let dp;if(d<1e-4){const p1=hl-abs(lf),p2=hw-abs(ls);if(p2<p1){nx=0;ny=Math.sign(ls)||1;dp=p2+G.w}else{nx=Math.sign(lf)||1;ny=0;dp=p1+G.w}}else{nx/=d;ny/=d;dp=G.w-d}
   const wx=nx*ax-ny*az,wz=nx*az+ny*ax,B=get?.(),D=impact(wx,wz,ox+cx*ax-cy*az,oz+cx*az+cy*ax,B),m=MASS[PKEY[pc.car]],sh=B?B.m/(B.m+m):1;pc.x+=wx*dp*sh;pc.z+=wz*dp*sh;pc.why=why;if(!B&&k&&(g||b))pc.h+=(wx*fz-wz*fx)*Math.sign(k)*1.1*dt;if(B)put(B,D,-wx*dp*(1-sh),-wz*dp*(1-sh))}};
  for(const c of cars)if(c.x!=null&&abs(c.x-pc.x)<9&&abs(c.z-pc.z)<9&&abs(c.y-pc.y)<2.6)box2(c.x,c.z,c.ry,HWT[c.t],c.len/2,()=>{const m=MASS[c.V.k],o=c.o;return{x:c.x,z:c.z,m,I:inert(m,c.len,HWT[c.t]*2),vx:(c.kn>0?0:sin(c.ry)*c.v)+(o?.vx||0)*(c.kn>0),vz:(c.kn>0?0:cos(c.ry)*c.v)+(o?.vz||0)*(c.kn>0),w:c.kn>0?o?.w||0:0}},(B,D,dx,dz)=>{knock(c,B,D);c.o.x+=dx;c.o.z+=dz;c.x+=dx;c.z+=dz},'traffic');
  const I0=floor(pc.x/6),J0=floor(pc.z/6);if(pc.y-ter(pc.x,pc.z)<1.5){for(const p of pkN)if(abs(p.x-pc.x)<6&&abs(p.z-pc.z)<6)box2(p.x,p.z,p.a,HWT[p.k],p.V.len/2,()=>body2(p),(B,D,dx,dz)=>{p.x+=dx;p.z+=dz;pkT=0},'parked');
   for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)for(const p of SG.get((I0+a)+','+(J0+b))??[])box2(p.x,p.z,p.a,p.V.w/2-.1,.6,null,null,'stall')}
  for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)for(const[x,z,rad,y,h]of PG.get((I0+a)+','+(J0+b))??[]){if(pc.y>y+h||pc.y<y-1.5)continue;for(const k of cs){const X=pc.x+fx*k,Z=pc.z+fz*k,dx=X-x,dz=Z-z,l=hypot(dx,dz)||1,d=G.w+rad-l;if(d<=0)continue;impact(dx/l,dz/l,x+dx/l*rad,z+dz/l*rad,null);pc.x+=dx/l*d;pc.z+=dz/l*d;pc.why='post'}}
"""+t[j:]
r("pc.brk=0;\n const DT=dt*n;","pc.brk=0;\n const DT=dt*n;stepLoose(DT);")
r("pc.vx=pc.vz=pc.v=pc.st=0;","pc.vx=pc.vz=pc.v=pc.st=pc.w=pc.gl=0;")
r("window.__city={","window.__city={PG,SG,loose,",1)
open(f,'w').write(t)
