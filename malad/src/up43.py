# traffic wheels turn: every wheel in the vehicle models is found by shape, tagged with its axle, and spun in the shader by the distance driven
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
r("whole=j.hi?[[j.hi]]:","whole=j.hi&&k!='auto'?[[j.hi]]:")
r("const vpick=t=>{","""/* wheels: loose parts that are round and touch the ground; parts sharing their axle (rim, hub, disc) turn with them */
const wheelTag=(g,ax)=>{const p=g.attributes.position,I=g.index.array,n=p.count,W=new Map,w=new Int32Array(n),U=[];for(let i=0;i<n;i++){const k=Math.round(p.getX(i)*1e3)+','+Math.round(p.getY(i)*1e3)+','+Math.round(p.getZ(i)*1e3);let q=W.get(k);if(q==null){W.set(k,q=U.length);U.push(q)}w[i]=q}
 const f=a=>{while(U[a]!=a)a=U[a]=U[U[a]];return a};for(let i=0;i<I.length;i+=3){const a=f(w[I[i]]);U[f(w[I[i+1]])]=a;U[f(w[I[i+2]])]=f(a)}
 const B=new Map;for(let i=0;i<n;i++){const k=f(w[i]),x=p.getX(i),y=p.getY(i),z=p.getZ(i);let b=B.get(k);if(!b)B.set(k,b=[x,x,y,y,z,z]);b[0]=min(b[0],x);b[1]=max(b[1],x);b[2]=min(b[2],y);b[3]=max(b[3],y);b[4]=min(b[4],z);b[5]=max(b[5],z)}
 if(!ax){ax=[];const c=[];for(const b of B.values()){const h=b[3]-b[2],l=b[5]-b[4];if(b[2]<.12&&h>.28&&abs(h-l)<.22*h&&b[1]-b[0]<h+.05)c.push([(b[2]+b[3])/2,(b[4]+b[5])/2,h/2])}c.sort((a,b)=>b[2]-a[2]);for(const q of c)if(!ax.some(a=>abs(a[1]-q[1])<a[2]))ax.push(q)}
 const o=new Float32Array(n*3);let m=0;for(let i=0;i<n;i++){const b=B.get(f(w[i]));for(const[y,z,R]of ax)if(abs((b[2]+b[3])/2-y)<R*.3&&abs((b[4]+b[5])/2-z)<R*.3&&b[3]-b[2]<R*2.15&&b[5]-b[4]<R*2.15&&b[1]-b[0]<R*1.3){o[i*3]=y;o[i*3+1]=z;o[i*3+2]=1;m++;break}}
 g.setAttribute('aW',new THREE.BufferAttribute(o,3));return[ax,m]};
/* the Nano came with jagged tyres: the Venue's wheels, scaled, take their place */
{const v=VM.nano,g=v.hi.geometry,[ax]=wheelTag(g),T=g.attributes.aW,I=[...g.index.array],keep=[];for(let i=0;i<I.length;i+=3)if(!T.getZ(I[i]))keep.push(I[i],I[i+1],I[i+2]);
 const S=.27/VJ.venue.wh[0][2],add=[];for(const[,z]of ax.slice(0,2))for(const s of[1,-1]){const k=VJ.venue.wheel.findIndex((w,i)=>Math.sign(VJ.venue.wh[i][0])==s),h=VJ.venue.wh[k],w=vg([[VJ.venue.wheel[k],-h[0],-h[2],-h[1]]]);w.scale(S,S,S).translate(s*.75,.27,z);add.push(w)}
 const o=new THREE.BufferGeometry,G=[g,...add];for(const[k,n]of[['position',3],['normal',3],['color',3],['uv',2]]){const a=[];for(const q of G)for(const x of q.attributes[k].array)a.push(x);o.setAttribute(k,new THREE.Float32BufferAttribute(a,n))}let b=g.attributes.position.count;for(const q of add){for(const i of q.index.array)keep.push(i+b);b+=q.attributes.position.count}o.setIndex(keep);v.hi.geometry=v.g=o}
const WINFO={};{const done=new Map;for(const v of VL){const own=k=>done.get(k);let ax=(VJ[v.k].wh??[]).map(([x,z,R])=>[R,z,R]).filter((a,i,A)=>A.findIndex(b=>abs(b[1]-a[1])<.1)==i);if(!ax.length)ax=null;
 for(const[L,m]of[[0,v.hi],[1,v.mid]]){const g=m.geometry;let t=done.get(g);if(!t){t=wheelTag(g,L&&g!==v.hi.geometry?v.ax:ax);done.set(g,t)}if(!L){v.ax=t[0];v.wr=t[0][0]?.[2]||.3}if((v.k=='auto'||v.k=='bus')&&!g.userData.sl){g.userData.sl=1;const P=g.attributes.position,C=g.attributes.color,T=g.attributes.aW;for(let i=0;i<P.count;i++)if(T.getZ(i)){const y=P.getY(i)-T.getX(i),z=P.getZ(i)-T.getY(i),d=hypot(y,z);if(d>v.wr*.12&&d<v.wr*.86){const q=(floor((Math.atan2(y,z)+PI)/(PI/4))&1)?.22:v.k=='bus'?6:1;C.setXYZ(i,min(.8,C.getX(i)*q),min(.8,C.getY(i)*q),min(.8,C.getZ(i)*q))}}}(WINFO[v.k]??=[]).push([t[0].length,t[1]]);
  const c=new THREE.BufferGeometry;for(const k in g.attributes)c.setAttribute(k,g.attributes[k]);c.setIndex(g.index);c.setAttribute('aS',m.userData.S=new THREE.InstancedBufferAttribute(new Float32Array(m.instanceMatrix.count),1).setUsage(THREE.DynamicDrawUsage));m.geometry=c}}}
const vpick=t=>{""")
r("vKc=color;vColor=vec3(1.);\\n'","vKc=color;vColor=vec3(1.);\\n'",1)
r("q.vertexShader=q.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vKc,vTi;')","if(inst)q.vertexShader=q.vertexShader.replace('#include <common>','#include <common>\\nattribute vec3 aW;attribute float aS;').replace('#include <beginnormal_vertex>','#include <beginnormal_vertex>\\nfloat wc=cos(aS),ws=sin(aS);if(aW.z>.5)objectNormal.yz=vec2(objectNormal.y*wc-objectNormal.z*ws,objectNormal.y*ws+objectNormal.z*wc);').replace('#include <begin_vertex>','#include <begin_vertex>\\nif(aW.z>.5){vec2 q=position.yz-aW.xy;transformed.yz=aW.xy+vec2(q.x*wc-q.y*ws,q.x*ws+q.y*wc);}');q.vertexShader=q.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vKc,vTi;')")
r("m.instanceColor.array.set(c.c,i*3);(m.userData.r??=[])[i]=c;","m.instanceColor.array.set(c.c,i*3);if(L<2){c.sp=((c.sp??0)+c.v*dt/c.V.wr)%(2*PI);m.userData.S.array[i]=c.sp}(m.userData.r??=[])[i]=c;")
r("[v.hi,v.mid].forEach((m,L)=>{m.count=n[j][L];","[v.hi,v.mid].forEach((m,L)=>{m.count=n[j][L];m.userData.S.needsUpdate=true;")
r('window.__city={','window.__city={WINFO,VL,cars,')
open('app.html','w').write(s)
