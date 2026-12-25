import re
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const uB={...scU,",open('shopart.js').read()+"const uB={...scU,shT:{value:shopT},")
r("uniform float uNight,uOff,uRes,uWet;flat varying","uniform sampler2D shT;uniform float uNight,uOff,uRes,uWet;flat varying")
r("lit=1.;\n     float cur","lit=1.;if(shopk>.5){float D0=2.4;vec2 b0=q2+sl*D0;vec2 cz=cell*vec2(1.,.8);float k0=floor(fract(h*41.7+h2*7.)*7.99),ck=1.;vec2 t0=(b0+lo*cell)/cz;float tm=1.;if(t0.x<0.||t0.x>1.){float e0=t0.x<0.?0.:1.;float t=((e0*cz.x-lo.x*cell.x)-q2.x)/sl.x;float y=(q2.y+sl.y*t)/cz.y;t0=vec2(e0<.5?.02+.3*t/D0:.98-.3*t/D0,y);ck=.62;}if(t0.y<0.){ic=vec3(.2,.17,.14);}else if(t0.y>1.){ic=vec3(.32,.3,.27);}else{vec2 fw2=fwidth(uv)/cz*.25;ic=textureGrad(shT,(vec2(mod(k0,4.),1.-floor(k0/4.))+clamp(t0,.005,.995))*vec2(.25,.5),vec2(fw2.x,0.),vec2(0.,fw2.y*2.)).rgb*ck;}ic*=.85;}\n     float cur")
r("*.6+.12,sg*.8);","*.32+.2,sg*.8);")
r("gC=mix(gC,gC*(ic*1.6+.1),nrm);","gC=mix(gC,gC*(ic*2.6+.05),nrm);")
s=re.sub(r"const PAL=\{0:\[.*?\],1:\[.*?\],2:\[.*?\]","const PAL={0:['#93a9aa','#bfae8f','#a3ab9a','#a88c7a','#8a8f96','#997a68','#889fae','#c3b8aa','#959d8c'],1:['#ddd3bf','#d0c1a6','#e3ddd1','#cfbcaa','#c9c6bc','#d8cab1','#cdd0cb','#c9ab94','#e5e2d8','#c2b49c','#d9d8d2','#b9b6ad','#dfd5c8','#c6c1b8'],2:['#e2ded4','#d3ccc1','#e9e6df','#c7bcae','#d9d7d2','#bfab98','#d8d0c3','#c4c6c4']",s,count=1)
r("*(.4+.8*h)*mix(.55+.6*w,.8,far));","*(.25+.95*h*h)*mix(.55+.6*w,.55,far));")
r("float p=mix(uRes,uOff,st>2.5&&st<4.5?1.:0.)","float p=mix(uRes*.62,uOff*.6,st>2.5&&st<4.5?1.:0.)")
r("new THREE.Color(1.55,1.6,1.7)","new THREE.Color(1.42,1.5,2.5)")
# depth pass poses the walkers itself
r("""(s.vertexShader.includes('#include <beginnormal_vertex>')?'':`float ff=instanceColor.r*${RB.frames}.,f0=floor(ff);mat4 bM=bms(f0)*(1.-ff+f0)+bms(f0+1.)*(ff-f0);`)+'vec3 transformed=(bM*vec4(position,1.)).xyz;')""","""`float fg=instanceColor.r*${RB.frames}.,g0=floor(fg);vec3 transformed=((bms(g0)*(1.-fg+g0)+bms(g0+1.)*(fg-g0))*vec4(position,1.)).xyz;`)""")
r("renderer,composer,camera,","renderer,composer,camera,scene,")
# cows and street dogs
r("const ppl=[...Array(NP)]","""{const AN=await load('animals.json'),t=new THREE.Texture(animI);t.colorSpace=THREE.SRGBColorSpace;t.needsUpdate=true;const m=std({map:t,roughness:.9}),P=[[],[]];let g0=0;for(const r of RD){if(r[2]<2||r[6]||r.L<30)continue;const e={r,rev:0};if(R()<.035)P[0].push([e,rr(5,r.L-5)]);if(R()<.3)P[1].push([e,rr(5,r.L-5)])}
 P.forEach((L,k)=>{const o=AN[k],g=new THREE.BufferGeometry,A=(a,q,n)=>new THREE.BufferAttribute(Float32Array.from(a,v=>v*q),n);g.setAttribute('position',A(un(o.p,Int16Array),1e-4,3));g.setAttribute('normal',A(un(o.n,Int8Array),1/127,3));g.setAttribute('uv',A(un(o.u,Uint16Array),1/65535,2));g.setIndex(new THREE.BufferAttribute(un(o.i,Uint16Array),1));const T={};for(const[e,d]of L){eAt(e,d,t2);const sd=R()<.5?-1:1,w=WD[e.r[2]]/2+(k?.9:.2),x=t2.x-t2.dz*w*sd,z=t2.z+t2.dx*w*sd;if(inside(x,z))continue;const q=floor(x/600)+','+floor(z/600);(T[q]??=[]).push([x,z,Math.atan2(t2.dx,t2.dz)+rr(-.7,.7)+(R()<.5?PI:0)])}
  for(const q in T){const a=T[q],i=far(new THREE.InstancedMesh(g,m,a.length));a.forEach(([x,z,h],j)=>{const s=k?.72:rr(.85,1);mat(x,ter(x,z)+(k?.3:.3),z,s,s,s,h);i.setMatrixAt(j,M)});i.castShadow=i.receiveShadow=true;i.computeBoundingSphere();scene.add(i);treeL.push([i,null,k?160:320])}})}
const ppl=[...Array(NP)]""")
r("for(const[o,q]of treeL){","for(const[o,q,lim]of treeL){");r("o.visible=d<(q?240:900);","o.visible=d<(lim??(q?240:900));")
r("['crowd.webp','leaf.webp',","['animals.webp','crowd.webp','leaf.webp',");r("const [crowdI,","const [animI,crowdI,")
open('app.html','w').write(s)
