s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# shared exact hash
r("float bx(vec2 f,vec2 lo","float ih(float a,float b,float c){uint x=uint(int(a))*374761393u+uint(int(b))*668265263u+uint(int(c))*2246822519u;x=(x^(x>>13))*1274126177u;x^=x>>16;return float(x&65535u)/65535.;}\n float bx(vec2 f,vec2 lo")
r("h=h21(id+vec2(sd*91.7,sd*37.3+floor(len*3.))),h2=h21(id.yx+sd*17.)","sk=floor(vA.x*255.+.5)+256.*floor(vColor.a*255.+.5),h=ih(id.x,id.y,sk),h2=ih(id.y+77.,id.x,sk)")
r("float n=max(1.,floor(len/cw))","float n=max(1.,floor(len/cw+1e-4))")
r("float col=h21(vec2(id.x,sd*31.));","float col=ih(id.x,9.,sk);")
r("for(let q=0;q<4;q++){c.n.push(nx*127,0,nz*127,0);c.c.push(...wc,255);","for(let q=0;q<4;q++){c.n.push(nx*127,0,nz*127,0);c.c.push(...wc,i&255);")
r("b.c=[pts.reduce","b.sd=sd;b.shop=shop;b.wc=[wc[0]/255,wc[1]/255,wc[2]/255];b.c=[pts.reduce")
# a flat window frame drawn by the shader isn't needed where parts exist
r("/* people keep to the streets around the camera */","@@KIT@@\n/* people keep to the streets around the camera */")
r("moveCam(dt);crowdNear(dt);","moveCam(dt);streamKit();crowdNear(dt);")
r("BL.forEach(b=>{const c=b[5];let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;for(let i=0;i<c.length;i+=2){x0=min(x0,c[i]);x1=max(x1,c[i]);z0=min(z0,c[i+1]);z1=max(z1,c[i+1])}b.bb=[x0/10,z0/10,x1/10,z1/10]});","")
r("z1=max(z1,c[i+1])}for(let i=floor(x0/400)","z1=max(z1,c[i+1])}b.bb=[x0/10,z0/10,x1/10,z1/10];for(let i=floor(x0/400)")
# cars
r("const hatch=(W0=true)=>[","@@CAR@@\nconst hatch=(W0=true)=>[...CB1(),...(W0?wh2(1.2,.74):[])];const hatchOld=(W0=true)=>[")
r("const suv=()=>[","const suv=()=>CB2();const suvOld=()=>[")
r("side:THREE.DoubleSide,envMapIntensity:.35}","side:THREE.DoubleSide,envMapIntensity:.7}")
# display-side contrast
r("aoP.material.blending=","composer.addPass(new ShaderPass(new THREE.ShaderMaterial({uniforms:{tDiffuse:{value:null}},vertexShader:VS,fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse;void main(){vec3 c=texture2D(tDiffuse,u).rgb;c=mix(c,c*c*(3.-2.*c),.55);c=pow(c,vec3(1.04));float l=dot(c,vec3(.3,.6,.1));gl_FragColor=vec4(mix(vec3(l),c,1.16),1.);}`})));\naoP.material.blending=")
r("const Wh=new THREE.CylinderGeometry(.33,.33,.22,8)","const Wh=new THREE.CylinderGeometry(.33,.33,.2,18)")
# shops: shutters, glass fronts, stocked shelves
r("vec3 goods=mix(vec3(.30,.24,.18),vec3(gd,fract(gd*5.3),fract(gd*9.1))*.55+.08,.65*(1.-far));","vec3 goods=mix(vec3(.16,.13,.11),mix(vec3(.3,.24,.18),vec3(gd,fract(gd*5.3),fract(gd*9.1)),.35)*.6,.5*(1.-far));")
r("rol=mix(vec3(.33,.36,.38),vec3(.16,.3,.42),step(.7,h2))*(.8+.25*step(.5,fract(uv.y*9.)));","rol=mix(vec3(.36,.38,.39),vec3(.17,.27,.36),step(.7,h2));if(sh>.5&&open<.5)scan(rol,uv/1.9+h,7.,1.-far);")
r("float open=step(.35,h);","float open=step(.45,h);")
r("if(kind>.5)c=mix(vec3(.25,.18,.12),vec3(h21(g+h*31.),h21(g+h*57.),h21(g+h*83.)),step(.12,fract(e.y*4.)));","if(kind>.5){vec2 g2=floor(e*vec2(7.,3.));vec3 pk=vec3(h21(g2+h*31.),h21(g2+h*57.),h21(g2+h*83.));float ft=step(.1,fract(e.y*3.))*step(fract(e.y*3.),.45+.45*h21(g2*1.7))*step(.08,fract(e.x*7.));vec3 tint=mix(vec3(.55,.42,.3),vec3(.35,.45,.55),fract(h*5.));c=mix(vec3(.5,.46,.4),mix(tint,pk,.5)*.75,ft);c=mix(c,vec3(.3,.2,.13),step(e.y,.95)*step(.12,e.y));}")
r("if(kind>.5){vec2 g=floor(vec2(t*3.,e.y*4.));c=vec3(h21(g+h*11.),h21(g+h*17.),h21(g+h*23.))*.8;}","if(kind>.5){vec2 g=floor(vec2(t*4.,e.y*3.));float ft=step(.1,fract(e.y*3.))*step(fract(e.y*3.),.75);c=mix(vec3(.45,.42,.37),mix(vec3(.5,.42,.33),vec3(h21(g+h*11.),h21(g+h*17.),h21(g+h*23.)),.4)*.7,ft);}")
# shared concrete / paint for piers, poles, walls
r("const paint=std({roughness:.8})","const paint=std({roughness:.9})")
r("const treeL=[];","const treeL=[];paint.onBeforeCompile=s=>{Object.assign(s.uniforms,scU);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 wp,wn;').replace('#include <begin_vertex>','#include <begin_vertex>\\nwp=position;wn=normal;\\n#ifdef USE_INSTANCING\\nwp=(instanceMatrix*vec4(position,1.)).xyz;wn=mat3(instanceMatrix)*normal;\\n#endif');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 wp,wn;\\n'+NOISE+SC).replace('#include <color_fragment>','#include <color_fragment>\\n{vec3 a=abs(normalize(wn));vec2 q=a.y>.7?wp.xz:vec2(wp.x*a.z+wp.z*a.x,wp.y);float nr=1.-smoothstep(120.,500.,length(cameraPosition-wp));scan(diffuseColor.rgb,q/3.3,3.,nr);diffuseColor.rgb*=mix(1.,.62+.6*fbm(vec2(q.x*1.1,q.y*.18)),nr);}').replace('#include <normal_fragment_maps>','if(gRf>=0.)'+BUMP('.7'))};")
r("mat(x+2.4,y-1,z,1.9,p[i*3+1]-y-.6,1.9);kit.put('#b4aea2')","const pa=Math.atan2(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]);mat(x+2.4,y-1,z,1.9,p[i*3+1]-y-.6,1.9,pa);kit.put('#b4aea2');mat(x+2.4,p[i*3+1]-3.1,z,8.6,1.35,2.3,pa);kit.put('#b9b3a7');mat(x+2.4,y,z,2.3,1.5,2.3,pa);kit.put(i%2?'#d8b63a':'#2b2c2d')")
r("g.fillStyle='#cfa92e';g.fillRect(0,0,w,h/2);g.fillStyle='#222';g.fillRect(0,h/2,w,h/2)","g.fillStyle='#b39a48';g.fillRect(0,0,w,h/2);g.fillStyle='#3a3a38';g.fillRect(0,h/2,w,h/2)")
r("vec3(.12,.19,.055),green),.5*dn+.12)","vec3(.15,.18,.085),green),.5*dn+.12)")
r("px=s.x+nx*.28,pz=s.z+nz*.28","of=s.up?.62:.7,px=s.x+nx*of,pz=s.z+nz*of")
# trees: branching trunk, broken umbrella crowns
a=s.index("{const q=[],N=[],UV=[],im=[];for(let i=0;i<30;i++)");b=s.index("lg.deleteAttribute('uv')")
s=s[:a]+'''{const q=[],N=[],UV=[],bl=[[0,.72,0,.62],[.52,.5,.12,.46],[-.46,.56,.3,.48],[-.12,.46,-.55,.46],[.3,.62,-.4,.42],[.1,.42,.56,.4]];for(const[X,Y,Z,Q]of bl)for(let i=0;i<17;i++){const a=i*2.39996+X*9,y=1-(i+.5)/17*1.7,r=Math.sqrt(max(0,1-y*y)),j=rr(.72,1.12),c=v3b(X+cos(a)*r*Q*j,Y+y*Q*.62*j,Z+sin(a)*r*Q*j),n=v3b(c.x,(c.y-.35)*1.5,c.z).normalize(),t=v3b(-sin(a)+rr(-.4,.4),rr(-.5,.5),cos(a)+rr(-.4,.4)).normalize(),b=v3b(cos(a)*r,y+.4,sin(a)*r).add(v3b(rr(-.7,.7),rr(-.5,.7),rr(-.7,.7))).normalize().cross(t).normalize(),s=rr(.2,.3);const P=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([u,w])=>c.clone().addScaledVector(t,u*s).addScaledVector(b,w*s*.85));for(const k of[0,1,2,0,2,3]){q.push(...P[k].toArray());N.push(n.x,n.y+.2,n.z);UV.push(k==1||k==2?1:0,k>1?1:0)}}
  '''+s[b:]
r("tg=cyl(5),T={};","tg=mergeGeometries([cyl(7).scale(.8,1.05,.8),...[[1.6,.5,.4],[-1.5,.6,1.1],[-.3,.55,-1.8],[.6,.7,1.6]].map(([x,y,z])=>new THREE.CylinderGeometry(.3,.5,1,5).translate(0,.5,0).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),new THREE.Vector3(x*.2,1,z*.2).normalize())).scale(1,.55,1).applyMatrix4(new THREE.Matrix4().makeShear(0,0,x*2.2,0,z*2.2,0)).translate(0,.72,0))]),T={};")
r("(150+R()*105|0)","(150+R()*105|0)",0)
r("for(let i=0;i<420;i++){const a=R()*7,q=Math.sqrt(R())*116","for(let i=0;i<1000;i++){const a=R()*7,q=Math.sqrt(R())*118") # leafcount
r("g.ellipse(0,0,10+R()*5,4+R()*2.4,0,0,7)","g.ellipse(0,0,6.5+R()*3,2.6+R()*1.4,0,0,7)")
r("const v=150+R()*105|0","const v=95+R()*150|0")
r("['#4b6b2f','#58783a','#3e5d2a','#6b8440','#4f7034','#5e7a2e']","['#4d5f35','#5b6b3f','#435434','#6a7446','#52643a','#5f6a38']")
s=s.replace('@@KIT@@',open('kit.js').read()).replace('@@CAR@@',open('car.js').read())
open('app.html','w').write(s)
