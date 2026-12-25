# Malad subway: both carriageways dip under the Western Railway tracks (look taken from video stills; depth and widths estimated)
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# --- shape: road drops below the ground, flat under the tracks
r("for(const r of RD){const[a,b,k,one,name,co,lf]=r,n=co.length/2,p=[];","""const SUBW=[];for(const r of RD)if(r[4]=='Malad Underpass'){const c=r[5],C=[],Y=[],P=[];let L=0;for(let i=0;i<c.length/2;i++){if(i){const l=hypot(c[2*i]-c[2*i-2],c[2*i+1]-c[2*i-1])/10,m=max(1,Math.round(l/2.5));for(let q=1;q<=m;q++)P.push([lerp(c[2*i-2],c[2*i],q/m),lerp(c[2*i-1],c[2*i+1],q/m),L+l*q/m]);L+=l}else P.push([c[0],c[1],0])}
 const xs=P.filter(q=>q[0]>7430&&q[0]<7800),s0=min(xs[0][2],xs.at(-1)[2]),s1=max(xs[0][2],xs.at(-1)[2]),S=t=>(t=clamp(t,0,1),t*t*(3-2*t));for(const[x,z,d]of P){C.push(x,z);Y.push(ter(x/10,z/10)-4.1*min(S((d-7)/(s0-10)),S((L-7-d)/(L-s1-10))))}
 r[5]=C;r[6]=Y;r[7]=90;r.sub=[s0,s1];SUBW.push(r)}
for(const r of RD){const[a,b,k,one,name,co,lf]=r,n=co.length/2,p=[];""")
r("if(k<5&&L>14){const st=k<4?30:38;","if(k<5&&L>14&&!r.sub){const st=k<4?30:38;")
# --- the open cut is taken out of the ground
r("const m=std({map:photo});m.onBeforeCompile=s=>{s.uniforms.lnd={value:landT};","const m=std({map:photo});m.onBeforeCompile=s=>{s.uniforms.lnd={value:landT};s.uniforms.cut={value:cutT};")
r("varying vec3 wp;uniform sampler2D lnd;\\n'+NOISE).replace('#include <map_fragment>','#include <map_fragment>\\n","varying vec3 wp;uniform sampler2D lnd,cut;\\n'+NOISE).replace('#include <map_fragment>','#include <map_fragment>\\n{vec2 cq=(wp.xz-vec2(660.,-345.))/vec2(200.,80.);if(cq.x>0.&&cq.x<1.&&cq.y>0.&&cq.y<1.&&texture2D(cut,cq).r>.5)discard;}\\n")
r("const photo=new THREE.TextureLoader().load('ground.jpg');","const cutC=document.createElement('canvas');cutC.width=1200;cutC.height=480;cutC.getContext('2d').fillRect(0,0,1200,480);const cutT=new THREE.CanvasTexture(cutC);cutT.flipY=false;cutT.generateMipmaps=false;cutT.minFilter=THREE.LinearFilter;const photo=new THREE.TextureLoader().load('ground.jpg');")
# --- walls, roof, walkway, railings, portals
r("const PBM=[];{","""if(SUBW.length){const g2=cutC.getContext('2d');g2.fillStyle='#fff';const qw=new Quads,qi=new Quads,qc=new Quads,qf=new Quads,qr=new Quads,qg=new Quads,qs=new Quads,ql=new Quads,qp=new Quads,qt=new Quads,qz=new Quads;
 for(const r of SUBW){const p=r.p,n=p.length/3,[s0,s1]=r.sub,w=r.w/2,OL=-(w+1.95),OR=w+.4,G=(i,o)=>{const a=off(p,i,o);return[a[0],ter(a[0],a[1]),a[1]]},at=(i,o,y)=>{const a=off(p,i,o);return[a[0],y,a[1]]},rd=i=>p[i*3+1]+.34,cov=i=>r.sl[i]>=s0-.01&&r.sl[i]<=s1+.01,ce=i=>rd(i)+3.3;
  const I00=r.sl.findIndex(q=>q>=(p[0]<p[n*3-3]?s0:s1)-.01);for(let i=0;i<n-1;i++){const j=i+1,dA=G(i,0)[1]-p[i*3+1],dB=G(j,0)[1]-p[j*3+1];if(max(dA,dB)<.12)continue;const C=cov(i)&&cov(j),l=r.sl[j]-r.sl[i],u=l/7,U0=r.sl[i]/7,hA=clamp(dA*1.4,.05,.95),hB=clamp(dB*1.4,.05,.95),K=min(1,dA/.9),Kb=min(1,dB/.9);
   if(!C){g2.beginPath();[off(p,i,OL-.15),off(p,j,OL-.15),off(p,j,OR+.15),off(p,i,OR+.15)].forEach((a,q)=>g2[q?'lineTo':'moveTo']((a[0]-660)*6,(a[1]+345)*6));g2.closePath();if(max(dA,dB)>.3)g2.fill()}
   for(const o of[OL,OR]){const ya=C?ce(i):G(i,o)[1]+hA,yb=C?ce(j):G(j,o)[1]+hB,Q=C?qi:p[i*3]<p[I00*3]&&p[i*3]<766?qz:qw,v=(ya-p[i*3+1]+.4)/7,k=o<0?-.3:.3;Q.add(at(i,o,p[i*3+1]-.4),at(j,o,p[j*3+1]-.4),at(j,o,yb),at(i,o,ya),0,v,u);{const U=Q.u;for(let q=U.length-12;q<U.length;q+=2)U[q]+=U0}
    if(!C){qw.add(at(i,o+k,G(i,o)[1]-.5),at(j,o+k,G(j,o)[1]-.5),at(j,o+k,yb),at(i,o+k,ya),0,.35,u);qf.add(at(i,o-k*.15,ya+.06),at(j,o-k*.15,yb+.06),at(j,o+k*1.15,yb+.06),at(i,o+k*1.15,ya+.06),0,.1,u);qf.add(at(i,o-k*.15,ya-.06),at(j,o-k*.15,yb-.06),at(j,o-k*.15,yb+.06),at(i,o-k*.15,ya+.06),0,.03,u)}}
   const e=-w-.12,ha=rd(i)+.45*K,hb=rd(j)+.45*Kb;qp.add(at(i,OL,ha),at(j,OL,hb),at(j,e,hb),at(i,e,ha),0,1.2,l/1.5);qf.add(at(i,e,rd(i)-.05),at(j,e,rd(j)-.05),at(j,e,hb),at(i,e,ha),0,.12,u);qf.add(at(i,w-.02,rd(i)-.02),at(j,w-.02,rd(j)-.02),at(j,OR,rd(j)+.12),at(i,OR,rd(i)+.12),0,.1,u);
   if(K>.35)qr.add(at(i,e-.06,ha),at(j,e-.06,hb),at(j,e-.06,hb+1.05),at(i,e-.06,ha+1.05),0,1,l/1.25);
   if(C){qc.add(at(i,OL,ce(i)),at(i,OR,ce(i)),at(j,OR,ce(j)),at(j,OL,ce(j)),0,u,2.5);if(i%2==0)for(const o of[-.12]){const m=off(p,i,OL+.12),M2=off(p,j,OL+.12);ql.add([m[0],ce(i)-.42,m[1]],[lerp(m[0],M2[0],.45),ce(i)-.42,lerp(m[1],M2[1],.45)],[lerp(m[0],M2[0],.45),ce(i)-.3,lerp(m[1],M2[1],.45)],[m[0],ce(i)-.3,m[1]])}}}
  const I0=r.sl.findIndex(q=>q>=s0-.01),I1=r.sl.findLastIndex(q=>q<=s1+.01);for(const[i,f]of[[I0,-1],[I1,1]]){const a=p[(i+(i<n-1?1:0))*3]-p[(i-1)*3],b=p[(i+(i<n-1?1:0))*3+2]-p[(i-1)*3+2],l=hypot(a,b),X=a/l*f,Z=b/l*f,T=G(i,0)[1],F=(o,y,d)=>{const q=off(p,i,o);return[q[0]+X*d,y,q[1]+Z*d]},c=ce(i),W=OR-OL+1.4,L0=OL-.7,R0=OR+.7;
   const WS=p[i*3]<766;(WS?qz:qw).add(F(L0,c-.02,.12),F(R0,c-.02,.12),F(R0,T+.42,.12),F(L0,T+.42,.12),0,.2,W/7);(WS?qz:qw).add(F(L0,c-.02,.12),F(R0,c-.02,.12),F(R0,c-.02,-.4),F(L0,c-.02,-.4),0,.1,W/3);(WS?qs:qw).add(F(L0,T+.42,.26),F(R0,T+.42,.26),F(R0,T+1.12,.26),F(L0,T+1.12,.26),0,1,W/3.2);qf.add(F(L0,T+.42,.26),F(R0,T+.42,.26),F(R0,T+.42,-.3),F(L0,T+.42,-.3),0,.2,2);qf.add(F(L0,T+1.12,.26),F(R0,T+1.12,.26),F(R0,T+1.12,-.3),F(L0,T+1.12,-.3),0,.2,2);qf.add(F(L0,T-.3,-.3),F(R0,T-.3,-.3),F(R0,T+1.12,-.3),F(L0,T+1.12,-.3),0,.4,2);
   if(!WS)for(const y of[.5])for(const k of[0,1,2]){const h=.2;qg.add(F(L0,T+y,[.32,.52,.42][k]),F(R0,T+y,[.32,.52,.42][k]),F(R0,T+y+h,[.32,.52,.42][k]),F(L0,T+y+h,[.32,.52,.42][k]),0,.05,2)}}
  const i=min(n-2,I0+3),a=off(p,i,OL+.03),b=off(p,min(n-1,i+2),OL+.03),y=rd(i)+1.75;qt.add([b[0],y,b[1]],[a[0],y,a[1]],[a[0],y+1.05,a[1]],[b[0],y+1.05,b[1]])}
 cutT.needsUpdate=true;
 const pl=(b,n0)=>tex(512,512,(g,w,h)=>{speck(g,w,h,b,['#7c746a','#958c80','#857d72','#6d675f'],9000,1.3);for(let i=0;i<n0;i++){const x=R()*w,y=R()*h,q=20+R()*70,G=g.createRadialGradient(x,y,0,x,y,q);G.addColorStop(0,pick(['rgba(60,56,50,.35)','rgba(176,166,148,.3)','rgba(92,84,70,.35)','rgba(70,82,58,.25)']));G.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=G;g.fillRect(x-q,y-q,q*2,q*2)}for(let i=0;i<9;i++){const x=R()*w,W=8+R()*34,G=g.createLinearGradient(x,0,x+W,0);G.addColorStop(0,'rgba(38,34,30,0)');G.addColorStop(.5,'rgba(38,34,30,'+(.06+R()*.12)+')');G.addColorStop(1,'rgba(38,34,30,0)');g.fillStyle=G;g.fillRect(x,0,W,h)}g.strokeStyle='rgba(40,36,32,.35)';for(let i=0;i<7;i++){let x=R()*w,y=R()*h;g.beginPath();g.moveTo(x,y);for(let k=0;k<6;k++)g.lineTo(x+=rr(-26,26),y+=rr(4,30));g.stroke()}});
 const wT=pl('#8d8579',46),cT=pl('#94897a',40),D=THREE.DoubleSide,lit=(t,k)=>std({map:t,side:D,emissive:'#ffc890',emissiveMap:t,emissiveIntensity:k});
 const rT=tex(128,128,(g,w,h)=>{g.clearRect(0,0,w,h);g.fillStyle='#b9bcbd';g.fillRect(0,4,w,9);g.fillRect(0,60,w,5);g.fillRect(0,108,w,5);g.fillRect(0,0,9,h);g.fillStyle='#8f9496';for(let x=22;x<w;x+=18)g.fillRect(x,10,4,100)});
 const sT=tex(256,64,(g,w,h)=>{g.fillStyle='#e0a51c';g.fillRect(0,0,w,h);g.fillStyle='#1b1e33';for(let x=-1;x<4;x++){g.beginPath();g.moveTo(x*64,h);g.lineTo(x*64+32,h);g.lineTo(x*64+50,0);g.lineTo(x*64+18,0);g.fill()}});
 const gT=tex(256,128,(g,w,h)=>{speck(g,w,h,'#cdc8b2',['#c2bda7','#d6d1bd','#b3ad97'],700,3);g.fillStyle='rgba(60,60,58,.5)';for(let x=0;x<w;x+=42)g.fillRect(x,0,3,h);g.fillRect(0,0,w,5);g.fillRect(0,h-6,w,6);for(let i=0;i<14;i++){g.fillStyle='rgba(110,74,44,'+(.1+R()*.2)+')';g.fillRect(R()*w,R()*40,3+R()*5,40+R()*60)}});
 const tT=tex(1024,216,(g,w,h)=>{g.fillStyle='#d9ccb0';g.fillRect(0,0,w,h);g.fillStyle='#4a3a5e';g.font='700 92px "Noto Sans Devanagari","Nirmala UI","Kohinoor Devanagari",sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('बृहन्मुंबई महानगरपालिका',w/2,h/2,w-50)});
 if(qw.p.length)qw.mesh(std({map:wT,side:D}),true);qi.mesh(lit(cT,.3));qz.mesh(std({map:wT,color:new THREE.Color(.55,1.02,1.12),side:D}),true);qc.mesh(lit(cT,.24),true);qf.mesh(std({map:wT,color:'#cfc9be',side:D}),true);qp.mesh(std({map:paveT,side:D}));qr.mesh(std({map:rT,alphaTest:.4,side:D,metalness:.5,roughness:.45}));qg.mesh(std({map:gT,side:D}),true);qs.mesh(std({map:sT,side:D}),true);qt.mesh(lit(tT,.3));ql.mesh(new THREE.MeshBasicMaterial({color:'#ffe3b0',side:D}))}
const SUBC=(x,z)=>{if(x<735||x>788||z<-325||z>-275)return 1e9;const c=nearSeg(x,z,q=>q.sub);if(!c||c.d>2.2)return 1e9;const r=c.r,d=r.sl[c.i]+c.t*(r.sl[c.i+1]-r.sl[c.i]);return d>r.sub[0]-1&&d<r.sub[1]+1?c.y+.34+3.3:1e9};
const PBM=[];{""")
# --- nothing grows, parks or stands in the cut
r("function growGrass(){","const inCut=(x,z)=>SUBW.length>0&&x>665&&x<860&&z>-340&&z<-265&&nearSeg(x,z,q=>q.sub)?.d<3.4;function growGrass(){")
r("if(s<.08)continue;mat(x,ter(x,z)-.03,z,","if(s<.08||inCut(x,z))continue;mat(x,ter(x,z)-.03,z,")
r("{const h=PK.filter(p=>p.kb||p.y||","{const h=PK.filter(p=>!(nearSeg(p.x,p.z,q=>q.sub)?.d<4.6)&&(p.kb||p.y||")
r("q[2]<6&&q[0]!=p.r[1]&&q[1]!=p.r[0])?.d<5));PK.length=0;","q[2]<6&&q[0]!=p.r[1]&&q[1]!=p.r[0])?.d<5)));PK.length=0;")
# --- driving through it
r("deck:r[6]&&yy-g>1.1}","deck:r[6]&&(yy-g>1.1||r.sub&&g-yy>.3)}")
r("function push(o,R0,y){let hit=0;","function push(o,R0,y){let hit=0;if(SUBW.length&&y<ter(o.x,o.z)-.2)return 0;")
r(" camera.position.copy(cv);camera.position.y+=sh;"," cv.y=min(cv.y,SUBC(cv.x,cv.z)-.22);camera.position.copy(cv);camera.position.y+=sh;")
r("if(pc.y-ter(pc.x,pc.z)<4&&inside(","if(abs(pc.y-ter(pc.x,pc.z)-1)<3&&inside(")
open('app.html','w').write(s)
