# up90: what lies beyond the edge of the area: real ground, sea and the taller buildings of the neighbours (far.json, made by mumbai/src/far.py), added after the page has opened
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
r("var water=new Water(","var seaY=(()=>{let k=0;base.water.forEach((w,i)=>{if(w.length>base.water[k].length)k=i});return base.waterY?.[k]??0})(),water=new Water(")
r("renderer.setAnimationLoop(t=>{if(Z.hold","""setTimeout(async()=>{const F=await(typeof PACK=='object'?PACK['far.json']:fetch('far.json').then(r=>r.ok?r.json():null).catch(()=>null));if(!F)return;
 const X=F.x,Zs=F.z,nx=X.length,nz=Zs.length,p=[],u=[],id=[],W=X.at(-1),D=Zs.at(-1);for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const h=F.h[j*nx+i],e=abs(X[i])<=HX+1&&abs(Zs[j])<=HZ+1;p.push(X[i],h<-900?seaY-5:e?ter(clamp(X[i],1-HX,HX-1),clamp(Zs[j],1-HZ,HZ-1))-.25:h/10-.4,Zs[j]);u.push(X[i]/W/2+.5,.5-Zs[j]/D/2)}
 for(let j=0;j<nz-1;j++)for(let i=0;i<nx-1;i++){if(X[i]>=-HX-1&&X[i+1]<=HX+1&&Zs[j]>=-HZ-1&&Zs[j+1]<=HZ+1)continue;const a=j*nx+i;id.push(a,a+nx,a+1,a+1,a+nx,a+nx+1)}
 const g=new THREE.BufferGeometry;g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));g.setIndex(id);g.computeVertexNormals();const T=new THREE.TextureLoader().load(F.img);T.colorSpace=THREE.SRGBColorSpace;T.anisotropy=4;scene.add(far(new THREE.Mesh(g,std({map:T}))));
 const G=[];for(const w of F.sea){const q=[];for(let i=0;i<w.length;i+=2)q.push(new THREE.Vector2(w[i],-w[i+1]));if(q.length>2)G.push(new THREE.ShapeGeometry(new THREE.Shape(q)))}if(G.length){const o=new THREE.Mesh(mergeGeometries(G).rotateX(-PI/2),std({color:'#5b6f78',roughness:.32,metalness:.1}));o.position.y=seaY;scene.add(far(o))}
 const n=F.b.length/7;if(n){const m=std({color:'#fff',emissive:'#ffdca8',emissiveIntensity:0});m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vl;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvl=vec3(abs(normal.x)>.5?position.z*length(instanceMatrix[2].xyz):position.x*length(instanceMatrix[0].xyz),position.y*length(instanceMatrix[1].xyz),abs(normal.y)>.5?0.:1.+float(gl_InstanceID%997));');
   s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vl;').replace('#include <emissivemap_fragment>','{vec2 q=vec2(vl.x/3.4,vl.y/3.1),f=abs(fract(q)-.5),w=max(fwidth(q),.001);float k=vl.z>.5?1.:0.,b=1.-smoothstep(.25,.7,max(w.x,w.y));float win=k*mix(.32,(1.-smoothstep(.27,.27+w.x,f.x))*(1.-smoothstep(.24,.24+w.y,f.y)),b);diffuseColor.rgb*=1.-.62*win;float l=step(.66,fract(sin(dot(floor(q)+vl.z,vec2(12.9,78.2)))*43758.5));totalEmissiveRadiance*=win*mix(.34,l,b)*1.5;}')};
  const o=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1).translate(0,.5,0),m,n),M=new THREE.Matrix4,Q=new THREE.Quaternion,U=v3(0,1,0),C=['#d8d0c0','#c9bda8','#e3ddd0','#b8b2a6','#cdb79a','#b9c0c4','#d9c9b4','#a8a49c'].map(c=>new THREE.Color(c));for(let i=0;i<n;i++){const[x,z,w,d,a,h,y]=F.b.slice(i*7,i*7+7);o.setMatrixAt(i,M.compose(v3(x,y-6,z),Q.setFromAxisAngle(U,a/100),v3(max(w,4),h+6,max(d,4))));o.setColorAt(i,C[(x*7+z*13&0x7fffffff)%8])}o.frustumCulled=false;scene.add(far(o));PBM.push(m)}},50);
renderer.setAnimationLoop(t=>{if(Z.hold""")
open(f,'w').write(t)
t=open(f).read()
r('Similar to a driving game, digital twin or city simulator.','Drive past the edge, or search another area, and the rest of Mumbai opens. Similar to a driving game or digital twin.')
open(f,'w').write(t)
