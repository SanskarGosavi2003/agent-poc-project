# photographed shop boards: real boards cut from CC BY-SA street photos, hung on the walls they stand on
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("if(v>=20){b.un.add(k);v-=20;if(v>8)continue}b.cl.set(k,v)}","if(v>=40){v-=40;b.cl.set(k,v);continue}if(v>=20){b.un.add(k);v-=20;if(v>8)continue}b.cl.set(k,v)}")
r("const want0=new THREE.Vector3;","""const want0=new THREE.Vector3;
/* photographed boards: [page,u,v,w,h (px), x,z (dm), angle*100, height of centre (cm), width, height (cm), depth (cm)] */
const PBM=[];{const PB=await fetch('boards.json').then(r=>r.ok?r.json():{p:0,b:[]}).catch(()=>({p:0,b:[]}));const by=new Map;for(const b of PB.b){const k=b[0]+'|'+floor(b[5]/3000)+'|'+floor(b[6]/3000);(by.get(k)??by.set(k,[]).get(k)).push(b)}
const tx=[...Array(PB.p)].map((_,i)=>{const t=new THREE.TextureLoader().load('boards'+i+'.webp');t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}),mt=tx.map(t=>new THREE.MeshStandardMaterial({map:t,roughness:.62,color:'#e4e2dd',emissive:'#ffffff',emissiveMap:t,emissiveIntensity:0})),em=new THREE.MeshStandardMaterial({color:'#4b4a47',roughness:.7});PBM.push(...mt);
for(const[k,L]of by){const p=[],u=[],q=[],S=PB.s;for(const b of L){const a=b[7]/100,nx=sin(a),nz=cos(a),X=cos(a),Z=-sin(a),w=b[10-1]/200,h=b[10]/200,d=b[11]/100,x=b[5]/10,z=b[6]/10,y=ter(x,z)+b[8]/100,V=(e,f,g)=>[x+X*e*w+nx*g,y+f*h,z+Z*e*w+nz*g],quad=(O,A,B,C,D)=>O.push(...A,...B,...C,...A,...C,...D),m=1;const A=V(-1,-1,d),B=V(1,-1,d),C=V(1,1,d),D=V(-1,1,d),a0=V(-1,-1,0),b0=V(1,-1,0),c0=V(1,1,0),d0=V(-1,1,0);quad(p,A,B,C,D);const u0=(b[1]+m)/S,u1=(b[1]+b[3]-m)/S,v1=1-(b[2]+m)/S,v0=1-(b[2]+b[4]-m)/S;u.push(u0,v0,u1,v0,u1,v1,u0,v0,u1,v1,u0,v1);quad(q,D,C,c0,d0);quad(q,a0,b0,B,A);quad(q,a0,A,D,d0);quad(q,B,b0,c0,C)}
 for(const[P,U,M]of[[p,u,mt[L[0][0]]],[q,0,em]]){const g=new THREE.BufferGeometry;g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));if(U)g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.computeVertexNormals();const o=new THREE.Mesh(g,M);o.receiveShadow=true;scene.add(far(o))}}}""")
open('app.html','w').write(s)
# SV Road divider as photographed: tall striped kerb, full hedge
s=open('app.html').read()
r("const a=q(A,w,.58),b=q(B,w,.58),k=.35,a1=q(A,w+min(k,ga),.58),b1=q(B,w+min(k,gb),.58);","const SVR=r[4]=='Swami Vivekanand Road',KH=SVR?.92:.58,a=q(A,w,KH),b=q(B,w,KH),k=SVR?.22:.35,a1=q(A,w+min(k,ga),KH),b1=q(B,w+min(k,gb),KH);")
r("qMed.add(q(A,w+ga,.56),q(B,w+gb,.56),b1,a1,","qMed.add(q(A,w+ga,KH-.02),q(B,w+gb,KH-.02),b1,a1,")
r("if(ga>1&&gb>1){const n=","if(SVR&&ga>.45&&gb>.45){const n=hypot(A[0]-B[0],A[1]-B[1])/.62|0;for(let j=0;j<n;j++){const t=(j+R())/n,o=w+lerp(ga,gb,t)*.82;HEDGE.push([lerp(A[0],B[0],t)-A[3]*o,lerp(A[1],B[1],t)+A[2]*o,rr(.62,.95),.5])}}else if(ga>1&&gb>1){const n=")
r("poolM.opacity=env.dark*.34;","for(const m of PBM)m.emissiveIntensity=env.dark*.55;poolM.opacity=env.dark*.34;")
r("L.forEach(([x,z,k],i)=>{mat(x,ter(x,z)+.2,z,","L.forEach(([x,z,k,up],i)=>{mat(x,ter(x,z)+.2+(up||0),z,")
open('app.html','w').write(s)
