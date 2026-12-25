s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# --- assets
r("document.getElementById('msg').textContent='Building Malad';","""const img=f=>new Promise((k,x)=>{const i=new Image;i.onload=()=>k(i);i.onerror=()=>x(Error(f));i.src=f});
const [scanI,scanN,...skyI]=await Promise.all(['scan.jpg','scann.jpg','sky0.jpg','sky1.jpg','sky2.jpg','sky3.jpg','sky4.jpg'].map(img));
document.getElementById('msg').textContent='Building Malad';""")
r("camera.layers.enable(1);\n","""camera.layers.enable(1);
/* ---------- scanned surfaces (Poly Haven, CC0) as two texture arrays: colour, then slope + roughness ---------- */
const TS=matchMedia('(pointer:coarse)').matches?512:1024,arr=(im,srgb)=>{const c=document.createElement('canvas');c.width=c.height=TS;const g=c.getContext('2d',{willReadFrequently:true}),d=new Uint8Array(TS*TS*4*12);for(let i=0;i<12;i++){g.drawImage(im,i%4*1024,(i>>2)*1024,1024,1024,0,0,TS,TS);d.set(g.getImageData(0,0,TS,TS).data,i*TS*TS*4)}const t=new THREE.DataArrayTexture(d,TS,TS,12);t.format=THREE.RGBAFormat;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.generateMipmaps=true;t.anisotropy=8;if(srgb)t.colorSpace=THREE.SRGBColorSpace;t.needsUpdate=true;return t};
const scU={tS:{value:arr(scanI,1)},tN:{value:arr(scanN,0)}};
const SC=`uniform mediump sampler2DArray tS,tN;vec2 gW=vec2(0.);float gRf=-1.;
 void scan(inout vec3 c,vec2 uv,float l,float k){vec3 t=texture(tS,vec3(uv,l)).rgb/.32,t2=texture(tS,vec3(uv.yx*.37+.31,l)).rgb/.32;vec3 n=texture(tN,vec3(uv,l)).rgb;c*=mix(vec3(1.),t*mix(vec3(1.),t2,.45),k);gW=mix(gW,(n.xy*2.-1.),k);gRf=n.z;}`;
/* slopes act along the surface: T runs level, B runs up (or north on the flat) */
const BUMP=(k,w='wn')=>`{vec3 Nw=normalize(${w});vec3 Tw=abs(Nw.y)>.7?vec3(1.,0.,0.):normalize(vec3(Nw.z,0.,-Nw.x)),Bw=abs(Nw.y)>.7?vec3(0.,0.,-1.):vec3(0.,1.,0.);vec3 p=Nw+(Tw*gW.x+Bw*gW.y)*${k};normal=normalize((viewMatrix*vec4(p,0.)).xyz);}`;
function scanMat(m,code,bump='.9'){const old=m.onBeforeCompile;m.onBeforeCompile=(s,g)=>{old.call(m,s,g);Object.assign(s.uniforms,scU);if(!s.vertexShader.includes('varying vec3 wp')){s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 wp;').replace('#include <begin_vertex>','#include <begin_vertex>\\nwp=position;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 wp;\\n'+NOISE)}
 s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\n'+SC).replace('#include <color_fragment>','#include <color_fragment>\\n'+code).replace('#include <roughnessmap_fragment>','float roughnessFactor=roughness*(gRf<0.?1.:mix(.55,1.05,gRf));').replace('#include <normal_fragment_maps>','if(gRf>=0.){vec3 up=vec3(0.,1.,0.);'+BUMP(bump,'up')+'}')};m.customProgramCacheKey=()=>code+bump;return m}
/* ---------- photographed skies (Poly Haven, CC0), blended by the hour ---------- */
const skT=skyI.map(i=>{const t=new THREE.Texture(i);t.wrapS=THREE.RepeatWrapping;t.minFilter=THREE.LinearFilter;t.generateMipmaps=false;t.needsUpdate=true;return t}),SAZ=[214.1,216,217.6,219.9,209.5];
const pU={a:{value:skT[0]},b:{value:skT[0]},o:{value:skT[4]},m:{value:0},w:{value:0},ga:{value:new THREE.Vector3},r:{value:new THREE.Vector3},hz:{value:new THREE.Color},uD:skyU.uD,sd:{value:0},st:{value:0},sc:{value:new THREE.Color},gb:{value:new THREE.Color},ev:{value:0}};
const PF=`varying vec3 d;uniform sampler2D a,b,o;uniform float m,w,sd,st;uniform vec3 ga,r,hz,uD,sc,gb;uniform float ev;
 vec3 S(sampler2D t,vec3 v,float ro){float u=atan(v.z,v.x)/6.2831853+ro,y=acos(clamp(v.y,0.,1.))/3.14159265*(1024./520.);vec3 c=textureGrad(t,vec2(u,1.-clamp(y,0.,.985)),vec2(0.),vec2(0.)).rgb;return pow(c,vec3(2.8))*4.08;}
 float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
 void main(){vec3 v=normalize(d);vec3 c=mix(S(a,v,r.x)*ga.x,S(b,v,r.y)*ga.y,m);c=mix(c,S(o,v,r.z)*ga.z,w);c=mix(hz,c,smoothstep(-.005,.16,v.y));
 if(st>.01&&v.y>0.){vec2 q=v.xz/(v.y+.35)*190.;float s=h2(floor(q));c+=st*step(.9975,s)*smoothstep(.4,0.,length(fract(q)-.5))*(s-.997)*90.*smoothstep(.05,.4,v.y);}
 c+=sc*sd*smoothstep(.99955,.9998,dot(v,uD))*30.;if(ev>0.){float l=dot(c,vec3(.3,.6,.1));c=mix(vec3(l)*vec3(1.03,1.,.95),c,.42);if(v.y<0.)c=mix(c,gb,smoothstep(0.,-.12,v.y));}gl_FragColor=vec4(c,1.);}`;
const pM=u=>new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:u,vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:PF});
dome.material=pM(pU);envScene.children[0].material=pM({...pU,sd:{value:0},st:{value:0},ev:{value:1}});
renderer.toneMapping=THREE.AgXToneMapping;
// hour, sky, sky strength, sunlight, sun colour, haze colour, exposure
const LK=[[0,3,.02,.22,'#8ea6de','#121722',2.3],[5,3,.03,.2,'#8ea6de','#1a2030',2.3],[6.15,2,.45,.5,'#ff9a5c','#b99a8c',1.25],[7.2,1,.8,3.2,'#ffc48a','#c9c3b8',1.05],[9,0,1.15,5,'#ffe9cf','#b4c3cf',1],[15.4,0,1.15,5,'#ffe6c8','#b6c2cc',1],[17,1,.85,3.7,'#ffc083','#cfc0ab',1.05],[18,2,.55,1.5,'#ff8a48','#c49a82',1.2],[18.7,3,.2,.12,'#ff8a60','#5f5768',1.6],[19.6,3,.045,.12,'#8ea6de','#252a3a',2.1],[21,3,.02,.22,'#8ea6de','#121722',2.3],[24,3,.02,.22,'#8ea6de','#121722',2.3]].map(k=>[...k.slice(0,4),new THREE.Color(k[4]),new THREE.Color(k[5]),k[6]]);
function photoSky(h){let i=1;while(LK[i][0]<h)i++;const a=LK[i-1],b=LK[i],t=(h-a[0])/(b[0]-a[0]),w=rainAmt,D=skyU.uD.value,ang=(h-6.1)/12.2*PI,el=sin(ang);if(el>-.02)D.set(cos(ang)*.95,max(el*.8,.012),.18+.5*max(0,el)).normalize();const az=Math.atan2(D.z,D.x)/(2*PI);
 pU.a.value=skT[a[1]];pU.b.value=skT[b[1]];pU.m.value=smooth(.2,.8,t);pU.w.value=w;const g=lerp(a[2],b[2],t);pU.ga.value.set(g,g,min(.75,g*.9));pU.r.value.set(SAZ[a[1]]/360-az,SAZ[b[1]]/360-az,SAZ[4]/360-az);
 pU.hz.value.copy(a[5]).lerp(b[5],t);const l=(pU.hz.value.r+pU.hz.value.g+pU.hz.value.b)/3;pU.hz.value.lerp(C.setRGB(l*.62,l*.66,l*.7),w);pU.sd.value=el>-.02?(1-w):0;pU.st.value=env.night*(1-w);pU.sc.value.copy(a[4]).lerp(b[4],t);
 sun.color.copy(pU.sc.value);sun.intensity=lerp(a[3],b[3],t)*(1-.93*w);hemi.intensity=0;pU.gb.value.copy(sun.color).multiplyScalar(sun.intensity*max(.15,D.y)/PI*.24).add(C.setRGB(.05,.05,.05).multiplyScalar(g));scene.environmentIntensity=1.25;scene.fog.color.copy(pU.hz.value);renderer.toneMappingExposure=lerp(a[6],b[6],t)*(1+.25*w);skyU.uH.value.copy(pU.hz.value)}
""")
r("setSky(hour);hemi.intensity*=1+1.3*env.night;","setSky(hour);photoSky(hour);")
r("scene.fog.near=lerp(900,80,rainAmt);scene.fog.far=lerp(9500,2000,rainAmt);","scene.fog.near=lerp(120,20,rainAmt);scene.fog.far=lerp(7200,1700,rainAmt);")
r("col=mix(vec3(l),col,1.1);vec2 q=u-.5;col*=1.-dot(q,q)*.38;","col=mix(vec3(l),col,1.12);vec2 q=u-.5;col*=1.-dot(q,q)*.16;")
# --- ground
r(" const o=new THREE.Mesh(g,m);o.receiveShadow=true;scene.add(o);\n const q=[];const ring"," scanMat(m,'{vec3 b=diffuseColor.rgb;float gm=smoothstep(.93,1.2,b.g/(max(b.r,b.b)+.002))*smoothstep(.42,.6,fbm(wp.xz*.11)+.12);float nr0=1.-smoothstep(120.,500.,length(cameraPosition-wp));vec3 a=b,g1=b;vec3 a0=a;scan(a0,wp.xz/3.3,10.,nr0);scan(a,wp.xz/3.7,8.,nr0);vec2 k=gW;scan(g1,wp.xz/2.6,9.,nr0);a=mix(a,a/(dot(b,vec3(.33))+.02)*.2*vec3(1.08,1.,.88),.6*nr0);{float pv=smoothstep(.72,.5,fbm(wp.xz*.035+7.));a0=a0/(dot(b,vec3(.33))+.02)*vec3(.27,.262,.245);vec2 sl=abs(fract(wp.xz/3.)-.5);a0*=1.-.35*smoothstep(.49,.498,max(sl.x,sl.y))*nr0;a=mix(a,a0,pv*nr0*.92);}gW=mix(k,gW,gm);diffuseColor.rgb=mix(a,g1,gm)*.82;}','.8');\n const o=new THREE.Mesh(g,m);o.receiveShadow=true;scene.add(o);\n const q=[];const ring")
# --- roads: paint comes from the canvas, the surface from the scan
r("const majT=tex(256,256,(g,w,h)=>{speck(g,w,h,'#515256',AS,7000);for(let i=0;i<9;i++){g.fillStyle=pick(['rgba(40,40,42,.5)','rgba(105,100,92,.35)','rgba(30,30,32,.35)']);g.fillRect(R()*w,R()*h,rr(14,60),rr(20,70))}","const majT=tex(256,256,(g,w,h)=>{speck(g,w,h,'#66666a',['#646468'],10);")
r("g.fillStyle='#d9d6cc';g.fillRect(w/2-2,0,4,h*.4);g.globalAlpha=.6;","g.fillStyle='#dcd9d0';g.fillRect(w/2-1.4,0,2.8,h*.4);g.globalAlpha=.75;")
r("speck(g,w,h,'#5c5b5b',AS,3500)","speck(g,w,h,'#68676a',['#666568'],10)");r("speck(g,w,h,'#77726b',['#6b665f','#827c74','#88827a','#625e58'],3500)","speck(g,w,h,'#7b766f',['#79746d'],10)")
r("speck(g,w,h,'#9a8f82',['#a5998a','#8d8276','#a88f7e'],900);g.strokeStyle='rgba(60,50,45,.4)';for(let i=0;i<w;i+=16){g.strokeRect(i,0,16,16);g.strokeRect(i-8,16,16,16);g.strokeRect(i,32,16,16);g.strokeRect(i-8,48,16,16)}","speck(g,w,h,'#978c80',['#958a7e'],9)")
RO="{float dd=length(cameraPosition-wp),nr=1.-smoothstep(150.,650.,dd);vec3 pc0=diffuseColor.rgb;float paint=smoothstep(.3,.6,min(pc0.r,min(pc0.g,pc0.b)))*smoothstep(.38,.55,fbm(wp.xz*3.1)+.18);vec3 a=vec3(.128,.128,.13)*mix(1.,1.18,TONE),c2=a;scan(a,wp.xz/3.1,0.,nr);vec2 k=gW;float r0=gRf;float cr=smoothstep(.55,.68,fbm(wp.xz*.045+3.));scan(c2,wp.zx/2.7,1.,nr);a=mix(a,c2,cr*.85);gW=mix(k,gW,cr);vec2 pq=floor(wp.xz/vec2(5.,7.)+vn(floor(wp.xz/9.))*3.);float pt=step(.86,h21(pq))*nr;a*=mix(1.,.66,pt);a*=.82+.36*fbm(wp.xz*.35);a=mix(a,vec3(.2,.18,.15),smoothstep(.36,.5,abs(vMapUv.x-.5))*.35*MAJ);diffuseColor.rgb=mix(a,vec3(.62,.6,.56)*(.75+.35*vn(wp.xz*9.)),paint*MAJ);}"
r("qLane.mesh(rm(laneT,2));qMin.mesh(rm(minT,3));qMaj.mesh(rm(majT,4)).castShadow=true;","const RO=(maj,tone)=>`"+RO+"`.replaceAll('MAJ',maj).replaceAll('TONE',tone);qLane.mesh(scanMat(rm(laneT,2),RO('0.','2.4')));qMin.mesh(scanMat(rm(minT,3),RO('0.','.6')));qMaj.mesh(scanMat(rm(majT,4),RO('1.','0.'))).castShadow=true;")
r("qDeck.mesh(conc,true);","conc.onBeforeCompile=s=>{Object.assign(s.uniforms,scU);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 wp,wn;').replace('#include <begin_vertex>','#include <begin_vertex>\\nwp=position;wn=normal;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 wp,wn;\\n'+NOISE+SC).replace('#include <color_fragment>','#include <color_fragment>\\n{float nr=1.-smoothstep(200.,700.,length(cameraPosition-wp));vec2 q=vec2(dot(wp.xz,vec2(wn.z,-wn.x)),wp.y);scan(diffuseColor.rgb,q/4.,5.,nr*.9);diffuseColor.rgb*=.75+.45*fbm(vec2(q.x*.5,q.y*.08));}')};qDeck.mesh(conc,true);")
r("qPave.mesh(rm(paveT,1));","qPave.mesh(scanMat(rm(paveT,1),'{float nr=1.-smoothstep(90.,420.,length(cameraPosition-wp));diffuseColor.rgb*=vec3(.9,.86,.84);scan(diffuseColor.rgb,wp.xz/1.7,2.,nr);diffuseColor.rgb*=.72+.5*fbm(wp.xz*.8);}','1.1'));")
# --- walls and roofs
r("varying vec3 wp,wn;float gG,gL,gR;vec3 gC;","varying vec3 wp,wn;float gG,gL,gR;vec3 gC;`+SC+`")
r("const uB={uNight:U.uNight,","const uB={...scU,uNight:U.uNight,")
r("  win=mix(win,area,far);gG=win;","""  {float nr=1.-smoothstep(160.,600.,length(cameraPosition-wp));vec2 q=uv+sd*vec2(37.,11.);float k=nr*(1.-win)*(1.-shopk);if(st<.5){if(sd>.8)scan(wall,q/2.2,6.,k);else{vec3 w2=wall;scan(w2,q/2.6,4.,k*.9);scan(wall,q/3.1,3.,k);wall=mix(wall,w2,smoothstep(.45,.6,stain)*.8);}}
   else if(st<1.5||st>4.5&&st<5.5){vec3 w2=wall;scan(w2,q/2.8,4.,k*.75);scan(wall,q/3.4,3.,k);float pe=smoothstep(.56,.7,stain)*(gf?.8:.4);wall=mix(wall,w2,pe);}
   else if(st<2.5)scan(wall,q/3.6,3.,k);else if(st<3.5)scan(wall,q/2.4,11.,k);else if(st<4.5)scan(wall,q/2.2,6.,k);else scan(wall,q/3.,3.,k);}
  win=mix(win,area,far);gG=win;""")
r("wall=mix(wall,vec3(.36,.34,.31),.35)*(.7+.55*n1);}","wall=mix(wall,vec3(.36,.34,.31),.35)*(.7+.55*n1);scan(wall,wp.xz/3.3,10.,.9*(1.-smoothstep(150.,600.,length(cameraPosition-wp))));}")
r("mix(.9-.3*uWet,mix(.12,.85,gR),gG);')","mix((gRf<0.?.9:mix(.6,1.,gRf))-.3*uWet,mix(.12,.85,gR),gG);').replace('#include <normal_fragment_maps>','if(gRf>=0.&&gG<.5)'+BUMP('.8'))")
r("envMapIntensity:.6,...o})","envMapIntensity:1,...o})")
open('app.html','w').write(s)
