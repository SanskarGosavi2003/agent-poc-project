import re
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# signboards
r("const uB={...scU,shT:{value:shopT},",open('boards.js').read()+"const uB={...scU,shT:{value:shopT},bdT:{value:boardT},")
r("uniform sampler2D shT;","uniform sampler2D shT,bdT;")
r("wall=mix(wall,.8*vec3(h2,fract(h2*7.),fract(h2*13.))*.32+.2,sg*.8);gC=vec3(1.,.9,.72);","gC=vec3(1.,.9,.72);if(sg>.01){float k0=floor(fract(h2*91.7+h*13.3)*63.99);vec2 bq=clamp(vec2(f.x,(f.y-.78)/.21),.01,.99);vec3 bc=textureGrad(bdT,(vec2(mod(k0,4.),15.-floor(k0/4.))+bq)/vec2(4.,16.),vec2(fw.x/4.,0.),vec2(0.,fw.y/3.4)).rgb;wall=mix(wall,bc*.92,sg);if(sg>.5){gC=bc*1.5+.05;gL=.8*step(.4,fract(h2*17.));}}")
# accents painted on rails and floor lines
r(" float stain=fbm("," vec3 AC=acc(sd);bool aon=fract(sd*57.3)>.35&&(st>.5&&st<2.5||st>4.5&&st<5.5);if(aon&&!(id.y<.5))wall=mix(wall,AC,bx(f,vec2(0.),vec2(1.,.07),a)*(1.-.5*far));\n  float stain=fbm(")
r("wall=mix(wall,wall*1.12+.03,rail);","wall=mix(wall,aon?AC:wall*1.12+.03,rail);")
r("wall=mix(wall,vec3(.62,.66,.66),bx(f,vec2(.0,.05),vec2(1.,.34),a)*.7);","wall=mix(wall,aon?AC:vec3(.62,.66,.66),bx(f,vec2(.0,.05),vec2(1.,.34),a)*.8);")
A=['.36,.15,.10','.23,.09,.075','.50,.30,.10','.13,.25,.29','.24,.31,.18','.50,.27,.23','.26,.25,.22','.60,.53,.42']
r(" vec4 room(vec2 q,"," vec3 acc(float sd){float k=floor(fract(sd*131.7)*8.);return "+''.join(f"k<{i+.5}?vec3({c}):" for i,c in enumerate(A[:-1]))+f"vec3({A[-1]});}}\n vec4 room(vec2 q,")
r("const AWC=[","const ACC=[["+'],['.join(A)+"]].map(c=>new THREE.Color(...c)),fr1=x=>x-floor(x);const AWC=[")
r("else if(bal){q('balcony');","else if(bal){q('balcony',fr1(b.sd/255*57.3)>.35?9:1);")
r("if(c>=2){const a=AWC[c-2];","if(c>=2){const a=c==9?ACC[Math.floor(fr1(b.sd/255*131.7)*8)]:AWC[c-2];")
r("if(c<1)q('tbal');","if(c<1)q('tbal',fr1(b.sd/255*57.3)>.35?9:1);")
r("{q('shop');","{q('shop');if(h<.42&&road>1.2)q('stuff');")
# metro underside, no sleepers showing
r("ribbon(qMetro,p,2.7,0,3);","ribbon(qMetro,p,2.7,0,3);for(let i=0;i<q.length-1;i++){const A=off(p,i,-2.7),B=off(p,i+1,-2.7),C=off(p,i+1,2.7),D=off(p,i,2.7),y=p[i*3+1]-1.7,Y=p[i*3+4]-1.7;qDeck.add([A[0],y,A[1]],[B[0],Y,B[1]],[C[0],Y,C[1]],[D[0],y,D[1]])}")
# footpaths: built once the road grid exists, dropped where another road crosses
i=s.index("/* raised footpaths");j=s.index("/* stations */");foot=s[i:j];s=s[:i]+s[j:]
k=s.index("const wg=new Map,wallP=new Map;");s=s[:k]+foot+s[k:]
r("ds.push(c1);for(const s of[-1,1])for(let i=0;i<ds.length-1;i++){const A=at(ds[i]+.01),B=at(ds[i+1]-.01),","ds.push(c1);for(let i=ds.length-1;i>0;i--){const g=ds[i]-ds[i-1],m=floor(g/(r[2]<4?3:6));for(let k=m;k>0;k--)ds.splice(i,0,ds[i-1]+g*k/(m+1))}for(const s of[-1,1])for(let i=0;i<ds.length-1;i++){const A=at(ds[i]+.01),B=at(ds[i+1]-.01);{const W=w+wd(r[2]),M=[(A[0]+B[0])/2,(A[1]+B[1])/2];let hit=0;for(const o of[w+.15,W])if(nearSeg(M[0]-A[3]*o*s,M[1]+A[2]*o*s,q=>q!==r&&q[2]<6)?.d<.1)hit=1;if(hit)continue}const ")
# gate pillars never stand in a road
r("const X=cx+tx*w*q,Z=cz+tz*w*q,y=ter(X,Z);","const X=cx+tx*w*q,Z=cz+tz*w*q,y=ter(X,Z);if(nearSeg(X,Z)?.d<.4)continue;")
r("const s=nearSeg(x,z);if(!s||s.d>14)continue;","const s=nearSeg(x,z);if(!s||s.d>14||s.r[2]<4)continue;")
# hedge and railing along the metro median
r("const wg=new Map,wallP=new Map;","""const medP=new Map,medH=new Map;{const put=(P,x,z,c)=>{const q=floor(x/260)+','+floor(z/260);(P.get(q)??P.set(q,new Pool).get(q)).put(c)};const done=[];for(const T of tracks)if(T.met)for(let d=0;d<T.L;d+=2.2){along(T,d,t0m);const l=hypot(t0m.dx,t0m.dz),ux=t0m.dx/l,uz=t0m.dz/l,x=t0m.x+2.4,z=t0m.z,s=nearSeg(x,z);if(!s||s.d<1.1||s.d>7||s.r[2]>3)continue;const y=ter(x,z),a=Math.atan2(ux,uz);mat(x,y+.25,z,2.0,.5,2.25,a);put(medP,x,z,'#8d877b');for(const e of[-1,1]){const X=x+uz*e*1.0,Z=z-ux*e*1.0;mat(X,y+.62,Z,.1,.28,2.25,a);put(medP,x,z,(floor(d/2.2)&1)?'#e0b21c':'#1d1e1f')}if(R()<.8){const k=rr(.75,1.05);mat(x+rr(-.2,.2),y+.5,z,k,k*rr(1.0,1.5),k,R()*6);put(medH,x,z,pick(['#ffffff','#e6f0d0','#cfdcb8','#ffd9e4']))}}}
const wg=new Map,wallP=new Map;""")
r("/* stations */","const t0m={};\n/* stations */")
r("const lm=std({color:'#8d9160'})","for(const P of medP.values()){const o=far(P.mesh(ubox.clone(),paint));o.computeBoundingSphere();o.frustumCulled=true;treeL.push([o,null,700])}{const hg=crown([[0,.42,0,.62],[.3,.6,.3,.5],[-.3,.55,-.35,.5]],8);for(const P of medH.values()){const o=far(P.mesh(hg.clone(),leafM));o.castShadow=false;o.computeBoundingSphere();o.frustumCulled=true;treeL.push([o,null,320])}}\n const lm=std({color:'#8d9160'})")
# traffic: busier where the eye is, busiest on the big roads
r("return pick(nearE);const v","{let e=pick(nearE);for(let k=0;k<3&&e.k>2;k++)e=pick(nearE);return e}const v")
r("const cap=min(650,","const cap=(mode=='drive'?.45:1)*min(1000,");r("/(17));","/(10));");r("||c>60)break","||c>(nearN<300?400:60))break")
r("const NP=1000,","const NP=1700,")
r("const ppl=[...Array(NP)]",open('footfall.js').read()+"const ppl=[...Array(NP)]")
i=s.index("function drawPeople(dt,f){const n=floor(NP*f),");s=s.replace("function drawPeople(dt,f){const n=floor(NP*f),","function drawPeople(dt,f){if((ffT-=dt)<0){ffT=1;footfall(hour,rainAmt)}const n=ffN,")
r("if(tries++>250)continue;const L=eg.get(X+floor(rr(-2,3))+','+(Z+floor(rr(-2,3))));if(!L){p.r=null;continue}const r=pick(L);p.r=r;p.e={r,rev:0};p.d=R()*r.L}","if(tries++>400)continue;if(!ffPut(p))continue}else if(R()<dt*.004&&hypot(p.x-foc.x,p.z-foc.z)>70)ffPut(p);")
r("p.d+=p.v*dt;if(p.d<0","p.d+=p.v*dt;if(p.at&&abs(p.d-p.at[0])>p.at[3]&&(p.d-p.at[0])*p.v>0)p.v*=-1;if(p.d<0")
r("camera.lookAt(...Z.free.slice(3,6));return}","camera.lookAt(...Z.free.slice(3,6));foc.copy(camera.position);return}")
r("photoSky(hour);","photoSky(hour);scene.environmentIntensity*=1+2.2*env.dark;")
r("composer,camera,scene,ter,","composer,camera,scene,ter,ff:()=>[ffN,nearN],")
i=s.index("for(const[n,x,z]of MST){const[T,i]=near(");j=s.index("\n{const[T,i]=near(700",i);s=s[:i]+"for(const[n,x,z]of MST){const[T,i]=near(x,z,T=>T.met);for(let k=-4;k<=4;k++){const P=along(T,T.sl[i]+k*20,{}),a=Math.atan2(P.dx,P.dz);mat(P.x+cos(a)*2.4,P.y-12,P.z-sin(a)*2.4,2.6,6.4,2.6,a);kit.put('#b4aea2')}}"+s[j:]
r("const VT=[{n:'car'",open('bikes.js').read()+"const VT=[{n:'car'")
r("g:MG([...bikeB,...rider])},\n","g:MG([...moto2(),...rider2()])},\n");r("g:MG([...bikeB,...rider]),len:2","g:MG([...moto2(),...rider2()]),len:2")
r("PK.push({x:t1.x-t1.dz*w*s,","PK.push({r,x:t1.x-t1.dz*w*s,")
r("const scoot=MG(bikeB)","{const h=PK.filter(p=>p.y||!((nearSeg(p.x,p.z)?.d??1)<-1.3)&&!(p.r[2]<4&&nearSeg(p.x,p.z,q=>q!==p.r&&q[2]<6&&q[0]!=p.r[1]&&q[1]!=p.r[0])?.d<5));PK.length=0;PK.push(...h)}const scoot=MG(scoot2())")
r("const s=R()<.5?-1:1,t=R(),k=t<.68","const s=r[3]?-1:R()<.5?-1:1,t=R(),k=t<.68")
r("L/100*PASS[r[2]]*c[9]","L/100*(PASS[r[2]]??.5)*c[9]")
r("const NV=2600,",open('station.js').read()+"const NV=2600,")
r("part(box,new THREE.Color(2.4,.08,.04),s*.33,.82,-.505,.2,.14,.02)","part(box,new THREE.Color(1.3,.015,.008),s*.36,.82,-.505,.11,.09,.02)")
r("s*.33,.8,.505,.2,.17,.02","s*.33,.8,.505,.15,.12,.02")
r("[E,lo,lm]","[E,crown([[.3,.62,.1,.6],[-.35,.5,.3,.55],[-.05,.55,-.4,.55]],6),mgM]")
r("const lm=std({color:'#8d9160'})","const mgM=leafM.clone();mgM.onBeforeCompile=leafM.onBeforeCompile;mgM.color.set(5.2,5.6,8.5);const lm=std({color:'#8d9160'})")
r("Façades are illustrative.</div>",'People: Microsoft Rocketbox, MakeHuman. Surfaces: Poly Haven. Façades and footfall are illustrative. <a href="credits.txt" style="color:inherit">Licences</a></div>')
r("const sM=new THREE.MeshBasicMaterial({map:sT,side:THREE.DoubleSide,","const sM=new THREE.MeshBasicMaterial({map:sT,")
r("max(.3,w+abs(p.o)*.7);p.x=","max(.3,w+abs(p.o)*(p.r.kerb?1.5:.8));p.x=")
k=s.index(";",s.index("const bodyM="));s=s[:k]+";bodyM.onBeforeCompile=q=>{q.fragmentShader=q.fragmentShader.replace('#include <color_fragment>','diffuseColor.rgb=mix(vColor.rgb,diffuse,step(.98,min(vColor.r,min(vColor.g,vColor.b))));')}"+s[k:]
r("</style>\n","@media(max-width:600px){.drive #bar .seg:not(:first-of-type){display:none}.drive #bar{bottom:26px}.drive #touch{bottom:100px}.drive #map{bottom:186px}.drive #dash{bottom:186px;width:calc(100vw - 156px);max-width:250px}.drive #d-snd{order:-1}#go{bottom:196px}}#src a{pointer-events:auto}\n</style>\n")
i=s.index('<div id="src">');j=s.index("</div>",i);s=s[:i]+'<div id="src"><a href="credits.txt" style="color:inherit">Credits</a>. Map: OpenStreetMap, Overture, Microsoft, Google, Copernicus. People: Rocketbox, MakeHuman. Façades and footfall are illustrative.'+s[j:]
r("walk the streets, ride in traffic,","walk crowded streets whose footfall changes by place and hour, ride in traffic,")
# rooftop cabins and tanks only where there is roof under them
r("if(h>9&&s!=4&&s!=6&&n<30){const e=pts[0],m=[lerp(b.c[0],e.x,.25),lerp(b.c[1],e.y,.25)],","const onR=(x,z)=>{let q=false;for(let i=0,j=pts.length-1;i<pts.length;j=i++){const A=pts[i],B=pts[j];if(A.y>z!=B.y>z&&x<(B.x-A.x)*(z-A.y)/(B.y-A.y)+A.x)q=!q}return q};let e0=null;if(h>9&&s!=4&&s!=6&&n<30)for(const q of pts){const x=lerp(b.c[0],q.x,.3),z=lerp(b.c[1],q.y,.3);if([[2,2],[-2,2],[2,-2],[-2,-2]].every(([a,d])=>onR(x+a,z+d))){e0=q;break}}if(e0){const e=e0,m=[lerp(b.c[0],e.x,.3),lerp(b.c[1],e.y,.3)],")
r("mat(lerp(b.c[0],w.x,.5),y1,lerp(b.c[1],w.y,.5),.75,1.7,.75);tank.put(","if(!onR(lerp(b.c[0],w.x,.5),lerp(b.c[1],w.y,.5)))continue;mat(lerp(b.c[0],w.x,.5),y1,lerp(b.c[1],w.y,.5),.75,1.7,.75);tank.put(")
# road lookup is needed before the viaduct piers, which step sideways off the lanes
i=s.index("const roadG=new Map,RC=40;");j=s.index("\n",s.index("function nearSeg(",i))+1;rg=s[i:j];s=s[:i]+s[j:]
k=s.index("const conc=std(");s=s[:k]+rg+s[k:]
r("const pa=Math.atan2(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]);mat(x+2.4,y-1,z,1.9,p[i*3+1]-y-.6,1.9,pa);","const pa=Math.atan2(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]);let po=0,pb=-1e9;for(const o of[0,.8,-.8,1.6,-1.6,2.4,-2.4,3.2,-3.2]){const v=min(1.4,nearSeg(x+2.4+cos(pa)*o,z-sin(pa)*o,r=>!r[6])?.d??9)-abs(o)*.05;if(v>pb){pb=v;po=o}}const px=x+2.4+cos(pa)*po,pz=z-sin(pa)*po;mat(px,y-1,pz,1.9,p[i*3+1]-y-.6,1.9,pa);")
r("mat(x+2.4,y,z,2.3,1.5,2.3,pa)","mat(px,y,pz,2.3,1.5,2.3,pa)")
r("{const G=[];for(const w of base.water){","{const G=[];for(const[wi,w]of base.water.entries()){")
r("if(p.length>2)G.push(new THREE.ShapeGeometry(new THREE.Shape(p)))}","if(p.length>2)G.push(new THREE.ShapeGeometry(new THREE.Shape(p)).translate(0,0,base.waterY?.[wi]??0))}")
# street lights: never in a lane. Try the kerb it was given, then the other kerb, then a few steps along, else leave it out
r("for(const[x,y,z,a,k]of lampA){const s=k<4?1:.8;","for(let[x,y,z,a,k]of lampA){const hi=y-ter(x,z),up=hi>1,w=WD[k]/2+.5,ok=(X,Z)=>(nearSeg(X,Z,r=>up?r[6]||hi<6:!r[6])?.d??9)>.3;let hit=0;for(const m of[0,4,-4,8,-8]){for(const o of[0,1]){const X=x-sin(a)*2*w*o+cos(a)*m,Z=z-cos(a)*2*w*o-sin(a)*m;if(ok(X,Z)){if(m||o){x=X;z=Z;if(!up)y+=ter(X,Z)-ter(x,z);a+=o*PI}hit=1;break}}if(hit)break}if(!hit)continue;if(!up)y=ter(x,z)+.2;const s=k<4?1:.8;")
r("hour=(hour+dt/12)%24","hour=(hour+dt/300)%24")
# one road height for everything: ribbons follow the ground in short steps, vehicles read the same surface
r("for(let i=0;i<n-1;i++){const L=hypot(p[i*3+3]-p[i*3],p[i*3+5]-p[i*3+2]),v=k=>{const j=i+(k>>1),[x,z]=off(p,j,k&1?w:-w);return[x,(ground?ter(x,z):p[j*3+1])+y,z]};q.add(v(0),v(1),v(3),v(2),s/rep,(s+L)/rep);s+=L}}","for(let i=0;i<n-1;i++){const L=hypot(p[i*3+3]-p[i*3],p[i*3+5]-p[i*3+2]),A=off(p,i,-w),B=off(p,i,w),C=off(p,i+1,-w),D=off(p,i+1,w),N=ground?max(1,Math.ceil(L/8)):1,v=(P,Q,t,j)=>{const x=lerp(P[0],Q[0],t),z=lerp(P[1],Q[1],t);return[x,(ground?ter(x,z):p[j*3+1])+y,z]};for(let k=0;k<N;k++){const a=k/N,b=(k+1)/N;q.add(v(A,C,a,i),v(B,D,a,i),v(B,D,b,i+1),v(A,C,b,i+1),(s+L*a)/rep,(s+L*b)/rep)}s+=L}}\nconst roadH=k=>k<4?.34:k==4?.3:.26,onRoad=(r,t,o)=>{if(r[6])return t.y+roadH(r[2]);const w=WD[r[2]]/2,a=ter(t.x+t.dz*w,t.z-t.dx*w),b=ter(t.x-t.dz*w,t.z+t.dx*w);return lerp(a,b,clamp(o/w*.5+.5,0,1))+roadH(r[2])};")
r("z=t1.z+t1.dx*o,a=Math.atan2(t1.dx,t1.dz);\n","z=t1.z+t1.dx*o,a=Math.atan2(t1.dx,t1.dz),cy=onRoad(c.e.r,t1,c.e.rev?-o:o)-.34;if(!c.e.r[6])t1.g=(ter(x+t1.dx*1.6,z+t1.dz*1.6)-ter(x-t1.dx*1.6,z-t1.dz*1.6))/3.2;\n")
r("c.ry=a;c.y=t1.y}else{c.x+=(x-c.x)*kx;c.z+=(z-c.z)*kx;c.y+=(t1.y-c.y)*kx;","c.ry=a;c.y=cy}else{c.x+=(x-c.x)*kx;c.z+=(z-c.z)*kx;c.y+=(cy-c.y)*min(1,kx*2);")
s=s.replace("c.y+.36","c.y+.35")
r("const yy=(r[6]?lerp(p[i*3+1],p[i*3+4],t):g)+.34,","const l=Math.sqrt(l2),ux=dx/l*w,uz=dz/l*w,o=((z-pz)*dx-(x-px)*dz)/l/w,yy=(r[6]?lerp(p[i*3+1],p[i*3+4],t):lerp(ter(px+uz,pz-ux),ter(px-uz,pz+ux),o*.5+.5))+roadH(r[2]),")
# parked: stand on whatever is really there, footpath, road or ground
r("(k==2?.5:.55);PK.push({r,x:t1.x-t1.dz*w*s,z:t1.z+t1.dx*w*s,","(k==2?.75:1.05);if(inside(t1.x-t1.dz*w*s,t1.z+t1.dx*w*s))continue;PK.push({r,x:t1.x-t1.dz*w*s,z:t1.z+t1.dx*w*s,")
r("PK.length=0;PK.push(...h)}","PK.length=0;PK.push(...h);const G=new Map,P=qPave.p;for(let i=0;i<P.length;i+=18){const k=floor((P[i]+P[i+6])/40)+','+floor((P[i+2]+P[i+8])/40);(G.get(k)??G.set(k,[]).get(k)).push(i)}\n for(const q of PK){const g=ter(q.x,q.z),n=nearSeg(q.x,q.z);let y=n&&n.d<0?roadH(n.r[2]):.05;const X=floor(q.x/20),Z=floor(q.z/20);for(let a=-1;a<2&&y<.5;a++)for(let b=-1;b<2&&y<.5;b++)for(const i of G.get((X+a)+','+(Z+b))??[]){let I=0;for(const[u,v]of[[0,3],[3,6],[6,15],[15,0]]){const x1=P[i+u],z1=P[i+u+2],x2=P[i+v],z2=P[i+v+2];if(z1>q.z!=z2>q.z&&q.x<(x2-x1)*(q.z-z1)/(z2-z1)+x1)I^=1}if(I){y=.52;break}}q.y=y;q.y0=g+y;const d=1.2,sx=sin(q.a),sz=cos(q.a);q.g=Math.atan((ter(q.x+sx*d,q.z+sz*d)-ter(q.x-sx*d,q.z-sz*d))/2/d)}}")
r("mat(p.x,ter(p.x,p.z)+(p.y??.24),p.z,1,1,1,p.a);","mat(p.x,p.y0,p.z,1,1,1,p.a,-p.g);")
open('app.html','w').write(s)
