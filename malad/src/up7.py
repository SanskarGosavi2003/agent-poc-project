import re
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const ppl=[...Array(NP)]",open('people.js').read()+open('crowd.js').read()+"const ppl=[...Array(NP)]")
r("if(p.f){wom.instanceColor.array.set(p.c,b*3);wom.setMatrixAt(b++,M)}else{man","const cd=hypot(p.x-camera.position.x,p.z-camera.position.z,camera.position.y-ter(p.x,p.z)-1);if(cd<85){p.k??=p.f?pick([-1,-1,-1,-2,-2,-2,-2,0,1,2,3,4,5,5,6]):pick([7,8,9,10,10,11,12,12,13,13,13,14,15,7,10]);if(p.k>=0){const q0=p.k,h2=cd<20&&rH[q0]<14,m=h2?RH[q0]:RL[q0],N=h2?rH:rL;if(N[q0]<m.instanceMatrix.count){const q=N[q0]++,H=p.h*.96;mat(p.x,ter(p.x,p.z)+.3,p.z,H,H,H,Math.atan2(t2.dx*s,t2.dz*s));m.instanceColor.array.set([((p.d*s/1.38)%1+1+p.o)%1,q0,0],q*3);m.setMatrixAt(q,M)}continue}const k=-p.k+1,hi=cd<24&&nH[k]<60,m=hi?PH[k]:PL[k],N=hi?nH:nL;if(N[k]<m.instanceMatrix.count){const q=N[k]++;mat(p.x,ter(p.x,p.z)+.3,p.z,1.68*p.h,1.68*p.h,1.68*p.h,Math.atan2(t2.dx*s,t2.dz*s));m.instanceColor.array.set(p.c,q*3);m.setMatrixAt(q,M)}}else if(p.f){wom.instanceColor.array.set(p.c,b*3);wom.setMatrixAt(b++,M)}else{man")
r("Z=floor(foc.z/EG);let a=0,b=0,tries=0;","Z=floor(foc.z/EG),nH=[0,0,0,0],nL=[0,0,0,0],rH=RH.map(()=>0),rL=RL.map(()=>0);let a=0,b=0,tries=0;")
r("man.count=a;wom.count=b;for(const m of[man,wom])","man.count=a;wom.count=b;for(let k=0;k<RH.length;k++)for(const[m,c]of[[RH[k],rH[k]],[RL[k],rL[k]]]){m.count=c;m.visible=c>0;m.instanceColor.needsUpdate=m.instanceMatrix.needsUpdate=true}for(let k=0;k<4;k++){PH[k].count=nH[k];PL[k].count=nL[k];PH[k].instanceColor.needsUpdate=PL[k].instanceColor.needsUpdate=PH[k].instanceMatrix.needsUpdate=PL[k].instanceMatrix.needsUpdate=true}for(const m of[man,wom])")
r("const T0=T","const T0=T",0)
# scanned leaves
r("const leafM=std({map:lfT,alphaTest:.42,","const lfS=new THREE.Texture(leafI);lfS.colorSpace=THREE.SRGBColorSpace;lfS.anisotropy=4;lfS.needsUpdate=true;const leafM=std({map:lfS,alphaTest:.33,color:new THREE.Color(1.55,1.6,1.7),")
r("lm=std({}),dist=[]","lm=std({color:'#667a3c'}),dist=[];LEAF.g=lg;LEAF.m=leafM;LEAF.l=lm;LEAF.o=ll",0) if 0 else None
r("const lm=std({}),dist=[];","const lm=std({color:'#8d9160'}),dist=[];LEAF.g=lg;LEAF.m=leafM;")
r("const treeL=[];","const treeL=[],LEAF={};")
r("['#4d5f35','#5b6b3f','#435434','#6a7446','#52643a','#5f6a38']","['#ffffff','#e9f0d2','#d3e0c0','#f6eccb','#dfe8d8','#cbd6b0']")
r("const [scanI,scanN,...skyI]=await Promise.all(['scan.jpg',","const [crowdI,leafI,scanI,scanN,...skyI]=await Promise.all(['crowd.webp','leaf.webp','scan.jpg',")
# hedges from the same leaves
s=re.sub(r"for\(let i=0;i<l\*1\.6;i\+\+\)E\.G\('plain',pick\(\[[^\]]*\]\),new THREE\.IcosahedronGeometry\(rr\(\.5,\.85\),1\)\.scale\(1\.1,\.8,1\)\.translate\(([^;]*)\)\)\}",r"for(let i=0;i<l*1.7;i++)bush(E,\1)}",s)
s=re.sub(r"F\.G\('plain',pick\(\[[^\]]*\]\),new THREE\.IcosahedronGeometry\(rr\(\.55,\.8\),1\)\.scale\(1\.1,\.85,1\)\.translate\(u,\.75,rr\(12\.2,12\.6\)\)\)",r"bush(F,u,.75,rr(12.2,12.6))",s);assert s.count('bush(')==2
r("const cy=(r,h,u,v,w,n=24","const BP=new Pool,bush=(F,u,v,w)=>{const p=F.at(u,v,w);mat(p.x,p.y-.45,p.z,rr(.7,.95),rr(.85,1.15),rr(.7,.95),R()*6);BP.put(pick(['#ffffff','#e6f0cf','#cfe0b4']))};const cy=(r,h,u,v,w,n=24")
r("for(const s of SGN)if((s.x>-925","{const o=far(BP.mesh(LEAF.g.clone(),LEAF.m));o.computeBoundingSphere();o.frustumCulled=true;treeL2.push(o)}for(const s of SGN)if((s.x>-925")
# doors: a lit lobby instead of cut-out figures
r("for(let i=0;i<14;i++)fig(x+20+i*36,y+236,rr(88,112),pick(['#234','#833','#ddd','#467','#a73']),'#7a5138');","g.fillStyle='rgba(120,84,50,.35)';g.fillRect(x,y+196,512,60);for(let i=0;i<5;i++){g.fillStyle=pick(['#5c4a3a','#85705a','#a78d6e']);g.fillRect(x+18+i*100,y+96,64,104);g.fillStyle='rgba(255,246,220,.9)';g.fillRect(x+24+i*100,y+102,52,18)}for(let i=0;i<5;i++)fig(x+50+i*98+rr(-14,14),y+232,rr(80,96),pick(['#2a3340','#6b3030','#a9a59c','#40525e']),'#4a3022');")
# free camera for stills
r("function moveCam(dt){","function moveCam(dt){if(Z.free){camera.position.set(...Z.free.slice(0,3));camera.lookAt(...Z.free.slice(3,6));return}")
open('app.html','w').write(s)
