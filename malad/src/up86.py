# up86: every ordinary building on the map: real names of schools, hospitals, temples, societies and shops from the map data (extra.json, made by names.py),
# compound walls and gates of housing blocks (estimated lines), solid shutters, blank boards, steps, cable bundles, house doors, windows and drums
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("const [base,BL,RD,TR,PLC,SITE,LAND]=await Promise.all(['base.json','buildings.json','roads.json','trees.json','places.json','site.json','land.json'].map(load));","const [base,BL,RD,TR,PLC,SITE,LAND,XTR]=await Promise.all(['base.json','buildings.json','roads.json','trees.json','places.json','site.json','land.json','extra.json'].map(load));for(const q of XTR.names)if(q[7]=='shop'){const b=BL[q[5]];if(!b[6])b[6]=[];b[6].push(q[8],q[9],q[10])}")
# boards
r("""['#f3e9ef','#8e245c','#8e245c']]];""","""['#f3e9ef','#8e245c','#8e245c']],[['#e6e0d2','#5a2418','#8a6a3a'],['#3a2b26','#e8d6a6','#b9975a'],['#cfc8ba','#23324a','#23324a'],['#5b5f60','#f1eee6','#c9c4b6']],[['#1d4f91','#fff','#ffd84a'],['#f4f1e6','#1b3f7a','#b3261e'],['#7a1f24','#fff','#ffe082']],[['#fff','#0b6b8a','#c62828'],['#0d5fa3','#fff','#fff'],['#f4f7f5','#14713f','#c62828']],[['#f28c1c','#7a1410','#fff'],['#f7d774','#9c1414','#9c1414'],['#9c1c14','#ffe082','#ffe082']]];""")
r("h:[...p[0]].reduce((a,c)=>a*31+c.charCodeAt(0)|0,7)>>>0,s:-1}));","h:[...p[0]].reduce((a,c)=>a*31+c.charCodeAt(0)|0,7)>>>0,s:-1}));for(const q of XTR.names){const s=q[7]=='shop',y=BL[q[5]][2]/10-.1;SGN.push({n:q[0],x:q[1]/10,z:q[2]/10,a:q[3]/100,w:q[4]/10,y,up:0,k:s?q[10]:{school:10,hospital:11,worship:12}[q[7]]??9,ly:s?null:q[6]/100,hh:s?.74:min(1.05,q[4]/10/3.6+.25),h:[...q[0]].reduce((a,c)=>a*31+c.charCodeAt(0)|0,7)>>>0,s:-1})}")
r("const w=s.w/2,h=.74,y=s.y+2.36+s.up*3.0,","const w=s.w/2,h=s.hh??.74,y=s.ly!=null?s.y+s.ly:s.y+2.36+s.up*3.0,")
r("of=s.up?.62:.7,","of=s.ly!=null?.6:s.up?.62:.7,")
r("s.k==1){const m=Y+H/2","s.k==1||s.k==11){const m=Y+H/2")
# walls, gates, board backs
r(" for(const[x,z]of SITE.gates){const s=nearSeg(x,z);",""" for(const[,c]of XTR.walls){const col=['#cbbfa8','#c2b49c','#bfb8aa','#c9b9a3','#b4ada0','#c4b8a6'][floor(h01(c[0]*.7+c[1])*6)];seg(c[0]/10,c[1]/10,c[2]/10,c[3]/10,0,col)}
 for(const[x0,z0,a0]of XTR.gates){const x=x0/10,z=z0/10,a=a0/100,tx=cos(a),tz=-sin(a),nx=sin(a),nz=cos(a),h=h01(x*3.1+z),c=['#cbbfa8','#b9a08a','#c6c0b2','#a89c8c'][floor(h*4)],ir=['#23303c','#3d2620','#26382c','#4a4d50'][floor(h*7%1*4)];
  for(const q of[-1,1]){const X=x+tx*2.45*q,Z=z+tz*2.45*q,y=ter(X,Z);inP(wallP,X,Z,c,y-.3,.6,2.75,.6,a);inP(wallP,X,Z,'#d9d0bf',y+2.45,.74,.1,.74,a);inP(wallP,X,Z,'#8d8578',y-.25,.68,.75,.68,a);inP(wallP,X,Z,'#f0ead8',y+2.55,.2,.24,.2,a);
   const lx=X-tx*.3*q-nx*1.05,lz=Z-tz*.3*q-nz*1.05,ly=ter(lx,lz);for(const v of[.18,1.05,1.95])inP(wallP,lx,lz,ir,ly+v,.05,.06,2.05,a);for(let k=0;k<12;k++)inP(wallP,lx+nx*(k*.18-.99),lz+nz*(k*.18-.99),ir,ly+.15,.03,1.95+(k%2)*.1,.03,a)}
  if(h>.45){const X=x+tx*4-nx*1.6,Z=z+tz*4-nz*1.6,y=ter(X,Z);if(!inside(X,Z)&&!inside(X+tx,Z+tz)&&!inside(X-tx,Z-tz)){inP(wallP,X,Z,'#d5cdbb',y-.2,1.5,2.4,1.5,a);inP(wallP,X,Z,'#8f9698',y+2.2,1.9,.08,1.9,a);inP(wallP,X-tx*.76,Z-tz*.76,'#2b3238',y+1,.03,.8,.9,a);inP(wallP,X+nx*.76,Z+nz*.76,'#2b3238',y+1,.9,.8,.03,a)}}}
 for(const q of XTR.names)if(q[7]!='shop'){const a=q[3]/100,w=q[4]/10,h=min(1.05,w/3.6+.25);inP(wallP,q[1]/10+sin(a)*.53,q[2]/10+cos(a)*.53,'#4b4640',BL[q[5]][2]/10-.1+q[6]/100-.04,w+.1,h+.08,.12,a);for(const o of[-.4,.4])inP(wallP,q[1]/10+sin(a)*.25+cos(a)*w*o,q[2]/10+cos(a)*.25-sin(a)*w*o,'#5b5a55',BL[q[5]][2]/10-.1+q[6]/100+h*.5,.05,.05,.5,a);BL[q[5]].nm=1}
 for(const[x,z]of SITE.gates){const s=nearSeg(x,z);""")
r("const ok=p=>{const sx=sin(p.a),sz=cos(p.a);","const wallAt=(x,z)=>{for(const[a,b,A,B]of wg.get(floor(x/RC)+','+floor(z/RC))??[]){const X=A-a,Z=B-b,t=clamp(((x-a)*X+(z-b)*Z)/(X*X+Z*Z||1),0,1);if(hypot(a+X*t-x,b+Z*t-z)<1)return 1}return 0};const ok=p=>{const sx=sin(p.a),sz=cos(p.a);if(!p.keep&&!p.kb&&(p.k==2?[0]:[-1.5,0,1.5]).some(l=>wallAt(p.x+sx*l,p.z+sz*l)))return false;")
# parts
r(" cope:[bx('#fff',0,1,.04,1,.035,.4)]};",""" cope:[bx('#fff',0,1,.04,1,.035,.4)],
 shut:[...rep(15,i=>part(new THREE.BoxGeometry(1,1,1).rotateX(.0),'#fff',0,.035+i*.0415,.02+(i%2)*.022,.9,.036,.03)),bx('#3c4043',-.47,.34,.05,.035,.68,.12),bx('#3c4043',.47,.34,.05,.035,.68,.12),bx('#fff',0,.70,.13,.95,.085,.3),bx('#4c5052',0,.022,.07,.9,.03,.07),bx('#8f8779',0,-.012,.36,1,.065,.72),bx('#26292b',0,.13,.075,.05,.03,.05),bx('#fff',-.5,.4,.02,.07,.86,.2)],
 fasc:[bx('#fff',0,.845,.1,.97,.17,.09),bx('#6d675c',0,.935,.12,.99,.014,.13),bx('#6d675c',0,.757,.12,.99,.014,.13),bx('#5d584f',-.49,.845,.1,.012,.18,.12),bx('#5d584f',.49,.845,.1,.012,.18,.12)],
 wires:[0,1,2,3].map(k=>part(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[-.5,.0],[-.2,-.03-.022*k],[.12,-.038-.017*k],[.5,0]].map(p=>new THREE.Vector3(p[0],p[1]+.985-k*.009,.07+k*.018))),7,.0055+.002*(k%2),3),['#1b1c1e','#4a4c50','#26282b','#6a665e'][k])).concat([bx('#7c7b76',.44,.93,.05,.03,.1,.08)]),
 meter:[bx('#a9a79f',.3,.5,.07,.2,.2,.14),...[0,1,2].map(i=>bx('#e4e2da',.235+i*.065,.5,.145,.05,.13,.02)),...[0,1,2].map(i=>bx('#22262a',.235+i*.065,.52,.158,.03,.035,.006)),bx('#5b5a55',.3,.8,.04,.02,.42,.05)],
 hdoor:[bx('#6f675b',-.4,.37,.03,.03,.74,.12),bx('#6f675b',-.06,.37,.03,.03,.74,.12),bx('#6f675b',-.23,.735,.03,.37,.03,.12),bx('#8d8678',-.23,-.02,.32,.46,.1,.62),bx('#a19a8c',-.23,.03,.16,.4,.035,.3),bx('#22282b',-.12,.36,.03,.02,.03,.05)],
 hwin:[bx('#77705f',.22,.76,.1,.34,.025,.22),bx('#8b8475',.22,.41,.06,.33,.025,.16),...rep(6,i=>bx('#2f3437',.115+i*.042,.58,.07,.008,.31,.014)),bx('#2f3437',.22,.52,.07,.26,.008,.014),bx('#2f3437',.22,.65,.07,.26,.008,.014)],
 plinth:[bx('#8a8377',0,.03,.07,1,.13,.14)],
 drum:[part(new THREE.CylinderGeometry(.29,.29,.31,14),'#2a5f9e',.4,.155,.45,1/2.7,1,1),part(new THREE.CylinderGeometry(.3,.3,.012,14),'#1d4675',.4,.31,.45,1/2.7,1,1),part(new THREE.CylinderGeometry(.17,.13,.09,12),'#a8443a',.18,.045,.4,1/2.7,1,1),part(new THREE.CylinderGeometry(.13,.1,.1,12),'#d8d4c8',.07,.05,.62,1/2.7,1,1)],
 line:[bx('#8d9296',0,.7,.75,1,.004,.008),bx('#6b6f70',-.49,.35,.75,.015,.7,.03),...rep(7,i=>{const h=[.24,.16,.28,.2,.3,.15,.22][i];return bx(['#7d5f73','#d6d1c5','#4f6884','#a98a56','#8f5550','#c9c4ba','#5f7462'][i],-.4+i*.13,.698-h/2,.75+(i%2)*.012,[.11,.08,.12,.09,.1,.06,.1][i],h,.012)})],
 wtarp:[part(new THREE.BoxGeometry(.66,.014,.95).rotateX(.42).translate(0,.8,.42),'#fff'),bx('#55595b',-.3,.72,.4,.01,.014,.8),bx('#55595b',.3,.72,.4,.01,.014,.8)],
 dish:[part(new THREE.SphereGeometry(.34,12,6,0,PI*2,0,.95).rotateX(1.15).translate(0,0,0),'#b9bcb9',.2,1.12,.1,1/3.1,1/3.05,1),bx('#6f7476',.2,1.04,.05,.014,.13,.04)]};""")
r("KMX={board:2600,","KMX={shut:1900,fasc:1900,wires:2600,plinth:1800,hdoor:900,hwin:1400,drum:400,line:500,wtarp:900,meter:700,dish:300,board:2600,").__class__
r("KD={grille:85,","KD={shut:95,fasc:125,wires:80,plinth:80,hdoor:80,hwin:80,drum:70,line:80,meter:60,dish:110,grille:85,")
r("if(s==0){if(low&&h2>.45&&free)q('tin');if(!low&&h>.6)q('frame')}","if(s==0){if(low&&h2>.45&&free)q('tin');if(!low&&h>.6)q('frame');if(low){q('plinth');if(free){q('hdoor');if(h>.72)q('drum');else if(h<.2&&road>1.6)q('line')}}if(a%2==0||h>.5)q('hwin');if(low&&road<5&&(b.sd+es)%5<2)add('wires',cx,y0+min(ht-3.2,0),cz,dx,dz,nx,nz,cw,3,1)}")
r("if(free&&b.un.has(i*200+a))q('board',2+floor(fr1(h*7.3+h2*3.1)*6))}","if(free&&b.un.has(i*200+a))q('board',2+floor(fr1(h*7.3+h2*3.1)*6));if(kn==null&&road>.25&&road<30){const R=fr1(h2*7.3+h*3.1);q('shut',R<.34?20:R<.52?21:R<.66?22:R<.8?23:R<.9?24:20);if(!b.un.has(i*200+a))q('fasc',25+floor(fr1(h*11.3+sd*5)*5))}if(road<7&&(b.sd+es)%5<3)q('wires');if(h2<.14&&free)q('meter')}")
r("else{q('chajja');q('frame');","else{q('chajja');q('frame');if(low&&road<6&&(b.sd+es)%5<2)q('wires');if(h>.42&&h<.47&&!b.nm)q('wtarp',2+floor(h2*6));if(f==nf-1&&h>.5&&h<.56)q('dish');")
r("if(c>=2){const a=c==9?","if(c>=20){const a=KTC[c-20];C3[q*3]=a.r;C3[q*3+1]=a.g;C3[q*3+2]=a.b}else if(c>=2){const a=c==9?")
r("const AWC=['#8c2f2a',","const KTC=['#9b9d9c','#4a6480','#805640','#a39d8a','#4e6b5c','#b9b2a2','#7f8b94','#9a7f62','#8f9a86','#c4bba6'].map(c=>new THREE.Color(c)),AWC=['#8c2f2a',")
r("if(low&&h2>.45&&free)q('tin')","if(low&&h2>.45&&free&&!b.nm)q('tin')")
# accents: weathered paint, not toy colours
r("k<6.5?vec3(.26,.25,.22):vec3(.60,.53,.42);}","k<6.5?vec3(.26,.25,.22):vec3(.60,.53,.42);}vec3 accw(float sd){vec3 c=acc(sd);return mix(vec3(dot(c,vec3(.3,.59,.11))*1.15),c,.62);}")
r("vec3 AC=acc(sd);","vec3 AC=accw(sd);")
r("[.60,.53,.42]].map(c=>new THREE.Color(...c))","[.60,.53,.42]].map(c=>{const m=(c[0]*.3+c[1]*.59+c[2]*.11)*1.15;return new THREE.Color(...c.map(v=>lerp(m,v,.62)))})")
open(f,'w').write(t)
