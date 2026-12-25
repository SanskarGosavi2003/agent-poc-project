s=open('app_v1.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---------- data ----------
r("const [base,BL,RD,TR,PLC]=await Promise.all(['base.json','buildings.json','roads.json','trees.json','places.json'].map(load));","const [base,BL,RD,TR,PLC,SITE]=await Promise.all(['base.json','buildings.json','roads.json','trees.json','places.json','site.json'].map(load));")
r("import {mergeGeometries} from","import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';\nimport {mergeGeometries,toCreasedNormals} from")
r("camera.layers.enable(1);","""camera.layers.enable(1);
/* ---------- contact shadows from the depth buffer, then a light colour grade ---------- */
for(const t of[composer.renderTarget1,composer.renderTarget2]){t.depthTexture=new THREE.DepthTexture(1,1,THREE.UnsignedIntType);t.setSize(innerWidth*ratio|0,innerHeight*ratio|0)}
const aoU={tDiffuse:{value:null},tD:{value:null},pi:{value:new THREE.Matrix4},pm:{value:new THREE.Matrix4},px:{value:new THREE.Vector2},amt:{value:1}},VS='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const aoP=new ShaderPass(new THREE.ShaderMaterial({uniforms:aoU,vertexShader:VS,fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse,tD;uniform mat4 pi,pm;uniform vec2 px;uniform float amt;
 vec3 vp(vec2 c){vec4 p=pi*vec4(vec3(c,texture2D(tD,c).x)*2.-1.,1.);return p.xyz/p.w;}
 void main(){vec4 c=texture2D(tDiffuse,u);float d=texture2D(tD,u).x;float ao=1.;if(d<.99999){vec3 p=vp(u);float dist=-p.z;
  vec3 a=vp(u+vec2(px.x,0.))-p,a2=p-vp(u-vec2(px.x,0.)),b=vp(u+vec2(0.,px.y))-p,b2=p-vp(u-vec2(0.,px.y));if(abs(a2.z)<abs(a.z))a=a2;if(abs(b2.z)<abs(b.z))b=b2;vec3 n=normalize(cross(a,b));
  float rad=clamp(dist*.035,.9,14.),sc=rad*pm[1][1]*.5/dist;vec2 q=mod(gl_FragCoord.xy,4.);float ph=(q.x*4.+q.y+.5)/16.,o=0.;
  for(int i=0;i<12;i++){float fi=(float(i)+ph)/12.,an=(float(i)*2.39996)+ph*6.2832;vec2 k=vec2(cos(an),sin(an)*1.)*fi*sc;k.x*=px.x/px.y;vec3 v=vp(u+k)-p;float l=length(v);o+=max(0.,dot(v,n)/(l+.001)-.08)*smoothstep(rad*1.6,rad*.3,l);}
  ao=clamp(1.-o/12.*2.3,0.,1.);ao=mix(ao,1.,smoothstep(700.,2200.,dist));}
  gl_FragColor=vec4(c.rgb,mix(1.,ao,amt));}`}));
const grU={tDiffuse:{value:null},tD:{value:null},px:aoU.px,nf:{value:new THREE.Vector2}};
const grP=new ShaderPass(new THREE.ShaderMaterial({uniforms:grU,vertexShader:VS,fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse,tD;uniform vec2 px,nf;float z(vec2 c){float d=texture2D(tD,c).x*2.-1.;return 2.*nf.x*nf.y/(nf.y+nf.x-d*(nf.y-nf.x));}
 void main(){vec4 c=texture2D(tDiffuse,u);float z0=z(u),s=0.,w=0.;for(int i=0;i<4;i++)for(int j=0;j<4;j++){vec2 o=u+(vec2(float(i),float(j))-1.5)*px;float k=step(abs(z(o)-z0),z0*.02+.15)+.001;s+=texture2D(tDiffuse,o).a*k;w+=k;}float ao=s/w;
 vec3 col=c.rgb*mix(vec3(.62,.6,.66)*ao,vec3(1.),ao);float l=dot(col,vec3(.3,.6,.1));col=mix(vec3(l),col,1.1);vec2 q=u-.5;col*=1.-dot(q,q)*.38;gl_FragColor=vec4(col,1.);}`}));
{const a=aoP.render.bind(aoP);aoP.render=(R0,w,rd,...x)=>{aoU.tD.value=grU.tD.value=rd.depthTexture;aoU.pi.value.copy(camera.projectionMatrixInverse);aoU.pm.value.copy(camera.projectionMatrix);aoU.px.value.set(1/rd.width,1/rd.height);grU.nf.value.set(camera.near,camera.far);a(R0,w,rd,...x)}}
aoP.material.blending=grP.material.blending=THREE.NoBlending;composer.insertPass(aoP,1);composer.insertPass(grP,2);""")
# ---------- façades with depth and rooms ----------
r("attribute vec4 aA;attribute vec4 aU;flat varying vec4 vA;varying vec4 vU;varying vec3 wp;'","attribute vec4 aA;attribute vec4 aU;flat varying vec4 vA;varying vec4 vU;varying vec3 wp,wn;'")
r("vA=aA;vU=aU;wp=position;'","vA=aA;vU=aU;wp=position;wn=normal;'")
r("varying vec4 vU;varying vec3 wp;float gG,gL;vec3 gC;","varying vec4 vU;varying vec3 wp,wn;float gG,gL,gR;vec3 gC;")
r("return m.x*m.y;}`)","""return m.x*m.y;}
 // look through an opening into a box-shaped room
 vec4 room(vec2 q,vec2 size,float dep,vec2 s,float h,float kind){vec2 t2=vec2(s.x>0.?(size.x-q.x)/max(s.x,1e-4):-q.x/min(s.x,-1e-4),s.y>0.?(size.y-q.y)/max(s.y,1e-4):-q.y/min(s.y,-1e-4));float t=min(dep,min(t2.x,t2.y));vec2 e=q+s*t;vec3 c;
  vec3 pw=mix(mix(vec3(.72,.66,.52),vec3(.5,.66,.68),step(.4,h)),vec3(.74,.55,.5),step(.75,h));
  if(t>=dep-.001){c=pw;vec2 g=floor(e*vec2(3.2,4.));if(kind>.5)c=mix(vec3(.25,.18,.12),vec3(h21(g+h*31.),h21(g+h*57.),h21(g+h*83.)),step(.12,fract(e.y*4.)));
    else{c=mix(c,vec3(.26,.16,.1),step(fract(h*7.)*size.x,e.x)*step(e.x,fract(h*7.)*size.x+1.)*step(e.y,1.95));c=mix(c,vec3(.8,.78,.7),step(abs(e.x-size.x*fract(h*3.)),.35)*step(abs(e.y-1.7),.25));}}
  else if(t2.x<t2.y){c=pw*.78;if(kind>.5){vec2 g=floor(vec2(t*3.,e.y*4.));c=vec3(h21(g+h*11.),h21(g+h*17.),h21(g+h*23.))*.8;}}
  else c=s.y>0.?vec3(.8):vec3(.36,.3,.25);
  return vec4(c*(1.-.5*t/dep),t);}`)""")
r("vec3 wall=diffuseColor.rgb;\n","vec3 wall=diffuseColor.rgb;gR=0.;\n")
r("bool gf=id.y<.5;float win=0.,area=.2;vec3 gl=","bool gf=id.y<.5;float win=0.,area=.2,dep=.16,gk=0.,shopk=0.;vec2 lo=vec2(.24,.32),hi=vec2(.76,.76);vec3 gl=")
r("w=bx(f,vec2(.58,.42),vec2(.86,.74),a);if(!gf)door=0.;","w=bx(f,vec2(.58,.42),vec2(.86,.74),a);lo=vec2(.58,.42);hi=vec2(.86,.74);if(!gf)door=0.;")
r("wall=mix(wall,mix(rol,goods,open),sh);","wall=mix(wall,mix(rol,goods,open),sh);shopk=open*sh;lo=vec2(.05,0.);hi=vec2(.95,.74);")
r("win=hole*.85;area=.45;","win=hole;area=.45;lo=vec2(.06,.36);hi=vec2(.94,.92);dep=1.15;")
r("gl=mix(gl,vec3(.45),gr*step(.8,fract(uv.x*7.)));}","gk=gr*step(.8,fract(uv.x*7.));gl=mix(gl,vec3(.45),gk);}")
r("gl=mix(gl,vec3(.38),win*gr*max(step(.82,fract(uv.x*6.)),step(.86,fract(uv.y*4.))));","gk=win*gr*max(step(.82,fract(uv.x*6.)),step(.86,fract(uv.y*4.)));gl=mix(gl,vec3(.38),gk);")
r("if(bal){win=bx(f,vec2(.0,.34),vec2(1.,.93),a);area=.55;","if(bal){lo=vec2(0.,.34);hi=vec2(1.,.93);dep=1.3;win=bx(f,lo,hi,a);area=.55;")
r("else{win=bx(f,vec2(.16,.24),vec2(.84,.82),a);area=.38;","else{lo=vec2(.16,.24);hi=vec2(.84,.82);win=bx(f,lo,hi,a);area=.38;")
r("else if(st<3.5){win=bx(f,vec2(.03,.05),vec2(.97,.80),a);","else if(st<3.5){lo=vec2(.03,.05);hi=vec2(.97,.80);dep=.05;win=bx(f,lo,hi,a);")
r("win=mix(win,area,far);gG=win;","""win=mix(win,area,far);gG=win;
  float cd=length(cameraPosition-wp),nrm=1.-smoothstep(90.,240.,cd);
  if(nrm>.0&&(win>.5||shopk>.5)&&(st<3.5||st>4.5)){vec3 vd=normalize(wp-cameraPosition),N=normalize(wn),Tn=vec3(N.z,0.,-N.x);float rz=max(.06,-dot(vd,N));vec2 sl=vec2(dot(vd,Tn),vd.y)/rz,cell=vec2(cw,fh),q=(f-lo)*cell,sz=(hi-lo)*cell,q2=q+sl*dep;vec3 ic;float lit=0.;
   if(q2.x<0.||q2.x>sz.x||q2.y<0.||q2.y>sz.y){float sh=q2.y>sz.y?.42:q2.y<0.?.82:.6;ic=wall*sh;gR=1.;if(shopk>.5)ic=vec3(.3);}
   else{vec2 q3=q2;if(dep>.9){vec2 dq=q2/sz;bool dr=dq.x>.3&&dq.x<.7;ic=dr?vec3(.12,.13,.13):wall*.62;ic*=1.-.35*dq.y;gR=1.;lit=dr?1.:.35;}
    else{vec4 rm=room(q2+lo*cell,cell,shopk>.5?2.6:3.6,sl,fract(h*13.7+h2),shopk);ic=rm.rgb*(shopk>.5?.75:.34);lit=1.;
     float cur=step(.5,h2)*step(shopk,.5),cx=q2.x/sz.x,cwid=.18+.3*fract(h*5.);if(cur>.5&&(cx<cwid||cx>1.-cwid)){ic=mix(vec3(.62,.3,.25),mix(vec3(.4,.5,.6),vec3(.75,.7,.55),fract(h*9.)),step(.5,fract(h*3.)))*(.6+.25*sin(q2.x*38.));}
     if(st<3.5&&st>2.5)ic=mix(ic,gl,.65);else if(shopk<.5)ic=mix(ic,vec3(.32,.33,.33),step(abs(fract(cx*2.)-.5),.03*1.)*0.+step(abs(cx-.5),.02));}
    ic=mix(ic,vec3(.4),gk);}
   if(shopk>.5){wall=mix(wall,ic,nrm);gC=mix(gC,gC*(ic*1.6+.1),nrm);}else{gl=mix(gl,ic,nrm);gC=mix(gC,gC*(ic*2.6+.06)*mix(.15,1.,lit),nrm);}}""")
r("float roughnessFactor=mix(.9-.3*uWet,.14,gG);","float roughnessFactor=mix(.9-.3*uWet,mix(.12,.85,gR),gG);")
r("gG*(floor(vA.y*255.+.5)==3.?.75:.25)","gG*(1.-gR)*(floor(vA.y*255.+.5)==3.?.75:.12)")
# ---------- kerbs ----------
r(" if(k<4&&g)ribbon(qPave,p,w+(k?2.2:1),.2,1.6,true);"," if(k<5&&g)r.kerb=1;")
r("/* stations */","""/* raised footpaths with painted kerbs, broken at every junction */
{const wd=k=>k<4?2.1:1.2;for(const r of RD){if(!r.kerb||r.L<9)continue;const p=r.p,n=p.length/3,w=WD[r[2]]/2,cut=i=>{const N=nodes[i];return N.cnt>2?WD[N.k]/2+1.6:0},c0=cut(r[0]),c1=r.L-cut(r[1]);if(c1-c0<4)continue;
 const at=d=>{let i=0;while(i<n-2&&r.sl[i+1]<d)i++;const t=clamp((d-r.sl[i])/(r.sl[i+1]-r.sl[i]||1),0,1),dx=p[i*3+3]-p[i*3],dz=p[i*3+5]-p[i*3+2],l=hypot(dx,dz)||1;return[lerp(p[i*3],p[i*3+3],t),lerp(p[i*3+2],p[i*3+5],t),dx/l,dz/l]};
 const ds=[c0];for(const d of r.sl)if(d>c0+.5&&d<c1-.5)ds.push(d);ds.push(c1);for(const s of[-1,1])for(let i=0;i<ds.length-1;i++){const A=at(ds[i]+.01),B=at(ds[i+1]-.01),q=(P,o,h)=>{const x=P[0]-P[3]*o*s,z=P[1]+P[2]*o*s;return[x,ter(x,z)+h,z]},a=q(A,w,.52),b=q(B,w,.52),c=q(B,w+wd(r[2]),.52),d=q(A,w+wd(r[2]),.52);(s<0?qPave.add(a,b,c,d,ds[i]/1.6,ds[i+1]/1.6,1):qPave.add(d,c,b,a,ds[i]/1.6,ds[i+1]/1.6,1));qKerb.add(q(A,w,.2),q(B,w,.2),b,a,ds[i]/2,ds[i+1]/2,1)}}}
qPave.mesh(rm(paveT,1));qKerb.mesh(rm(tex(16,64,(g,w,h)=>{g.fillStyle='#cfa92e';g.fillRect(0,0,w,h/2);g.fillStyle='#222';g.fillRect(0,h/2,w,h/2)}),1));
/* stations */""")
r("qPave.mesh(rm(paveT,1));qLane.mesh","qLane.mesh")
r("qCap=new Quads;","qKerb=new Quads;")
r("N.k=min(N.k,k)}","N.k=min(N.k,k);N.cnt=(N.cnt||0)+1}")
r("g.fillStyle='rgba(120,105,85,.35)';","for(let i=0;i<9;i++){g.fillStyle=pick(['rgba(40,40,42,.5)','rgba(105,100,92,.35)','rgba(30,30,32,.35)']);g.fillRect(R()*w,R()*h,rr(14,60),rr(20,70))}g.fillStyle='rgba(120,105,85,.35)';")
# ---------- trees ----------
r("const lm=std({}),dist=[];","""const lfT=tex(256,256,(g,w,h)=>{g.clearRect(0,0,w,h);for(let i=0;i<420;i++){const a=R()*7,q=Math.sqrt(R())*116,x=w/2+cos(a)*q,y=h/2+sin(a)*q;g.save();g.translate(x,y);g.rotate(R()*7);const v=150+R()*105|0;g.fillStyle=`rgb(${v*.9|0},${v},${v*.72|0})`;g.beginPath();g.ellipse(0,0,10+R()*5,4+R()*2.4,0,0,7);g.fill();g.restore()}});
 {const q=[],N=[],UV=[],im=[];for(let i=0;i<30;i++){const a=i*2.39996,y=1-(i+.5)/30*1.75,r=Math.sqrt(max(0,1-y*y)),c=v3b(cos(a)*r*.68,y*.36+.5,sin(a)*r*.68),n=c.clone().sub(v3b(0,.38,0)).normalize(),t=v3b(-sin(a),rr(-.5,.5),cos(a)).normalize(),b=n.clone().add(v3b(rr(-.5,.5),rr(-.2,.6),rr(-.5,.5))).normalize().cross(t).normalize(),s=rr(.44,.6);const P=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([u,w])=>c.clone().addScaledVector(t,u*s).addScaledVector(b,w*s*.72));for(const k of[0,1,2,0,2,3]){q.push(...P[k].toArray());N.push(n.x,n.y+.25,n.z);UV.push(k==1||k==2?1:0,k>1?1:0)}}
  lg.deleteAttribute('uv');lg.setAttribute('position',new THREE.Float32BufferAttribute(q,3));lg.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));lg.setAttribute('uv',new THREE.Float32BufferAttribute(UV,2))}
 const leafM=std({map:lfT,alphaTest:.42,side:THREE.DoubleSide,envMapIntensity:.35});leafM.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')};
 const lm=std({}),dist=[];""")
r("[B,lg,lm]","[B,lg,leafM]");r("q=far(new THREE.InstancedMesh(ll,m,o.count))","q=far(new THREE.InstancedMesh(ll,lm,o.count))")
r("o.visible=d<(q?170:900)","o.visible=d<(q?240:900)")
r("const tmpC","const tmpC",0) if "const tmpC" not in s else None
r("/* trees, in tiles","const v3b=(x,y,z)=>new THREE.Vector3(x,y,z);\n/* trees, in tiles")
# ---------- vehicles ----------
a=s.index("const MG=mergeGeometries,VT=[");b=s.index("const NV=2600")
s=s[:a]+r"""const MG=mergeGeometries;
const ext=(pts,w,bv,col,tum=0,ty=.95)=>{const g=new THREE.ExtrudeGeometry(new THREE.Shape(pts.map(p=>new THREE.Vector2(...p))),{depth:w-2*bv,bevelEnabled:bv>0,bevelSize:bv,bevelThickness:bv,bevelSegments:2,curveSegments:4});g.translate(0,0,-(w/2-bv)).rotateY(-PI/2);const p=g.attributes.position;if(tum)for(let i=0;i<p.count;i++)if(p.getY(i)>ty)p.setX(i,p.getX(i)*(1-tum*(p.getY(i)-ty)));return part(toCreasedNormals(g,.7),col)};
const wh2=(l,w,r=.31)=>wh(l,w,r/.33).concat([-1,1].flatMap(a=>[-1,1].map(b=>part(new THREE.CylinderGeometry(.19,.19,.03,8).rotateZ(PI/2),'#a9adb0',a*(w+.115),r,b*l))));
const plate=(z,c='#f2f2ee')=>part(box,c,0,.52,z,.48,.12,.02);
const hatch=(W0=true)=>[ext([[-1.84,.3],[-1.9,.72],[-1.8,.94],[.8,.94],[1.5,.82],[1.86,.66],[1.9,.3],[1.55,.24],[-1.5,.24]],1.7,.09,'#fff',.1,.7),ext([[-1.72,.9],[-1.52,1.36],[-1.2,1.44],[.02,1.43],[.88,.9]],1.52,.05,'#12181c',.32),ext([[-1.5,1.38],[-1.2,1.49],[.0,1.48],[.16,1.4],[-.9,1.4]],1.4,.05,'#fff',.3),part(box,'#fff',.69,1.17,-.42,.05,.5,.09),part(box,'#fff',-.69,1.17,-.42,.05,.5,.09),part(box,'#15181a',0,.4,1.88,1.5,.16,.08),part(box,'#15181a',0,.38,-1.87,1.5,.16,.08),part(box,'#e9edf0',.6,.68,1.78,.34,.14,.14),part(box,'#e9edf0',-.6,.68,1.78,.34,.14,.14),part(box,'#7d1512',.72,.8,-1.84,.16,.26,.08),part(box,'#7d1512',-.72,.8,-1.84,.16,.26,.08),part(box,'#fff',.92,.98,.55,.16,.12,.1),part(box,'#fff',-.92,.98,.55,.16,.12,.1),plate(1.94),plate(-1.94),...(W0?wh2(1.2,.74):[])];
const auto=(W0=true)=>[ext([[-1.28,.32],[-1.3,.92],[-.5,.92],[-.45,.48],[.8,.44],[.8,.3]],1.26,.05,'#1b1d1d'),ext([[-1.3,.9],[-1.22,1.62],[-.92,1.78],[.6,1.77],[.9,1.6],[.84,1.55],[.5,1.69],[-.86,1.69],[-1.08,1.56],[-1.14,.9]],1.3,.03,'#e6b01c'),ext([[.72,.36],[1.36,.42],[1.38,.74],[1.02,1.04],[.86,1.04],[.78,.5]],.78,.12,'#1b1d1d'),part(box,'#93a6aa',0,1.32,.93,1.02,.54,.03,0,-.22),part(box,'#1b1d1d',.58,1.3,.35,.05,.85,.05),part(box,'#1b1d1d',-.58,1.3,.35,.05,.85,.05),part(box,'#4a372a',0,.82,-.75,1.1,.16,.5),part(box,'#4a372a',0,1.15,-1.05,1.1,.55,.1),part(box,'#4a372a',0,.8,.15,.6,.14,.4),part(new THREE.CapsuleGeometry(.19,.34,3,8),'#8a7a5c',0,1.14,.15),part(new THREE.SphereGeometry(.13,8,6),'#a8764f',0,1.55,.16),part(new THREE.SphereGeometry(.11,8,6),'#e9edf0',0,.8,1.36),plate(-1.33,'#e8c33c'),...(W0?[part(Wh,'#16181a',0,.26,1.1,.6,.78,.78),part(Wh,'#16181a',-.55,.26,-.75,.6,.78,.78),part(Wh,'#16181a',.55,.26,-.75,.6,.78,.78)]:[])];
const rider=[part(new THREE.CapsuleGeometry(.17,.36,3,8),'#39434f',0,1.12,-.15),part(new THREE.SphereGeometry(.16,10,8),'#1b1d20',0,1.56,-.08),part(box,'#39434f',.2,1.12,.18,.07,.07,.55,0,.35),part(box,'#39434f',-.2,1.12,.18,.07,.07,.55,0,.35),part(box,'#23262c',.14,.72,.05,.12,.14,.5),part(box,'#23262c',-.14,.72,.05,.12,.14,.5)];
const bikeB=[ext([[-.75,.62],[-.6,.8],[.1,.78],[.28,.92],[.52,.82],[.4,.52],[-.2,.4]],.26,.05,'#fff'),part(Wh,'#16181a',0,.31,.66,.4,.95,.95),part(Wh,'#16181a',0,.31,-.62,.4,.95,.95),part(box,'#8d9296',0,.62,.58,.05,.7,.05,0,-.35),part(box,'#22262a',0,1,.48,.62,.05,.05),part(box,'#16181a',0,.84,-.28,.24,.07,.66)];
const VT=[{n:'car',len:3.9,sh:.34,v:1,g:MG(hatch())},{n:'auto rickshaw',len:2.7,sh:.28,v:.8,g:MG(auto())},{n:'motorbike',len:2,sh:.24,v:1.1,g:MG([...bikeB,...rider])},
 {n:'BEST bus',len:11,sh:.035,v:.8,g:MG([ext([[-5.4,.4],[-5.45,2.9],[-5.2,3.05],[5.2,3.05],[5.42,2.8],[5.45,.4]],2.45,.08,'#fff'),part(box,'#12181c',0,2.12,0,2.47,.9,10),part(box,'#12181c',0,2,5.47,2.15,1.4,.05),part(box,'#eceae2',0,1.28,0,2.47,.18,10.8),part(box,'#f3c53a',0,2.8,5.48,1.6,.24,.05),part(box,'#c9c7c0',0,3.12,0,2.1,.1,9.8),...[-4,-2,0,2,4].map(z=>part(box,'#d8d6cf',0,2.12,z,2.49,.9,.1)),...wh(3.6,1.12,1.4)])},
 {n:'tempo',len:5.2,sh:.1,v:.85,g:MG([ext([[1.1,.45],[1.1,1.85],[2.05,1.85],[2.4,1.15],[2.5,.9],[2.5,.45]],1.8,.07,'#fff'),part(box,'#12181c',0,1.5,2.2,1.5,.55,.05,0,-.46),part(box,'#c9c2b4',0,1.55,-.8,1.95,1.75,3.6),part(box,'#3a3d40',0,.6,-.6,1.5,.2,3.9),plate(-2.62,'#e8c33c'),...wh(1.65,.85,1.1)])}];
"""+s[b:]
r("VT.forEach(t=>t.mesh=dyn(t.g,std({vertexColors:true,roughness:.45,metalness:.1,envMapIntensity:1}),NV));","VT.forEach(t=>t.mesh=dyn(t.g,std({vertexColors:true,roughness:.32,metalness:.25,envMapIntensity:1.15}),NV));")
a=s.index("const scoot=MG([");b=s.index(",PM=[0,1,2,3,4]");s=s[:a]+"const scoot=MG(bikeB)"+s[b:]
# ---------- people who walk ----------
a=s.index("const leg=[part(");b=s.index("const ppl=[...Array(NP)]")
s=s[:a]+r"""const cap=(r,l)=>new THREE.CapsuleGeometry(r,l,2,7),sw=(g,a,y)=>{const n=g.attributes.position.count,b=new Float32Array(n*2);for(let i=0;i<n;i++){b[i*2]=a;b[i*2+1]=y}g.setAttribute('sw',new THREE.BufferAttribute(b,2));return g};
const walkM=std({vertexColors:true});walkM.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec2 sw;').replace('#include <begin_vertex>','#include <begin_vertex>\nfloat wa=sin((instanceMatrix[3].x+instanceMatrix[3].z)*4.2)*.5*sw.x,dy=transformed.y-sw.y;transformed.z+=sin(wa)*-dy;transformed.y+=abs(sin(wa)*dy)*.18;')};
const SK='#a8764f',hd=[sw(part(new THREE.SphereGeometry(.115,10,8),SK,0,1.6,0,1,1.18,1),0,0),sw(part(cap(.05,.06),SK,0,1.46,0),0,0),sw(part(new THREE.SphereGeometry(.128,10,8),'#15110f',0,1.64,-.025,1,1.08,1),0,0)],arm=(c)=>[-1,1].flatMap(k=>[sw(part(cap(.052,.2),c,k*.235,1.26,0),-k*.7,1.4),sw(part(cap(.042,.24),SK,k*.25,.98,0),-k*.7,1.4)]);
const man=dyn(MG([-1,1].flatMap(k=>[sw(part(cap(.085,.62),'#33363d',k*.095,.47,0),k,.88),sw(part(box,'#1a1a1c',k*.095,.05,.05,.11,.09,.27),k,.88)]).concat([sw(part(cap(.165,.34),'#fff',0,1.15,0,1.15,1,.75),0,0),...arm('#fff'),...hd])),walkM,NP),wom=dyn(MG([sw(part(new THREE.CylinderGeometry(.17,.3,.98,10,3),'#fff',0,.52,0),.12,1),sw(part(cap(.15,.28),'#fff',0,1.17,0,1.1,1,.75),0,0),sw(part(box,'#f4d9a0',.03,1.12,.1,.3,.62,.03,0,0,.5),0,0),...arm('#fff'),...hd,sw(part(cap(.05,.36),'#15110f',0,1.34,-.13),0,0)]),walkM,NP);
"""+s[b:]
r("const NP=900","const NP=1000")
open('app2.html','w').write(s);print(len(s))
