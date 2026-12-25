# up57: Khandwala Lane, east side from the chartered accountants' row (z -328) to the end of the sheet fence (z -277).
# Traced from: two angled views flattened onto the shop line (rectify.py), square-on views at z -300, -290 and -278.
# Seen: boards, awnings, upper wall, stair, passage, school gate and board, fence, concrete frame, trees, poles. Estimated: depth of the buildings, the frame's back, the school drive beyond the first few metres.
f='app.html';t=open(f).read()
import re
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]);t=t.replace(a,b)
for k in('40545','40460'):
    m=re.search(r",?\["+k+r",\{e:1,h:[^}]*\}\]",t);assert m,k;t=t.replace(m[0],'',1)
r("BL[20797][5]=go.slice();","BL[20797][5]=go.slice();BL[40460][5]=go.slice();BL[40545][5]=go.slice();")
i=t.index("  // unfinished frame behind a rusted sheet fence");j=t.index("  // stair to the little cream house",i);k=t.index("\n",t.index("  {const F=frame(1130.6,-302,0,1",j));t=t[:i]+t[k+1:]
r("[1122.5,-281],[1127,-298],[1128.5,-318],","")
r("(s>0?A[1]<-331&&A[1]>-388:","(s>0?A[1]<-276&&A[1]>-388:")
r("PK[i].x>1112&&PK[i].x<1134&&PK[i].z>-392&&PK[i].z<-309)","PK[i].x>1112&&PK[i].x<1134&&PK[i].z>-392&&PK[i].z<(PK[i].x>1120?-275:-309))")
r("X>1106&&X<1134&&Z>-392&&Z<-309)","X>1106&&X<1134&&Z>-392&&Z<(X>1120?-275:-309))")
row=r"""
 rowKit({a:[1130.6,-328],b:[1130.2,-300.1],road:1126,K:126,up:.46,walls:[[0,20.4],[21,22.6],[22.6,26.8,.05],[26.8,27.9]],V:{p:[-320.5,562.5,75],s:[-310,562.5,75],e:[-300,545,80]}},({wire,litter,limb,mark,sack,shift,solid,F,u,v,B,pic,lay,layS,box,rect,wall,shut,tx,win,cage,roof,body,pipe,bush,rod,jali,fold,rail,g,q,qr})=>{
  // ---- two-storey row: strip-tiled upper wall under one sheet roof (picture p)
  pic('p');const strips=(x0,x1,y0,y1)=>{rect('#94866a',x0,x1,y0,y1);for(let x=x0;x<x1;x+=10)for(let y=y0;y<y1;y+=20){const o=((x-x0)/10+(y-y0)/20)%2<1;for(let k=0;k<3;k++){g.fillStyle=['#7a6d54','#a3957a','#8a7c62'][k];o?g.fillRect(x+k*3.3,y,2.4,19):g.fillRect(x,y+k*6.7,9.4,5.6)}}g.fillStyle='rgba(60,48,36,.22)';for(let k=0;k<26;k++){const a=qr(x0,x1);g.fillRect(a,y0,qr(4,16),qr(20,y1-y0))}};
  strips(30,1212,170,345);wall('#4a4038',34,325,292,345,.8);wall('#5b5046',30,86,176,345,1.2);
  const door=(a,b,c,d)=>{rect('#6b5a44',a-3,b+3,c-3,d);rect('#1d1916',a,b,c,d)};door(370,415,212,288);door(456,530,206,286);door(690,745,196,282);win(560,620,222,266,2,'#4a4038');door(1158,1200,205,285);rect('#2a2522',930,980,190,280);
  rect('#d5d3da',88,246,218,288);rect('#4a2f6a',88,246,274,288);g.fillStyle='#2b3a55';g.beginPath();g.moveTo(92,238);g.lineTo(108,256);g.lineTo(130,226);g.lineTo(108,242);g.fill();tx('NIRMAL BANG',188,241,17,'#3a3a4a',{W:108,f:'Georgia,serif'});
  lay(30,1212,170,345,.02);box(88,246,218,288,.16,.12,'#555');box(985,1142,168,212,.0,.0,'#555');solid('plain','#9a875f',u(30),u(1212),-.3,v(178),-7,-.03);roof(20,1216,150,184,-3.6,.75,'#8d8a83',.03);solid('plain','#7d7a74',u(24),u(1216),v(178),v(170),-7,.6);
  // sports shop board, hung by its top edge
  shift(985,1142,168,212,-180,.62,()=>{rect('#d6d2d2',985,1142,168,212);tx('कृष्णा',1024,190,25,'#b0452e',{W:62});tx('स्पोर्ट्स',1096,190,25,'#4a4038',{W:76});});B('metal','#666',985,1142,166,169,0,.64);
  // air conditioners
  for(const[a,b,c,d]of[[650,708,218,260],[815,882,234,278],[1055,1122,220,274]]){B('plain','#d8d6cf',a,b,c,d,.06,.5);F.G('metal','#2f3234',new THREE.CylinderGeometry(.22,.22,.02,18).rotateX(PI/2).translate(u(a+(b-a)*.42),v((c+d)/2),.51));B('metal','#777',a-3,b+3,d,d+4,0,.52)}B('plain','#59534c',284,326,204,240,0,.35);
  // ground floor, painted as one sheet and laid back under the awnings
  rect('#2f2a25',30,1212,345,566);for(let i=0;i<70;i++){const x=qr(30,1180),y=qr(400,520);rect(['#3d362f','#26221e','#4a423a','#38322c'][q()*4|0],x,x+qr(12,60),y,y+qr(20,60))}{const h=g.createLinearGradient(0,345,0,480);h.addColorStop(0,'rgba(12,10,9,.8)');h.addColorStop(1,'rgba(12,10,9,0)');g.fillStyle=h;g.fillRect(30,345,1182,135)}wall('#8f8576',30,82,345,566,1.6);rect('#d8d4c6',138,250,404,523);rect('#2a2a2c',165,193,408,425);tx('CA',179,417,15,'#e9e6da');tx('RAKESH SHETTY',190,444,21,'#26262a',{W:98,w:'800'});tx('& CO',241,443,9,'#26262a',{W:16});tx('CHARTERED ACCOUNTANTS',194,469,11,'#26262a',{W:104});g.strokeStyle='#55504a';g.lineWidth=2;for(let x=172;x<250;x+=13){g.beginPath();g.moveTo(x,566);g.lineTo(x,484);g.stroke()}
  rect('#4a4640',92,136,404,566);rect('#6a5a50',380,486,468,566);for(let y=470;y<564;y+=8)for(let x=382+(y/8%2)*8;x<484;x+=17)rect('#8a5d52',x,x+15,y,y+6);
  for(let y=396;y<530;y+=26){rect('#3b3631',496,640,y,y+2);for(let x=498;x<636;){const w=qr(5,13),h=qr(8,20);rect(['#4a4d52','#6a6e74','#2f3236','#6d3a34','#8d9095','#3f4a5a'][q()*6|0],x,x+w,y-h,y);x+=w+qr(1,5)}}for(const x of[512,534,556]){g.strokeStyle='#0f1011';g.lineWidth=6;g.beginPath();g.arc(x,382,11,0,7);g.stroke();g.strokeStyle='#77797c';g.lineWidth=1.5;g.beginPath();g.arc(x,382,7,0,7);g.stroke()}rect('#c9c7c2',648,658,370,470);rect('#c4c3bf',659,685,396,470);for(let y=414;y<470;y+=18)rect('#8f8e8a',659,685,y,y+2);fold(694,925,372,566,'#4f4a44','#1a1817');rect('#77726a',1100,1212,380,566);for(let y=384;y<566;y+=8)rect('#5c5852',1100,1212,y,y+2);
  lay(30,1212,345,566,.03);
  // leaf-covered lean-to of the accountants, cream cloth, bank strip, bike shop board
  roof(66,322,346,398,.0,1.75,'#6d5a48',.03);for(let i=0;i<150;i++){const a=q(),w=qr(.1,1.7);F.G('plain',['#7a4a30','#8f6040','#5f3d2b','#a3764c'][i%4],new THREE.PlaneGeometry(.17,.1).rotateX(-1.3+qr(-.4,.4)).rotateY(qr(0,6)).translate(lerp(u(70),u(318),a),lerp(v(346),v(398),w/1.75)+.05,w))}
  B('plain','#4a453f',80,318,392,410,1.68,1.78);for(const x of[92,330])rod(F,[u(x),0,1.7],[u(x),v(396),1.7],.035,'#5d5a55');rail(u(82),u(82)+.02,.1,1.7,1.45,'#77736b',9);
  roof(336,532,334,370,.0,1.5,'#cdbb94',.012);shift(340,490,368,392,-300,1.42,()=>{rect('#3f7f86',340,490,368,392);g.strokeStyle='#d8dfe0';g.lineWidth=4;g.beginPath();g.arc(356,380,8,0,7);g.stroke();rect('#8a5a6a',382,404,370,390);rect('#c9b48a',406,428,370,390);rect('#7a3a44',430,470,370,378);});box(340,490,368,392,1.4,.05,'#46585a');for(const x of[418,487])rod(F,[u(x),0,1.4],[u(x),v(370),1.4],.03,'#6f7274');
  shift(487,622,265,342,-305,1.3,()=>{rect('#5f9fc4',487,622,265,342);const gr=g.createLinearGradient(0,265,0,300);gr.addColorStop(0,'#c4322a');gr.addColorStop(1,'rgba(214,120,110,0)');g.fillStyle=gr;g.fillRect(487,265,135,36);tx('RAJ BIKE POINT',548,275,16,'#f0d42a',{W:112,w:'900'});rect('#2f5fa8',522,585,292,308);for(const[x,y,s,c]of[[508,322,9,'#e6e6e6'],[545,326,8,'#26282c'],[572,326,8,'#26282c'],[606,288,7,'#3a3a40']]){g.strokeStyle=c;g.lineWidth=3;for(const d of[-1,1]){g.beginPath();g.arc(x+d*s,y+4,s*.55,0,7);g.stroke()}g.fillStyle=c;g.fillRect(x-s,y-4,s*2,5)}});box(487,622,265,342,1.28,.06,'#444');for(const x of[500,612])rod(F,[u(x),0,1.25],[u(x),v(342),1.25],.03,'#5a5d60');
  // blue tarpaulins on poles, brown cabinet, sacks, hung cloth
  for(const[a,b,c,d,w,k]of[[640,975,280,364,1.9,'#5b78a4'],[960,1215,276,362,1.7,'#66809f']]){const G=new THREE.PlaneGeometry(1,1,14,5).rotateX(-PI/2),P=G.attributes.position;for(let i=0;i<P.count;i++){const s=P.getX(i)+.5,m=P.getZ(i)+.5;P.setXYZ(i,lerp(u(a),u(b),s),lerp(v(c),v(d),m)-.16*Math.sin(m*PI)+.05*Math.sin(s*17+m*3),w*m)}G.computeVertexNormals();F.G('plain',k,G)}for(const x of[690,925,1090,1205])rod(F,[u(x),0,1.75],[u(x),v(360),1.75],.03,'#77716a');
  B('plain','#4f3d33',780,876,437,562,.9,1.5);B('plain','#5f4a3d',786,870,480,484,1.5,1.52);for(const[x,w,h,c]of[[640,1.3,1.35,'#8d8f90'],[712,1.1,.95,'#a89c8c']])F.G('plain',c,new THREE.CylinderGeometry(.3,.36,h,10).translate(u(x),h/2,w));shift(945,1100,362,480,-325,1.6,()=>{rect('#8f928c',945,1100,362,480);rect('#2f6f5a',985,1090,362,436);const h=g.createLinearGradient(0,425,0,480);h.addColorStop(0,'#5f8a78');h.addColorStop(1,'#b9bcb6');g.fillStyle=h;g.fillRect(945,425,155,55)});for(let i=0;i<4;i++)sack(u(1085)+i*.4,0,1.4+(i%2)*.25,'#c9c9c4',.95);
  // ---- south end of the row (picture s): leaning sheet, small house, dark shopfront
  pic('s');strips(330,650,140,300);rect('#1f1b18',380,450,190,240);wall('#8d8a84',450,645,300,370,.9);wall('#9a938a',425,650,370,566,1.2);rect('#23211f',470,640,370,496);rect('#3d3a37',476,556,376,490);rect('#3d3a37',562,636,376,490);lay(330,650,140,566,.025);F.G('plain','#a19a8c',new THREE.BoxGeometry(2.2,.04,.8).rotateZ(-.42).translate(u(558),v(232),.5));B('plain','#cfcdc6',515,600,262,292,.05,.5);
  B('plain','#d4d1c8',482,526,516,566,1.2,1.5);B('plain','#c9c6be',430,472,508,566,1.3,1.6);
  wall('#c9b98e',745,885,112,190,.7);wall('#d3d1ca',745,885,190,340,.8);rect('#26231f',748,850,376,556);wall('#8f8578',850,890,340,566,1.4);rect('#5a544c',745,850,340,376);lay(745,892,112,566,-.0);solid('plain','#c9bd9c',u(700),u(892),-.3,v(112),-5,-.03);roof(735,900,104,120,-3,.5,'#8f8c86',.02);B('plain','#d8d6cf',885,965,250,302,-.2,.3);
  // pole in its round white planter
  F.G('plain','#d9d8d2',new THREE.CylinderGeometry(1.05,1.1,.5,24).translate(15.8,.25,1.9));rod(F,[15.75,0,1.8],[15.6,9.6,1.8],.17,'#6b6258');rod(F,[15.75,.5,1.8],[15.74,1.5,1.8],.18,'#c9c6bd');
  // red box at the kerb
  F.B('plain','#a82722',17.2,18.2,.12,2,3.9,4.5);F.B('metal','#7a1d1a',17.15,18.25,1.98,2.06,3.85,4.55);F.B('metal','#5f5a55',17.2,18.2,0,.12,3.9,4.5);

  // ---- stair up to the first floor, pink passage, school gate (picture e)
  pic('e');for(let k=0;k<14;k++){const w=2.7-k*.2;F.B('plain',k%2?'#8f938c':'#9a9d95',20.45,21.5,0,.2+k*.2,w-.2,w)}for(const a of[20.5,21.45]){rod(F,[a,1.05,2.7],[a,3.75,0],.022,'#7d8086');rod(F,[a,.62,2.7],[a,3.3,0],.018,'#7d8086');for(let k=0;k<5;k++)rod(F,[a,.2+k*.62,2.6-k*.62],[a,1.15+k*.62,2.6-k*.62],.018,'#7d8086')}
  F.B('plain','#c4a7b0',21.55,21.7,0,2.35,-3.5,.5);F.B('plain','#c4a7b0',22.95,23.1,0,2.35,-3.5,.3);F.B('plain','#b698a2',21.7,22.95,0,2.4,-3.6,-3.5);F.B('plain','#8d8a84',21.6,23,-.02,.06,-3.5,1.6);F.B('plain','#c98f98',22.55,23.05,0,1.5,.5,.72);
  rect('#2c2529',78,216,340,376);tx('सारंग',118,356,17,'#e6e2e0',{W:32});tx('Sarang',164,357,18,'#e6e2e0',{W:58,f:'Georgia,serif',w:'italic 700'});rect('#8d8a90',204,214,344,366);lay(78,216,340,376,.75);box(78,216,340,376,.72,.12,'#3a3438');roof(74,324,318,342,-2.6,.95,'#a19d95',.025);
  B('plain','#c9bd86',230,330,330,420,-2.6,-2.4);solid('plain','#c3b9a0',u(130),u(330),2.7,5.3,-7,-3.2);roof(126,334,178,196,-7,-2.9,'#8f8c86',.03);win(332,340,190,200);
  F.B('plain','#bfae8c',23.6,23.8,0,2.9,-14,-.4);F.B('plain','#77736b',23.8,27,-.25,.02,-14,.2);B('plain','#3f6f96',468,592,308,334,-4.6,-4.5);for(const x of[498,585])rod(F,[u(x),0,-4.5],[u(x),v(312),-4.5],.04,'#77736b');
  for(const[a,b]of[[215,250],[552,590]]){B('plain','#83827c',a,b,420,545,-.1,.35);B('plain','#97958e',a-3,b+3,414,420,-.13,.38)}for(const x of[228,572])rod(F,[u(x),0,.1],[u(x),v(244),.1],.045,'#5a2f28');
  rect('#cfd0d0',232,566,246,292);g.fillStyle='#4f8199';g.beginPath();g.moveTo(240,254);g.lineTo(266,254);g.lineTo(266,274);g.lineTo(253,288);g.lineTo(240,274);g.fill();tx('FATIMADEVI ENGLISH SCHOOL',402,256,15,'#b0402f',{W:264,w:'800'});tx('फातिमादेवी इंग्लिश स्कूल',408,269,13,'#2f4f86',{W:160});tx('PRIMARY SECTION',402,279,6.5,'#33363c',{W:80});tx('KHANDWALA LANE, MALAD (EAST), MUMBAI - 400097',402,287,5.5,'#33363c',{W:186});lay(232,566,246,292,.16);box(232,566,246,292,.14,.06,'#5a2f28');
  for(let i=0;i<=26;i++){const a=u(254)+i*(u(550)-u(254))/26;F.B('metal','#6f6660',a-.012,a+.012,.08,1.5+(i%2?.06:0),.1,.13)}for(const y of[.12,.8,1.42])F.B('metal','#5f5650',u(252),u(552),y,y+.05,.09,.14);F.B('metal','#5f5650',u(396),u(404),.05,1.6,.08,.15);
  for(const[a,b,c,d]of[[316,382,446,482],[426,492,440,474]]){rect('#c9c04a',a,b,c,d);tx('NO PARKING IN',(a+b)/2,c+8,8,'#2a2a22',{W:60});tx('FRONT OF',(a+b)/2,c+18,8,'#2a2a22',{W:40});tx('SCHOOL GATE',(a+b)/2,c+28,8,'#2a2a22',{W:56});lay(a,b,c,d,.17)}
  // almond tree in front of the accountants: forked trunk, big light leaves
  {const X=3.7,W=1.2;limb([[X+.25,-.1,W],[X-.05,1,W],[X-.4,2.3,W],[X-.5,3.7,W]],.25,.19);limb([[X-.5,3.5,W],[X-1.15,4.6,W+.2],[X-1.9,6.3,W+.4]],.16,.09);limb([[X-.5,3.5,W],[X-.05,4.9,W],[X+.35,6.8,W-.2]],.16,.08);limb([[X+.05,5.1,W],[X+1.1,5.7,W+.3],[X+2.6,6.6,W+.7]],.09,.045);limb([[X-1.3,4.9,W+.2],[X-2.2,5.5,W],[X-3.3,6,W-.5]],.09,.04);limb([[X-1.7,5.9,W+.3],[X-1.2,6.9,W+1],[X-.6,7.6,W+1.4]],.06,.03);
   for(let i=0;i<15;i++){const a=i*2.4,d=Math.sqrt((i+.4)/15)*3.5,y=5.3+2.3*h01(i*3.1)*(1.15-d/4);bush(F,X-.3+Math.cos(a)*d,y,W+.2+Math.sin(a)*d*.8,1.25,i%3?'#e9f2b8':'#cfdc92')}}
  for(const[y,w,s,n]of[[4.9,.9,.25,3],[5.7,1.2,.5,2]]){wire([.4,y,w],[7.5,y,w],s,n);wire([7.5,y,w],[15.7,y+.3,w+.5],s,n)}wire([15.65,8.6,1.8],[3,5.2,.5],1.1,2);wire([15.65,8.4,1.8],[27.8,8.2,2.4],1,3);wire([15.65,6,1.8],[15.7,1.2,2],-.03,4);wire([15.65,8.2,1.8],[22,4.6,-1],.8,2);litter(.2,9,.2,4,420);litter(9,27.8,.3,4,160);
  // school's white block behind, under a dark sloping roof
  solid('plain','#cfcdc4',19,31,0,11,-22,-13);solid('plain','#4b4c50',18.4,31.6,11,11.25,-22.6,-12.2);for(let i=0;i<4;i++)solid('plain','#4a4038',20.5+i*2.8,21.9+i*2.8,8.6,9,-13.02,-12.97);
  for(let k=0;k<27.9;k+=1.5)F.B('pave',['#9b988f','#94918a','#a09d95'][k*2%3|0],k,min(27.9,k+1.485),-.8,0,-.1,4.1);F.B('stone','#aeaba2',0,27.9,-.8,.02,4.1,4.28)
 });
 rowKit({a:[1130,-300.1],b:[1125.6,-277],road:1123,K:126,up:.46,walls:[[0,23.5]],V:{e:[-300,545,80],f:[-290,545,80],h:[-278,535,80]}},({wire,litter,limb,mark,sack,shift,solid,F,u,v,B,pic,lay,layS,box,rect,wall,shut,tx,win,cage,roof,body,pipe,bush,rod,jali,fold,rail,g,q,qr})=>{
  // ---- rusted black sheet fence with a panelled door at its north end
  const sheet=(x0,x1,y0,y1,cs)=>{for(let x=x0;x<x1;x+=6){rect(cs[q()*cs.length|0],x,x+6,y0+qr(-2,2),y1);rect('rgba(0,0,0,.35)',x+4,x+6,y0,y1);rect('rgba(255,255,255,.06)',x+1,x+2.4,y0,y1)}for(let i=0;i<(x1-x0)/9;i++){const x=qr(x0,x1),y=qr(y0,y1-30);g.fillStyle=q()<.5?'rgba(150,140,128,.22)':'rgba(96,58,40,.3)';g.fillRect(x,y,qr(2,9),qr(20,90))}mark(3,x0,x1,y0-3,y1)};
  pic('e');sheet(592,1000,318,548,['#4a4541','#544e49','#423d39']);rect('#2b2f2c',597,660,388,535);for(const[c,d]of[[396,440],[448,480],[488,528]])for(const a of[602,631]){rect('#3b423d',a,a+25,c,d);rect('#252926',a+3,a+22,c+4,d-4)}
  pic('f');sheet(196,372,330,548,['#4a4541','#423d39']);sheet(372,740,342,552,['#6a5f55','#5f554c','#746a60']);sheet(740,1165,328,548,['#3a3633','#322f2c','#45403c']);pic('h');sheet(195,426,328,540,['#5a544e','#4f4a45','#625b54']);sheet(426,662,306,520,['#2a2827','#312e2c']);rect('#1b1a19',426,430,300,520);rect('#1b1a19',538,542,306,520);
  pic('e');lay(592,1000,318,548,.02);pic('f');lay(196,740,330,552,.02);lay(740,1165,328,548,.02);pic('h');lay(195,426,328,540,.02);lay(426,664,306,524,.05);solid('metal','#3a3633',0,20.1,-.2,2.72,-.05,.0);solid('metal','#2a2827',20.1,23.3,-.2,2.95,-.05,.03);rod(F,[20.05,0,.1],[20.05,3.1,.1],.05,'#3a3633');rod(F,[23.35,0,.1],[23.35,3.2,.1],.05,'#3a3633');
  // ---- unfinished concrete frame: slabs, columns, low walls, brick infill, shutters below
  const C='#8a867e',FL=[4.1,7.5,10.9,14.3,17.6],W0=-1.4,W1=-13.5;for(const h of FL)solid('conc',C,-.4,17.9,h,h+.2,W1,h==4.1?W0+.75:W0+.3);
  for(let i=0;i<=5;i++)for(const w of[W0,-5.4,-9.4,-13])solid('conc',i%2?'#928e86':'#8a867e',.1+i*3.35,.55+i*3.35,0,17.6,w-.4,w);
  for(let i=0;i<5;i++){const a=.55+i*3.35,b=a+2.9;solid('conc','#77726a',a,b,4.3,4.95,W0+.2,W0+.32);solid('conc','#6d6962',a,b,5.2,5.36,W0+.15,W0+.4);solid('conc','#6d6962',a+1.35,a+1.55,4.3,5.3,W0+.15,W0+.38);
   solid('metal','#4a4745',a,b,.1,3.1,W0-.4,W0-.32);solid('metal','#5a5652',a-.1,b+.1,3.1,3.45,W0-.4,W0-.05);for(let k=0;k<9;k++)solid('conc','#a09a90',a+.1+k*.31,a+.24+k*.31,3.62,3.74,W0-.4,W0-.3);
   for(const h of FL.slice(1,4)){const n=(i*7+h*3|0)%4;solid('conc',C,a,b,h+.2,h+1.1,W0-.3,W0-.18);if(n<2)solid('conc','#6d5348',a,b-(n?1.3:0),h+.2,h+3.2,-5.6,-5.4)}solid('conc','#5a5650',a,b,4.3,7.4,-9.7,-9.5)}
  for(const h of FL.slice(0,4))solid('conc','#6d5348',-.1,.05,h+.2,h+3.2,-9,-5.6);for(let i=0;i<=5;i++)for(const w of[W0,-9.4])solid('conc',C,.1+i*3.35,.5+i*3.35,17.6,18.9,w-.4,w);
  // steel scaffold past the south end
  for(let i=0;i<3;i++)for(const w of[-1.6,-3.6]){rod(F,[18.4+i*1.1,0,w],[18.4+i*1.1,14.4,w],.03,'#4a4038');if(i<2)for(let k=0;k<7;k++){rod(F,[18.4+i*1.1,k*2,w],[19.5+i*1.1,k*2+2,w],.02,'#4a4038');rod(F,[18.4+i*1.1,k*2+2,w],[19.5+i*1.1,k*2+2,w],.022,'#4a4038')}}
  // filled sacks along the fence, stacked drain pipes, parked site board
  const SK=['#b9b7ae','#b8a5a0','#a99a5a','#a8a69d','#c4c1b7','#9f9676'];for(const[a,n]of[[1.7,14],[7.4,5],[11.3,6]])for(let i=0;i<n;i++)for(let k=0;k<(a<2?2:1);k++)sack(a+i*.38,k*.42,.6-k*.14+qr(-.06,.06),SK[(i*5+k*2+(a|0))%6]);
  for(const[x,y]of[[0,0],[.52,0],[1.04,0],[.26,.45],[.78,.45]])F.G('plain','#b3b1a9',new THREE.CylinderGeometry(.25,.25,2.4,16,1,true).rotateX(PI/2).translate(5.6+x,.26+y,2.6));for(let i=0;i<6;i++)F.G('plain','#a5a39b',new THREE.CylinderGeometry(.36,.36,.55,16,1,true).translate(14.9+(i%3)*.76,.28,1.6+(i>2?.8:0)));
  F.G('plain','#7a5a50',new THREE.BoxGeometry(2.5,1.2,.05).rotateX(-.1).translate(17.3,.68,.35));
  // the three street trees: bare forked trunks, sparse crowns
  const tree=(X,W,P,L)=>{for(const[a,b,c,d,e,f,s]of P)limb([[X+a,b,W+c],[X+(a+d)/2+.1*Math.sin(b*3),(b+e)/2,W+(c+f)/2+.06],[X+d,e,W+f]],s,s*.78);for(const[a,b,c,s]of L)for(let i=0;i<4;i++)if(i<3)bush(F,X+a+Math.cos(i*2.1)*s*.6,b+Math.sin(i*2.3)*.4,W+c+Math.sin(i*2.1)*s*.6,.75,i%2?'#a9b083':'#8f9a6c')};
  tree(5.2,1,[[0,0,0,.05,.8,0,.24],[0,.7,0,-1.1,1.9,0,.17],[-1.1,1.9,0,-1.9,3.9,.1,.15],[-1.9,3.9,.1,-2.3,6.2,.2,.1],[-1.9,3.9,.1,-3.6,5,.3,.08],[0,.7,0,1.3,1.9,.1,.16],[1.3,1.9,.1,.8,3.4,.1,.1],[.8,3.4,.1,1.5,6.4,0,.07]],[[-2.4,6.4,.2,1.5],[-3.8,5.4,.3,1.2],[1.4,6.8,0,1.4],[-.6,7.4,.1,1.5]]);
  tree(13.4,.9,[[0,0,0,.35,2,0,.2],[.35,2,0,.75,4.1,0,.16],[.75,4.1,0,-.4,5,.2,.1],[-.4,5,.2,-3.4,6.2,.4,.07],[.75,4.1,0,1.7,5.9,0,.13],[1.7,5.9,0,2,7.8,-.1,.1]],[[-3.4,6.7,.4,1.3],[-.6,5.8,.3,1.1],[2,8,-.1,1.6],[2.9,6.6,0,1.2],[.6,8.4,.2,1.4]]);
  wire([0,8.2,2.4],[7.3,8.1,2.4],.5,3);wire([7.3,8.1,2.4],[23.4,8.2,2.6],1.2,3);wire([7.38,8,2.45],[7.42,1.4,2.5],-.02,5);litter(0,23.4,.2,3.8,360);
  // concrete lamp post
  F.G('plain','#a5a197',new THREE.CylinderGeometry(.09,.15,8.6,8).translate(7.3,4.3,2.4));F.G('metal','#8d918e',new THREE.CylinderGeometry(.035,.04,1.7,8).rotateX(1.3).translate(7.3,8.75,3.2));F.B('metal','#cfd2cf',7.18,7.42,8.95,9.06,3.9,4.5);
  for(let k=0;k<23.5;k+=1.5)F.B('pave',['#9b988f','#94918a','#a09d95'][k*2%3|0],k,min(23.5,k+1.485),-.8,0,-.1,3.9);F.B('stone','#aeaba2',0,23.5,-.8,.02,3.9,4.08)
 });
"""
a="\n /* teal curved glass front and white blade below the flats at z -89 */"
assert t.count(a)==1;t=t.replace(a,row.rstrip('\n')+a)
open(f,'w').write(t)
