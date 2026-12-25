# up50: vehicles follow a curve through junctions, slow for bends, pick the lane that suits the turn and give way to the bigger road; walkers keep out of the open underpass; the car and walker stop at water.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]);t=t.replace(a,b)
# bends inside a road, and the roads that arrive at each node
r("const t1={},t2={};for(const e of DE){eAt(e,0,t1);e.d0=[t1.dx,t1.dz];eAt(e,e.L,t1);e.d1=[t1.dx,t1.dz]}",
r"""const t1={},t2={};for(const e of DE){eAt(e,0,t1);e.d0=[t1.dx,t1.dz];eAt(e,e.L,t1);e.d1=[t1.dx,t1.dz];(nodes[e.b].inn??=[]).push(e);e.bn=[];const p=e.r.p,n=p.length/3;for(let i=1;i<n-1;i++){const ax=p[i*3]-p[i*3-3],az=p[i*3+2]-p[i*3-1],bx=p[i*3+3]-p[i*3],bz=p[i*3+5]-p[i*3+2],l=hypot(ax,az),m=hypot(bx,bz);if(l<.05||m<.05)continue;const a=Math.acos(clamp((ax*bx+az*bz)/l/m,-1,1));if(a>.3)e.bn.push([e.rev?e.L-e.r.sl[i]:e.r.sl[i],vTurn(a,min(9,(l+m)/2))])}}
/* comfortable speed for a turn of angle a whose curve starts B metres before the corner */
function vTurn(a,B){return clamp(Math.sqrt(2*B/max(.02,Math.tan(min(a,2.8)/2))),2.2,20)}""")
i=t.index("function choose(c){");j=t.index("const cars=[];function place(c)",i)
t=t[:i]+r"""function choose(c){const e=c.e,set=(x,l)=>{const dt=clamp(e.d1[0]*x.d0[0]+e.d1[1]*x.d0[1],-1,1);c.nx=x;c.nl=l;c.turn=dt<.75;c.B=min(9,e.L*.48,x.L*.48);c.vt=vTurn(Math.acos(dt),max(c.B,2.5))},O=nodes[e.b].out.filter(x=>x!==e.op&&(c.t!=3&&c.V.k!='lorry'||x.k<4));if(!O.length){if(e.op)set(e.op,0);else c.nx=null;c.turn=1;return}
 const lo=min(...e.of),hi=max(...e.of),me=e.of[c.l];let best=null,bs=-1e9,bc=0;for(const x of O){const dt=e.d1[0]*x.d0[0]+e.d1[1]*x.d0[1],cr=e.d1[0]*x.d0[1]-e.d1[1]*x.d0[0];let s=dt*1.6-x.k*.55+R()*2.2;if(dt<-.6)s-=2;if(e.of.length>1&&dt<.75)s-=(cr<0?me-lo:hi-me)>.5?1.6:0;if(x.ln.every(q=>q.length&&q.at(-1).s<9&&q.at(-1).v<.5))s-=1.5;if(s>bs){bs=s;best=x;bc=dt<.75?cr:0}}
 /* left turn into the left lane, right turn into the right lane, otherwise the lane nearest in line */
 let l=0,b=1e9;best.of.forEach((o,i)=>{const d=bc<0?o:bc>0?-o:abs(o-me);if(d<b){b=d;l=i}});set(best,l)}
/* where a vehicle is drawn: its lane, joined through junctions by a smooth curve */
const pA={},pB={},pC={},pD={};function laneP(e,l,c,s,o){eAt(e,s,o);const f=e.of[l]+c.j*(e.k>4?.3:1);o.Y=onRoad(e.r,o,e.rev?-f:f)-.34;o.X=o.x-o.dz*f;o.Z=o.z+o.dx*f;return o}
function joinP(c,e,l,x,m,B,u,o){laneP(e,l,c,e.L-B,pA);laneP(x,m,c,B,pB);const k=hypot(pB.X-pA.X,pB.Z-pA.Z)*.39+(x===e.op?2.5:0),v=1-u,a=v*v*v,b=3*v*v*u,d=3*v*u*u,q=u*u*u;o.X=a*pA.X+b*(pA.X+pA.dx*k)+d*(pB.X-pB.dx*k)+q*pB.X;o.Z=a*pA.Z+b*(pA.Z+pA.dz*k)+d*(pB.Z-pB.dz*k)+q*pB.Z;o.Y=lerp(pA.Y,pB.Y,u);return o}
function pathP(c,s,o){const e=c.e;if(c.nx&&c.B>.3&&s>e.L-c.B)return joinP(c,e,c.l,c.nx,c.nl,c.B,min(1,(s-e.L+c.B)/(2*c.B)),o);if(c.pe&&c.pB>.3&&s<c.pB)return joinP(c,c.pe,c.pl,e,c.l,c.pB,max(0,(s+c.pB)/(2*c.pB)),o);return laneP(e,c.l,c,clamp(s,0,e.L),o)}
/* a smaller road waits for traffic close by on a bigger one */
function giveWay(c,N,e){if(N.sig!=null||c.q>9)return false;for(const x of N.inn??[]){if(x===e||x===e.op||x.k>=e.k||x.op===c.nx&&x.k<1)continue;for(const A of x.ln){const o=A[0];if(o&&o.v>1.5&&(x.L-o.s)/o.v<2.6)return true}}return false}
"""+t[j:]
r("choose(c);c.x=null;return true","c.pe=null;choose(c);c.x=null;return true")
r("let v0=SPD[e.k]*c.m,gap=1e9,vl=0,d=e.L-c.s;","let v0=SPD[e.k]*c.m,gap=1e9,vl=0,d=e.L-c.s;if(c.nx)v0=min(v0,Math.sqrt(c.vt*c.vt+3.4*max(0,d-c.B)));if(c.pe&&c.s<c.pB)v0=min(v0,c.pv);for(const b of e.bn){const g=b[0]-c.s;if(g>-4&&g<60)v0=min(v0,Math.sqrt(b[1]*b[1]+3.4*max(0,g-4)))}")
r("if(d<22){if(c.turn||(e.k>3&&N.k<e.k))v0=min(v0,3.6);","if(d<22){if(e.k>3&&N.k<e.k)v0=min(v0,3.6);if(d<12&&d>1.5&&e.k>N.k&&giveWay(c,N,e))gap=min(gap,max(.1,d-c.len/2-1));")
r("if(p==2||p==1&&d>6)gap=d-c.len/2-3;","if(p==2||p==1&&d>6)gap=min(gap,d-c.len/2-3);")
r("c.s-=c.e.L;c.e=c.nx;c.l=c.nl;","c.s-=c.e.L;c.pe=c.e;c.pl=c.l;c.pB=c.B;c.pv=c.vt;c.e=c.nx;c.l=c.nl;")
r("eAt(c.e,c.s,t1);const o=c.e.of[c.l]+c.j*(c.e.k>4?.3:1),x=t1.x-t1.dz*o,z=t1.z+t1.dx*o,a=Math.atan2(t1.dx,t1.dz),cy=onRoad(c.e.r,t1,c.e.rev?-o:o)-.34;",
  "eAt(c.e,c.s,t1);const nr=c===ride||hypot(t1.x-CX,t1.z-CZ)<450,w0=nr?min(1.6,c.len*.35):0;let x,z,a,cy;if(nr){pathP(c,c.s-w0,pC);pathP(c,c.s+w0,pD);x=(pC.X+pD.X)/2;z=(pC.Z+pD.Z)/2;cy=(pC.Y+pD.Y)/2;a=hypot(pD.X-pC.X,pD.Z-pC.Z)>.2?Math.atan2(pD.X-pC.X,pD.Z-pC.Z):c.ry??0}else{laneP(c.e,c.l,c,c.s,pC);x=pC.X;z=pC.Z;cy=pC.Y;a=Math.atan2(t1.dx,t1.dz)}")
r("if(q<-PI)q+=2*PI;c.ry+=q*ka}","if(q<-PI)q+=2*PI;const mr=max(.04,c.v/2.4)*dt;c.ry+=clamp(q*ka,-mr,mr)}")
r("const kx=1-Math.exp(-dt*7),ka=1-Math.exp(-dt*6);for(const c of cars)","const kx=1-Math.exp(-dt*12),ka=1-Math.exp(-dt*9);for(const c of cars)")
# open underpass: walkers go round it
r("function drawPeople(dt,f){",r"""function cutOut(p,dt){if(p.x<665||p.x>860||p.z<-340||p.z>-265)return;const c=nearSeg(p.x,p.z,q=>q.sub);if(!c||c.d>.9||ter(p.x,p.z)-c.y<.35||SUBC(p.x,p.z)<1e8)return;const q=c.r.p,i=c.i*3,cx=lerp(q[i],q[i+3],c.t),cz=lerp(q[i+2],q[i+5],c.t),dx=q[i+3]-q[i],dz=q[i+5]-q[i+2],l=hypot(dx,dz)||1,s=(p.x-cx)*dz/l-(p.z-cz)*dx/l<0?-1:1,w=c.r.w/2+1;p.X=p.x=cx+dz/l*s*w;p.Z=p.z=cz-dx/l*s*w;if((p.sk=(p.sk||0)+dt)>5){p.sk=0;p.o*=-1;p.tr=0}}
function drawPeople(dt,f){""")
r("t2.dx*s,t2.dz*s);const gy=","t2.dx*s,t2.dz*s);cutOut(p,dt);const gy=")
# water
r("function surf(x,z,y,not){",r"""const WAT=base.water.map(w=>{let a=1e9,b=-1e9,c=1e9,d=-1e9;for(let i=0;i<w.length;i+=2){a=min(a,w[i]);b=max(b,w[i]);c=min(c,w[i+1]);d=max(d,w[i+1])}return[a,b,c,d,w]}),inWater=(x,z)=>{x*=10;z*=10;for(const[a,b,c,d,w]of WAT){if(x<a||x>b||z<c||z>d)continue;let k=false;for(let i=0,j=w.length-2;i<w.length;j=i,i+=2)if(w[i+1]>z!=w[j+1]>z&&x<(w[j]-w[i])*(z-w[i+1])/(w[j+1]-w[i+1])+w[i])k=!k;if(k)return true}return false};
function surf(x,z,y,not){""")
r("let S1=surf(pc.x,pc.z,pc.y);if(pc.s?.deck){","let S1=surf(pc.x,pc.z,pc.y);if(!S1.r&&inWater(pc.x,pc.z)){if(pc.dry&&hypot(pc.dry[0]-pc.x,pc.dry[1]-pc.z)<12){const v=hypot(pc.vx,pc.vz);[pc.x,pc.z]=pc.dry;pc.vx*=-.15;pc.vz*=-.15;if(v>1)bump(v);S1=surf(pc.x,pc.z,pc.y)}}else pc.dry=[pc.x,pc.z];if(pc.s?.deck){")
r("wk.y=ter(wk.x,wk.z)+2;","if(!inWater(ox,oz)&&inWater(wk.x,wk.z)&&!(nearSeg(wk.x,wk.z,q=>q[2]<7)?.d<0)){wk.x=ox;wk.z=oz}wk.y=ter(wk.x,wk.z)+2;")
r("window.__city={","window.__city={inWater,WAT,pathP,",1)
open(f,'w').write(t)
