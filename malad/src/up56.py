# up56: Khandwala Lane, west side from the Priti Apartment gate (z -311) to the mandal (z -362), traced from square-on street views at z -332, -344, -356 (90 px per metre) and an angled one of the gate.
# Seen: ground and first floor, boards, gate. Estimated: floors above the first (repeated), building depth, exact gap at the gate.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]);t=t.replace(a,b)
import re
for k in('20797','20796'):
    m=re.search(r",?\["+k+r",\{h:[^}]*\}\]",t);assert m,k;t=t.replace(m[0],'',1)
r("BL[20796][5]=[11030,-3500,11130,-3500,11150,-3610,11040,-3600];","BL[20796][5]=go.slice();BL[20797][5]=go.slice();")
i=t.index("  strip(1112.6,-311.5,1113.4,-324.5,");j=t.index("\n",i);t=t[:i]+t[j+1:]
i=t.index("  {const z=-348.4,[x]=at(z)");j=t.index("  // east: Khandwala Arcade",i);t=t[:i]+t[j:]
r("[1116.5,-334],[1118.5,-356],","")
r("[1115.5,-318],","")
r("TR.push([11248,-3400,3]);","TR.push([11163,-3502,3]);")
r("s>0&&r[4]=='Khandwala Road'&&A[1]<-331&&A[1]>-388","r[4]=='Khandwala Road'&&(s>0?A[1]<-331&&A[1]>-388:A[1]<-309&&A[1]>-364)")
r("PK[i].z>-392&&PK[i].z<-326)PK.splice","PK[i].z>-392&&PK[i].z<-309)PK.splice")
r("X>1112&&X<1134&&Z>-392&&Z<-326","X>1106&&X<1134&&Z>-392&&Z<-309")
row=r"""
 rowKit({a:[1110.2,-310],b:[1113.8,-362],road:1117.5,K:78,up:.44,walls:[[8.5,52],[3.3,5.7,3.4],[9.3,12.4,3.4]],V:{w:[-356.4,630,90],m:[-344.3,630,90],n:[-332.3,630,90],k:[-370,630,90]}},({limb,wire,litter,F,u,v,B,pic,lay,layS,box,rect,wall,shut,tx,win,cage,roof,body,pipe,bush,rod,jali,fold,rail,g,q,qr})=>{
  const WH='#cfcfc8',PKC='#b98a78',UP=[3.3,6.6,9.9],pc='#c9cac4';
  // upper floors: the first floor as photographed, repeated upwards
  const flat=(x0,x1)=>{lay(x0,x1,-20,326,.0);for(const h of UP)lay(x0,x1,-20,277,.0,0,h)},cages=L=>{for(const h of[0,...UP])for(const[a,b,c,d,w,n,m]of L)F&&(B0(h,a,b,c,d,w,n,m))},B0=(h,a,b,c,d,w,n,m)=>{const y=h*90;cage(a,b,c-y,d-y,w,'#3a3632',n,m);B('metal','#8d8a83',a-6,b+6,c-y-7,c-y-3,0,w+.12)};
  // ---- blank south end, A.V.S. Mart, Sanghvi Catering (picture n)
  const TOP=630-16.6*90;pic('n');body(-645,1146,TOP,WH,9.5);wall(WH,-645,1146,-20,632,1.9);win(-360,-190,60,205,3,'#4a4640');win(0,140,60,205,2,'#4a4640');pipe(-470,-20,560,.16,'#c4c3bd');pipe(232,-20,250,.14,'#c4c3bd');
  rect(PKC,238,556,22,42);rect(PKC,540,556,22,330);fold(240,538,72,212,'#6d6a66','#22201f');for(const[x,c]of[[300,'#c2466a'],[330,'#d8d4cc'],[395,'#d8742c'],[440,'#d8742c'],[505,'#6d4a5c']])rect(c,x,x+30,214,qr(236,250));rect('#a9a49a',240,540,250,330);
  rect(PKC,556,1000,284,300);win(790,890,100,240,2,'#3f3b37');rect('#dcdad3',830,888,106,196);win(905,990,100,240,1,'#3f3b37');jali(918,1034,-20,212);wall('#a5a29a',1035,1130,-20,340,1.6);flat(-645,1146);cages([[-370,-180,50,215,.5,14,5],[780,1002,88,292,.75,16,6]]);
  // boards and shopfronts
  rect('#23924a',52,425,242,438);g.fillStyle='#2fae5a';g.beginPath();g.moveTo(150,242);g.lineTo(290,242);g.lineTo(230,438);g.lineTo(90,438);g.fill();g.fillStyle='#e9d43a';g.beginPath();g.arc(352,276,17,0,7);g.fill();g.save();g.translate(345,308);g.rotate(-.12);g.fillStyle='#1b7a3a';g.fillRect(-60,-24,120,46);tx('Sprite',0,0,42,'#f2f5f0',{f:'Georgia,serif',w:'italic 700'});g.restore();rect('#dedfdc',425,590,242,438);tx('ए.व्हि.एस.',508,285,34,'#2a2a2c',{W:120});tx('मार्ट',508,325,30,'#2a2a2c');tx('A. V. S. MART',508,360,20,'#2a2a2c',{W:120});box(52,590,242,438,1.55,.1,'#5a5a58');
  for(let i=0;i<34;i++)B('plain',i%2?'#8d4a44':'#cfc6b8',78+i*15,93+i*15,428,450,1.42,1.5);B('plain','#a39c90',70,590,425,432,0,1.5);
  rect('#1b1715',75,588,430,632);for(let y=470;y<600;y+=27){rect('#5a4a3a',240,468,y+21,y+24);for(let x=244;x<464;x+=8)rect(['#b9402f','#d9c39a','#3a6a9a','#d9d6cd','#c98a2a','#5a7a4a'][q()*6|0],x,x+6.5,y+qr(2,12),y+21)}wall('#8a3a34',75,185,445,600,.9);lay(75,588,430,632,.02);
  B('plain','#2f6fae',470,546,508,640,.5,1.05);B('gl','#8fa6a8',477,539,520,600,1.05,1.07);B('plain','#c9a24a',480,536,560,566,1.06,1.09);B('plain','#2f9a3f',274,322,615,700*.93,1.2,1.7);for(let i=0;i<7;i++)B('plain',i%2?'#c9b0b4':'#d9d2cc',120,248,632-i*8,639-i*8,1.1,1.75);B('plain','#5a3a7a',118,250,639,662,1.05,1.8);B('plain','#a8242a',566,594,455,640,.9,.96);
  rect('#2f6f9a',588,600,440,632);rect('#d3d3ce',597,907,368,392);rect('#27406d',597,907,392,408);tx('SANGHVI CATERING STORE',752,381,25,'#27406d',{W:300});tx('टेबल खुर्ची, गादी वस्तू भाड्याने मिळतील',752,400,11,'#e6e6e2',{W:290});box(597,907,368,408,.3,.05,'#555');fold(602,835,410,612,'#b08a7a','#6d5a50');fold(835,1112,410,612,'#5f5a55','#1d1b1a');lay(600,1112,408,632,.02);
  roof(640,1125,336,366,.02,1.1,'#8f887c',.03);roof(905,1210,372,470,.3,2.3,'#7d7468',.06);for(const x of[925,1105])rod(F,[u(x),v(630),2.2],[u(x),v(452),2.2],.035,'#8a7350');rod(F,[u(925),v(560),2.2],[u(1105),v(560),2.2],.025,'#8a7350');
  // tree trunks are the page's own trees; dish and rag roof beside the gate
  F.G('metal','#b9b3a4',new THREE.SphereGeometry(.48,18,8,0,7,0,1.05).rotateX(1.2).translate(u(-420),v(195),.55));roof(-640,40,300,400,.0,2,'#7a7a72',.07);B('plain','#2f5f9a',-640,40,392,404,1.9,2.02);

  // ---- Sunhearrt Ceramik and Parag Tiles (picture m)
  pic('m');body(70,1200,TOP,WH,9.5);wall(WH,70,1200,-20,632,1.9);jali(156,205,-20,245);rect(PKC,198,765,60,76);rect(PKC,750,765,-20,240);win(212,430,105,218,4,'#4a4640');fold(440,752,82,238,'#7d7a76','#26231f');wall('#a09b92',205,760,238,300,1.4);wall('#d3d3cc',765,781,-20,262,.6);jali(781,946,-20,212);wall('#a19d94',946,1032,-20,262,1.7);win(1045,1200,50,200,2,'#4a4640');lay(70,1200,-20,300,.0);for(const h of UP)lay(70,1200,-20,277,.0,0,h);cages([[198,436,94,232,.45,20,5],[1030,1200,24,212,.8,12,5]]);
  for(const h of[0,...UP])for(let i=0;i<=8;i++){}
  rect('#2b2256',68,278,301,376);rect('#d6d6d9',278,434,301,376);rect('#2b2256',434,728,301,378);tx('SUNHEARRT',170,326,29,'#e6e4ee',{W:180});tx('CERAMIK',170,357,22,'#e6e4ee');tx('PARAG TILES',356,322,21,'#2a2a2e',{W:136});tx('पराग टाईल्स',356,352,24,'#2a2a2e',{W:130});tx('SUNHEARRT',578,326,34,'#e6e4ee',{W:240});tx('CERAMIK',578,359,25,'#e6e4ee');box(68,728,300,378,.35,.08,'#3a3a40');
  fold(70,430,380,632,'#6a6560','#24211f');rect('#1d2a4a',98,162,380,452);tx('NIRALI',130,393,17,'#d9dde6',{W:56});tx('BG',130,413,15,'#d9dde6');rect('#55565c',432,528,384,632);rect('#6b6c73',440,520,392,632);fold(528,662,380,632,'#8a847c','#2a2623');wall('#8a857c',662,735,380,632,1.2);lay(70,735,378,632,.02);
  rect('#b3b7c2',735,1283,262,396);tx('पराग टाईल्स',900,327,44,'#2a2b30',{W:230});tx('PARAG TILES',1148,327,46,'#2a2b30',{W:215});box(735,1283,262,396,1.15,1.1,'#a4a8b4');B('metal','#dfe1e6',735,1283,258,264,0,1.2);
  rect('#c6c6c2',735,792,396,632);rect('#8f8d88',792,980,396,632);for(let x=984;x<1040;x+=14)rect('#d3d3cf',x,x+7,396,632);rect('#5a5a57',980,984,396,632);rect('#1f2224',1040,1283,396,632);rect('#5d6a6c',1046,1160,402,630);rect('#39454a',1166,1278,402,630);for(let i=0;i<9;i++)rect('rgba(220,225,225,.12)',1046+i*24,1052+i*24,402,630);lay(735,1283,396,632,.04);
  // stacks of tiles leaning in front
  const tile=['#b5aea2','#c9c5bb','#8f8a80','#a79a8a','#d2cfc8','#9aa2a4'],pile=(x,w,n,h,L)=>{for(let i=0;i<n;i++)F.G('plain',tile[(i*3+x|0)%6],new THREE.BoxGeometry(.035,h,L).rotateZ(-.13).translate(u(x)+i*.043,h/2+.02,w))};
  for(const[x,w,n,h,L]of[[20,2,20,.62,.7],[90,1.1,18,.8,.65],[170,1.9,16,.55,.7],[250,.9,14,1,.7],[385,1.9,26,.6,.75],[480,1.4,18,1.05,.8],[600,2.2,22,.62,.7],[700,1.2,20,.75,.7],[770,2.3,26,.62,.75],[985,2.2,24,.65,.75],[1080,1.5,20,.8,.7]])pile(x,w,n,h,L);
  F.G('plain','#8f7566',new THREE.BoxGeometry(1.5,1.6,.04).rotateX(-.16).translate(u(300),.8,1.5));F.G('plain','#cfcfcb',new THREE.BoxGeometry(2.2,2,.05).rotateX(-.1).translate(u(824),1,1.1));for(let i=0;i<3;i++)F.G('plain','#d6dbe0',new THREE.CylinderGeometry(.14,.13,.3,12).translate(u(970),.15+i*.31,.9));
  {const X=u(345);F.G('metal','#8d918e',new THREE.CylinderGeometry(.11,.16,9,12).translate(X,4.5,2.7));F.G('metal','#8d918e',new THREE.CylinderGeometry(.04,.05,1.9,8).rotateX(1.35).translate(X,8.95,3.55));F.B('metal','#cfd2cf',X-.12,X+.12,9.1,9.22,4.2,4.8);F.G('plain','#24508f',new THREE.CylinderGeometry(.165,.17,1.1,14).translate(X,1.35,2.7));F.G('plain','#8a6a4a',new THREE.CylinderGeometry(.15,.15,.22,10).translate(X,5,2.7))}

  // ---- Karan Textiles, clinic, mandal (picture w)
  pic('w');body(192,1100,TOP,WH,9.5);wall(WH,192,1240,-20,632,1.8);wall('#b9a79c',222,545,205,330,1);rect(PKC,196,234,-20,330);win(255,535,60,208,4,'#5a5650');wall('#dcdcd5',545,602,-20,330,.8);win(640,870,40,198,3,'#5a5650');rect('#8a7466',788,872,86,178);win(915,1122,48,196,3,'#5a5650');rect('#bcbbb4',602,1170,280,300);lay(192,1240,-20,330,.0);for(const h of UP)lay(192,1240,-20,277,.0,0,h);cages([[222,546,40,306,.7,22,7],[632,1172,22,202,.8,34,5]]);pipe(604,-20,240,.14,'#d3d3cd');
  for(const h of[0,3.3,6.6])for(const[a,b]of[[776,870],[902,980]]){const y=h*90;B('plain','#d9d9d4',a,b,204-y,268-y,.1,.55);F.G('metal','#3b3d3f',new THREE.CylinderGeometry(.27,.27,.02,20).rotateX(PI/2).translate(u(a+(b-a)*.42),v(236)+h,.555))}
  rect('#dcd5d9',204,530,341,406);rect('#3a2b5a',212,250,348,376);tx('KT',231,362,20,'#e6d9e6',{W:32});tx('करन टेक्सटाईल्स',390,358,32,'#3a2b4a',{W:262});tx('KARAN TEXTILES',370,379,17,'#8a2a4a',{W:150});tx('DEALERS: BUTTER CRAPE',370,392,8,'#3a5a3a');rect('#c24a8a',204,530,402,406);box(204,530,341,406,.9,.06,'#77707a');roof(196,545,318,342,.0,1,'#8a8378',.03);
  for(let y=406;y<632;y+=9)for(let x=232+((y-406)/9%2)*9;x<560;x+=18)rect(['#b7b0bb','#a9a1ad','#c4bec7'][q()*3|0],x,x+16.5,y,y+7.6);rect('#191514',273,545,408,632);for(let y=440;y<560;y+=20)for(let x=332;x<486;x+=13)rect(['#8a8580','#5a4a5a','#a39a8a','#3a4a5a','#7a5a4a'][q()*5|0],x,x+11,y+4,y+17);rect('#4a3a30',360,490,508,570);wall('#94714f',273,326,408,632,1.1);wall('#94714f',488,548,408,632,1.1);lay(232,560,406,632,.02);rod(F,[u(405),v(632),.25],[u(405),v(408),.25],.022,'#c9c4b8');F.G('plain','#a81f5a',new THREE.BoxGeometry(1.15,.04,.9).translate(u(410),.08,.8));F.G('plain','#b9c3cc',new THREE.CylinderGeometry(.3,.33,1.15,10).translate(u(252),.6,1.2));
  rect('#6d7076',563,850,341,408);for(let y=366;y<408;y+=6)rect('#4a4d52',563,850,y,y+2);wall('#c9c9c3',563,850,341,364,.6);tx('DR.',588,353,13,'#2a3a5a');fold(563,602,408,632,'#6a5a50','#2a2422');rect('#a9a69e',602,760,408,632);wall('#b9b6ae',602,745,412,520,.4);rect('#6a675f',602,760,540,632);rect('#7a7a76',634,718,470,478);rect('#8f8f8a',638,684,478,522);rect('#c6c6c0',692,742,496,506);for(let x=748;x<782;x+=9)rect(x%2?'#8d9299':'#5d6269',x,x+7,408,632);wall('#a59c94',782,822,408,632,1);fold(822,850,408,632,'#5a3f36','#2a1f1b');lay(563,850,341,632,.02);
  rect('#22201f',855,1240,340,632);rect('#3a4a6a',855,1240,348,384);for(let x=862;x<1236;x+=58)rect(['#c4452f','#d99a2f','#7a2f5a','#c9b48a'][q()*4|0],x,x+44,352,380);for(const x of[866,1086]){rect('#d3d6dc',x,x+44,388,482);tx(x<900?'शुभ':'लाभ',x+22,404,20,'#b3302a',{W:38})}rect('#8f989b',912,1082,388,560);rect('#26304a',1150,1240,400,500);for(let i=0;i<30;i++){g.fillStyle=i%2?'#d99a1f':'#e0c02a';g.beginPath();g.arc(930+i*6,404+Math.sin(i*.42)**2*18,4.4,0,7);g.fill()}lay(855,1240,340,632,.02);roof(852,1245,310,346,.0,1.9,'#8d8f8d',.03);for(const x of[950,1010,1072])rod(F,[u(x),0,1.8],[u(x),v(346),1.8],.035,'#dfe1e2');
  rail(u(575),u(738),2.4,2.4,1.15,'#e2e3e2',10);rail(u(738),u(715),2.4,1,1.15,'#e2e3e2',8);rail(u(885),u(1085),2.6,2.6,1.2,'#e2e3e2',12);rail(u(855),u(885),.4,2.6,1.2,'#e2e3e2',12);rail(u(1092),u(1235),2.6,2.6,1.35,'#e2e3e2',9);rail(u(398),u(560),2.8,2.8,.55,'#8d8a82',5);
  for(const[a,y0,w,b,y1,c]of[[575,700,2,548,-20,'#a08a62'],[545,632,1.7,470,250,'#8a6a4a'],[1088,632,2,1068,200,'#8a6a4a']])rod(F,[u(a),max(0,v(y0)),w],[u(b),v(y1),w],.03,c);for(const[x,y]of[[478,262],[1080,205]]){const s=new THREE.Shape;s.moveTo(0,0);s.lineTo(.36,-.75);s.lineTo(.3,-1.15);s.lineTo(-.02,-1.1);const P=new THREE.ShapeGeometry(s);F.G('plain','#ea6a22',P.clone().translate(u(x),v(y),1.75));F.G('plain','#ea6a22',P.rotateY(PI).translate(u(x)+.34,v(y),1.74))}

  // ashoka trees: thin trunk, leaves hanging close to it
  for(const[z,h,lean]of[[-332.9,8.5,.2],[-331.9,7.5,-.15],[-344.8,9,0],[-338.4,6.5,.9]]){const X=-310-z;limb([[X-lean,-.1,1.9],[X-lean*.45,h*.45,1.95],[X,h,1.9]],.12,.05);for(let i=0;i<17;i++){const y=2.5+(h-2.1)*i/17,a=i*2.4,R0=.34*(1-i/26);bush(F,X-lean*(1-y/h)+Math.cos(a)*R0,y,1.9+Math.sin(a)*R0)}}

  for(const[y,w,s,n]of[[5.4,.95,.5,3],[6.3,1.6,.8,2],[8.6,2.7,1.1,2]])for(const[a,b]of[[8,19],[19,31.5],[31.5,43],[43,52]])wire([a,y,w],[b,y+.1*Math.sin(b),w],s,n);wire([31.5,8.4,2.7],[25,3.4,.2],.6,2);wire([31.5,8.4,2.7],[40,3.5,.2],.7,2);wire([31.5,7.9,2.7],[31.7,3,2.75],-.05,3);litter(8,52,.4,4.5,260);

  // ---- Priti Apartment gate: arched name pillar, driveway, double pillar, watchman's room
  pic('k');{const A=3.3,W=2.35,Hb=1.35,Rr=W/2,w=3.4,px=x=>600+(x-60)*90,py=y=>630-y*90,band=(a,b,h)=>{for(let k=0;k<h/.19;k++)for(let i=0;i<(b-a)/.38;i++){const x=a+i*.38,y=k*.19;rect(k%2?'#c79b62':'#25282a',px(x),px(min(b,x+.37)),py(min(h,y+.18)),py(y))}};
   const arch=(a,Wd,h,R0)=>{const s=new THREE.Shape;s.moveTo(a,0);s.lineTo(a+Wd,0);s.lineTo(a+Wd,h);s.absarc(a+Wd/2,h,R0,0,PI);s.lineTo(a,0);return s};
   rect('#33383a',px(A),px(A+W),py(Hb+Rr),py(0));for(let k=0;k<14;k++){const a=k*PI/14;g.strokeStyle='#6d7274';g.lineWidth=1.5;g.beginPath();g.moveTo(px(A+Rr+Math.cos(a)*.86),py(Hb+Math.sin(a)*.86));g.lineTo(px(A+Rr+Math.cos(a)*Rr),py(Hb+Math.sin(a)*Rr));g.stroke()}g.fillStyle='#d9d8cf';g.beginPath();g.arc(px(A+Rr),py(Hb+.02),.88*90,PI,0);g.fill();
   {const S='MALAD PRITI APARTMENTS CO-OP HSG SOCY LTD';for(let i=0;i<S.length;i++){const a=PI-(i+.5)/S.length*PI;g.save();g.translate(px(A+Rr+Math.cos(a)*.77),py(Hb+.03+Math.sin(a)*.77));g.rotate(PI/2-a);tx(S[i],0,0,10,'#3a3a36');g.restore()}}tx('PRITI APARTMENT',px(A+Rr),py(Hb+.36),19,'#3a3a36',{W:128});tx('199, KHANDWALA LANE, MALAD',px(A+Rr),py(Hb+.12),11,'#3a3a36',{W:146});band(A,A+W,Hb);
   const solid=(s,c)=>F.G('plain',c,new THREE.ExtrudeGeometry(s,{depth:.45,bevelEnabled:false,curveSegments:24}).translate(0,0,w-.46));layS(new THREE.ShapeGeometry(arch(A,W,Hb,Rr),24),w);solid(arch(A,W,Hb,Rr),'#4a4f51');F.G('metal','#d3d3ca',cy(.045,.75,A+Rr,Hb+Rr,w-.22,10));F.G('plain','#e6e4da',new THREE.CylinderGeometry(.2,.12,.32,8).translate(A+Rr,Hb+Rr+.88,w-.22));F.G('metal','#a9a89f',new THREE.ConeGeometry(.24,.18,8).translate(A+Rr,Hb+Rr+1.12,w-.22));
   const D=9.3;band(D,D+3.1,1.25);for(const a of[D,D+1.55]){rect('#2d3234',px(a),px(a+1.55),py(1.25+.78),py(1.25));rect('#b98f5c',px(a),px(a+1.55),py(1.55),py(1.38));layS(new THREE.ShapeGeometry(arch(a,1.55,1.25,.775),20),w);solid(arch(a,1.55,1.25,.775),'#4a4f51')}
   F.B('plain','#d3d0c6',.1,1.9,0,2.5,.2,2.4);F.B('plain','#8f8d85',0,2,2.5,2.62,0,2.7);F.B('gl','#2f383b',.5,1.4,1,1.9,2.4,2.43);for(let i=0;i<5;i++){F.B('plain','#c2b9a8',-.1,.1,0,1.3,-1.3-i*1.5,.1-i*1.5)}
   for(const x of[2.35,2.95]){F.B('plain','#8a5f55',x,x+.45,.42,.47,1.2,1.65);F.B('plain','#8a5f55',x,x+.45,.47,.9,1.2,1.25);for(const a of[0,.4])for(const b of[1.2,1.6])F.B('plain','#8a5f55',x+a,x+a+.05,0,.42,b,b+.05)}}
  for(let k=0;k<52;k+=1.5)F.B('pave',['#97948b','#918e86','#9c998f'][k*2%3|0],k,k+1.485,-.9,0,-.1,4.6);F.B('stone','#aeaba2',0,52,-.9,.02,4.6,4.78)
 });
"""
a="\n /* teal curved glass front and white blade below the flats at z -89 */"
assert t.count(a)==1;t=t.replace(a,row.rstrip('\n')+a)
open(f,'w').write(t)
