# planted dividers between the two carriageways of a main road; people cross the whole road
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("{const wd=k=>k<4?2.1:1.2;for(const r of RD){if(!r.kerb||r.L<9)continue;","""const qMed=new Quads,HEDGE=[];{const op=(r,x,z,dx,dz)=>{let b=null;for(const o of[4,9,14,19,24]){const q=nearSeg(x-dz*(WD[r[2]]/2+o),z+dx*(WD[r[2]]/2+o),q=>q!==r&&q[3]&&q[2]<4&&!q[6]);if(!q||q.d>2)continue;const p=q.r.p,i=q.i*3,ex=p[i+3]-p[i],ez=p[i+5]-p[i+2],l=hypot(ex,ez)||1;if((ex*dx+ez*dz)/l<-.8){b=[q.r,o+q.d];break}}return b};
for(const r of RD){if(!r.kerb||!r[3]||r[2]>3||r.L<9||r[6])continue;let h=0,n=0;for(let i=0;i<r.p.length/3-1;i++){const p=r.p,X=p[i*3],Z=p[i*3+2],ex=p[i*3+3]-X,ez=p[i*3+5]-Z,l=hypot(ex,ez)||1;for(let d=min(4,l/2);d<l;d+=8){n++;const o=op(r,X+ex*d/l,Z+ez*d/l,ex/l,ez/l);if(o&&o[1]>.8&&o[1]<26){h++;r.opp=o[0]}}}if(!n||h/n<.5)r.opp=null}
r_op=op}
{const wd=k=>k<4?2.1:1.2;for(const r of RD){if(!r.kerb||r.L<9)continue;""")
r("const qMaj=new Quads","let r_op;const qMaj=new Quads")
r("for(const s of[-1,1])for(let i=0;i<ds.length-1;i++){const A=at(ds[i]+.01),B=at(ds[i+1]-.01);{const W","""for(const s of[-1,1])for(let i=0;i<ds.length-1;i++){const A=at(ds[i]+.01),B=at(ds[i+1]-.01);if(s>0&&r.opp){const g=P=>{const o=r_op(r,P[0],P[1],P[2],P[3]);return o&&o[1]<26?o[1]/2+.02:0},ga=g(A),gb=g(B);if(ga<.3||gb<.3)continue;const q=(P,o,h)=>{const x=P[0]-P[3]*o,z=P[1]+P[2]*o;return[x,ter(x,z)+h,z]},a=q(A,w,.58),b=q(B,w,.58),k=.35,a1=q(A,w+min(k,ga),.58),b1=q(B,w+min(k,gb),.58);qPave.add(a1,b1,b,a,ds[i]/1.6,ds[i+1]/1.6,.2);qMed.add(q(A,w+ga,.56),q(B,w+gb,.56),b1,a1,ds[i]/3,ds[i+1]/3,1);qKerb.add(a,b,q(B,w,.2),q(A,w,.2),ds[i]/2,ds[i+1]/2,1);if(ga>1&&gb>1){const n=hypot(A[0]-B[0],A[1]-B[1])/.9|0;for(let j=0;j<n;j++){const t=(j+.5)/n,m=lerp(ga,gb,t);if(sin((A[0]+A[1]+j)*.21)<-.55)continue;const x=lerp(A[0],B[0],t)-A[3]*(w+.85),z=lerp(A[1],B[1],t)+A[2]*(w+.85);HEDGE.push([x,z,rr(.75,1.15)]);if(m>4&&R()<.35){const o=rr(1.8,m-.6);HEDGE.push([x-A[3]*o,z+A[2]*o,rr(.6,1.5)])}}}continue}{const W""")
r("qPave.mesh(scanMat(","""qMed.mesh(rm(tex(128,128,(g,w,h)=>{g.fillStyle='#6b5a42';g.fillRect(0,0,w,h);for(let i=0;i<900;i++){g.fillStyle=pick(['#5f6b34','#75803f','#4d5a2b','#7d6a4b','#574833']);g.fillRect(R()*w,R()*h,rr(1,4),rr(1,3))}}),1));
qPave.mesh(scanMat(""")
r("const qMed=new Quads,","const HM=[],qMed=new Quads,")
r("function drawPeople(dt,f){","function crossOver(p){const r=p.r.opp;if(r&&nearSeg(p.X??p.x,p.Z??p.z,q=>q===r)){const q=nearSeg(p.X??p.x,p.Z??p.z,q=>q===r);p.d=clamp(r.sl[q.i]+q.t*(r.sl[q.i+1]-r.sl[q.i]),0,r.L);p.r=r;p.e={r,rev:0};p.at=null;p.v*=-1;p.o=-abs(p.o)}else p.o*=-1}\nfunction drawPeople(dt,f){for(const m of HM)m.visible=hypot(m.userData.c[0]-camera.position.x,m.userData.c[1]-camera.position.z)<330;")
r("R()<dt*(p.at?.009:.004))p.o*=-1;","R()<dt*(p.at?.009:.004))crossOver(p);if(p.r.opp&&p.o>0)p.o=-p.o;")
r("hypot(tx-p.X,tz-p.Z)>26","hypot(tx-p.X,tz-p.Z)>46")
r("const NP=1700,","""{const cs=new Map;for(const h of HEDGE){const k=floor(h[0]/160)+','+floor(h[1]/160);(cs.get(k)??cs.set(k,[]).get(k)).push(h)}for(const L of cs.values()){const m=new THREE.InstancedMesh(LEAF.g,LEAF.m,L.length),C=new THREE.Color;L.forEach(([x,z,k],i)=>{mat(x,ter(x,z)+.2,z,k*.8,k*.95,k*.8,x*3);m.setMatrixAt(i,M);m.setColorAt(i,C.set(pick(['#ffffff','#e6f0cf','#cfe0b4','#f3d9e6'])))});m.computeBoundingSphere();m.castShadow=false;m.receiveShadow=true;scene.add(m);HM.push(m);m.userData.c=L[0]}}
const NP=1700,""")
open('app.html','w').write(s)
s=open('app.html').read()
r("about 35,000 building blocks with satellite-measured heights","about 45,000 building blocks with satellite-measured heights")
open('app.html','w').write(s)
