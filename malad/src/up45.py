# up45: Oberoi Mall modelled from photographs; Highway metro stations clear of the road; flyover exits: no wall across the mouth, level until the lanes part, same tar as the Highway
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]);t=t.replace(a,b)
# --- mall shell replaces three stand-in blocks
r("const MALL=new Set([9168,","const OBM=[18640,13960,19920,13800,20190,13850,20240,14320,20120,14470,18690,14800];if(BL[27994][4]!=null||1){BL[27994][5]=OBM.slice();for(const i of[28002,28023,44401,44402])BL[i][5]=[-36300,-20900,-36298,-20900,-36298,-20898]}\nconst MALL=new Set([9168,")
r("const LMK=new Set;{","const LMK=new Set([27994]);{")
# --- slip roads carry the Highway's tar
r("DARK=r=>r[2]==0||r[4]=='Link Road',","HWN=new Set(RD.filter(r=>r[2]==0).flatMap(r=>[r[0],r[1]])),DARK=r=>r[2]==0||r[4]=='Link Road'||r[3]&&r[2]<4&&(!r[4]||r[6])&&HWN.has(r[0])!=HWN.has(r[1]),")
# --- ramps stay down for the first metres where another lane leaves beside them
r("for(const r of RD)if(!r[6]&&r[2]<8){gnd.add(r[0]);gnd.add(r[1])}","const gd=new Map;for(const r of RD)if(!r[6]&&r[2]<8)for(const q of[r[0],r[1]]){gnd.add(q);if(r[2]<4)gd.set(q,(gd.get(q)||0)+1)}")
r("{v.y=v.g;v.j=0;H.push(N[k])}","{v.y=v.g;v.j=gd.get(+k)>1?-24:0;H.push(N[k])}")
r("v.y=max(v.g,min(v.y,v.g+.075*v.j))","v.y=max(v.g,min(v.y,v.g+.075*max(0,v.j)))")
# --- side walls: drawn once every road is known, left out where they would cross another lane at the same level
a="if(max(ga,gb)>.5)qDeck.add([A[0],y-(ga<3.2?ga+.6:1.1),A[1]],[B[0],Y-(gb<3.2?gb+.6:1.1),B[1]],[B[0],Y+1.2,B[1]],[A[0],y+1.2,A[1]])"
r(a,"if(max(ga,gb)>.5)WALLS.push([r,A,B,y,Y,ga,gb])")
r("const nodes=[],lampA=[],piers=[];","const nodes=[],lampA=[],piers=[],WALLS=[];")
r("for(const[x,g,z,y,a,w,big]of piers){if(big)","for(const[r,A,B,y,Y,ga,gb]of WALLS){const on=(P,y)=>{const c=nearSeg(P[0],P[1],q=>q!==r&&q[2]<5);return c&&c.d<-.5&&abs(c.y-y)<1.7},M=[(A[0]+B[0])/2,(A[1]+B[1])/2],cut=on(A,y)||on(B,Y)||on(M,(y+Y)/2),h=cut?.05:1.2;qDeck.add([A[0],y-(ga<3.2?ga+.6:1.1),A[1]],[B[0],Y-(gb<3.2?gb+.6:1.1),B[1]],[B[0],Y+h,B[1]],[A[0],y+h,A[1]])}\nfor(const[x,g,z,y,a,w,big]of piers){if(big)")
# --- Highway stations: the concourse clears whatever carriageway passes beneath by about 5.5 m; both tracks share one deck
r("   if(S.length){const E=","   if(q[0][0]>1000)for(let i=0;i<q.length;i++)if([[1743,1923],[1705,768],[1732,-67],[1961,-1267]].some(s=>hypot(s[0]-q[i][0],s[1]-q[i][1])<100)){let m=ter(q[i][0],q[i][1]);for(let o=-9;o<14;o+=3){const c=nearSeg(q[i][0]+o,q[i][1],r=>r[2]<6);if(c&&c.d<1)m=max(m,c.y)}S.push([sl[i],m+12.9])}\n   if(S.length){const E=")
r("  ribbon(qMetro,p,2.35,0,3);","  for(const G of GIRD)if(hypot(G[27]-q[9][0],G[29]-q[9][1])<60||hypot(G.at(-30)-q[9][0],G.at(-28)-q[9][1])<60){for(let i=0;i<q.length;i++){let b=1e9,y=0;for(let k=0;k<G.length-3;k+=3){const ax=G[k],az=G[k+2],dx=G[k+3]-ax,dz=G[k+5]-az,u=clamp(((q[i][0]-ax)*dx+(q[i][1]-az)*dz)/(dx*dx+dz*dz||1),0,1),d=hypot(ax+dx*u-q[i][0],az+dz*u-q[i][1]);if(d<b){b=d;y=lerp(G[k+1],G[k+4],u)}}if(b<9)p[i*3+1]=y}break}\n  ribbon(qMetro,p,1.5,.06,3);")

# --- open paved forecourt: no compound wall, street trees or stray shop boards in front of the mall
r("const OBM=[","{const f=(x,z)=>x>1840&&x<2032&&z>1352&&z<1500;SITE.walls=SITE.walls.filter(w=>{const c=w[1];let n=0;for(let i=0;i<c.length;i+=2)if(f(c[i]/10,c[i+1]/10))n++;return n<c.length/6});SITE.gates=SITE.gates.filter(g=>!f(g[0]/10,g[1]/10));for(let i=TR.length-1;i>=0;i--)if(f(TR[i][0]/10,TR[i][1]/10)&&TR[i][1]<14000)TR.splice(i,1);for(const p of PLC)if(p[4]&&f(p[4][0]/10,p[4][1]/10))p[4]=0}\nconst OBM=[")
r("if(inside(X,Z)||nearSeg(X,Z,q=>q[2]<7)?.d<.9)continue;TR.push(","if(inside(X,Z)||X>1866&&X<2015&&Z>1346&&Z<1400||nearSeg(X,Z,q=>q[2]<7)?.d<.9)continue;TR.push(")
# --- station columns run from the ground to the concourse; where a lane is in the way, a pair of legs stands either side of it
r("mat(P.x+cos(a)*2.4,P.y-12,P.z-sin(a)*2.4,2.5,5.6,3.6,a);kit.put('#d2d5d6')","const X=P.x+cos(a)*2.4,Z=P.z-sin(a)*2.4,ex=cos(a),ez=-sin(a),T0=P.y-6.6,fr=o=>(nearSeg(X+ex*o,Z+ez*o,r=>r[2]<7)?.d??9)>1.3,leg=o=>{const x=X+ex*o,z=Z+ez*o,g=ter(x,z)-1;mat(x,g,z,1.8,T0-g,2.2,a);kit.put('#c3c8ca')};let q=[0,1.5,-1.5,3,-3,4.5,-4.5].find(fr);if(q!=null)leg(q);else{let A=0,B=0;for(let o=5;o<26&&!A;o+=.7)if(fr(o))A=o;for(let o=5;o<26&&!B;o+=.7)if(fr(-o))B=-o;if(A&&B){leg(A);leg(B);mat(X+ex*(A+B)/2,T0-1.5,Z+ez*(A+B)/2,A-B+1.8,1.6,2.2,a);kit.put('#c3c8ca')}}")
# --- Oberoi Mall
mall=r"""
 /* ---- Oberoi Mall: green glass front to Vaidya Marg, white hoarding wall to the Highway, plain white back ---- */
 {const y=ter(1925,1385),P=[];for(let i=0;i<OBM.length;i+=2)P.push([OBM[i]/10,OBM[i+1]/10]);const G=frame(0,0,1,0,y),H=20.6,WH='#e6e6e0',GL='#a8cbc5',ST='#a9afb1',DK='#43484b',fr=(a,b)=>[frame(P[a][0],P[a][1],P[b][0]-P[a][0],P[b][1]-P[a][1],y),hypot(P[b][0]-P[a][0],P[b][1]-P[a][1])];
  G.slab('plain',WH,P,-3,H-.4);G.slab('plain','#bdbcb4',P.map(p=>[p[0]+(1940-p[0])*.012,p[1]+(1430-p[1])*.03]),H-.4,H-.2);
  const[F,L]=fr(1,0),bay=(a,b,w,h=H)=>{F.B('plain','#7fa39d',a,b,5.1,h-.1,-1,w-.12);F.Q(()=>w,a,b,5.1,h,max(1,Math.round((b-a)/1.9)),'gl',GL);for(let v=5.1;v<h+.1;v+=(h-5.1)/8)F.B('metal',ST,a-.1,b+.1,v-.06,v+.06,w,w+.22);for(let u=a;u<b+.1;u+=(b-a)/Math.round((b-a)/1.9))F.B('metal','#93a9a6',u-.02,u+.02,5.1,h,w,w+.05);F.B('plain',GL,a,a+.12,5.1,h,-1,w);F.B('plain',GL,b-.12,b,5.1,h,-1,w)},
   shop=(a,b,w)=>{F.B('plain','#5c6163',a,b,4.5,5.1,-1,w);for(let u=a;u<b-1;u+=5.6){const e=min(b,u+5.4);F.Q(()=>w-.5,u,e,.45,4.5,3,'gl','#c9d6d2');F.B('metal','#8c9294',e,min(b,e+.2),0,4.6,-1,w);const g=new THREE.BoxGeometry(e-u-.5,.09,2.1).rotateX(.2).translate((u+e)/2,5,w+1.05);F.G('metal','#c3c8ca',g)}F.B('stone','#8b8f90',a,b,-2,.45,-1,w)},
   mast=u=>{for(const d of[-.9,.9])for(const w of[1.2,2.7])rod(F,[u+d,0,w],[u+d,H+1.2,w],.13,'#8f989c');for(let v=1;v<H;v+=2.6){rod(F,[u-.9,v,2.7],[u+.9,v+1.3,2.7],.07,'#8f989c');rod(F,[u+.9,v+1.3,2.7],[u-.9,v+2.6,2.7],.07,'#8f989c');rod(F,[u-.9,v,1.2],[u-.9,v+1.3,2.7],.06,'#8f989c');rod(F,[u+.9,v,1.2],[u+.9,v+1.3,2.7],.06,'#8f989c')}};
  bay(0,29,1.4);shop(0,29,1.2);mast(31.5);bay(34,62,1.4,H+.6);shop(34,62,1.2);bay(85,107,1.4);shop(85,107,1.2);mast(109.5);bay(112,L,1.4);shop(112,L,1.2);F.B('plain','#737a7d',29,34,0,H-1,-1,.3);F.B('plain','#737a7d',107,112,0,H-1,-1,.3);
  // recessed middle: grey panels, name on the parapet, big dark door wall under the canopy
  F.B('plain','#b5babb',62,85,0,H+.8,-3,-.4);F.B('plain','#e9eae6',63.5,83.5,H-1.2,H+2.6,-1,.6);
  sign(F,64,83,H-.9,H+2.3,.72,'#e9eae6',(g,x,y0,w,h,T)=>{g.strokeStyle='#c0532f';g.lineWidth=h*.05;g.beginPath();g.moveTo(x+w*.06,y0+h*.3);g.quadraticCurveTo(x+w*.1,y0+h*.1,x+w*.17,y0+h*.35);g.quadraticCurveTo(x+w*.12,y0+h*.3,x+w*.13,y0+h*.6);g.stroke();T('oberoi mall',.57,.55,.62,'#55595b','400')},false);
  sign(F,66,81,10.5,16.5,-.25,'#3d5c5a',(g,x,y0,w,h,T)=>T('ओबेरॉय मॉल',.5,.5,.3,'#f4f4ef','600'),false);F.B('plain','#2a2f33',64,83,0,8.4,-.5,.1);F.A('door',67,80,.2,4.3,.2,3);sign(F,65,72,4.8,8,.24,'#20252a',['FOSSIL','#d9a441',.4]);F.B('stone','#8d9294',61.6,63.2,0,9.4,-1,1.6);F.B('stone','#8d9294',83.8,85.4,0,9.4,-1,1.6);
  // steel and glass canopy lifting toward the street, hung from two leaning masts
  {const n=8,A=-.15,cv=w=>9.2+w*.151;F.G('gl','#cfe0dc',new THREE.BoxGeometry(24,.05,21).rotateX(A).translate(73.5,cv(11)+.2,11));for(let i=0;i<=n;i++){const u=61.5+i*3;rod(F,[u,cv(.4),.4],[u,cv(21.5),21.5],.13,'#aeb5b8')}for(let w=.6;w<22;w+=3)rod(F,[61.5,cv(w)-.18,w],[85.5,cv(w)-.18,w],.09,'#aeb5b8');for(const s of[-1,1]){const u=73.5+s*8;rod(F,[u+s*3.4,0,17.5],[u-s*1.2,19.5,8.5],.36,'#b4babd');rod(F,[u-s*1.2,19.4,8.5],[u-s*4,cv(20),20],.05,'#8f989c');rod(F,[u-s*1.2,19.4,8.5],[u+s*3.6,cv(20),20],.05,'#8f989c')}for(let u=64;u<84;u+=3.6)F.B('metal','#c9cdcf',u,u+.7,0,1.15,7,9.2)}
  sign(F,2,9,14.4,18.8,1.75,'#1f3f73',['GAP','#f3f3ee',.6,'500']);F.A('a1',2,9,7,13.6,1.75);F.A('b0',12,26,7.5,18.6,1.75);
  sign(F,36,44,17,20.4,1.75,'#6e5d50',['lifestyle','#f1ece3',.44,'500']);sign(F,36,43,12.2,16,1.75,'#d6241f',['UNIQLO','#fff',.36]);F.A('a3',36.5,43.5,6.4,11.6,1.75);F.A('a0',47,53.5,9,17.6,1.75);sign(F,47,53,6,8.4,1.75,'#f4f3ef',['ZARA','#161616',.62,'500']);
  sign(F,87,96,10.6,20.2,1.75,'#23272b',(g,x,y0,w,h,T)=>{T('PVR',.5,.13,.15,'#ece7da','500');T('ICON',.5,.31,.13,'#ece7da','400');T('P[XL]',.5,.58,.18,'#e8b43a');T('PLAYHOUSE',.5,.83,.1,'#df5b68')});F.A('b0',98.5,105.5,7,18.8,1.75);F.A('a1',114,125,9.5,19,1.75);sign(F,113.5,118,5.6,7.4,1.75,'#1d1f22',['croma','#2fd0b8',.6]);
  sign(F,87,92,3.6,4.5,1.45,'#15181b',['ethos','#e9e4d8',.6]);sign(F,98,104,3.6,4.5,1.45,'#6d1f4d',['CARATLANE','#f3e4ec',.5]);
  for(let u=3;u<L;u+=3.1){if(u>60&&u<87)continue;const p=F.at(u,0,5.2);G.G('stone','#9d9b93',new THREE.CylinderGeometry(.62,.4,.5,14).translate(p.x,p.y-y+.3,p.z));bush(F,u,.75,5.2)}
  // Highway side: glass fin at the corner, white wall of hoardings on a dark stone base
  const[W,Lw]=fr(0,5);W.B('plain',WH,2.6,Lw,5.2,H+.5,-1,.35);W.B('stone',DK,2.6,Lw,-3,5.6,-1,.6);W.Q(()=>.6,0,2.8,3,H+1,2,'gl',GL);for(let v=3;v<H+1;v+=2)W.B('metal',ST,-.3,2.9,v-.06,v+.06,-.2,.85);
  sign(W,3.6,14,17,19.9,.5,WH,(g,x,y0,w,h,T)=>{g.strokeStyle='#c0532f';g.lineWidth=h*.05;g.beginPath();g.moveTo(x+w*.03,y0+h*.2);g.quadraticCurveTo(x+w*.1,y0+h*.05,x+w*.16,y0+h*.4);g.stroke();T('oberoi mall',.55,.5,.5,'#55595b','400');T('FUN · FOOD · FASHION · FILMS',.55,.86,.13,'#77797a','500')},false);
  sign(W,4.5,12.6,7,16.4,.55,'#35221f',(g,x,y0,w,h,T)=>{for(const[a,b]of[[.2,.13],[.8,.13],[.25,.88],[.76,.88]]){g.fillStyle='#d9a06a';g.beginPath();g.arc(x+w*a,y0+h*b,w*.15,0,7);g.fill();g.fillStyle='#6f8a35';g.beginPath();g.arc(x+w*a,y0+h*b,w*.08,0,7);g.fill()}T('oberoi mall',.5,.34,.07,'#f1e6da','400');T('Unlock New Flavours',.5,.45,.06,'#fff');T('KITCHEN GARDEN',.5,.6,.04,'#e9d6c6','500')});
  W.A('b3',15.5,33,10.4,21.4,.6);sign(W,15.5,33,6.2,10,.55,'#2c7f69',['ओबेरॉय मॉल','#f5f7f2',.5,'500'],false);sign(W,37,41.4,14.6,18.8,.55,'#d6241f',['UNIQLO','#fff',.34]);W.A('b0',37.2,41.2,8.6,13.4,.55);
  sign(W,45,63,9.8,19.6,.6,'#eceae6',(g,x,y0,w,h,T)=>{T('ENDLESS CHOICES.',.62,.16,.07,'#5a5a60','500');T('ENDLESS',.62,.31,.17,'#c93752');T('EXPERIENCES.',.62,.45,.07,'#5a5a60','500');for(let i=0;i<15;i++){g.fillStyle=['#b33','#27508a','#444','#c8932f'][i%4];g.fillRect(x+w*(.36+i%5*.12),y0+h*(.58+(i/5|0)*.12),w*.05,h*.04)}});
  sign(W,37,53,5.9,7.9,.75,'#e3e3dc',['MARKS & SPENCER','#33373a',.5,'500']);W.A('a3',68,74.5,8,20,.55);W.A('a1',76.5,82.5,9,20,.55);for(let u=4;u<Lw;u+=1.1)bush(W,u,.7,3.6);W.B('stone','#8d8d86',3,Lw,-2,.5,2.9,4.3);
  // back and far side: plain white, dark louvre strips, long window band, open concrete stair
  const[S,Ls]=fr(5,4),[X,Lx]=fr(4,3),[Y,Ly]=fr(3,2),[Z,Lz]=fr(2,1);S.B('metal','#4a5053',8,96,5.4,6.8,-.1,.25);S.B('plain','#cfcfc8',6,98,6.8,7.3,-.1,1.6);for(const u of[24,58,101,126]){S.B('metal','#3e4447',u,u+2.6,8,H-1.5,-.1,.3);for(let v=8.4;v<H-1.6;v+=.55)S.B('metal','#6b7275',u,u+2.6,v,v+.1,.2,.42)}
  S.B('plain','#b9b8b0',104,121,-2,H-2.6,0,.5);for(let k=0;k<4;k++){S.B('plain','#c9c8c0',105,120,3.9+k*4,4.25+k*4,.4,4.2);const g=new THREE.BoxGeometry(13.4,.3,1.7).rotateZ(k%2?.3:-.3).translate(112.5,2+k*4,k%2?1.5:3.2);S.G('plain','#bfbeb6',g);S.B('metal','#8c9294',105,120,5.2+k*4,5.3+k*4,4.1,4.2)}for(const u of[105,119.5])S.B('plain','#bfbeb6',u,u+.5,-2,17,3.8,4.3);
  S.B('plain','#33383b',4,20,0,4.4,-.1,.3);S.B('metal','#a6abad',Ls-24,Ls-8,0,4.6,-.1,.3);
  for(const[Q,n]of[[Y,Ly],[Z,Lz]]){for(let u=5;u<n-6;u+=10){rod(Q,[u,1,.15],[u+7,H-2,.15],.05,'#9fcabb');rod(Q,[u+7,1,.15],[u,H-2,.15],.05,'#9fcabb')}Q.B('metal','#3e4447',n*.7,n*.7+2.4,6,H-1.5,-.1,.3)}
  for(let i=0;i<46;i++){const x=1885+R()*115,z=1405+R()*48,q=rr(1.8,5);if(z>1476-(x-1869)*.23)continue;G.B('metal',pick(['#c2c6c5','#a9afb0','#d2d1ca']),x,x+q,H-.3,H+rr(1,2.6),z,z+q*.7)}
  G.B('plain','#d5d4cc',1905,1935,H-.3,H+4,1412,1430);G.B('plain','#d5d4cc',1962,1980,H-.3,H+3.4,1404,1420)}
"""
r("\n const E_=(x,z,y=ter(x,z))=>frame(x,z,0,-1,y)",mall+" const E_=(x,z,y=ter(x,z))=>frame(x,z,0,-1,y)")
r("BIG=[['Inorbit Mall',","BIG=[['Oberoi Mall',1925,1370,'mall',90],['Inorbit Mall',");r("['Infiniti Mall',-855,172,42]","['Infiniti Mall',-855,172,42],['Oberoi Mall',1930,1400,32]")
open(f,'w').write(t)
