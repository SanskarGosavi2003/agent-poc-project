# junctions, signals and site hoardings where the drive footage has them
import re
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
m=re.search(r"qMin\.mesh\(",s);i=m.end();d=1;j=i
while d:
    d+={'(':1,')':-1}.get(s[j],0);j+=1
arg=s[i:j-1];s=s[:m.start()]+"const minM="+arg+";qMin.mesh(minM"+s[j-1:]
# the divider runs unbroken past side roads and opens wide only where a road crosses both carriageways
r("{const wd=k=>k<4?2.1:1.2;for(const r of RD){","""const XN=new Map,qGap=new Quads;{const S=new Set,N=new Set;for(const r of RD)if(LKD(r)){const q=r.p.at(-1)>r.p[2]?S:N;q.add(r[0]);q.add(r[1])}for(const q of RD){const[a,b]=q;if(!LKD(q)&&q[2]<6&&!q[6]&&q.L<34&&(S.has(a)&&N.has(b)||N.has(a)&&S.has(b)))for(const e of[a,b])XN.set(e,abs(nodes[e].z+285)<25||abs(nodes[e].z-528)<25||abs(nodes[e].z-742)<20?14:10)}}
for(const r of RD){if(!LKD(r)||r.L<3)continue;const p=r.p,n=p.length/3,w=r.w/2,c0=XN.get(r[0])??0,c1=r.L-(XN.get(r[1])??0),D=[0];for(let d=3;d<r.L-1;d+=3)D.push(d);D.push(r.L);for(const v of[c0,c1])if(v>.5&&v<r.L-.5)D.push(v);D.sort((a,b)=>a-b);
 const at=d=>{let i=0;while(i<n-2&&r.sl[i+1]<d)i++;const t=clamp((d-r.sl[i])/(r.sl[i+1]-r.sl[i]||1),0,1),dx=p[i*3+3]-p[i*3],dz=p[i*3+5]-p[i*3+2],l=hypot(dx,dz)||1;return[lerp(p[i*3],p[i*3+3],t),lerp(p[i*3+2],p[i*3+5],t),dx/l,dz/l]},g=P=>{const o=r_op(r,P[0],P[1],P[2],P[3]);return o&&o[1]<26?o[1]/2+.02:0},q=(P,o,h)=>{const x=P[0]-P[3]*o,z=P[1]+P[2]*o;return[x,ter(x,z)+h,z]};
 for(let i=0;i<D.length-1;i++){if(D[i+1]-D[i]<.05)continue;const A=at(D[i]+.01),B=at(D[i+1]-.01),ga=g(A),gb=g(B);if(ga<.3||gb<.3)continue;if(D[i+1]<=c0+.01||D[i]>=c1-.01){qGap.add(q(A,w-.3,.325),q(A,w+ga+.3,.325),q(B,w+gb+.3,.325),q(B,w-.3,.325),D[i]/7,D[i+1]/7,.4);continue}
  const I=min(.45,ga*.35),J=min(.45,gb*.35),T=.24;for(const[o,O,f]of[[I,J,1],[I+T,J+T,0]]){const a=q(A,w+o,.1),b=q(B,w+O,.1),c=q(B,w+O,1.02),d=q(A,w+o,1.02);f?qBar.add(a,b,c,d,D[i]/2.4,D[i+1]/2.4,1):qBar.add(b,a,d,c,D[i+1]/2.4,D[i]/2.4,1)}
  qBcp.add(q(A,w+I,1.02),q(B,w+J,1.02),q(B,w+J+T,1.02),q(A,w+I+T,1.02));if(ga>I+T&&gb>J+T)qMed.add(q(A,w+I+T,.34),q(A,w+ga,.4),q(B,w+gb,.4),q(B,w+J+T,.34),D[i]/3,D[i+1]/3,1);qSho.add(q(A,w-.3,.215),q(A,w+I,.215),q(B,w+J,.215),q(B,w-.3,.215),D[i]/4,D[i+1]/4,.12);const u=q(A,w+I,0),v=q(B,w+J,0);MW.push([u[0],u[2],v[0],v[2]]);
  /* square end to the divider at an opening */
  for(const[P,G,K,on]of[[A,ga,I,c0>.5&&abs(D[i]-c0)<.02],[B,gb,J,c1<r.L-.5&&abs(D[i+1]-c1)<.02]])if(on){const a=q(P,w+K,.1),b=q(P,w+G,.1),c=q(P,w+G,1.02),d=q(P,w+K,1.02);qBar.add(a,b,c,d,0,1,1);qBar.add(b,a,d,c,0,1,1);MW.push([a[0],a[2],b[0],b[2]])}}}
qGap.mesh(minM);
{const wd=k=>k<4?2.1:1.2;for(const r of RD){""")
r("if(s>0&&r.opp){const g=P=>","if(s>0&&LKD(r))continue;if(s>0&&r.opp){const g=P=>")
# signals: overhead arm on Link Road, with the crossing at z -285 that the footage shows
r("for(const N of nodes)if(N&&N.k<4&&base.signals","base.signals.push([-669,-285],[-681,-276]);\nfor(const N of nodes)if(N&&N.k<4&&base.signals")
r("for(const q of s){mat(q.x,q.y,q.z,1,1,1,Math.atan2(-q.d[0],-q.d[1]));P.put('#fff')}","const PG=new Pool;for(const q of s){const far_=q.N.x<-430&&q.N.x>-900&&q.N.z>-1100&&q.N.z<1450&&abs(q.d[1])>.8;mat(q.x,q.y,q.z,1,1,1,Math.atan2(-q.d[0],-q.d[1]));(far_?PG:P).put('#fff');if(far_){q.x-=q.d[1]*4.7;q.z+=q.d[0]*4.7;q.y+=1.75}}if(PG.ref.length){const rd=(a,b,w,c='#7d868c')=>rodP(a,b,w,c);far(PG.mesh(MG([rd([0,0,0],[0,4.6,0],.1),rd([0,4.6,0],[.5,5.7,0],.08),rd([.5,5.7,0],[1.9,6.35,0],.07),rd([1.9,6.35,0],[4.9,6.6,0],.06),part(box,'#1d2322',4.7,5.98,0,.4,1.15,.28),part(box,'#1d2322',.05,3.1,.12,.36,1.05,.26),part(box,'#c9c4b8',0,.3,0,.5,.6,.5)].map(g=>g.index?g.toNonIndexed():g)),vc))}")
a=" /* compound walls where a plot"
r(a,r""" /* metal site sheets and barricades as the 2021 footage has them: [side E 1 / W 0, z0, z1, colour, height, 1 hazard band | 2 net above, distance beyond the traffic lane] */
 for(const[E,z0,z1,c,h,m,of]of[[1,-782,-738,'#2f7fc0',2.6,0,5.6],[1,-712,-668,'#2f7fc0',2.6,2,5.6],[1,-668,-604,'#d9dbd8',2.6,2,5.6],[1,-88,52,'#b98a1f',2.5,1,3.9],[0,-84,-24,'#b98a1f',2.5,1,3.9],[0,28,112,'#2e8fc9',2.6,0,4.2],[1,108,190,'#2f7a5c',1.1,0,3.7],[0,232,268,'#2e6fa8',2.4,0,4.2],[0,436,486,'#2d9a8c',2.3,0,6.2],[0,1262,1318,'#dfe0dc',2.2,0,4.2]])
  for(const r of RD){if(!LKD(r)||r.p.at(-1)>r.p[2]!=!!E)continue;const p=r.p;for(let d=1;d<r.L-3;d+=3){let i=0;while(i<p.length/3-2&&r.sl[i+1]<d)i++;const t=(d-r.sl[i])/(r.sl[i+1]-r.sl[i]||1),x=lerp(p[i*3],p[i*3+3],t),z=lerp(p[i*3+2],p[i*3+5],t),dx=p[i*3+3]-p[i*3],dz=p[i*3+5]-p[i*3+2],l=hypot(dx,dz)||1,ux=dx/l,uz=dz/l;if(z<z0||z>z1)continue;const o=r.w/2+of,X=x+uz*o,Z=z-ux*o,X1=X+ux*3,Z1=Z+uz*3;if(inside(X,Z)||inside(X1,Z1)||[[X,Z],[X1,Z1],[(X+X1)/2,(Z+Z1)/2]].some(q=>nearSeg(q[0],q[1],q=>q[2]<7&&!q[6])?.d<1.2))continue;
   const F=frame(X,Z,ux,uz,ter((X+X1)/2,(Z+Z1)/2)),k='#'+new THREE.Color(c).multiplyScalar(.86+.22*h01(d*7+z0)).getHexString(),lo=h01(d+z0*3)<.12&&m!=1?.35:0;for(let q=0;q<15;q++){F.B('metal',k,q*.2,q*.2+.12,.08,h-lo,-.05,0);F.B('metal','#'+new THREE.Color(k).multiplyScalar(.7).getHexString(),q*.2+.12,q*.2+.2,.08,h-lo,-.09,-.05)}
   F.B('metal','#6d6a64',-.05,.03,0,h+.12,-.2,-.09);for(const v of[.6,h-.5])F.B('metal','#77726a',0,3,v,v+.06,-.14,-.09);if(h01(d*3+z0)<.4)F.B('plain','#5d4a36',.2+h01(d)*1.8,.9+h01(d)*1.8,.1,.5+h01(d*5),.002,.006);
   if(m==1){F.B('metal','#26241f',0,3,h-.36,h-.02,0,.03);for(let q=0;q<6;q++)F.B('metal','#d8a82c',q*.5,q*.5+.25,h-.36,h-.02,.03,.035)}
   if(m==2)F.B('plain','#2f8a74',0,3,h+.6,h+1.9,-1.3,-1.24);MW.push([X,Z,X1,Z1])}}
"""+a)
open('app.html','w').write(s)
