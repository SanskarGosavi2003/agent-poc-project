# Link Road matched to drive footage: one smooth box girder on round flared piers, barrier-walled median, dark tar, parking strip, paved footpath, big roadside trees
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# --- metro
r("ribbon(qMetro,p,2.7,0,3);for(let i=0;i<q.length-1;i++){const A=off(p,i,-2.7),B=off(p,i+1,-2.7),C=off(p,i+1,2.7),D=off(p,i,2.7),y=p[i*3+1]-1.7,Y=p[i*3+4]-1.7;qDeck.add([A[0],y,A[1]],[B[0],Y,B[1]],[C[0],Y,C[1]],[D[0],y,D[1]])}for(const s of[-1,1])for(let i=0;i<q.length-1;i++){const A=off(p,i,s*2.7),B=off(p,i+1,s*2.7),y=p[i*3+1],Y=p[i*3+4];qDeck.add([A[0],y-1.7,A[1]],[B[0],Y-1.7,B[1]],[B[0],Y+1,B[1]],[A[0],y+1,A[1]])}\n  if(","""ribbon(qMetro,p,2.35,0,3);
  if(""")
i=s.index("mat(px,y-1,pz,1.9,p[i*3+1]-y-.6,1.9,pa)");j=s.index("}}\n",i)
s=s[:i]+"MPR.push([px,y,pz,p[i*3+1]-y,pa,x+2.4,z])}\n   if(!MDK.has(p)){MDK.add(p);GIRD.push(p)}}}\n"+s[j+3:]
# the pier loop is now a block that also records which of the two tracks carries the shared girder
r("<60))for(let i=1;i<q.length;i++){const[x,z]=q[i],y=ter(x,z);","<60)){for(let i=1;i<q.length;i++){const[x,z]=q[i],y=ter(x,z);")
r("const line=co=>{const q=[]","const MPR=[],MDK=new Set,GIRD=[];const line=co=>{const q=[]")
r("const RO=(maj,tone)=>","""{const S=[[-4.45,1.05],[-4.45,-.42],[-3.5,-.62],[-2.35,-2.05],[-.3,-2.05],[.3,-2.05],[2.35,-2.05],[3.5,-.62],[4.45,-.42],[4.45,1.05],[4.27,1.05],[4.27,0],[-4.27,0],[-4.27,1.05],[-4.45,1.05]],P=[],C=[],K=[],c0=new THREE.Color('#aeb4bb'),c1=new THREE.Color('#d99a2b'),c2=new THREE.Color('#8c9299');
 for(const p of GIRD){const n=p.length/3,F=(i,k)=>{const X=[p[i*3]+2.4,p[i*3+1],p[i*3+2]],a=max(0,i-1),b=min(n-1,i+1),dx=p[b*3]-p[a*3],dz=p[b*3+2]-p[a*3+2],l=hypot(dx,dz)||1;return[X[0]-dz/l*S[k][0],X[1]+S[k][1],X[2]+dx/l*S[k][0]]};
  for(let i=0;i<n-1;i++)for(let k=0;k<S.length-1;k++){const A=F(i,k),B=F(i+1,k),D=F(i,k+1),E=F(i+1,k+1),c=k==4?c1:k==11?c2:c0;P.push(...A,...D,...E,...A,...E,...B);for(let q=0;q<6;q++)C.push(c.r,c.g,c.b)}}
 const g=new THREE.BufferGeometry;g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('color',new THREE.Float32BufferAttribute(C,3));g.computeVertexNormals();
 const cm=std({vertexColors:true,side:THREE.DoubleSide,roughness:.86});cm.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 wp;').replace('#include <begin_vertex>','#include <begin_vertex>\\n#ifdef USE_INSTANCING\\nwp=(instanceMatrix*vec4(position,1.)).xyz;\\n#else\\nwp=position;\\n#endif');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 wp;\\n'+NOISE).replace('#include <color_fragment>','#include <color_fragment>\\n{float h=wp.x+wp.z;diffuseColor.rgb*=.9+.16*fbm(vec2(h*.6,wp.y*.12))-.05*smoothstep(.02,.0,abs(fract(wp.z/3.1)-.5));}')};
 const o=new THREE.Mesh(g,cm);o.castShadow=o.receiveShadow=true;o.frustumCulled=false;scene.add(o);
 const col=(g,a,b,t)=>{const n=g.attributes.position.count,c=new Float32Array(n*3),A=new THREE.Color(a),B=new THREE.Color(b);for(let i=0;i<n;i++)(g.attributes.position.getY(i)<t?B:A).toArray(c,i*3);g.setAttribute('color',new THREE.BufferAttribute(c,3));return g};
 const sh=col(new THREE.CylinderGeometry(1,1,1,22,1,true).translate(0,.5,0),'#b4bac1','#b4bac1',-9),bs=col(new THREE.CylinderGeometry(1.06,1.06,1,22).translate(0,.5,0),'#686f7a','#686f7a',-9);
 // hammerhead: straight top, underside sweeping up from the column to square ends
 const f=new THREE.Shape;f.moveTo(-4.1,0);f.lineTo(-4.1,-.72);f.quadraticCurveTo(-1.75,-.95,-1.02,-2.3);f.lineTo(1.02,-2.3);f.quadraticCurveTo(1.75,-.95,4.1,-.72);f.lineTo(4.1,0);f.closePath();
 const cp=col(new THREE.ExtrudeGeometry(f,{depth:1.9,bevelEnabled:true,bevelSize:.07,bevelThickness:.07,bevelSegments:1,curveSegments:9}).translate(0,0,-.95),'#b7bdc4','#b7bdc4',-9);
 const a=new Pool,b=new Pool,c=new Pool;for(const[x,y,z,h,pa,cx,cz]of MPR){mat(x,y-1,z,.98,h-3.1,.98,pa);a.put('#fff');mat(x,y-1,z,1,2.25,1,pa);b.put('#fff');mat((x+cx)/2,y+h-2.05,(z+cz)/2,1,1,1,pa);c.put('#fff')}
 if(a.ref.length)for(const[q,g]of[[a,sh],[b,bs],[c,cp]])q.mesh(g,cm)}
const RO=(maj,tone)=>""")
# --- tar: main roads darker, even, faint lane dashes at thirds
r("vec3 a=vec3(.128,.128,.13)*mix(1.,1.18,TONE)","vec3 a=vec3(.128,.128,.13)*mix(1.,1.18,TONE)*mix(1.,.66,MAJ)")
r("a*=mix(1.,.66,pt);","a*=mix(1.,.66,pt*(1.-.7*MAJ));")
r("a=mix(a,c2,cr*.85);gW=mix(k,gW,cr);","cr*=1.-.65*MAJ;a=mix(a,c2,cr*.85);gW=mix(k,gW,cr);")
r("g.fillRect(w/2-1.4,0,2.8,h*.4);","for(const q of[1,2])g.fillRect(w*q/3-1.2,0,2.4,h*.28);")
# --- median and left-hand edge
r("const HM=[],qMed=new Quads,HEDGE=[];","const HM=[],qMed=new Quads,HEDGE=[],MW=[],qBar=new Quads,qBcp=new Quads,qSho=new Quads,qPink=new Quads,LKD=r=>r.opp&&r[2]==1&&r.p[0]<0;")
r("a=q(A,w,.58),b=q(B,w,.58),k=.35,a1=","""_=0;if(LKD(r)){const I=min(.45,ga*.35),J=min(.45,gb*.35),T=.24;for(const[o,O,f]of[[I,J,1],[I+T,J+T,0]]){const a=q(A,w+o,.1),b=q(B,w+O,.1),c=q(B,w+O,1.02),d=q(A,w+o,1.02);f?qBar.add(a,b,c,d,ds[i]/2.4,ds[i+1]/2.4,1):qBar.add(b,a,d,c,ds[i+1]/2.4,ds[i]/2.4,1)}qBcp.add(q(A,w+I,1.02),q(B,w+J,1.02),q(B,w+J+T,1.02),q(A,w+I+T,1.02));if(ga>I+T&&gb>J+T)qMed.add(q(A,w+I+T,.34),q(A,w+ga,.4),q(B,w+gb,.4),q(B,w+J+T,.34),ds[i]/3,ds[i+1]/3,1);qSho.add(q(A,w-.3,.215),q(A,w+I,.215),q(B,w+J,.215),q(B,w-.3,.215),ds[i]/4,ds[i+1]/4,.12);const u=q(A,w+I,0),v=q(B,w+J,0);MW.push([u[0],u[2],v[0],v[2]]);continue}
   const a=q(A,w,.58),b=q(B,w,.58),k=.35,a1=""")
r("const o=r_op(r,P[0],P[1],P[2],P[3]);return o&&o[1]<26?o[1]/2+.02:0},ga=g(A),gb=g(B);if(ga<.3||gb<.3)continue;const q=(P,o,h)=>{const x=P[0]-P[3]*o,z=P[1]+P[2]*o;return[x,ter(x,z)+h,z]},_=0;","const o=r_op(r,P[0],P[1],P[2],P[3]);return o&&o[1]<26?o[1]/2+.02:0},ga=g(A),gb=g(B);if(ga<.3||gb<.3)continue;const q=(P,o,h)=>{const x=P[0]-P[3]*o,z=P[1]+P[2]*o;return[x,ter(x,z)+h,z]};")
r("continue}{const W=w+wd(r[2]),M=","""continue}
  if(s<0&&LKD(r)){const free=(P,o)=>{const x=P[0]+P[3]*o,z=P[1]-P[2]*o;return !inside(x,z)&&!(nearSeg(x,z,q=>q!==r&&q[2]<6)?.d<.4)},ok=o=>free(A,o)&&free(B,o),q=(P,o,h)=>{const x=P[0]+P[3]*o,z=P[1]-P[2]*o;return[x,ter(x,z)+h,z]};let e=0;for(const o of[.6,1.6,2.6,3.6]){if(!ok(w+o))break;e=o}if(e<1.5)continue;const S=e>3.5&&ok(w+4.4)?3.4:e-.2;
   qSho.add(q(A,w-.55,.21),q(B,w-.55,.21),q(B,w+S,.21),q(A,w+S,.21),ds[i]/4,ds[i+1]/4,1);if(S>3)(r.sh??=[]).push([ds[i],ds[i+1]]);let F=0;for(const o of[.6,1.2,1.8,2.4])if(ok(w+S+o))F=o;else break;if(F){const a=q(A,w+S,.42),b=q(B,w+S,.42);qPink.add(a,b,q(B,w+S+F,.42),q(A,w+S+F,.42),ds[i]/2.4,ds[i+1]/2.4,F/2.4);qKerb.add(q(A,w+S,.18),q(B,w+S,.18),b,a,ds[i]/2,ds[i+1]/2,1);r.fp=1}continue}
  {const W=w+wd(r[2]),M=""")
r("qMed.mesh(rm(tex(","""qSho.mesh(scanMat(rm(tex(64,64,(g,w,h)=>speck(g,w,h,'#8d877d',['#968f84','#847e75'],200,2)),2),'{float nr=1.-smoothstep(90.,420.,length(cameraPosition-wp));vec3 c=diffuseColor.rgb;scan(c,wp.xz/2.9,1.,nr);diffuseColor.rgb=mix(diffuseColor.rgb,c,.6)*(.72+.42*fbm(wp.xz*.4))*mix(.62,1.,smoothstep(.0,.3,vMapUv.x+.25*fbm(wp.xz*.7)-.12));}','1.'));
qPink.mesh(scanMat(rm(tex(128,128,(g,w,h)=>{speck(g,w,h,'#a8796a',['#b0806f','#9c6e61','#b58c7d'],900,3);g.strokeStyle='rgba(80,60,52,.5)';for(let i=0;i<8;i++)for(let j=0;j<4;j++){g.strokeRect(j*32+(i%2)*16,i*16,32,16)}}),2),'{diffuseColor.rgb*=.62+.55*fbm(wp.xz*.7);}','1.'));
{const bt=tex(512,128,(g,w,h)=>{speck(g,w,h,'#a7a096',['#9a9389','#b1aba0','#8b857c'],2600,3);for(let i=0;i<4;i++){const y=i*128;for(let k=0;k<2;k++){g.globalAlpha=[.8,.62,.72,.3][i];g.fillStyle=k?'#b99a3c':'#2c2b2a';g.fillRect(i*128+k*64,16,64,h-16)}}g.globalAlpha=1;for(let i=0;i<700;i++){g.fillStyle=pick(['rgba(150,143,132,.55)','rgba(70,64,56,.35)','rgba(120,110,95,.4)']);g.fillRect(R()*w,R()*h,rr(2,16),rr(1,7))}const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'rgba(60,52,42,0)');q.addColorStop(.7,'rgba(60,52,42,.1)');q.addColorStop(1,'rgba(52,45,36,.75)');g.fillStyle=q;g.fillRect(0,0,w,h)});
 for(const Q of[qBar])for(let i=0;i<Q.u.length;i+=2){const a=Q.u[i],b=Q.u[i+1];Q.u[i]=b/4;Q.u[i+1]=a}qBar.mesh(rm(bt,2),true);qBcp.mesh(std({color:'#a39c90'}))}
/* roadside trees along Link Road, thick or thin as the footage shows, block by block */
{const E=[[-1000,-850,.55,.1],[-850,-650,.35,.2],[-650,-290,.95,.15],[-270,20,.45,.6],[20,230,.3,.95],[240,520,.45,.2],[520,590,.35,.3],[590,745,.14,.5],[745,815,.2,.4],[815,1130,.95,.35],[1130,1390,.6,.3]],W=[[-1000,-850,.5,.1],[-850,-600,.45,.1],[-600,-290,.95,.2],[-270,0,.95,.1],[0,240,.15,.6],[240,520,.5,.3],[520,740,.45,.2],[740,1390,.8,.2]];
 for(let z=134;z<204;z+=9.4)TR.push([-6334,z*10,3]);for(const r of RD){if(!LKD(r)||!r.fp)continue;const p=r.p,n=p.length/3,L=p.at(-1)>p[2]?E:W;for(let d=rr(2,8);d<r.L-2;d+=rr(6.5,11)){let i=0;while(i<n-2&&r.sl[i+1]<d)i++;const t=(d-r.sl[i])/(r.sl[i+1]-r.sl[i]||1),x=lerp(p[i*3],p[i*3+3],t),z=lerp(p[i*3+2],p[i*3+5],t),dx=p[i*3+3]-p[i*3],dz=p[i*3+5]-p[i*3+2],l=hypot(dx,dz)||1,g=L.find(q=>z>=q[0]&&z<q[1]);if(!g||R()>g[2])continue;const o=r.w/2+rr(4.4,6.6),X=x+dz/l*o,Z=z-dx/l*o;if(inside(X,Z)||nearSeg(X,Z,q=>q[2]<6)?.d<1.2)continue;TR.push([X*10,Z*10,R()<g[3]?3:2])}}}
qMed.mesh(rm(tex(""")
r("else if(t<.13){const s=rr(.8,1.35);","else if(m==3||!m&&t<.13){const s=m==3?rr(1,1.5):rr(.8,1.35);")
r("if(m){const s=rr(2.2,3.8)","if(m==1){const s=rr(2.2,3.8)")
r("else{const s=rr(2.4,5);mat(x,y,z,.28","else{const s=m==2?rr(4.6,6.6):rr(2.4,5);mat(x,y,z,m==2?.42:.28")
# parked cars on the strip
r("{const h=PK.filter(p=>p.y||","""for(const r of RD)for(const[a,b]of r.sh??[])for(let d=a+rr(0,4);d<b;d+=rr(5.4,9)){if(R()<.35)continue;eAt({r,rev:0},d,t1);const t=R(),k=t<.3?2:t<.42?1:0,w=r.w/2+(k==2?2.2:1.75),x=t1.x+t1.dz*w,z=t1.z-t1.dx*w;if(PK.length&&hypot(PK.at(-1).x-x,PK.at(-1).z-z)<5.2)continue;PK.push({r,x,z,y:.21,k,a:Math.atan2(t1.dx,t1.dz)+(k==2?PI/2*.8:0)+rr(-.06,.06),c:new THREE.Color(k==1?'#fff':pick(k==2?['#1d1f22','#8c2323','#2b4a7a','#62676b']:CARC)).toArray()})}
{const h=PK.filter(p=>p.y||""")
r("const hitN=[0,0];","const hitN=[0,0];for(const w of MW){const s=new Set;for(let t=0;t<=1;t+=.25)s.add(floor(lerp(w[0],w[2],t)/RC)+','+floor(lerp(w[1],w[3],t)/RC));for(const k of s)(wg.get(k)??wg.set(k,[]).get(k)).push(w)}")
r("let y=n&&n.d<0?roadH(n.r[2]):.05;","let y=n&&n.d<0?roadH(n.r[2]):max(.05,q.y||0);")
open('app.html','w').write(s)
