# open-source vehicle models (veh.json, vatlas.webp) replace the home-made ones
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const[animI,crowdI,","const[vatI,animI,crowdI,") if "const[animI" in s else r("const [animI,crowdI,","const [vatI,animI,crowdI,")
r("['animals.webp','crowd.webp',","['vatlas.webp','animals.webp','crowd.webp',")
r("const NV=2600,carM=","""const VJ=await load('veh.json'),vdec=(b,A)=>{const q=atob(b),u=new Uint8Array(q.length);for(let i=0;i<q.length;i++)u[i]=q.charCodeAt(i);return new A(u.buffer)};
/* parts: decoded models [q,dx,dy,dz] and hand-made pieces, merged to one indexed geometry */
function vg(qs,extra=[]){const P=[],N=[],C=[],U=[],I=[];for(const[q,ox=0,oy=0,oz=0]of qs){const b=P.length/3,p=vdec(q.p,Int16Array),n=vdec(q.n,Int8Array),c=vdec(q.c,Uint8Array),u=q.u&&vdec(q.u,Uint16Array),x=vdec(q.i,Uint16Array),m=p.length/3;for(let i=0;i<m;i++){P.push(p[i*3]/1e3+ox,p[i*3+1]/1e3+oy,p[i*3+2]/1e3+oz);N.push(n[i*3]/127,n[i*3+1]/127,n[i*3+2]/127);for(let k=0;k<3;k++)C.push(c[i*3+k]==255?1:(c[i*3+k]/255)**2.2);U.push(u?u[i*2]/65535:.875,u?u[i*2+1]/65535:.875)}for(const i of x)I.push(i+b)}
 for(const g0 of extra){const g=g0.index?g0.toNonIndexed():g0,b=P.length/3,a=g.attributes,m=a.position.count;for(let i=0;i<m;i++){P.push(a.position.getX(i),a.position.getY(i),a.position.getZ(i));N.push(a.normal.getX(i),a.normal.getY(i),a.normal.getZ(i));C.push(min(.97,a.color.getX(i)),min(.97,a.color.getY(i)),min(.97,a.color.getZ(i)));U.push(.875,.875);I.push(b+i)}}
 const g=new THREE.BufferGeometry;for(const[k,A,z]of[['position',P,3],['normal',N,3],['color',C,3],['uv',U,2]])g.setAttribute(k,new THREE.Float32BufferAttribute(A,z));g.setIndex(I);return g}
const vatT=new THREE.Texture(vatI);vatT.flipY=false;vatT.colorSpace=THREE.SRGBColorSpace;vatT.anisotropy=4;vatT.needsUpdate=true;
/* white parts take the car's colour; painted panels in the texture are re-coloured, the rest keeps its photo colours */
const VPAINT='float pw=step(.98,min(vKc.r,min(vKc.g,vKc.b)));vec3 tx=texture2D(map,vMapUv).rgb;float bl=step(.75,min(vMapUv.x,vMapUv.y));vec3 tc=TINT;float mx=max(tx.r,max(tx.g,tx.b)),sa=(mx-min(tx.r,min(tx.g,tx.b)))/max(mx,.02);diffuseColor.rgb=mix(tx*vKc,mix(mix(tx,tc*min(1.,mx*1.9+.05),smoothstep(.35,.6,sa)*step(.02,mx)),tc,bl),pw);';
const vpaint=(m,inst)=>{m.onBeforeCompile=q=>{q.vertexShader=q.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vKc,vTi;').replace('#include <color_vertex>','vKc=color;vColor=vec3(1.);\\n'+(inst?'vTi=instanceColor;':'vTi=vec3(1.);'));q.fragmentShader=q.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vKc,vTi;').replace('#include <map_fragment>','').replace('#include <color_fragment>',VPAINT.replace('TINT',inst?'vTi':'diffuse'))};return m};
const vehM=vpaint(std({vertexColors:true,map:vatT,roughness:.34,metalness:.2,envMapIntensity:1.1,side:THREE.DoubleSide}),true);
const NV=2600,carM=""")
r("VT.forEach((t,i)=>{t.mesh=dyn(t.g,carM,900);t.low=dyn(MG(LOW[i]),carM,NV)});","""VT.forEach((t,i)=>{t.low=dyn(MG(LOW[i]),carM,NV)});
const VK=[[['swift',.42],['venue',.3],['nano',.12],['tucson',.16]],[['auto',1]],[['bike',.62],['scoot',.38]],[['bus',1]],[['mini',.68],['lorry',.32]]],VM={},VL=[];
for(const[k,j]of Object.entries(VJ)){const t=VK.findIndex(a=>a.some(q=>q[0]==k)),whole=j.hi?[[j.hi]]:[[j.body],...j.wheel.map(w=>[w])],ri=k=='bike'?rider2().map(g=>g.translate(0,.02,0)):k=='scoot'?rider2().map(g=>g.translate(0,-.03,-.06)):k=='auto'?manAt(.62,.18,'#8a7a52'):[],v=VM[k]={k,t,len:j.len,w:j.w,h:j.h,wh:j.wh};
 const H=vg(whole),mid=j.mid?vg([[j.mid]]):null;v.hi=dyn(ri.length?vg(whole,ri):H,vehM,90);v.mid=dyn(mid?ri.length?vg([[j.mid]],ri):mid:H,vehM,420,{cast:true});v.g=H;v.pg=mid;v.ps=[1,1,1];VL.push(v)}
for(const k of['swift','nano']){const v=VM[k],u=VM.venue,a=vdec(VJ.venue.mid.p,Int16Array);v.mid.geometry=u.mid.geometry;v.pg=u.pg;v.ps=[v.w/u.w,v.h/u.h,v.len/u.len]}
const vpick=t=>{let x=R();for(const[k,w]of VK[t])if((x-=w)<=0)return VM[k];return VM[VK[t][0][0]]};""")
r("const T=VT[t],c={t,len:T.len,","const T=VT[t],V=vpick(t),c={t,V,len:V.len,")
r("if(c.t==3&&e.k>3)continue;","if((c.t==3||c.V.k=='lorry')&&e.k>3)continue;")
r("(c.t!=3||x.k<4)","(c.t!=3&&c.V.k!='lorry'||x.k<4)")
r("PM=[0,1,2,3,4].map(i=>i==3?null:dyn(i==2?scoot:VT[i].g,carM,500));","PM=VL.map(v=>v.t==3?null:[dyn(v.g,vehM,90),dyn(v.pg??v.g,vehM,420)]);for(const p of PK){p.V=vpick(p.k);if(p.V.k=='lorry')p.V=VM.mini}")
s=s.replace("const scoot=MG(scoot2()),PM","const PM")
a=s.index("function parked(dt){");b=s.index("\n",a)
s=s[:a]+"""function parked(dt){if((pkT-=dt)>0)return;pkT=.4;const n=VL.map(()=>[0,0]);if(camera.position.y-ter(camera.position.x,camera.position.z)<200)for(const p of PK){if(abs(p.x-foc.x)>190||abs(p.z-foc.z)>190)continue;const v=p.V,j=VL.indexOf(v),d=hypot(p.x-camera.position.x,p.z-camera.position.z);let L=d<32&&n[j][0]<90?0:1;if(L&&n[j][1]>=420)continue;const i=n[j][L]++,m=PM[j][L],q=L?v.ps:[1,1,1];mat(p.x,p.y0,p.z,q[0],q[1],q[2],p.a,-p.g);m.setMatrixAt(i,M);m.instanceColor.array.set(p.c,i*3)}PM.forEach((a,j)=>a?.forEach((m,L)=>{m.count=n[j][L];m.instanceMatrix.needsUpdate=m.instanceColor.needsUpdate=true}))}"""+s[b:]
r("function drawCars(dt){const n=[0,0,0,0,0],nl=","function drawCars(dt){const n=VL.map(()=>[0,0]),nl=")
r("const T=VT[c.t],nearC=cd<140&&n[c.t]<900,m=nearC?T.mesh:T.low,i=nearC?n[c.t]++:nl[c.t]++;mat(c.x,c.y+.35,c.z,1,1,1,","const T=VT[c.t],j=VL.indexOf(c.V),L=cd<34&&n[j][0]<90?0:cd<170&&n[j][1]<420?1:2,m=L==0?c.V.hi:L==1?c.V.mid:T.low,i=L<2?n[j][L]++:nl[c.t]++,q=L==1?c.V.ps:L==2?[1,1,c.len/T.len]:[1,1,1];mat(c.x,c.y+.35,c.z,q[0],q[1],q[2],")
r("t.mesh.count=n[i];t.mesh.instanceMatrix.needsUpdate=t.mesh.instanceColor.needsUpdate=true;t.mesh.boundingSphere=null;","")
r("heads.count=beams.count=h;","VL.forEach((v,j)=>[v.hi,v.mid].forEach((m,L)=>{m.count=n[j][L];m.instanceMatrix.needsUpdate=m.instanceColor.needsUpdate=true;m.boundingSphere=null}));heads.count=beams.count=h;")
r("...VT.map(t=>t.mesh),","...VL.flatMap(v=>[v.hi,v.mid]),")
r("VT[p.k].len/2","p.V.len/2")
# cars you drive
a=s.index("const GAR=[");b=s.index("\n",a)
s=s[:a]+"""const gar=(n,k,o)=>{const j=VJ[k];return{n,g:j.body?vg([[j.body]],o.ex):vg([[j.hi]],o.ex),len:j.len,wh:j.body?j.wh:[],wg:j.body?j.wheel.map((w,i)=>vg([[w,-j.wh[i][0],-j.wh[i][2],-j.wh[i][1]]])):[],...o}};
const GAR=[gar('Maruti Swift','swift',{w:.86,wb:2.46,max:36,acc:5.2,eye:[.34,1.2,.1]}),gar('Hyundai Venue','venue',{w:.88,wb:2.5,max:38,acc:5.4,eye:[.36,1.28,.12]}),gar('Hyundai Tucson','tucson',{w:.94,wb:2.64,max:42,acc:6,eye:[.38,1.36,.15]}),gar('Auto rickshaw','auto',{w:.68,wb:1.9,max:16,acc:2.8,paint:'#ffffff',ex:manAt(.62,.18,'#8a7a52'),eye:[0,1.4,.6]}),gar('Motorbike','bike',{w:.4,wb:1.3,max:34,acc:6.5,ex:rider2().map(g=>g.translate(0,.02,0)),eye:[0,1.62,.25],lean:1})];"""+s[b:]
a=s.index("bodyM.onBeforeCompile=q=>");b=s.index("\n",a)
s=s[:a]+"bodyM.map=vatT;bodyM.side=THREE.DoubleSide;vpaint(bodyM,false);"+s[b:]
r("wheels=G.wh.map(([x,z,r])=>{const m=new THREE.Mesh(tyre(r),wheelM);","wheels=G.wh.map(([x,z,r],i)=>{const m=new THREE.Mesh(G.wg[i],bodyM);")
r('beams.visible=env.dark>.15;','heads.visible=beams.visible=env.dark>.15;')
open('app.html','w').write(s)
# flyovers: heights per vertex, embankments on the low ends, columns kept off the road below
s=open('app.html').read()
r("h=lf?lerp(lf[0],lf[1],sl[i]/(L||1)):0;p.push(x,ter(x,z)+h,z)}","g=ter(x,z);p.push(x,lf?max(lf[i],g):g,z)}")
r("if(max(lf[0],lf[1])>.8)qDeck.add([A[0],y-1.1,A[1]],[B[0],Y-1.1,B[1]],","const ga=y-ter(A[0],A[1]),gb=Y-ter(B[0],B[1]);if(max(ga,gb)>.5)qDeck.add([A[0],y-(ga<3.2?ga+.6:1.1),A[1]],[B[0],Y-(gb<3.2?gb+.6:1.1),B[1]],")
r("if(y-g>3.4){mat(x,g-1,z,2,y-g-.1,2);kit.put('#aaa69c')}d+=26}","if(y-g>3.4)piers.push([x,g,z,y,Math.atan2(p[i*3+3]-p[i*3],p[i*3+5]-p[i*3+2]),w]);d+=26}")
r("const nodes=[],lampA=[];","const nodes=[],lampA=[],piers=[];")
r("const conc=std(","for(const[x,g,z,y,a,w]of piers){if((nearSeg(x,z,r=>!r[6])?.d??9)<1.2)continue;mat(x,g-1,z,2,y-g-1.2,1.6,a);kit.put('#aaa69c');mat(x,y-1.7,z,w*1.7,1.1,1.9,a);kit.put('#b2ada2')}\nconst conc=std(")
open('app.html','w').write(s)
