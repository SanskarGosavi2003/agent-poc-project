# up48: Highway metro line, columns and portal frames at positions read from Apple's overhead pictures and street views (metro_line.json), replacing the lane-dodging rules of up46 there.
# Seen: the line, the side of each road, the portal frames south and north of Kurar station and north of Akurli, station roofs, planted kerbed strips. Estimated: spacing of single columns (about 27 m) and planting.
import json,os
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]);t=t.replace(a,b)
H=os.path.dirname(os.path.abspath(__file__));G=json.load(open(os.path.join(H,'..','src','metro_line.json')))['c'];ML=[[round(x,1),round(z,1)] for x,z in G[::2] if z>-1640]
for a,b in(('1743,1923','1734,1916'),('1705,768','1695,779'),('1732,-67','1726,-53'),('1961,-1267','1971,-1272')):
    r('['+a+']','['+b+']',3);t=t.replace("',"+a,"',"+b)
# the two tracks follow the measured line; stray crossover pieces beside the old line go
r("for(const[t,el,co]of base.rails2){const q=line(co).filter(ins);","const ML="+json.dumps(ML,separators=(',',':'))+r""";
{const D=[];for(const T of base.rails2){if(T[0]!='m'||!(T[2][0]>10000))continue;const c=T[2];if(c.length<100){D.push(T);continue}const S=c[1]<c.at(-1),A=ML.map(([x,z],i)=>{const a=ML[max(0,i-1)],b=ML[min(ML.length-1,i+1)],l=hypot(b[0]-a[0],b[1]-a[1]),e=S?-2.35:2.35;return[x-(b[1]-a[1])/l*e,z+(b[0]-a[0])/l*e]}),z0=max(...ML.map(q=>q[1]))+35,z1=min(...ML.map(q=>q[1]))-60,n=[],s=[];for(let i=0;i<c.length;i+=2){if(c[i+1]/10>z0)s.push([c[i],c[i+1]]);else if(c[i+1]/10<z1)n.push([c[i],c[i+1]])}
  const M=A.map(q=>[Math.round(q[0]*10),Math.round(q[1]*10)]);T[2]=(S?[...n,...M.reverse(),...s]:[...s,...M,...n]).flat()}for(const T of D)base.rails2.splice(base.rails2.indexOf(T),1)}
for(const[t,el,co]of base.rails2){const q=line(co).filter(ins);""")
r("for(let i=1;i<q.length;i++){const[x,z]=q[i],y=ter(x,z);const pa","for(let i=1;i<q.length;i++){const[x,z]=q[i],y=ter(x,z);if(x>1000&&z>-1640)continue;const pa")
r("const X=[p[i*3]+2.4,p[i*3+1],p[i*3+2]],a=max(0,i-1),b=min(n-1,i+1),dx=p[b*3]-p[a*3],dz=p[b*3+2]-p[a*3+2],l=hypot(dx,dz)||1;","const X=[p[i*3]+2.4,p[i*3+1],p[i*3+2]],a=max(0,i-1),b=min(n-1,i+1),dx=p[b*3]-p[a*3],dz=p[b*3+2]-p[a*3+2],l=hypot(dx,dz)||1;if(p[0]>1000){const s=dz<0?-2.35:2.35;X[0]=p[i*3]+dz/l*s;X[2]-=dx/l*s}")
# columns
r("{const S=[[-4.45,1.05],[-4.45,-.42]",r"""/* [distance north-south, west leg, east leg] of the portal frames, metres from the line */
const MCOL=[],MFR=[[230,-4.4,12.5],[200,-8.7,5.5],[-269,-9.5,5.5],[-295,-6.5,9.7],[-344,-8.5,5.5],[-1468,-4.8,12.3],[-1492,-5.5,11.2],[-1517,-7.3,8.6],[-1541,-8.5,7]];
{const Gd=GIRD.find(p=>p[0]>1000),n=Gd.length/3,C=[],sg=Gd[2]<Gd.at(-1)?1:-1;let L=0;for(let j=0;j<n;j++){const i=sg>0?j:n-1-j,a=max(0,i-1),b=min(n-1,i+1),dx=(Gd[b*3]-Gd[a*3])*sg,dz=(Gd[b*3+2]-Gd[a*3+2])*sg,l=hypot(dx,dz)||1,x=Gd[i*3]+dz/l*2.35,z=Gd[i*3+2]-dx/l*2.35;if(C.length)L+=hypot(x-C.at(-1)[0],z-C.at(-1)[2]);C.push([x,Gd[i*3+1],z,L])}
 const at=s=>{let i=0;while(i<C.length-2&&C[i+1][3]<s)i++;const A=C[i],B=C[i+1],t=(s-A[3])/(B[3]-A[3]),l=hypot(B[0]-A[0],B[2]-A[2]);return[lerp(A[0],B[0],t),lerp(A[1],B[1],t),lerp(A[2],B[2],t),(B[0]-A[0])/l,(B[2]-A[2])/l]},sz=z=>{let i=0;while(i<C.length-2&&C[i+1][2]<z)i++;return C[i][3]+(z-C[i][2])/(C[i+1][2]-C[i][2])*(C[i+1][3]-C[i][3])};
 const stop=[[sz(-1640),sz(-1640)],...MFR.map(q=>[sz(q[0]),sz(q[0])]),...[1916,779,-53,-1272].map(z=>[sz(z)-93,sz(z)+93]),[sz(2060),sz(2060)]].sort((a,b)=>a[0]-b[0]);
 for(const[z,w,e]of MFR){const[X,Y,Z,ux,uz]=at(sz(z));PILS.push([X+uz*w,Z-ux*w,Y,'p'],[X+uz*e,Z-ux*e,Y,'p']);PORT.push([X,Y,Z,Math.atan2(ux,uz),e,w,uz,-ux]);MCOL.push([X+uz*w,Z-ux*w],[X+uz*e,Z-ux*e])}
 for(let k=0;k<stop.length-1;k++){const a=stop[k][1],b=stop[k+1][0],m=Math.round((b-a)/27);for(let j=1;j<m;j++){const s0=a+(b-a)*j/m;let ok=0;for(const d of[0,1.5,-1.5,3,-3,4.5,-4.5,6,-6,7.5,-7.5,9,-9]){const[X,Y,Z,ux,uz]=at(s0+d);if(clr(X,Z,Y-1)<1.1)continue;PILS.push([X,Z,Y,'m']);MPR.push([X,ter(X,Z),Z,Y-ter(X,Z),Math.atan2(ux,uz),X,Z]);MCOL.push([X,Z]);ok=1;break}if(!ok){const q=at(s0);PILS.push([q[0],q[2],q[1],'none'])}}}
 MCOL.at=at;MCOL.L0=sz(-1640);MCOL.L1=sz(2040);MCOL.st=[1916,779,-53,-1272].map(z=>[sz(z)-94,sz(z)+94])}
{const S=[[-4.45,1.05],[-4.45,-.42]""")
# station columns: one row on the line
r("let q=[0,1.5,-1.5,3,-3,4.5,-4.5].find(fr);","let q=x>1000?0:[0,1.5,-1.5,3,-3,4.5,-4.5].find(fr);")
# flyover piers on the Highway: a wall pier under the middle of the deck; only its place along the deck gives way to a cross road. Ramps are solid banks as in the views at Dindoshi and Kurar
r("let ok=0;const ex=cos(a),ez=-sin(a),fx=sin(a),fz=cos(a);for(const s of","let ok=0;const ex=cos(a),ez=-sin(a),fx=sin(a),fz=cos(a);if(x>1600&&x<2300){if(BANK(x,z))continue;for(const s of[0,2,-2,4,-4,6,-6,8,-8,10,-10]){const X=x+fx*s,Z=z+fz*s;if(clr(X,Z,y)<1.2||min(clr(X+ex*w*.3,Z+ez*w*.3,y),clr(X-ex*w*.3,Z-ez*w*.3,y))<.5)continue;const g0=ter(X,Z);mat(X,g0-1,Z,w*.75,y-g0-1.2,1.5,a);kit.put('#aaa69c');mat(X,y-1.7,Z,w*1.75,1.1,1.9,a);kit.put('#b2ada2');PILS.push([X,Z,y,'f']);ok=1;break}if(!ok)PILS.push([x,z,y,'none']);continue}for(const s of")
r("for(const[r,A,B,y,Y,ga,gb]of WALLS)",r"""const BANK=(x,z)=>x>1680&&x<1760&&(z>735&&z<1060||z>600&&z<684||z>-318&&z<594)&&!(()=>{for(const o of[0,4,-4,8,-8])for(const u of[0,5,-5]){const c=nearSeg(x+o,z+u,q=>!q[6]&&q[2]<7);if(c&&c.d<1.5&&abs(c.dx)>.7)return 1}return 0})();
for(const[r,A,B,y,Y,ga,gb]of WALLS)""")
r("qDeck.add([A[0],y-(ga<3.2?ga+.6:1.1),A[1]],[B[0],Y-(gb<3.2?gb+.6:1.1),B[1]]","const bk=BANK(M[0],M[1]);qDeck.add([A[0],y-(bk||ga<3.2?ga+.6:1.1),A[1]],[B[0],Y-(bk||gb<3.2?gb+.6:1.1),B[1]]")
# ground under the line: kerbed planted strip where there is room, paving with a black and white kerb below stations, asphalt elsewhere under the decks
r("\nqMed.mesh(",r"""
{const qA=new Quads,P=(q,o,h)=>{const x=q[0]+q[4]*o,z=q[2]-q[3]*o;return[x,ter(x,z)+h,z]},rm_=(q,sg)=>{let o=.9;const X=P(q,0,0);if((nearSeg(X[0],X[2],z=>!z[6]&&z[2]<7)?.d??9)<1)return 0;for(;o<4.4;o+=.3){const p=P(q,o*sg,0),c=nearSeg(p[0],p[2],z=>z[2]<7&&(!z[6]||z.p&&abs(ter(p[0],p[2])-(nearSeg(p[0],p[2],y=>y===z)?.y??0))<2.4));if(c&&c.d<.35||inside(p[0],p[2]))break}return o-.3};
 for(let s=MCOL.L0;s<MCOL.L1;s+=2){const st=MCOL.st.some(q=>s>q[0]&&s<q[1]),a=MCOL.at(s),b=MCOL.at(s+2),wa=rm_(a,-1),wb=rm_(b,-1),ea=rm_(a,1),eb=rm_(b,1);if(min(wa,wb,ea,eb)<.55)continue;const h=.58,A=P(a,-wa,h),B=P(b,-wb,h),C=P(b,eb,h),D=P(a,ea,h);(st?qPave:qMed).add(D,C,B,A,0,1.2,(wa+ea)/1.6);const K=st?qKerb:qKerbP;K.add(P(a,-wa,.2),P(b,-wb,.2),B,A,s/2,s/2+1,1);K.add(P(b,eb,.2),P(a,ea,.2),D,C,s/2,s/2+1,1);
  if(!st)for(let o=-min(wa,wb)+.45;o<min(ea,eb)-.3;o+=.8)if(!MCOL.some(q=>hypot(q[0]-P(a,o,0)[0],q[1]-P(a,o,0)[2])<1.7)&&h01(floor(s/14)*3.7)>.18){const p=P(a,o+rr(-.2,.2),0);HEDGE.push([p[0],p[2],rr(.6,1.05),.25])}}
 const AS=(x,z)=>{const y=ter(x,z);if(inside(x,z)||(nearSeg(x,z,q=>!q[6]&&q[2]<7)?.d??9)<-.4)return 0;const c=nearSeg(x,z,q=>q[6]&&q[2]<5);return c&&c.d<1&&c.y-y>2.6&&!BANK(x,z)};
 const CE=new Set;for(const r of RD)if(r[6]&&r[2]<5&&r.p[0]>1600&&r.p[0]<2300)for(let i=0;i<r.p.length;i+=3){const n=i+3<r.p.length?i+3:i,m=Math.ceil(hypot(r.p[n]-r.p[i],r.p[n+2]-r.p[i+2])/3)||1,w=Math.ceil(r.w/4)+1;for(let k=0;k<m;k++){const X=Math.round(lerp(r.p[i],r.p[n],k/m)/2),Z=Math.round(lerp(r.p[i+2],r.p[n+2],k/m)/2);for(let u=-w;u<=w;u++)for(let v=-1;v<2;v++)CE.add((X+u)*1e4+Z+v+5e3)}}
 for(const k of CE){const x=floor(k/1e4)*2,z=(k%1e4-5e3)*2;if(!AS(x,z))continue;const q=(a,b)=>[a,ter(a,b)+.29,b];qA.add(q(x-1,z-1),q(x-1,z+1),q(x+1,z+1),q(x+1,z-1),0,1,1)}
 for(let i=0;i<qA.u.length;i++)qA.u[i]=.5;if(qA.p.length)qA.mesh(scanMat(rm(tex(64,64,(g,w,h)=>speck(g,w,h,'#4c5059',['#4a4e57'],10)),11),RO('.22','1.')))}
qMed.mesh(""")
open(f,'w').write(t)
