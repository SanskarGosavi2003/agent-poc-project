# up59: inside the Priti Apartment gate, and the shoe shop front beside it.
# Seen through the gate (three views): stained pink block on the left, scalloped compound wall with planting, banyan, royal palm, banana, ashoka tree, parked cars, wing on stilts, cream block and grey block at the end.
# Overhead picture and outlines give the plan. Estimated: number of floors above what is in view, back faces, the yard behind the wing, the exact car models.
f='app.html';t=open(f).read()
import re
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
r("if(s<.08||inCut(x,z)||","if(s<.08||inCut(x,z)||x>1061&&x<1118&&z<-314.5&&z>-326||")
m=re.search(r"\[20802,\{[^}]*\}\],",t);t=t.replace(m[0],'',1)
i=t.index("  strip(1110.4,-298.2,1110.4,-310,");t=t[:i]+t[t.index("\n",i)+1:]
r("BL[20797][5]=go.slice();BL[40460]","BL[20797][5]=go.slice();BL[20802][5]=go.slice();BL[20799][5]=go.slice();BL[22119][1]=145;for(let i=TR.length-1;i>=0;i--){const x=TR[i][0]/10,z=TR[i][1]/10;if(x>1060&&x<1112.5&&z<-309&&z>-329)TR.splice(i,1)}BL[40460]")
r("const PK=[];{const e=RD","const PK=[];{const e=RD.find(q=>q[4]=='Khandwala Road');for(const[x,z,a,c,v]of[[1102.2,-318.9,-1.32,'#15171a','tucson'],[1096.4,-321.2,-1.36,'#1a1a1d','tucson'],[1088,-323.2,-1.36,'#9fb0b8','swift'],[1082,-318.6,-1.5,'#d9dcde','swift']])PK.push({r:e,keep:1,x,z,k:0,vk:v,y:.06+.45*Math.min(1,Math.max(0,(x-1097.3)/4.5)),a,c:new THREE.Color(c).toArray()})}{const e=RD")
r("p.V=vpick(p.k);","p.V=p.vk?VM[p.vk]:vpick(p.k);")
row=r"""
 // ---- stained seven-storey block along the south of the drive, compound wall, planting and the drive itself
 rowKit({U:1,a:[1109.3,-310.6],b:[1071.6,-313.1],K:104,walls:[[0,37.7],[3.2,37,4.3]],V:{g:[6,630,100]}},({palm,banana,roots,limb,wire,litter,solid,F,u,v,B,pic,lay,layS,box,rect,wall,shut,tx,win,cage,roof,body,pipe,bush,rod,jali,fold,rail,sack,g,q,qr,T})=>{
  const sh=(Q,a,b,c,s,col,h=2)=>bush(Q,a,b,c,s,col,h);pic('g');const N=7,H=3,gy=(a,w)=>{const p=F.at(a,0,w);return ter(p.x,p.z)-p.y};solid('conc','#b9a79f',0,37.7,-.5,21,-11.5,-.03);solid('conc','#8d8a84',-.3,38,21,21.9,-11.8,.2);
  // one floor painted, hung seven times: grey pilasters, pink panels, grilled windows, damp
  wall('#b79a94',0,3770,20,320,1.35);for(let k=0;k<7;k++){const x=k*539;wall('#aeaca6',x,x+62,20,320,1.42);wall('#c0b8b2',x+62,x+150,20,320,1.4);win(x+170,x+330,70,205,3,'#57524c');rect(['#6d5a5a','#8a8476','#5a6672','#7a6a4a'][k%4],x+176,x+226,74,200);win(x+392,x+500,78,205,2,'#57524c');wall('#8f8a83',x+160,x+510,300,320,1.4);rect('#4a4641',x+345,x+352,20,320)}
  const fl=[];for(let i=0;i<N-1;i++)fl.push(i*H);for(const h of fl)lay(0,3770,20,320,.02,0,h-.1);
  wall('#a9a39c',0,3770,322,632,1.42);for(let k=0;k<7;k++){const x=k*539;win(x+190,x+300,390,500,2,'#4a4641');win(x+400,x+480,390,500,1,'#4a4641')}lay(0,3770,322,632,.02);
  for(const[i,h]of fl.entries())for(let k=0;k<7;k++){const x=k*539,s=(i*3+k)%4,y=h*100-10;cage(x+160,x+340,58-y,218-y,s==1?.95:.6,'#4a453f',8,4);if(s!=2)cage(x+384,x+508,66-y,214-y,.45,'#4a453f',5,4);B('metal',s%2?'#7f7a72':'#6a625a',x+150,x+350,48-y,54-y,0,.95);if(s==0)B('plain','#cfccc4',x+230,x+300,222-y,268-y,.05,.42);if(s==3)for(let q0=0;q0<4;q0++)B('plain',['#8d3a3f','#c9c1b2','#3f5a78','#b98a3a'][q0],x+392+q0*28,x+414+q0*28,150-y,206-y,.5,.52)}
  for(let k=0;k<7;k++)pipe(k*539+72,-1500,620,.14,k%2?'#8a8883':'#a5a29b');
  // compound wall with rounded scallops, plants spilling over it
  const wz=a=>4.1+a*.035;for(let k=0;k<22;k++){const a=3.2+k*1.55,w=wz(a),y=gy(a,w);F.B('old','#a09a90',a,a+1.55,y-.3,y+1.25,w-.1,w+.1);const s=new THREE.Shape;s.absarc(0,0,.72,0,PI);F.G('old','#a8a298',new THREE.ExtrudeGeometry(s,{depth:.18,bevelEnabled:false,curveSegments:12}).scale(1,.8,1).translate(a+.775,y+1.25,w-.09));F.B('old','#8f8a81',a-.12,a+.12,y-.3,y+1.4,w-.15,w+.16)}
  for(let i=0;i<110;i++){const a=5+qr(0,31),w=qr(1.2,4.4),y=qr(.7,2.1)+(a>12&&a<26?.5:0);sh(F,a,y+.25,w,qr(.35,.62),['#cdd6cc','#b0bdb2','#dbe2d6','#a3b0a4'][i%4])}for(let i=0;i<14;i++)sh(F,7+i*1.9,.75,wz(7+i*1.9)+.35,.42,i%2?'#b0bdb2':'#c6cfc4');
  banana(14.5,2.6,3.6);banana(16.4,3.2,3);banana(19.8,2.2,3.4);
  for(const[a,w,h]of[[22.5,2.4,4.5],[28,2.8,5.5],[11,1.8,4.2]]){limb([[a,0,w],[a+.2,h*.5,w+.1],[a-.1,h,w]],.09,.04);for(let i=0;i<7;i++)sh(F,a+Math.cos(i*2.4)*.9,h-.3+Math.sin(i*3)*.7,w+Math.sin(i*2.4)*.9,.75,i%2?'#cdd6cc':'#b0bdb2')}
  // banyan behind the cabin: several trunks, spreading limbs, a curtain of roots
  {const X=2.6,W=4.6;for(let i=0;i<6;i++){const A=i*1.05,d=.32+.12*(i%2);limb([[X+Math.cos(A)*d*1.3,-.1,W+Math.sin(A)*d*1.3],[X+Math.cos(A+.5)*d*.7,2.2,W+Math.sin(A+.5)*d*.7],[X+Math.cos(A+1)*d,4.6,W+Math.sin(A+1)*d]],.21,.15,'#7a6d5e')}
   for(const[a,b,c]of[[-2.6,8,2.6],[3.4,8.4,1.4],[-.6,9.6,-1.2],[1.6,8.6,4],[4.4,7.2,3.2],[-3.6,7.2,.2]]){limb([[X,4.2,W],[X+a*.45,(4.6+b)/2+.2,W+c*.45],[X+a,b,W+c]],.18,.06,'#857867');for(let i=0;i<5;i++)sh(F,X+a+Math.cos(i*2.4)*1.1,b+.4+Math.sin(i*2.1)*.6,W+c+Math.sin(i*2.4)*1.1,1.05,i%2?'#d3dcd0':'#b8c4b8');roots(X+a*.6,W+c*.6,(4.8+b)/2,.9,16)}roots(X,W,4.4,.8,22)}
  palm(3.6,7,7.6,.2,2.7);palm(45,10.5,9.5,.16,3,.8);palm(48,9,11,.17,3.1,-.6);palm(43,6,8.6,.16,2.8,.5);
  // ashoka tree at the far corner: tall narrow column of leaves
  {const X=26.6,W=11.3;limb([[X,-.1,W],[X+.05,5,W],[X,11.2,W]],.14,.04);for(let i=0;i<46;i++){const y=1.6+i*.21,A=i*2.4,d=.62*(1-i/52);sh(F,X+Math.cos(A)*d,y,W+Math.sin(A)*d,.4*(1.15-i/70),i%3?'#aab8aa':'#c0cbbd',3)}}
  // concrete drive, patched and wet in places, laid on the real ground
  const up=a=>.085+.45*(1-min(1,max(0,(a-7.5)/4.5)));{const G=new THREE.PlaneGeometry(47.5,1,96,10).rotateX(-PI/2),p=G.attributes.position;for(let i=0;i<p.count;i++){const a=p.getX(i)+15.75,w=lerp(a<-3.2?-.2:4.5+max(0,a)*.035,a<-6?12.9:14.6,p.getZ(i)+.5);p.setXYZ(i,a,gy(a,w)+up(a),w)}G.computeVertexNormals();F.G('pave','#a19d94',G)}
  for(const[a,w,L,D]of[[5.5,8.4,2.6,1.1],[8.4,9.2,1.7,.7],[13,10.5,2.2,.8]]){const G=new THREE.CircleGeometry(1,22).rotateX(-PI/2),p=G.attributes.position;for(let i=1;i<p.count;i++){const q1=(i-1)/22*PI*2,k=1+.18*Math.sin(q1*2+a)+.1*Math.sin(q1*3+w);const X=a+p.getX(i)*k*L/2,Z=w+p.getZ(i)*k*D/2;p.setXYZ(i,X,gy(X,Z)+up(X)+.03,Z)}p.setXYZ(0,a,gy(a,w)+up(a)+.03,w);F.G('gl','#4a4844',G)}
  for(let i=0;i<260;i++){const a=qr(0,36),w=qr(4.8,8.5),s=qr(.03,.07);F.G('plain',['#75624c','#5e4c3c','#85775a'][i%3],new THREE.PlaneGeometry(s*1.8,s).rotateX(-PI/2+qr(-.3,.3)).rotateY(qr(0,6)).translate(a,gy(a,w)+up(a)+.02,w))}
 });
 // ---- wing on stilts along the north of the drive: maroon bands, sheet-roofed grilled balconies
 rowKit({U:1,a:[1090.6,-327.2],b:[1105,-326],K:126,walls:[[0,14.4]],V:{m:[6,630,100]}},({solid,F,u,v,B,pic,lay,rect,wall,win,cage,roof,pipe,jali,g,q,qr})=>{
  pic('m');const MR='#7a4d43';solid('conc','#8d6a5e',0,14.4,2.9,9.5,-11.5,-.03);solid('plain','#2a2623',.2,14.2,0,2.9,-11.4,-4.2);for(let i=0;i<5;i++)for(const w of[0,-3.8])solid('conc','#a58f7c',i*3.5,i*3.5+.4,-.4,2.9,w-.4,w);solid('conc','#a58f7c',0,14.4,2.6,2.95,-4,.02);
  for(const y of[340,20])0;wall('#a07a68',0,1440,20,340,1.4);wall(MR,0,1440,250,340,1.4);wall(MR,0,1440,20,40,1.3);for(let k=0;k<4;k++){const x=k*360;win(x+60,x+230,70,235,3,'#4a3a34');jali(x+268,x+318,60,250,'#a5614c')}lay(0,1440,20,340,.02);lay(0,1440,20,340,.02,0,3.2);
  for(const h of[0,3.2])for(let k=0;k<4;k++){const x=k*360,y=h*100;cage(x+40,x+250,60-y,330-y,1,'#3f3632',9,6);B('conc',MR,x+36,x+254,262-y,336-y,.92,1.02);B('conc','#8d6a5e',x+36,x+254,332-y,342-y,0,1.02);roof(x+20,x+270,34-y,62-y,0,1.25,'#8f7a6d',.025);for(let c=0;c<4;c++)B('plain',['#b9b2a6','#8a3f44','#4a6078','#c9a95a'][(c+k)%4],x+60+c*46,x+92+c*46,120-y,190-y,.86,.88)}
  roof(-20,1460,-322,-262,-3,1.3,'#8a5a4c',.03);for(const x of[345,705,1065])pipe(x,-290,620,.12,'#a5a29b')
 });
 // ---- cream block closing the drive: stained grey balcony bands, tiled roof in two ridges
 rowKit({U:1,a:[1083.4,-324.3],b:[1084.3,-340.9],K:126,walls:[[0,16.6]],V:{c:[6,630,60]}},({solid,F,u,v,B,pic,lay,rect,wall,win,cage,pipe,g,q,qr})=>{
  pic('c');solid('plain','#c3a07e',0,16.6,-.4,8.8,-20.6,-.03);const L=996;wall('#c7a27d',240,240+L,100,632,.75);for(const y of[120,300]){wall('#8f8c84',240,240+L,y,y+74,1.42);rect('#4a3c30',240,240+L,y+74,y+82)}for(let k=0;k<4;k++){const x=262+k*250;for(const y of[214,392]){win(x+20,x+110,y,y+66,2,'#6a5646');rect('#5a4636',x+140,x+190,y-6,y+76)}win(x+30,x+100,520,580,2,'#6a5646')}lay(240,240+L,100,632,.02);
  for(const y of[120,300])B('conc','#8f8c84',240,240+L,y,y+74,.02,.85);
  for(const[a,b]of[[-.3,8.2],[8.4,16.9]])for(const s of[-1,1]){const m=(a+b)/2,G=new THREE.PlaneGeometry(21.6,hypot((b-a)/2,2.3),86,1),p=G.attributes.position;for(let i=0;i<p.count;i++){const k=p.getY(i)>0?1:0,x=p.getX(i);p.setXYZ(i,k?m:(s<0?a:b),8.8+k*2.3+.03*Math.sin(x*26),-10.3+(s<0?x:-x))}G.computeVertexNormals();F.G('old','#8a5b4a',G)}
 });
 // ---- shoe shop building facing the lane: pink centre strip, crossed panels, grilled windows (oblique view, straightened by eye)
 rowKit({a:[1110.4,-298.3],b:[1110.4,-310.2],road:1117.5,K:126,up:.44,walls:[[0,11.9]],V:{n:[-304.3,630,100]}},({solid,F,u,v,B,pic,lay,layS,box,rect,wall,tx,win,cage,roof,pipe,bush,sack,shift,wire,litter,g,q,qr})=>{
  pic('n');const CR='#cfc6b8',PK_='#c08f8a';solid('conc','#c9b9a6',0,11.9,-.3,21,-12,-.03);
  wall(CR,0,1190,-110,190,1.1);wall(PK_,430,640,-110,190,1);for(const x of[40,64,350,374,398,664,688,712,1110,1134,1158]){rect('rgba(60,50,42,.5)',x,x+2,-110,96)}
  for(const[a,b]of[[95,335],[745,1085]]){rect('#4a453f',a-6,b+6,-52,-44);win(a,b,-40,120,3,'#6a655e');rect('#a8693f',a-8,b+8,126,140)}for(const[a,b]of[[36,86],[345,415],[655,735],[1100,1175]]){rect('#d9d4c9',a,b,56,132);g.strokeStyle='#5f5a53';g.lineWidth=3;g.strokeRect(a,56,b-a,76);g.beginPath();g.moveTo(a,56);g.lineTo(b,132);g.moveTo(b,56);g.lineTo(a,132);g.stroke()}
  g.fillStyle='#e0dace';g.beginPath();g.ellipse(535,78,38,66,0,0,7);g.fill();g.fillStyle='#2b2826';g.beginPath();g.ellipse(535,78,31,59,0,0,7);g.fill();g.strokeStyle='#e0dace';g.lineWidth=8;for(const s of[-1,1]){g.beginPath();g.ellipse(535+s*46,78,40,72,0,s<0?-1:PI-1,s<0?1:PI+1);g.stroke()}
  for(let k=0;k<5;k++)lay(0,1190,-110,190,.03,0,3*k);for(let k=0;k<5;k++){const y=k*300;cage(95,335,-46-y,122-y,.5,'#3f3b37',11,4);cage(745,1085,-46-y,122-y,.55,'#3f3b37',15,4);B('conc','#b9aea0',85,345,-62-y,-54-y,0,.7);B('conc','#b9aea0',735,1095,-62-y,-54-y,0,.75)}
  B('conc','#c9c0b2',-20,1210,190,236,-.1,.95);B('conc','#a8693f',-10,1200,186,191,0,.7);
  roof(-30,1225,246,272,.1,1.55,'#8a857c',.028);
  // boards
  rect('#c4402c',-20,395,272,362);for(let i=0;i<6;i++){g.save();g.translate(48+i*50,316);g.rotate(-.45);g.fillStyle=['#d9b23a','#1f1d1b','#2a2826','#c99a2f','#8a2a22','#2a2826'][i];g.beginPath();g.ellipse(0,0,11,28,0,0,7);g.fill();g.fillStyle='#2a2320';g.fillRect(-10,-9,20,5);g.restore()}rect('#ecebe6',318,392,280,354);rect('#b3302a',324,354,300,316);tx('VKC',339,308,11,'#fff');tx('PRIDE',371,308,14,'#2a2a2c',{W:34});box(-20,395,272,362,1.4,.1,'#555');
  rect('#c9d3df',400,610,272,362);tx('न्यू लिबर्टी फुटवेअर',505,296,26,'#2a3550',{W:196});tx('New Liberty Footwear',505,328,21,'#2a4a8a',{W:176,f:'Georgia,serif',w:'italic 600'});{const h=g.createLinearGradient(0,272,0,362);h.addColorStop(0,'#cfe0e6');h.addColorStop(.7,'#dfe8df');h.addColorStop(1,'#d3dc9a');g.fillStyle=h;g.fillRect(610,272,600,90)}tx('FLITE',710,312,52,'#5aa0b4',{w:'800 italic',W:190});g.fillStyle='#4a8aa0';g.beginPath();g.moveTo(822,328);g.lineTo(884,288);g.lineTo(858,330);g.fill();tx('न्यू लिबर्टी फुटवेअर',1040,350,17,'#2a3a40',{W:170});box(400,1210,272,362,1.42,.1,'#555');
  // shops
  rect('#241f1c',0,1190,364,632);wall('#b9c0c4',0,70,364,632,1);const slip=(x0,x1,y0,y1)=>{rect('#d3d3cf',x0,x1,y0,y1);for(let y=y0+8;y<y1-26;y+=36)for(let x=x0+5;x<x1-8;x+=13){g.save();g.translate(x+5,y+12);g.rotate(.12);g.fillStyle=['#26221f','#3a2f28','#1f2430','#4a3a2f','#2b2b2d'][q()*5|0];g.beginPath();g.ellipse(0,0,4.6,12,0,0,7);g.fill();g.fillStyle='rgba(200,190,170,.35)';g.fillRect(-3,-3,6,2);g.restore()}};
  slip(72,190,372,560);rect('#c9c9c4',72,190,560,600);rect('#3a332c',196,370,372,632);for(let y=390;y<560;y+=34){rect('#6a5f52',200,365,y+26,y+29);for(let x=202;x<360;x+=15)rect(['#8a8478','#c9b48a','#5a6a7a','#a5493a','#d3cfc4'][q()*5|0],x,x+13,y+qr(4,14),y+26)}wall('#b3bcc0',376,420,364,632,1);wall('#a9b3b8',420,610,364,632,1);rect('#5a2f30',428,474,376,560);g.save();g.translate(451,468);g.rotate(-PI/2);tx('Paragon',0,0,42,'#c9b9b4',{W:170,f:'Georgia,serif',w:'700'});g.restore();wall('#a8a497',400,612,560,632,1.2);
  slip(616,760,372,590);rect('#1b1816',762,900,372,632);slip(902,985,372,520);rect('#2f2822',986,1130,372,632);for(let y=392;y<520;y+=32)for(let x=990;x<1124;x+=14)rect(['#4a4038','#6a5a4a','#2f3a48','#7a3a34'][q()*4|0],x,x+12,y+4,y+26);rect('#c9ccca',905,1040,540,632);wall('#b9c4cc',1136,1190,364,632,1);lay(0,1190,364,632,.04);B('plain','#d0d2cf',905,1030,548,632,.5,1.1);
  F.G('plain','#4f86a8',new THREE.PlaneGeometry(.5,2.4).rotateZ(.35).translate(u(560),v(468),.4));for(let i=0;i<4;i++)sack(u(700)+i*.36,0,1.7+(i%2)*.3,'#d6d6d2',1.2);for(let i=0;i<9;i++)B('plain',['#b0957a','#a88b70','#ba9f84'][i%3],-60+(i%3)*42,-22+(i%3)*42,632-((i/3|0)+1)*30,630-(i/3|0)*30,1.9,2.4);F.B('conc','#b3ab9d',11.6,11.8,0,1.1,0,2.1);F.B('conc','#b9b3a6',-.1,11.9,-.3,.16,0,2);
  for(let k=0;k<11.9;k+=1.5)F.B('pave',['#9b988f','#94918a','#a09d95'][k*2%3|0],k,min(11.9,k+1.485),-.9,0,-.1,4.4);litter(0,11.9,.5,4.2,90);bush(F,.5,5.6,.8,.55,'#9aa86a')
 });
"""
a="\n /* teal curved glass front and white blade below the flats at z -89 */"
assert t.count(a)==1;t=t.replace(a,row.rstrip('\n')+a)
r("(s>0?A[1]<-276&&A[1]>-388:A[1]<-309&&A[1]>-364)","(s>0?A[1]<-276&&A[1]>-388:A[1]<-297&&A[1]>-364)")
open(f,'w').write(t)
