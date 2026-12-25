# up51: riders and auto drivers are the same open-source people as the walkers (Microsoft Rocketbox, MIT), seated by people/ride.py into riders.json; two-wheeler riders wear helmets. Replaces the capsule figures.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]);t=t.replace(a,b)
r("ri=k=='bike'?rider2().map(g=>g.translate(0,.02,0)):k=='scoot'?rider2().map(g=>g.translate(0,-.03,-.06)):k=='auto'?manAt(.62,.18,'#8a7a52'):[]","ri=[]")
r(",ex:manAt(.62,.18,'#8a7a52')","");r(",ex:rider2().map(g=>g.translate(0,.02,0))","")
i=t.index("const RH=RB.m.map(m=>rbI(rbG(m.h),14))")
t=t[:i]+r"""const RIDE=await load('riders.json'),riM=std({map:rbT,alphaTest:.4,roughness:.8,side:THREE.DoubleSide}),riG=o=>{const g=new THREE.BufferGeometry,A=(a,k,n)=>new THREE.BufferAttribute(Float32Array.from(a,v=>v*k),n);g.setAttribute('position',A(un(o.p,Int16Array),1e-4,3));g.setAttribute('normal',A(un(o.n,Int8Array),1/127,3));g.setAttribute('uv',A(un(o.u,Uint16Array),1/65535,2));g.setIndex(new THREE.BufferAttribute(un(o.i,Uint16Array),1));return g};
const helG=MG([part(new THREE.SphereGeometry(.142,20,14,0,2*PI,0,1.75),'#fff',0,.11,.0,.95,1.06,1.12),part(new THREE.SphereGeometry(.146,16,8,.35,PI-.7,1.15,.55),'#0c1014',0,.115,.004,.95,1.06,1.12),part(new THREE.CylinderGeometry(.139,.118,.1,20,1,true),'#fff',0,.045,.0,.95,1,1.12),part(new THREE.TorusGeometry(.128,.012,6,22).rotateX(PI/2),'#15171a',0,-.004,0,.93,1,1.1)]),helM=std({vertexColors:true,roughness:.25,side:THREE.DoubleSide});helM.onBeforeCompile=carM.onBeforeCompile;
const HELC=['#16181b','#16181b','#26282c','#7d1f1c','#d9d8d2','#26406b'].map(c=>new THREE.Color(c).toArray());
for(const k in RIDE)RIDE[k]=RIDE[k].map(o=>{const g=o.m.map(riG);return{g,head:o.head,I:[dyn(g[0],riM,k=='auto'?30:36),dyn(g[1],riM,150)]}});const hel=dyn(helG,helM,700),rdN={};
function ridersBegin(){for(const k in RIDE)for(const o of RIDE[k])o.n=[0,0];hel.n=0}
const rM=new THREE.Matrix4;
function riderPut(c,L){const S=RIDE[c.V.k];if(!S)return;const v=c.rv??=floor(R()*S.length),o=S[v],q=L==0&&o.n[0]<o.I[0].instanceMatrix.count?0:1,m=o.I[q];if(o.n[q]>=m.instanceMatrix.count)return;m.setMatrixAt(o.n[q]++,M);if(c.V.k!='auto'&&hel.n<700){rM.makeTranslation(o.head[0],o.head[1],o.head[2]).premultiply(M);hel.setMatrixAt(hel.n,rM);hel.instanceColor.array.set(HELC[(c.rv*5+floor(c.m*97))%HELC.length],hel.n*3);hel.n++}}
function ridersEnd(){for(const k in RIDE)for(const o of RIDE[k])o.I.forEach((m,i)=>{m.count=o.n[i];m.visible=o.n[i]>0;m.instanceMatrix.needsUpdate=true});hel.count=hel.n;hel.instanceMatrix.needsUpdate=hel.instanceColor.needsUpdate=true}
/* the driver of your own auto or bike */
function riderFor(k){const S=RIDE[k];if(!S)return null;const g=new THREE.Group,a=new THREE.Mesh(S[1].g[0],riM);a.castShadow=true;g.add(a);if(k!='auto'){const h=new THREE.Mesh(helG,std({vertexColors:true,roughness:.25,side:THREE.DoubleSide,color:'#1b1d20'}));h.position.fromArray(S[1].head);h.castShadow=true;g.add(h)}return g}
"""+t[i:]
r("(m.userData.r??=[])[i]=c;","(m.userData.r??=[])[i]=c;if(L<2&&RIDE)riderPut(c,L);")
r("let h=0;const CX=camera.position.x,CZ=camera.position.z;const kx","let h=0;ridersBegin();const CX=camera.position.x,CZ=camera.position.z;const kx")
i=t.index("beams.setMatrixAt(h++,M)}")+len("beams.setMatrixAt(h++,M)}");t=t[:i]+"ridersEnd();"+t[i:]
r("body.castShadow=body.receiveShadow=true;tilt.add(body);","body.castShadow=body.receiveShadow=true;tilt.add(body);{const q=riderFor(['swift','venue','tucson','auto','bike'][pc.car]);if(q){q.name='rider';body.add(q)}}")
open(f,'w').write(t)
