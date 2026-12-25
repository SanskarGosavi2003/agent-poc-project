# junctions: one clean asphalt surface over the overlapping road ends, and over the gap where a divided road opens; street trees on the other main roads
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const XN=new Map,qGap=new Quads;","""const qJn=new Quads;for(const N of nodes)if(N&&N.k>0&&N.k<4&&N.cnt>2&&abs(N.y-ter(N.x,N.z))<.4){const r=N.w/2*1.3+.6,m=14;for(let i=0;i<m;i++){const P=[i,i+1].map(j=>{const a=j/m*PI*2,x=N.x+cos(a)*r,z=N.z+sin(a)*r;return nearSeg(x,z,q=>q[2]<6&&!q[6])?.d<.05?[x,ter(x,z)+.352,z]:null});if(P[0]&&P[1])qJn.add([N.x,ter(N.x,N.z)+.352,N.z],P[1],P[0],[N.x,ter(N.x,N.z)+.352,N.z],0,1,1)}}
for(const r of RD){if(!r.opp||LKD(r)||r.L<9)continue;const p=r.p,n=p.length/3,w=r.w/2,cut=i=>{const N=nodes[i];return N.cnt>2?N.w/2+1.6:0},at=d=>{let i=0;while(i<n-2&&r.sl[i+1]<d)i++;const t=clamp((d-r.sl[i])/(r.sl[i+1]-r.sl[i]||1),0,1),dx=p[i*3+3]-p[i*3],dz=p[i*3+5]-p[i*3+2],l=hypot(dx,dz)||1;return[lerp(p[i*3],p[i*3+3],t),lerp(p[i*3+2],p[i*3+5],t),dx/l,dz/l]};
 for(const[u,v]of[[0,cut(r[0])],[r.L-cut(r[1]),r.L]])if(v-u>.5&&v-u<r.L)for(let d=u;d<v-.1;d+=2){const A=at(d+.01),B=at(min(v,d+2)-.01),g=P=>{const o=r_op(r,P[0],P[1],P[2],P[3]);return o&&o[1]<16?o[1]/2+.05:0},ga=g(A),gb=g(B),q=(P,o)=>{const x=P[0]-P[3]*o,z=P[1]+P[2]*o;return[x,ter(x,z)+.345,z]};if(ga>.2&&gb>.2)qJn.add(q(A,w-1),q(A,w+ga),q(B,w+gb),q(B,w-1),0,1,1)}}
for(const r of RD)if(r[2]>0&&r[2]<4&&!r[6]&&r.L<22&&nodes[r[0]].cnt>1&&nodes[r[1]].cnt>1)ribbon(qJn,r.p,r.w/2+.25,.349,9,true);
for(let i=0;i<qJn.u.length;i++)qJn.u[i]=.5;qJn.mesh(scanMat(rm(tex(64,64,(g,w,h)=>speck(g,w,h,'#4c5059',['#4a4e57'],10)),11),RO('1.','.6')));
const XN=new Map,qGap=new Quads;""")
r("const treeL=[...PLOTM],LEAF={};","""for(const r of RD){if(!r.kerb||r[2]>3||LKD(r)||r.L<20)continue;const p=r.p,n=p.length/3;for(const sd of r[3]?[1]:[1,-1])for(let d=rr(9,20);d<r.L-9;d+=rr(10,24)){if(R()<.42)continue;let i=0;while(i<n-2&&r.sl[i+1]<d)i++;const t=(d-r.sl[i])/(r.sl[i+1]-r.sl[i]||1),x=lerp(p[i*3],p[i*3+3],t),z=lerp(p[i*3+2],p[i*3+5],t),dx=p[i*3+3]-p[i*3],dz=p[i*3+5]-p[i*3+2],l=hypot(dx,dz)||1,o=r.w/2+rr(1.3,1.9),X=x+dz/l*o*sd,Z=z-dx/l*o*sd;if(inside(X,Z)||nearSeg(X,Z,q=>q[2]<7)?.d<.9)continue;TR.push([X*10,Z*10,R()<.12?3:5])}}
const treeL=[...PLOTM],LEAF={};""")
r("else{const s=m==2?rr(4.6,6.6):rr(2.4,5);","else{const s=m==2?rr(4.6,6.6):m==5?rr(3,4.6):rr(2.4,5);")
open('app.html','w').write(s)
s=open('app.html').read()
r("about 45,000 building blocks","about 49,000 building blocks");r("about 1,900 shop boards from real listings","about 2,300 shop boards from real listings, open plots and building sites")
open('app.html','w').write(s)
