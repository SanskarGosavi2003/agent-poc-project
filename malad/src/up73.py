# up73: daylight of the whole map, matched to the street pictures by measuring them (lightcmp.js): sun nearly overhead and a little north
# (north-side fronts in shade, south-side fronts lit, as in the pictures), pale hazy sky, light bounced from ground and walls, neutral white, bright whites.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
# all day-light knobs in one place; day = 0 at night, 1 in full daylight
r("const LK=[[0,3,","const LT={wide:1,tm:1,dome:1.7,sun:1,sky:.6,bounce:.26,exp:.8,haze:.55,con:.55,gam:1,sat:1,wb:[1.07,1.09,1.15],ao:[.5,.5,.52],far:5200};\nconst LK=[[0,3,")
r("[9,0,1.15,5,'#ffe9cf','#b4c3cf',1],[15.4,0,1.15,5,'#ffe6c8','#b6c2cc',1]","[9,0,1.15,5,'#fff1de','#c6cdd0',1],[15.4,0,1.15,5,'#fff0db','#c8cdce',1]")
r("D.set(cos(ang)*.95,max(el*.8,.012),.18+.5*max(0,el)).normalize();const az=Math.atan2(D.z,D.x)/(2*PI);","D.set(cos(ang)*.97,max(el*.95,.012),-.2+.06*max(0,el)).normalize();const az=Math.atan2(D.z-.4*max(0,el),D.x)/(2*PI),dy=smooth(.05,.45,el);")
r("const g=lerp(a[2],b[2],t);","const g=lerp(a[2],b[2],t)*lerp(1,LT.sky,dy);")
r("sun.intensity=lerp(a[3],b[3],t)*(1-.93*w)","sun.intensity=lerp(a[3],b[3],t)*(1-.93*w)*lerp(1,LT.sun,dy)")
r("/PI*.24)","/PI*lerp(.24,LT.bounce,dy)).lerp(C.setScalar((pU.gb.value.r+pU.gb.value.g+pU.gb.value.b)/3),.45*dy)")
r("renderer.toneMappingExposure=lerp(a[6],b[6],t)*(1+.25*w)","renderer.toneMappingExposure=lerp(a[6],b[6],t)*(1+.25*w)*lerp(1,LT.exp,dy);pU.hk.value=LT.haze*dy*(1-w);pU.dg.value=lerp(1,LT.dome,dy*(1-w));LT.day=dy")
r("ev:{value:0}};\nconst PF=`varying vec3 d;","ev:{value:0},hk:{value:0},dg:{value:1}};\nconst PF=`varying vec3 d;uniform float hk,dg;")
r("c=mix(hz,c,smoothstep(-.005,.16,v.y));","{float l0=dot(c,vec3(.3,.6,.1));c=mix(c,mix(vec3(l0),hz*1.25,.6),hk*mix(1.,.45,smoothstep(.15,.95,v.y)));if(ev<.5)c*=dg;}c=mix(hz,c,smoothstep(-.005,mix(.16,.42,hk),v.y));")
# grade: its strength follows the day so that evenings and nights keep their look
r("uniforms:{tDiffuse:{value:null}},vertexShader:VS,fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse;void main(){vec3 c=texture2D(tDiffuse,u).rgb;c=mix(c,c*c*(3.-2.*c),.55);c=pow(c,vec3(1.04));float l=dot(c,vec3(.3,.6,.1));gl_FragColor=vec4(mix(vec3(l),c,1.16),1.);}`","uniforms:LT.u={tDiffuse:{value:null},k:{value:new THREE.Vector3(.55,1.04,1.16)},wb:{value:new THREE.Vector3(1,1,1)}},vertexShader:VS,fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse;uniform vec3 k,wb;void main(){vec3 c=texture2D(tDiffuse,u).rgb*wb;c=clamp(c,0.,1.);c=pow(c,vec3(k.y));c=mix(c,c*c*(3.-2.*c),k.x);float l=dot(c,vec3(.3,.6,.1));gl_FragColor=vec4(mix(vec3(l),c,k.z),1.);}`")
r("composer.addPass(new ShaderPass(new THREE.ShaderMaterial({uniforms:LT.u=","composer.addPass(LT.p=new ShaderPass(new THREE.ShaderMaterial({uniforms:LT.u=")
r("scene.environmentIntensity*=1+2.2*env.dark;","scene.environmentIntensity*=1+2.2*env.dark;{const d=LT.day??0,q=LT.p.uniforms;q.k.value.set(lerp(.55,LT.con,d),lerp(1.04,LT.gam,d),lerp(1.16,LT.sat,d));q.wb.value.set(lerp(1,LT.wb[0],d),lerp(1,LT.wb[1],d),lerp(1,LT.wb[2],d))}")
r("renderer.toneMapping=THREE.AgXToneMapping;","")
r("{const d=LT.day??0,q=LT.p.uniforms;","{const d=LT.day??0,q=LT.p.uniforms;renderer.toneMapping=LT.tm?THREE.ACESFilmicToneMapping:THREE.AgXToneMapping;")
r("scene.fog.near=lerp(120,20,rainAmt);scene.fog.far=lerp(7200,1700,rainAmt);","scene.fog.near=lerp(lerp(120,25,LT.day),20,rainAmt);scene.fog.far=lerp(lerp(7200,LT.far,LT.day),1700,rainAmt);")
r("hour=15.8,","hour=13.8,")
r("const Z=window.__city={","const Z=window.__city={LT,")
# shade that deepens under awnings, in doorways and between walls: the depth-buffer occlusion looks further out, and the darkening is a knob
r("uniform vec2 px;uniform float amt;","uniform vec2 px;uniform float amt,wide;")
r("amt:{value:1}},VS=","amt:{value:1},wide:{value:0}},VS=")
r("float rad=clamp(dist*.035,.9,14.)","float rad=clamp(dist*mix(.035,.09,wide),mix(.9,2.6,wide),14.)")
r("for(int i=0;i<12;i++){float fi=(float(i)+ph)/12.,","for(int i=0;i<18;i++){float fi=(float(i)+ph)/18.;fi*=mix(1.,fi,wide*.6);float ")
r("ao=clamp(1.-o/12.*2.3,0.,1.)","ao=clamp(1.-o/18.*mix(2.3,2.9,wide),0.,1.)")
r("uniform vec2 px,nf;float z(","uniform vec2 px,nf;uniform vec3 aoT;float z(")
r("mix(vec3(.62,.6,.66)*ao,vec3(1.),ao)","mix(aoT*ao,vec3(1.),ao)")
r("nf:{value:new THREE.Vector2}}","nf:{value:new THREE.Vector2},aoT:{value:new THREE.Vector3(.62,.6,.66)}}")
r("const d=LT.day??0,q=LT.p.uniforms;","const d=LT.day??0,q=LT.p.uniforms;aoU.wide.value=d*LT.wide;grU.aoT.value.set(lerp(.62,LT.ao[0],d),lerp(.6,LT.ao[1],d),lerp(.66,LT.ao[2],d));")
# leaves let sunlight through: yellow-green glow on the side away from the sun; fuller street-tree crowns
r("material.specularF90=.06;')};",'''material.specularF90=.06;').replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
#if NUM_DIR_LIGHTS>0
{vec3 Ls=directionalLights[0].direction;float bk=max(0.,-dot(normalize(vNormal),Ls)),se=pow(max(0.,dot(-normalize(vViewPosition),Ls)),3.);reflectedLight.directDiffuse+=directionalLights[0].color*material.diffuseColor*vec3(1.05,1.12,.42)*(.1+.2*bk+.25*se);}
#endif`)};''')
r("for(let i=0;i<n;i++)bush(F,x+qr(-s,s),y+qr(-s*.55,s*.55),z+qr(-s,s),qr(.45,.8),","for(let i=0;i<n*1.7;i++)bush(F,...ballPt(x,y,z,s,qr),qr(.6,1.02),",2)
r("const std=o=>","const ballPt=(x,y,z,s,qr)=>{const A=qr(0,6.283),V=qr(-.75,1),Q=Math.sqrt(1-V*V)*s*qr(.55,1.05);return[x+Math.cos(A)*Q,y+V*s*.78,z+Math.sin(A)*Q]};\nconst std=o=>")
# painted plaster: fewer scanned stains
r("conc:wm({roughness:.95},5,3.1,'.9','',5)","conc:wm({roughness:.95},5,3.1,'.55','',5)");r("plain:wm({roughness:.9},3,3.2,'.75',WASH)","plain:wm({roughness:.9},3,3.2,'.5',WASH)")
# tied sacks that slump and crease; row trees get lower and side leaf clumps so that crowns are not flat pads
i=t.index("sack=(a,y,w,c,s=1)=>");j=t.index(",shift=(x0,x1,y0,y1,dy,w,paint)",i)
t=t[:i]+"sack=(a,y,w,c,s=1)=>{const G=new THREE.SphereGeometry(.26,20,16),p=G.attributes.position;for(let i=0;i<p.count;i++){let X=p.getX(i),Y=p.getY(i),Z=p.getZ(i);const T=Y/.26,A=Math.atan2(Z,X),r=1+.08*Math.sin(A*3+a*9)+.05*Math.sin(A*8+T*6+a*3)+.03*Math.sin(A*15-T*11),k=T>.3?1-(T-.3)*.75:1;X*=r*k*1.12;Z*=r*k*.95;Y=max(Y,-.16)*(1+.05*Math.sin(A*2+a*5));if(T>.9){const q=(T-.9)*10;Y+=.09*q;X*=1+q*1.6;Z*=1+q*1.6}p.setXYZ(i,X*s,(Y+.16)*s,Z*s)}G.computeVertexNormals();F.G('plain',c,G.rotateZ(Math.sin(a*37)*.1).rotateY(a*5).translate(a,y,w))}"+t[j:]
r("if(LB.length){const P=new Pool;for(const b of LB){","if(LB.length){const P=new Pool,LX=LB.length>300?LB:LB.flatMap(b=>b[3]>.35&&(b[5]??1)<1.5?[b,...[1,2].map(k=>{const s=b[3],A=b[0]*31+b[2]*17+k*2.4;return[b[0]+Math.cos(A)*s*.6,b[1]-s*(k==1?.55:-.35),b[2]+Math.sin(A)*s*.6,s*.86,b[4],b[5]]})]:[b]);for(const b of LX){")
open(f,'w').write(t)
