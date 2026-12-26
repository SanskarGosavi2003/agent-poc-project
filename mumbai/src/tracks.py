"""tracks.py [city.html]: tracks, flyovers and lamp posts of the city page. engine.py calls apply(); with a file name it patches a finished page.
1 tracks: metro and monorail always run on a viaduct whatever the map calls them, one deck centred under each pair of tracks; lines not built or in tunnels are left out; suburban lines climb a bank and cross streets on a girder, or a small lane ends at the line; port, yard and siding tracks lie in the street and carry no trains
2 flyovers: side walls open wherever another lane meets the deck at the same height, whatever lies underneath; no divider, compound wall or building stands on a ramp
3 lamp posts: none through a deck or in a lane, steady side of the road, a small paved base"""
import sys,re
def apply(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
    # ---- shared: nearest lane whose surface lies between two heights
    r("const NDG=new Map;for(const N of nodes)","""const laneAt=(x,z,y0,y1,K=7,not=null,dk=0)=>{let m=9,o=null;for(const[r,i]of roadG.get(floor(x/RC)+','+floor(z/RC))??[]){if(r===not||r[2]>=K||dk&&!r[6])continue;const p=r.p,ax=p[i*3],az=p[i*3+2],dx=p[i*3+3]-ax,dz=p[i*3+5]-az,t=clamp(((x-ax)*dx+(z-az)*dz)/(dx*dx+dz*dz||1),0,1),y=p[i*3+1]+(p[i*3+4]-p[i*3+1])*t;if(y<y0||y>y1)continue;const d=hypot(ax+dx*t-x,az+dz*t-z)-r.w/2;if(d<m){m=d;o={r,d,y}}}return o},onRamp=(x,z,m=.2)=>{const g=ter(x,z),c=laneAt(x,z,g-1,g+2.4,7,null,1);return c&&c.d<m},rampSeg=(a,b,A,B)=>{const n=max(2,Math.ceil(hypot(A-a,B-b)/2));for(let k=0;k<=n;k++)if(onRamp(lerp(a,A,k/n),lerp(b,B,k/n)))return true;return false},offRamp=q=>{const f=q.add;q.add=(a,b,c,d,...e)=>rampSeg(a[0],a[2],c[0],c[2])||f.call(q,a,b,c,d,...e);return q};
const NDG=new Map;for(const N of nodes)""")
    # ---- 2 flyover side walls
    i=s.index("const on=(P,y)=>{const c=nearSeg(P[0],P[1],q=>q!==r&&q[2]<5)");j=s.index("h=cut?.05:1.2;",i)
    s=s[:i]+"let cut=0;for(let k=0;k<=6&&!cut;k++){const t=k/6,yy=lerp(y,Y,t),c=laneAt(lerp(A[0],B[0],t),lerp(A[1],B[1],t),yy-1.7,yy+1.7,7,r);if(c&&c.d<-.35)cut=1}const M=[(A[0]+B[0])/2,(A[1]+B[1])/2],"+s[j:]
    r("for(const[r,A,B,y,Y,ga,gb]of WALLS){","for(const WL of WALLS){const[r,A,B,y,Y,ga,gb]=WL;");r("h=cut?.05:1.2;","h=cut?.05:1.2;WL.cut=cut;")
    # buildings the map puts through a deck: cut down to stand under it, or left out
    r("const conc=std({color:'#bdb7aa',side:THREE.DoubleSide});","""for(const r of RD)if(r[6]&&r[2]<6)for(let i=0;i<r.p.length-3;i+=3){const p=r.p,dx=p[i+3]-p[i],dz=p[i+5]-p[i+2],l=hypot(dx,dz)||1,n=max(1,Math.ceil(l/3));for(let k=0;k<=n;k++)for(const f of[-1,-.5,0,.5,1]){const o=f*(r.w/2-.5),t=k/n,x=p[i]+dx*t-dz/l*o,z=p[i+2]+dz*t+dx/l*o,y=p[i+1]+(p[i+4]-p[i+1])*t;for(const b of bg.get(floor(x/40)+','+floor(z/40))??[]){if((b[1]+b[2])/10<y-1.2||b[1]>220&&abs(f)==1)continue;const c=b[5];let q=false;for(let i=0,j=c.length-2;i<c.length;j=i,i+=2)if(c[i+1]>z*10!=c[j+1]>z*10&&x*10<(c[j]-c[i])*(z*10-c[i+1])/(c[j+1]-c[i+1])+c[i])q=!q;if(!q)continue;const h=y*10-b[2]-16;if(h>27)b[1]=h;else{b[5]=[-36300,-20900,-36298,-20900,-36298,-20898];b[1]=5;b[0]=0;b.length=min(b.length,6);if(b.bb)b.bb=[-3630,-2090,-3629.8,-2089.8]}}}}
const conc=std({color:'#bdb7aa',side:THREE.DoubleSide});""")
    # solid things: a lane is free at its own height, on a deck as on the ground
    r("if(y-ter(o.x,o.z)<2.6){const c=nearSeg(o.x,o.z,q=>q[2]<7&&!q[6]);if(c&&c.d<(c.r.w<4.5?.4:-.3))return 0}","{const c=laneAt(o.x,o.z,y-2.3,y+.9);if(c&&c.d<(c.r.w<4.5?.4:-.3))return 0}")
    r("for(const w of MW){const s=new Set;","for(const w of MW){if(rampSeg(w[0],w[1],w[2],w[3]))continue;const s=new Set;")
    r("const L=hypot(X-x,Z-z);if(L<.4||inBare((x+X)/2,(z+Z)/2,1))return;","const L=hypot(X-x,Z-z);if(L<.4||inBare((x+X)/2,(z+Z)/2,1)||rampSeg(x,z,X,Z))return;")
    r("if(inBare(x0/10,z0/10,1))continue;const x=x0/10","if(inBare(x0/10,z0/10,1)||onRamp(x0/10,z0/10,3))continue;const x=x0/10")
    for q in('qBar','qBcp','qBW','qCW','qRl'):
        m=re.search(r'(?<=[ ,{])'+q+r'=new Quads',s);assert m,q;s=s[:m.start()]+q+'=offRamp(new Quads)'+s[m.end():]
    m=re.search(r'qTin=\{[^}]*\}',s);s=s[:m.start()]+m.group(0).replace('new Quads','offRamp(new Quads)')+s[m.end():]
    # ---- 3 lamp posts
    r("s=lk?-1:R()<.5&&!FG?1:-1,","s=lk?-1:(R(),k>3||r[3])&&!FG?1:lampA.n=-(lampA.n||1),")
    r("ok=(X,Z)=>(nearSeg(X,Z,r=>up?r[6]||hi<6:!r[6])?.d??9)>.3;","ok=(X,Z)=>lampOK(X,Z,up?y:ter(X,Z),9);")
    r("const LAMPS=[],POSTS=[],lampP=new Pool,","const lampOK=(x,z,y,h)=>{const c=laneAt(x,z,y-2.6,y+h+1);return(!c||c.d>.3)&&!(y-ter(x,z)<1&&hypot(...((q=>[q.x-x,q.z-z])(nodes.nr(x,z)??{x:1e9,z:1e9})))<(nodes.nr(x,z)?.w??0)/2+.6)},plinth=(x,y,z,a,q)=>{mat(x,y+.03,z,1.0*q,.66,1.9*q,a);kit.put('#a7a196')};nodes.nr=(()=>{const G=new Map;for(const N of nodes)if(N&&N.cnt>1){const k=floor(N.x/20)+','+floor(N.z/20);(G.get(k)??G.set(k,[]).get(k)).push(N)}return(x,z)=>{let m=1e9,b=null;for(let u=-1;u<2;u++)for(let v=-1;v<2;v++)for(const N of G.get((floor(x/20)+u)+','+(floor(z/20)+v))??[]){const d=hypot(N.x-x,N.z-z)-N.w/2;if(d<m&&abs(N.y-ter(x,z))<2){m=d;b=N}}return b}})();const LAMPS=[],POSTS=[],lampP=new Pool,")
    r("mat(x,y,z,s,s,s,a);lampP.put('#fff');POSTS.push([x,z,.1,y,8]);","if(!up)plinth(x,y-.2,z,a,1);mat(x,y,z,s,s,s,a);lampP.put('#fff');POSTS.push([x,z,.1,y,8]);")
    r("s=n++%2?1:-1,o=w+(k>4?.45:.6),","s=k>3||r[3]?1:n++%2?1:-1,o=w+(k>4?.55:.7),")
    r("if((nearSeg(x,z,r=>!r[6])?.d??9)<.35||","if(!lampOK(x,z,ter(x,z),8.2*big)||(nearSeg(x,z,r=>!r[6])?.d??9)<.35||")
    r("mat(x,y,z,big,big,big,a);lampP.put('#fff');","plinth(x,y-.1,z,a,.55+.45*big);mat(x,y,z,big,big,big,a);lampP.put('#fff');")
    # trees and pillars likewise: no trunk or crown through a deck
    r("for(const[x,z,m]of T[k]){const y=ter(x,z),t=R();","for(const[x,z,m]of T[k]){const y=ter(x,z),t=R();{const c=laneAt(x,z,y+.9,y+11,7,null,1),q=laneAt(x,z,y-1,y+.9,7,null,1);if(c&&c.d<1.2||q&&q.d<.4)continue}")
    # ---- 1 tracks
    i=s.index("const MST=[];{const M=base.rails2.filter")
    s=s[:i]+r"""/* what each line really is: up = metro on a viaduct, run = a line with trains, else yard, port and siding tracks */
const TRK={up:[],run:[],yard:[]};{const DEAD=/line 11|high-speed|bullet|thane ring|toy train/i,MET=/metro|monorail|^line \d/i,YARD=/port trust|fci|siding|yard|depot|car ?shed/i,B={};
 for(const[c,n0,co,lv]of base.rails??[]){const n=n0||'';if(DEAD.test(n)||lv<0||co.length<4)continue;const up=MET.test(n)||lv>0&&(c=='subway'||c=='monorail'||c=='light_rail'||c=='unknown'&&!YARD.test(n)),k=up?'up'+(lv||2):c=='standard_gauge'&&n&&!YARD.test(n)?'run':'yard';(B[k]??=[]).push(co)}
 for(const k in B){const at=new Map,key=(x,z)=>x+','+z,C=B[k].map(c=>({c,u:0}));for(const q of C)for(const e of[0,1])(w=>(at.get(w)??at.set(w,[]).get(w)).push(q))(e?key(q.c.at(-2),q.c.at(-1)):key(q.c[0],q.c[1]));
  const rev=c=>{const o=[];for(let i=c.length-2;i>=0;i-=2)o.push(c[i],c[i+1]);return o};
  for(const q of C){if(q.u)continue;q.u=1;let c=q.c.slice();for(let s=0;s<2;s++){for(;;){const w=key(c.at(-2),c.at(-1)),L=(at.get(w)??[]).filter(o=>!o.u);let b=null,m=.9;const dx=c.at(-2)-c.at(-4),dz=c.at(-1)-c.at(-3),l=hypot(dx,dz)||1;for(const o of L){const v=key(o.c[0],o.c[1])==w?o.c:rev(o.c),ex=v[2]-v[0],ez=v[3]-v[1],d=(dx*ex+dz*ez)/l/(hypot(ex,ez)||1);if(d>m){m=d;b=[o,v]}}if(!b)break;b[0].u=1;c=c.concat(b[1].slice(2))}c=rev(c)}
   k[0]=='u'?TRK.up.push([c,+k.slice(2)]):TRK[k].push(c)}}
 base.rails2=TRK.up.map(([c])=>['m',1,c])}
"""+s[i:]
    i=s.index("const ML=[];\n{const D=[];for(const T of base.rails2)");j=s.index("/* [distance north-south, west leg, east leg] of the portal frames")
    old=s[i:j];a=old.index("for(let i=1;i<q.length;i++){const[x,z]=q[i],y=ter(x,z);if(false&&false)continue;const pa=");b=old.index("\n   if(!MDK.has(p))");pil=old[a:b].replace('+2.4+ux*sh','+ux*sh')
    assert pil.count('2.4')==2,pil.count('2.4')   # the two that are left are sideways steps of a column
    assert pil.count('{')==pil.count('}')
    new=r"""const CTR=[],nearC=(x,z)=>{let m=1e9,r;for(const T of CTR)for(let i=1;i<T.q.length;i++){const d=hypot(T.q[i][0]-x,T.q[i][1]-z);if(d<m){m=d;r=[T,i]}}return r?[...r,m]:[null,0,1e9]};
const evenly=(c,g)=>{const q=[[c[0]/10,c[1]/10]];let need=g;for(let i=0;i<c.length-2;i+=2){let x=c[i]/10,z=c[i+1]/10;const X=c[i+2]/10,Z=c[i+3]/10;let l=hypot(X-x,Z-z);while(l>=need){const t=need/l;x+=(X-x)*t;z+=(Z-z)*t;q.push([x,z]);l=hypot(X-x,Z-z);need=g}need-=l}const e=[c.at(-2)/10,c.at(-1)/10],o=q.at(-1);if(q.length>1&&hypot(e[0]-o[0],e[1]-o[1])<g*.4)q.pop();q.push(e);return q},lens=q=>{const sl=[0];for(let i=1;i<q.length;i++)sl.push(sl[i-1]+hypot(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]));return sl},runsIn=(c,g)=>{const o=[];let q=[];for(const p of evenly(c,g)){if(ins(p))q.push(p);else{if(q.length>2)o.push(q);q=[]}}if(q.length>2)o.push(q);return o};
/* metro and monorail */
{const A=[];for(const[c,lv]of TRK.up)for(const q of runsIn(c,20)){const sl=lens(q);A.push({q,lv,sl,L:sl.at(-1)})}
 const G=new Map;A.forEach((T,t)=>T.q.forEach((p,i)=>{if(i){const o=T.q[i-1],k=floor((p[0]+o[0])/80)+','+floor((p[1]+o[1])/80);(G.get(k)??G.set(k,[]).get(k)).push([t,i])}}));
 const dir=(q,i)=>{const a=q[max(0,i-1)],b=q[min(q.length-1,i+1)],l=hypot(b[0]-a[0],b[1]-a[1])||1;return[(b[0]-a[0])/l,(b[1]-a[1])/l]},onSeg=(a,b,x,z)=>{const dx=b[0]-a[0],dz=b[1]-a[1],t=clamp(((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz||1),0,1);return[a[0]+dx*t,a[1]+dz*t,hypot(a[0]+dx*t-x,a[1]+dz*t-z),t,dx,dz]};
 const mate=(t,x,z,d)=>{let b=null,m=5.9;for(let u=-1;u<2;u++)for(let v=-1;v<2;v++)for(const[k,i]of G.get((floor(x/40)+u)+','+(floor(z/40)+v))??[]){if(k==t)continue;const q=A[k].q,s=onSeg(q[i-1],q[i],x,z),l=hypot(s[4],s[5])||1;if(s[2]<m&&s[2]>1.8&&abs(s[4]*d[0]+s[5]*d[1])/l>.96){m=s[2];b=s}}return b};
 const deck=(x,z,d,c=.9,R=5.6)=>{let b=null,m=R;for(const T of CTR)for(let i=1;i<T.q.length;i++){const a=T.q[i-1];if(abs(a[0]-x)>40||abs(a[1]-z)>40)continue;const s=onSeg(a,T.q[i],x,z),l=hypot(s[4],s[5])||1;if(s[2]<m&&(!d||abs(s[4]*d[0]+s[5]*d[1])/l>c)){m=s[2];b=[T,i,s[3],lerp(T.p[i*3-2],T.p[i*3+1],s[3])]}}return b};
 const order=A.map((_,i)=>i).sort((a,b)=>A[a].lv-A[b].lv||A[b].L-A[a].L);
 for(const t of order){const T=A[t];const N=T.q.length,off=T.q.map((p,i)=>{const s=mate(t,p[0],p[1],dir(T.q,i));return s?[(s[0]-p[0])/2,(s[1]-p[1])/2]:null});
  for(let i=0;i<N;i++)if(!off[i]){let a=i,b=i;while(a>=0&&!off[a])a--;while(b<N&&!off[b])b++;const U=off[a],V=off[b];off[i]=null;T['f'+i]=U&&V&&b-a<9?[lerp(U[0],V[0],(i-a)/(b-a)),lerp(U[1],V[1],(i-a)/(b-a))]:U&&i-a<4?[U[0]*(1-(i-a)/4),U[1]*(1-(i-a)/4)]:V&&b-i<4?[V[0]*(1-(b-i)/4),V[1]*(1-(b-i)/4)]:[0,0]}
  let C=T.q.map((p,i)=>{const o=off[i]??T['f'+i];return[p[0]+o[0],p[1]+o[1]]});for(let k=0;k<2;k++)C=C.map((p,i)=>i&&i<N-1?[(C[i-1][0]+2*p[0]+C[i+1][0])/4,(C[i-1][1]+2*p[1]+C[i+1][1])/4]:p);
  const cov=C.map((p,i)=>!!deck(p[0],p[1],dir(C,i)));let a=0;while(a<N){while(a<N&&cov[a])a++;let b=a;while(b<N&&!cov[b])b++;if(b-a>2||b-a>0&&T.L<200&&b-a>1){const q=C.slice(max(0,a-1),min(N,b+1)),sl=lens(q),L=sl.at(-1),p=[];if(q.length>2){for(const[x,z]of q)p.push(x,ter(x,z)+MY,z);const n=q.length;for(let r=0;r<30;r++)for(let i=1;i<n-1;i++)p[i*3+1]=(p[i*3-2]+p[i*3+1]+p[i*3+4])/3;
    const S=[];for(let i=0;i<n-1;i++)for(let k=0;k<5;k++){const x=lerp(q[i][0],q[i+1][0],k/5),z=lerp(q[i][1],q[i+1][1],k/5),s=sl[i]+(sl[i+1]-sl[i])*k/5;for(const e of[0,-3.6,3.6]){const d=dir(q,i),c=nearSeg(x-d[1]*e,z+d[0]*e,r=>r[6]&&r[2]<7);if(c&&c.d<1.5)S.push([s,c.y+7])}const o=deck(x,z,null,0,9);if(o&&o[0].lv<=T.lv&&o[1]>1){const d=dir(q,i),e=dir(o[0].q,o[1]);if(abs(d[0]*e[0]+d[1]*e[1])<.8)S.push([s,o[3]+8.4])}S.push([s,ter(x,z)+8.6])}
    const E=q.map((_,i)=>{let m=-1e9;for(const[d,y]of S)m=max(m,y-.04*max(0,abs(d-sl[i])-26));return m});for(let i=0;i<n;i++)p[i*3+1]=max(p[i*3+1],E[i]);for(let k=0;k<8;k++)for(let i=1;i<n-1;i++)p[i*3+1]=max(E[i],(p[i*3-2]+p[i*3+1]*2+p[i*3+4])/4);
    for(const e of[0,n-1]){const o=deck(q[e][0],q[e][1],dir(q,e),.8,9);if(o){const d=o[3]-p[e*3+1];for(let i=0;i<n;i++)p[i*3+1]+=d*max(0,1-abs(sl[i]-sl[e])/160)}}
    CTR.push({q,p,L,sl,lv:T.lv,met:true});GIRD.push(p)}}a=b+1}}
 for(const T of A){const p=[];let y=null;T.q.forEach(([x,z],i)=>{const o=deck(x,z,dir(T.q,i),.8,8);y=o?o[3]:y??ter(x,z)+MY;p.push(x,y,z)});for(let i=T.q.length-2;i>=0;i--)if(!deck(T.q[i][0],T.q[i][1],dir(T.q,i),.8,8)&&T.q.slice(0,i).every((q,k)=>!deck(q[0],q[1],null,0,8)))p[i*3+1]=p[i*3+4];ribbon(qMetro,p,1.5,.06,3);tracks.push({q:T.q,p,L:T.L,sl:T.sl,met:true})}
 for(const{q,p}of CTR){MPR.lo=0;PILCODE}
 for(let i=MST.length;i--;)if(nearC(MST[i][1],MST[i][2])[2]>70)MST.splice(i,1)}
/* railways: a street in the way goes under the line on a girder; where the line cannot climb there, the street ends short of it */
const LIFT=new Map,liftAt=(x,z)=>{let m=0,b=15;for(let u=-1;u<2;u++)for(let v=-1;v<2;v++)for(const q of LIFT.get((floor(x/20)+u)+','+(floor(z/20)+v))??[]){const d=hypot(q[0]-x,q[1]-z);if(d<b){b=d;m=q[2]}}return m};
{for(const T of TRKL){const{q,sl,run}=T,n=q.length,p=[];for(let i=0;i<n;i++){const h=T.h?.[i]??0;p.push(q[i][0],ter(q[i][0],q[i][1])+h,q[i][1]);if(h>.2){const k=floor(q[i][0]/20)+','+floor(q[i][1]/20);(LIFT.get(k)??LIFT.set(k,[]).get(k)).push([q[i][0],q[i][1],h])}}
  // ballast, left out where the rails lie in a street
  let a=0;for(let i=1;i<=n;i++){const x=i<n?(q[i][0]+q[i-1][0])/2:0,z=i<n?(q[i][1]+q[i-1][1])/2:0,y=i<n?(p[i*3+1]+p[i*3-2])/2:0,c=i<n?laneAt(x,z,y-1.4,y+1.4,6):null,cut=i==n||c&&c.d<1;if(cut){if(i-1>a){const v=p.slice(a*3,i*3);ribbon(qBal,v,2.1,.32,3.2,!T.h)}a=i}}
  if(T.h)for(let i=0;i<n-1;i++){const h=max(T.h[i],T.h[i+1]);if(h<.25)continue;const x=(q[i][0]+q[i+1][0])/2,z=(q[i][1]+q[i+1][1])/2,g=ter(x,z),c=laneAt(x,z,g-1,g+1.2,7),gap=c&&c.d<1.6,y=p[i*3+1]+.3,Y=p[i*3+4]+.3;for(const s of[-1,1]){const A=off(p,i,s*2.65),B=off(p,i+1,s*2.65),e=gap?y-1.1:ter(A[0],A[1])-.5,f=gap?Y-1.1:ter(B[0],B[1])-.5;qDeck.add([A[0],e,A[1]],[B[0],f,B[1]],[B[0],Y+(gap?.5:0),B[1]],[A[0],y+(gap?.5:0),A[1]])}{const A=off(p,i,-2.65),B=off(p,i+1,-2.65),C=off(p,i+1,2.65),D=off(p,i,2.65);if(gap)qDeck.add([A[0],y-1.1,A[1]],[B[0],Y-1.1,B[1]],[C[0],Y-1.1,C[1]],[D[0],y-1.1,D[1]]);qDeck.add([D[0],y-.03,D[1]],[C[0],Y-.03,C[1]],[B[0],Y-.03,B[1]],[A[0],y-.03,A[1]]);
    if(i&&gap!=T.g){const y0=ter(q[i][0],q[i][1])-.5;qDeck.add([A[0],y0,A[1]],[D[0],y0,D[1]],[D[0],y,D[1]],[A[0],y,A[1]])}}T.g=gap}
  if(run&&T.L>3000)for(let d=25;d<T.L;d+=50){let i=0;while(sl[i+1]<d)i++;const[x,z]=off(p,i,2.9),y=ter(x,z);if(laneAt(x,z,y-1,y+7.6,7)?.d<.5)continue;mat(x,y,z,.22,7.4+(T.h?.[i]??0),.22);kit.put('#8b8f90');mat((x+q[i][0])/2,p[i*3+1]+6.7,(z+q[i][1])/2,3.4,.12,.12);kit.put('#8b8f90')}
  if(T.L>1500||T.h)tracks.push({q,p,L:T.L,sl,met:false,quiet:!run||T.L<1500})}}
""".replace("PILCODE",pil)
    s=s[:i]+new+s[j:]
    # crossings are settled before the streets are laid out
    r("let r_op;const qMaj=new Quads,",r"""const TRKL=[];{const HXi=q=>abs(q[0])<HX&&abs(q[1])<HZ,cutR=[];const step=(c,g)=>{const o=[];let q=[];for(let i=0;i<c.length-2;i+=2){const x=c[i]/10,z=c[i+1]/10,X=c[i+2]/10,Z=c[i+3]/10,n=max(1,Math.ceil(hypot(X-x,Z-z)/g));for(let k=0;k<n;k++){const p=[lerp(x,X,k/n),lerp(z,Z,k/n)];if(HXi(p))q.push(p);else{if(q.length>2)o.push(q);q=[]}}}const e=[c.at(-2)/10,c.at(-1)/10];if(HXi(e))q.push(e);if(q.length>2)o.push(q);return o};
 for(const run of[1,0])for(const c of run?TRK.run:TRK.yard)for(const q of step(c,10)){const sl=[0];for(let i=1;i<q.length;i++)sl.push(sl[i-1]+hypot(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]));TRKL.push({q,sl,L:sl.at(-1),run,x:[],up:[]})}
 // streets by place, then where each line meets them
 const G=new Map;RD.forEach((r,ri)=>{if(r[2]>6)return;const c=r[5];for(let i=0;i<c.length-2;i+=2)for(let a=floor(min(c[i],c[i+2])/400);a<=floor(max(c[i],c[i+2])/400);a++)for(let b=floor(min(c[i+1],c[i+3])/400);b<=floor(max(c[i+1],c[i+3])/400);b++){const k=a+','+b;(G.get(k)??G.set(k,[]).get(k)).push([r,i])}});
 for(const T of TRKL){const q=T.q;for(let i=0;i<q.length-1;i++){const[a,b]=q[i],[c,d]=q[i+1],seen=new Set;for(const P of[q[i],q[i+1]])for(const e of G.get(floor(P[0]/40)+','+floor(P[1]/40))??[]){if(seen.has(e))continue;seen.add(e);const[r,j]=e,C=r[5],x=C[j]/10,z=C[j+1]/10,X=C[j+2]/10-x,Z=C[j+3]/10-z,dx=c-a,dz=d-b,D=dx*Z-dz*X;if(abs(D)<1e-9)continue;const t=((x-a)*Z-(z-b)*X)/D,u=((x-a)*dz-(z-b)*dx)/D;if(t<0||t>1||u<0||u>1)continue;const px=a+dx*t,pz=b+dz*t,s=T.sl[i]+(T.sl[i+1]-T.sl[i])*t;let y=0;if(r[6]){const jj=j/2;y=r[6][jj]+(r[6][jj+1]-r[6][jj])*u-ter0(px,pz)}y>4.2?T.up.push([s,y]):T.x.push({s,r,j,u,px,pz,sn:max(.35,abs(D)/(hypot(dx,dz)*hypot(X,Z)))})}}}
 const FT=5.5,GR=.028,wd=r=>(r[7]??[13,10.5,9.5,8,6,3.6,3.6][r[2]]*10)/10,XM=TRKL.filter(T=>T.run).flatMap(T=>T.x.map(x=>({...x,T})));
 // the same street over neighbouring tracks is one crossing: all of them climb or none
 const done=new Set;for(const A of XM){if(done.has(A))continue;const K=[A];done.add(A);for(let i=0;i<K.length;i++)for(const B of XM)if(!done.has(B)&&hypot(B.px-K[i].px,B.pz-K[i].pz)<26&&(B.r===K[i].r||B.r[4]==K[i].r[4]&&B.r[4]||B.r[0]==K[i].r[0]||B.r[0]==K[i].r[1]||B.r[1]==K[i].r[0]||B.r[1]==K[i].r[1])){done.add(B);K.push(B)}
  const big=K.some(q=>q.r[2]<5||q.r[2]==5&&q.r[4]),room=min(...K.map(q=>min(9,...q.T.up.map(([s,y])=>y-7+GR*max(0,abs(s-q.s)-14)))));
  if(big&&room>FT-.6)for(const q of K)(q.T.lf??=[]).push([q.s,min(FT,room),wd(q.r)/2/q.sn+3]);else for(const q of K)if(q.r[2]>4)cutR.push(q)/* a through road is never ended: where the line has no room to climb it crosses on the level */}
 for(const T of TRKL)if(T.lf){T.h=T.sl.map(s=>{let m=0;for(const[o,h,w]of T.lf)m=max(m,h-GR*max(0,abs(s-o)-w));return m});for(let k=0;k<6;k++){const H=T.h.slice();for(let i=1;i<H.length-1;i++)T.h[i]=max(H[i]>FT-.65?H[i]:0,(H[i-1]+H[i]*2+H[i+1])/4)}}
 // yard tracks beside a raised line rise with it at that street
 // lanes meeting a line low on its bank end there too
 for(const T of TRKL)if(T.h)for(const x of T.x){let i=0;while(T.sl[i+1]<x.s)i++;if(T.h[i]<4.2&&x.r[2]>4&&!cutR.some(c=>c.r===x.r&&hypot(c.px-x.px,c.pz-x.pz)<3))cutR.push({...x,T})}
 let ND=0;for(const r of RD)ND=max(ND,r[0],r[1]);const by=new Map;for(const q of cutR)if(!q.r[6]||1)(by.get(q.r)??by.set(q.r,[]).get(q.r)).push(q);const add=[];
 for(const[r,K]of by){const c=r[5],n=c.length/2,sl=[0];for(let i=1;i<n;i++)sl.push(sl[i-1]+hypot(c[2*i]-c[2*i-2],c[2*i+1]-c[2*i-1])/10);const S=K.map(q=>{const i=q.j/2;return sl[i]+(sl[i+1]-sl[i])*q.u}),lo=min(...S)-4.5,hi=max(...S)+4.5,L=sl[n-1],piece=(a,b)=>{const C=[],H=r[6]?[]:0,at=d=>{let i=0;while(i<n-2&&sl[i+1]<d)i++;const t=(d-sl[i])/(sl[i+1]-sl[i]||1);C.push(Math.round(lerp(c[2*i],c[2*i+2],t)),Math.round(lerp(c[2*i+1],c[2*i+3],t)));if(H)H.push(lerp(r[6][i],r[6][i+1],t))};at(a);for(let i=0;i<n;i++)if(sl[i]>a+.5&&sl[i]<b-.5){C.push(c[2*i],c[2*i+1]);if(H)H.push(r[6][i])}at(b);return[C,H]};
  r.cut=1;if(lo>9){const o=r.slice();[o[5],o[6]]=piece(0,lo);o[1]=++ND;o.ix=r.ix;add.push(o)}if(L-hi>9){const o=r.slice();[o[5],o[6]]=piece(hi,L);o[0]=++ND;o.ix=r.ix;add.push(o)}}
 for(let i=RD.length;i--;)if(RD[i].cut)RD.splice(i,1);RD.push(...add);globalThis.XCUT=cutR.map(q=>[q.r[4],q.r[2],Math.round(q.px),Math.round(q.pz)]);globalThis.XUP=TRKL.flatMap(T=>(T.lf??[]).map(q=>Math.round(q[0])))}
let r_op;const qMaj=new Quads,""")
    # that block needs TRK first
    i=s.index("/* what each line really is: up");j=s.index("const MST=[];{const M=base.rails2.filter");b=s[i:j];s=s[:i]+s[j:];r("const TRKL=[];{const HXi",b+"const TRKL=[];{const HXi")
    # users of the old east-shifted deck
    r("const[T,i]=near(x,z,T=>T.met);","const[T,i]=nearC(x,z);",2)
    r("P.x+cos(a)*2.4","P.x",2);r("P.z-sin(a)*2.4","P.z",2)
    r("const X=[p[i*3]+2.4,p[i*3+1],p[i*3+2]]","const X=[p[i*3],p[i*3+1],p[i*3+2]]")
    r("const done=[];for(const T of tracks)if(T.met)for(let d=0;d<T.L;d+=2.2){","const done=[];for(const T of CTR)for(let d=0;d<T.L;d+=2.2){");r("x=t0m.x+2.4,z=t0m.z,s=nearSeg(x,z)","x=t0m.x,z=t0m.z,s=nearSeg(x,z)")
    # stations and foot bridges rise with the line
    r("ter=(x,z)=>terW(...wo(x,z)),inside=","ter=(x,z)=>terW(...wo(x,z))+liftAt(...wo(x,z)),inside=")
    r("m=P(X,z+ST,-1.4),n=P(x,z,-1.4);","m=P(X,z+ST,-1.4-liftAt(...wo(X,z+ST))),n=P(x,z,-1.4-liftAt(...wo(x,z)));")
    r("y:max(...p.map(q=>ter(q[0],q[1])))+(r?6.6:5.9)","y:max(...p.map(q=>ter(q[0],q[1])+(r?liftAt(q[0],q[1]):0)))+(r?6.6:5.9)")
    r("if(q)return 1.25}return.1}","if(q)return 1.25+liftAt(x,z)}return.1}")
    # trains
    r("vc,96),metr=","vc,160),metr=");r("0,1.1,0,2.95,.5,21.42)]),vc,48)","0,1.1,0,2.95,.5,21.42)]),vc,240)")
    r("const rk=tracks.filter(t=>!t.met),mk=tracks.filter(t=>t.met),","const rk=tracks.filter(t=>!t.met&&!t.quiet).sort((a,b)=>b.L-a.L),mk=tracks.filter(t=>t.met&&t.L>700),")
    r("rk.slice(0,6)","rk.slice(0,10)");r("i>47)continue","i>239)continue")
    return s
if __name__=='__main__':
    f=sys.argv[1];t=open(f).read();open(sys.argv[2] if len(sys.argv)>2 else f,'w').write(apply(t));print('tracks.py ok')
