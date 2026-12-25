# trees, palms, kerb paint and paint tones against the footage; Evershine Mall from the developer's elevation
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("color:new THREE.Color(1.42,1.5,2.5),side:THREE.DoubleSide,roughness:1,envMapIntensity:.38","color:new THREE.Color(1.42,1.42,2.7)/*recv*/,side:THREE.DoubleSide,roughness:1,envMapIntensity:1.15")
r("pick(['#a9b98a','#97ab78','#b5bd8c','#8fa274'])","pick(['#9ab07a','#8aa26e','#a6b67e','#849a68'])")
r("A.put('#5f4d3c')","A.put('#544e47')");r("m==2?.42:.28,s*.9,.28)","m==2?.3:.24,s*.9,.24)")
# coconut: longer, narrower fronds that hang
r("L*.62*t*t;for(const[s,v]of[[-1,.98],[0,.54],[1,.1]]){const w=s*.95*(1-.15*t)","L*.95*t*t;for(const[s,v]of[[-1,.98],[0,.54],[1,.1]]){const w=s*.62*(1-.45*t)")
r("y-abs(s)*(.18+.4*t)","y-abs(s)*(.3+.35*t)")
r("Array.from({length:17},(_,i)=>frond(i*2.39996,.75-.055*i,rr(2.9,3.6)))","Array.from({length:24},(_,i)=>frond(i*2.39996,1.05-.05*i,rr(3.4,4.3)))")
r("return part(g,'#8fa860')","return part(g,'#5c7540')")
r("g.globalAlpha=[.8,.62,.72,.3][i];g.fillStyle=k?'#b99a3c':'#2c2b2a'","g.globalAlpha=[.55,.5,.5,.25][i];g.fillStyle=k?'#a99a62':'#35332f'")
r("new THREE.Color('#b9862f')","new THREE.Color('#a47c33')")
r("if(o.x)continue;const b=BL[i]","if(o.x)continue;for(const k of['c','t','pc','band','stripe','rail'])if(o[k]){const q=new THREE.Color(o[k]),h={};q.getHSL(h);o[k]='#'+q.setHSL(h.h,h.s*.55,h.l*.97).getHexString()}const b=BL[i]")
r("'gl','#2f8f8a'","'gl','#2f625f'")
r("[-612,251,3],","[-612,251,3],[-634,823,9],")
a=" /* compound walls where a plot"
r(a,r""" /* Evershine Mall: a drum of cream bands and ribbon glass, stepping back to a tall glass sheet under an open crown */
 {const F=frame(-632.4,825.6,1,0,ter(-620,826)),P=(q,a0=0,a1=PI*2,cx=0,cz=0,n=40)=>Array.from({length:n},(_,i)=>{const a=a0+(a1-a0)*i/(a1-a0>6?n:n-1);return[cx+cos(a)*q,cz+sin(a)*q]}),CR='#cfccc0',SH='#b5b2a6';
  F.slab('gl','#4e6066',P(26.6),.2,4.6);for(let i=0;i<26;i++){const a=i/26*PI*2;F.B('plain',CR,cos(a)*27-.45,cos(a)*27+.45,0,5,sin(a)*27-.45,sin(a)*27+.45)}F.slab('plain',CR,P(27.6),4.5,6.4);F.slab('metal','#b9bcba',P(30.2,-.7,.5),4.3,4.6);
  let v=6.4;for(const q of[27,27,25,23]){F.slab('gl','#3f6f88',P(q-.5),v,v+2.3);F.slab('plain',CR,P(q+.15),v+2.3,v+4.2);F.slab('plain',SH,P(q+.3),v+2.3,v+2.5);for(let i=0;i<40;i++){const a=i/40*PI*2;rod(F,[cos(a)*(q-.44),v,sin(a)*(q-.44)],[cos(a)*(q-.44),v+2.3,sin(a)*(q-.44)],.05,'#8c918f')}v+=4.2}
  F.slab('gl','#4a7a6a',P(20.5),v,v+6.4);for(let k=0;k<4;k++)F.slab('metal','#aeb5b0',P(20.62),v+k*1.6,v+k*1.6+.09);for(let i=0;i<48;i++){const a=i/48*PI*2;rod(F,[cos(a)*20.6,v,sin(a)*20.6],[cos(a)*20.6,v+6.4,sin(a)*20.6],.06,'#aeb5b0')}v+=6.4;F.slab('plain',SH,P(20.4),v,v+.5);
  for(let i=0;i<30;i++){const a=i/30*PI*2;F.B('plain',CR,cos(a)*20.4-.3,cos(a)*20.4+.3,v+.4,v+2.2,sin(a)*20.4-.3,sin(a)*20.4+.3)}const R1=P(22),h=new THREE.Shape(R1.map(q=>new THREE.Vector2(q[0],-q[1])));h.holes.push(new THREE.Path(P(18.6).map(q=>new THREE.Vector2(q[0],-q[1]))));F.G('plain',CR,new THREE.ExtrudeGeometry(h,{depth:1,bevelEnabled:false}).rotateX(-PI/2).translate(0,v+2.2,0));
  /* the panelled pier that ties the drum to the block behind */
  F.B('plain','#c4c1b5',-6,3,0,v+3.2,-28.3,-19);for(let k=1;k<9;k++)F.B('plain','#96938a',-6.05,3.05,k*3.4,k*3.4+.09,-28.36,-19);const N=frame(-605.6,832,0,-1,ter(-605,826));sign(N,1,12,6.4+2.45,6.4+4.05,.5,CR,['EVERSHINE MALL','#3a3d40',.62],false)}
"""+a)
r("if(g==lg||g==lgB||g==tg||g==palmG){let q=null;","if(g==lg||g==lgB||g==palmG)o.receiveShadow=false;if(g==lg||g==lgB||g==tg||g==palmG){let q=null;")
for a,b in(("'#b4bac1','#b4bac1'","'#949aa1','#949aa1'"),("'#b7bdc4','#b7bdc4'","'#979da4','#979da4'"),("new THREE.Color('#aeb4bb')","new THREE.Color('#8f959c')"),("new THREE.Color('#8c9299')","new THREE.Color('#6d7379')")):r(a,b)
r("'vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')};","'vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;').replace('#include <lights_physical_fragment>','#include <lights_physical_fragment>\\nmaterial.specularColor*=.12;material.specularF90=.06;')};")
r("palmM=std({map:frT,vertexColors:true,alphaTest:.4,side:THREE.DoubleSide,roughness:.75});","palmM=std({map:frT,vertexColors:true,alphaTest:.4,side:THREE.DoubleSide,roughness:.9});palmM.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <lights_physical_fragment>','#include <lights_physical_fragment>\\nmaterial.specularColor*=.15;material.specularF90=.08;')};")
open('app.html','w').write(s)
