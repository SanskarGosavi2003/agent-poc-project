# pedestrians with road sense; drivers slow, stop and honk for them
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("function drawPeople(dt,f){","""/* everyone moves towards a spot beside the road. A step of more than a couple of metres means crossing: look, wait for a gap, stop between lanes, hurry when something is close */
const PKG=new Map;for(const p of PK){const k=floor(p.x/8)+','+floor(p.z/8);(PKG.get(k)??PKG.set(k,[]).get(k)).push(p)}
let pedOn=[],nCar=[],evx=0,evz=0;const pedG=new Map;
function carsNear(){nCar=[];for(const c of cars){if(c.x==null||abs(c.x-foc.x)>150||abs(c.z-foc.z)>150)continue;nCar.push([c.x,c.z,sin(c.ry),cos(c.ry),c.v,c.V.w/2,c.len/2])}if(pc.on)nCar.push([pc.x,pc.z,sin(pc.h),cos(pc.h),abs(pc.v),GAR[pc.car].w,GAR[pc.car].len/2])}
/* 0 clear, 1 wait, 2 already in its path: hurry */
function danger(p,ux,uz,v){let k=0;const m=p.wt>p.pt?.15:1.1;for(const[x,z,ax,az,cv,hw,hl]of nCar){const X=p.x-x,Zz=p.z-z;if(abs(X)>48||abs(Zz)>48)continue;const f=X*ax+Zz*az-hl,l=-X*az+Zz*ax,lv=(-ux*az+uz*ax)*v,W=hw+.55;if(f<-hl*2-.6)continue;
  if(cv<.6){if(f<.5&&abs(l)<W+.3&&abs(l+lv*.4)<abs(l)&&abs(l)>hw)k=max(k,3);continue}
  let t1=0,t2=9;if(abs(l)>=W){if(l*lv>=0)continue;t1=(abs(l)-W)/abs(lv);t2=(abs(l)+W)/abs(lv)}else t2=abs(lv)<.1?9:(W+Math.sign(lv)*-l)/abs(lv);const c1=max(0,f)/cv,c2=(f+hl*2)/cv;if(c1-m<t2&&c2+.3>t1&&c1<7){if(abs(l)<W){k=max(k,2);evx=-az*(Math.sign(l)||1);evz=ax*(Math.sign(l)||1)}else k=max(k,1)}}return k}
function walk(p,dt,tx,tz,dx,dz){const far=p.X==null||hypot(tx-p.X,tz-p.Z)>26||hypot(tx-foc.x,tz-foc.z)>130;if(far){p.X=tx;p.Z=tz;p.x=tx;p.z=tz;p.tr=0;p.a=Math.atan2(dx,dz);p.ph=(p.ph||0)+abs(p.v)*dt;return}
 let ex=tx-p.X,ez=tz-p.Z,D=hypot(ex,ez);if(!p.tr&&D>2.4){p.tr=1;p.wt=0;p.pt=rr(9,24)}else if(p.tr&&(D<.35||D<1.6&&p.tt>5||p.tt>70))p.tr=0;p.tt=p.tr?(p.tt||0)+dt:0;p.x=p.X;p.z=p.Z;let v=0,ux=dx,uz=dz,ox=0,oz=0;const w=abs(p.v);
 if(p.tr){ux=ex/D;uz=ez/D;const q=danger(p,ux,uz,w*1.15);if(q==1||q==3){v=q==3?w*.5:0;if(q==3){const a=p.s<.5?1:-1;[ux,uz]=[uz*a,-ux*a]}p.wt+=dt}else{v=q==2?w*2.1:w*1.15;if(p.wt>p.pt+4)p.wt=0}}
 else{const q=nCar.length&&abs(p.X-foc.x)<120?danger(p,dx,dz,w):0;if(q==1){p.d-=p.v*dt;p.wt=(p.wt||0)+dt}else{if(D>.02){v=min(w*1.9,D/dt);ux=ex/D;uz=ez/D}if(q==2){ox=evx*2.4*dt;oz=evz*2.4*dt}else p.wt=0}}
 let X=p.X+ux*v*dt+ox,Z_=p.Z+uz*v*dt+oz;
 // give way to parked vehicles and to each other
 const gx=floor(X/8),gz=floor(Z_/8);for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)for(const k of PKG.get((gx+a)+','+(gz+b))??[]){const sn=sin(k.a),cs=cos(k.a),rx=X-k.x,rz=Z_-k.z,f=rx*sn+rz*cs,l=rx*cs-rz*sn,F=k.V.len/2+.3-abs(f),L=k.V.w/2+.32-abs(l);if(F>0&&L>0){if(L<F+.4){const o=(Math.sign(l)||1)*min(L,3*dt);X+=cs*o;Z_-=sn*o}else{const o=(Math.sign(f)||1)*min(F,3*dt);X+=sn*o;Z_+=cs*o}}}
 for(const k of pedG.get(floor(X/2)+','+floor(Z_/2))??[]){if(k===p)continue;const rx=X-k.X,rz=Z_-k.Z,d=hypot(rx,rz);if(d<.6&&d>.01){const o=min(.6-d,1.2*dt)/d,dt0=rx*uz-rz*ux>0?1:-1;X+=rx*o+uz*dt0*.4*dt;Z_+=rz*o-ux*dt0*.4*dt}}
 if(pc.on&&abs(pc.v)>1){const fx=sin(pc.h),fz=cos(pc.h),rx=X-pc.x,rz=Z_-pc.z,f=rx*fx+rz*fz,l=-rx*fz+rz*fx;if(f>0&&f<3+abs(pc.v)*1.1&&abs(l)<1.8){const o=(Math.sign(l)||1)*4.2*dt;X-=fz*o;Z_+=fx*o;v=max(v,3)}}
 const mx=X-p.X,mz=Z_-p.Z,m=hypot(mx,mz);p.X=X;p.Z=Z_;p.x=X;p.z=Z_;p.ph=(p.ph||0)+m;const ta=p.tr&&v==0?Math.atan2(ex,ez):m>.15*dt?Math.atan2(mx,mz):p.a;let q=(ta-p.a)%(2*PI);if(q>PI)q-=2*PI;if(q<-PI)q+=2*PI;p.a+=q*min(1,dt*7);
 if(p.tr&&v>0||p.r[2]>3)pedOn.push([X,Z_,p.tr])}
/* what a driver sees ahead: [free metres, creep] */
function pedAhead(c){let g=1e9,cr=0;if(c.x==null||abs(c.x-foc.x)>150||abs(c.z-foc.z)>150)return null;const ax=sin(c.ry),az=cos(c.ry),hw=c.V.w/2;for(const[x,z,t]of pedOn){const X=x-c.x,Zz=z-c.z;if(abs(X)>32||abs(Zz)>32)continue;const f=X*ax+Zz*az-c.len/2;if(f<-.3||f>30)continue;const l=abs(-X*az+Zz*ax);if(t){if(l<hw+.7)g=min(g,f-1.1)}else if(l<hw+.05)g=min(g,f-.9);else if(l<hw+.3&&f<12)cr=1}if(g<14&&c.v>1.5&&AC&&!mute&&T-(c.hk||-9)>6&&R()<.05){c.hk=T;const d=hypot(c.x-camera.position.x,c.z-camera.position.z);if(d<70&&T-pedHk>.8){pedHk=T;beep(c.t==1||c.t==2?640:430,.05*(1-d/70),R()<.4?.35:.14)}}return[g,cr]}
let pedHk=0;function beep(f,v,l){const q=AC.createGain(),t=AC.currentTime;q.gain.setValueAtTime(v,t);q.gain.setTargetAtTime(0,t+l,.03);q.connect(AC.destination);for(const k of[f,f*1.25]){const o=AC.createOscillator();o.type='square';o.frequency.value=k;o.connect(q);o.start();o.stop(t+l+.2)}}
function drawPeople(dt,f){carsNear();pedOn=[];pedG.clear();for(let i=0;i<ffN;i++){const p=ppl[i];if(p.X==null||abs(p.X-foc.x)>60||abs(p.Z-foc.z)>60)continue;const a=floor(p.X/2-.25),b=floor(p.Z/2-.25);for(const k of new Set([a+','+b,(a+1)+','+b,a+','+(b+1),(a+1)+','+(b+1)]))(pedG.get(k)??pedG.set(k,[]).get(k)).push(p)}
 """)
r("if(!ffPut(p))continue}else","if(!ffPut(p))continue;p.X=null}else")
r(">70)ffPut(p);",">70){ffPut(p);p.X=null}")
r("  p.d+=p.v*dt;if(p.at","  if(!p.tr)p.d+=p.v*dt;if(!p.tr&&p.r[2]<5&&R()<dt*(p.at?.009:.004))p.o*=-1;if(p.at")
a=s.index("p.x=t2.x-t2.dz*o;p.z=t2.z+t2.dx*o;if(pc.on){const fx");b=s.index("const s=Math.sign(p.v);",a)
s=s[:a]+"const s=Math.sign(p.v);walk(p,dt,t2.x-t2.dz*o,t2.z+t2.dx*o,t2.dx*s,t2.dz*s);const gy=ter(p.x,p.z)+(p.tr?.34:p.r.kerb?.52:.28);"+s[b+len("const s=Math.sign(p.v);"):]
i=s.index("walk(p,dt,t2.x");j=s.index("/* trains */",i);t=s[i:j]
t=t.replace("ter(p.x,p.z)+.3+abs(sin(T*5.5+i))*.04","gy").replace("Math.atan2(t2.dx*s,t2.dz*s)","p.a").replace("ter(p.x,p.z)+(p.r.kerb?.52:.26)","gy").replace("mat(p.x,ter(p.x,p.z)+.3,p.z,1.68","mat(p.x,gy,p.z,1.68").replace("((p.d*s/1.38)%1+1+p.o)%1","(p.ph/1.38+p.s)%1")
s=s[:i]+t+s[j:]
r("gap=max(gap,.1);const ss=","const pa=pedOn.length?pedAhead(c):null;if(pa){if(pa[1])v0=min(v0,2.4);if(pa[0]<gap){gap=pa[0];vl=0}}gap=max(gap,.1);const ss=")
r("LAB,","LAB,") if 0 else None
r("window.__city={pc,","window.__city={ppl,peds:()=>pedOn,drawPeople,foc,pc,")
open('app.html','w').write(s)
# sharper boards
s=open('app.html').read()
r("const NS=256,SW=256,SH=64,sc=document.createElement('canvas');sc.width=2048;sc.height=2048;","const NS=128,SW=512,SH=128,sc=document.createElement('canvas');sc.width=4096;sc.height=2048;")
r("v=1-floor(i/8)/32;sU.set([u,v-1/32,u+1/8,v-1/32,","v=1-floor(i/8)/16;sU.set([u,v-1/16,u+1/8,v-1/16,")
r("signBoard(sx,X,Y,SW,SH,s);","sx.save();sx.scale(2,2);signBoard(sx,X/2,Y/2,SW/2,SH/2,s);sx.restore();")
open('app.html','w').write(s)
s=open('app.html').read()
r("Drive your own hatchback, SUV, auto rickshaw or motorbike","Drive your own Swift, Venue, Tucson, auto rickshaw or motorbike")
r("thousands of named shops","about 1,900 shop boards from real listings, flyovers and pedestrians who watch for traffic")
r("Façades and footfall are illustrative","Shop names are real listings; façades and footfall are illustrative")
open('app.html','w').write(s)
