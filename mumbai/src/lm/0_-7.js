/* Fort and Colaba. Proportions from general knowledge of the buildings and the map's outlines; not measured from photos unless said */
{/* Gateway of India: every height and width read off Wikimedia Commons "Mumbai 03-2016 30 Gateway of India.jpg" (front, square on) and "Gateway of India aerial view.jpg"; scale from the published 26 m and the mapped outline. The two long faces are alike */
 name('Gateway of India');hide(-1172,470,-1116,518);hide(-1112,380,-1098,395);const f=FR(-1144,493,.649),st='#8f7a5c',lt='#9d8767',dk='#66553f',sh='#43372a',ja='#a28c6c',vo='#1d1914';
 const both=g=>{for(const w of[-1,1])g(w,(p,u,y,v,W,H,D,c)=>f.put(p,u,y,w*v,W,H,D,c,w<0?PI:0))};
 // stepped plinth
 f.put('box',0,-1,0,46.5,1.45,22.5,'#746a58');f.put('box',0,-1,0,45,1.75,21,'#83765f');const B=.75;
 // side halls, solid behind their carved fronts
 for(const s of[-1,1]){f.put('box',s*14.2,0,0,11.8,16,17,st);
  // stone courses
  for(let y=1.9;y<10.4;y+=1.06)f.put('box',s*14.2,y,0,11.86,.07,17.06,dk);
  f.put('box',s*14.2,B,0,12.2,.8,17.5,lt);f.put('box',s*14.2,B+.8,0,12,.25,17.3,dk)}
 both((w,q)=>{for(const s of[-1,1]){const c=s*13.4;
  // the tall sunk panel: raised frame round it, two mouldings
  for(const e of[-1,1]){q('box',c+e*3.45,B+.8,8.6,.42,9,.5,lt);q('box',c+e*3,B+.8,8.52,.2,8.7,.3,dk)}q('box',c,10.1,8.6,7.3,.42,.5,lt);q('box',c,9.85,8.52,6.2,.2,.3,dk);
  for(const e of[-1,1]){q('disc',c+e*2.35,9.2,8.6,.3,.3,.2,lt);q('disc',c+e*2.35,9.2,8.7,.15,.15,.2,dk)}
  // upper pointed arch with its stone lattice
  q('rpar',c,5.6,8.56,4.1,3.75,.42,lt);q('parch',c,5.6,8.62,4.1,3.75,1,vo);for(let k=-6;k<=6;k++){const x=k*.29,H=3.45*Math.sqrt(Math.max(0,1-(x/2.05)**2))*.96;q('box',c+x,5.6,8.68,.085,Math.max(.3,H),.12,ja)}for(let k=0;k<11;k++){const y=k*.31,W=3.95*Math.min(1,Math.sqrt(Math.max(0,1-((y-1.2)/2.4)**2*(y>1.2?1:0))));q('box',c,5.62+y,8.7,W,.085,.12,ja)}
  q('box',c,5.25,8.62,5.6,.35,.6,lt);
  // door: carved square frame, cusped arch, dark inside, strips of pierced stone beside it
  q('box',c,B,8.55,4,4.35,.5,lt);q('box',c,B,8.62,3.5,4.05,.5,st);q('box',c,B,8.7,2.9,3.75,.5,dk);q('rpar',c,B,8.75,2.05,3.35,.45,lt);q('parch',c,B,9.05,2.05,3.35,1,vo);
  for(const e of[-1,1]){q('box',c+e*2.5,B+.9,8.6,.62,7.6,.35,sh);for(let y=1.9;y<9;y+=.62){q('pyr',c+e*2.5,y,8.78,.42,.34,.16,ja);q('box',c+e*2.5,y+.44,8.78,.56,.07,.16,ja)}}
  // heavy cornice on carved brackets
  for(let k=0;k<9;k++){const u=s*(9.35+k*1.27);q('box',u,10.35,8.95,.34,.45,.9,dk);q('box',u,10.7,9.2,.36,.45,1.4,lt);q('box',u,11.05,9.45,.38,.4,1.9,st);q('hemi',u,10.1,8.95,.2,-.25,.2,dk)}
  q('box',s*14.6,11.45,9.4,13.4,.28,2.6,lt);q('box',s*14.8,11.73,9.6,13.8,.2,3.1,dk);q('box',s*14.5,11.93,9.1,13,.3,1.9,st);
  // attic: pierced band, carved frieze, cornice, cresting
  q('box',s*14.2,12.2,8.6,11.9,.22,.5,lt);for(let k=0;k<17;k++)q('pyr',s*(8.7+k*.69),12.45,8.62,.5,.5,.2,ja);q('box',s*14.2,13,8.6,11.9,.15,.45,lt);
  q('box',c,13.25,8.56,6.6,1.25,.3,sh);for(let k=0;k<12;k++){const u=c-3.02+k*.55;q('onion',u,13.32,8.74,.2,.62,.1,ja);q('pyr',u,13.95,8.74,.4,.45,.12,ja);q('disc',u+.27,13.6,8.72,.12,.12,.12,ja)}for(const y of[13.18,14.5])q('box',c,y,8.68,6.9,.12,.3,lt);
  q('box',s*14.3,14.75,8.75,12.4,.25,.9,dk);q('box',s*14.35,15,8.9,12.8,.28,1.3,lt);q('box',s*14.2,15.28,8.45,12,.35,.5,st);for(let k=0;k<20;k++)q('box',s*(8.6+k*.6),15.6,8.45,.42,.62,.34,k%2?dk:st);q('box',s*14.2,16.2,8.45,12,.12,.5,dk)}});
 for(const s of[-1,1]){// short ends: three arches, the same bands carried round
  const e=(p,y,v,o,W,H,D,c)=>f.put(p,s*(20.1+o),y,v,W,H,D,c,s*PI/2);
  for(const v of[-5.4,0,5.4]){e('rpar',B,v,.1,3,7.4,.4,lt);e('parch',B,v,.36,3,7.4,1,vo);e('box',4.4,v,.4,2.9,.3,.3,lt);for(let k=-4;k<=4;k++)e('box',4.7,v+k*.31,.42,.08,k%4==0&&k?1.7:3,.1,ja);for(let k=0;k<8;k++)e('box',4.8+k*.33,v,.44,2.7-k*k*.03,.08,.1,ja)}
  for(let k=0;k<13;k++){const v=-7.8+k*1.3;e('box',10.35,v,.35,.34,.45,.9,dk);e('box',10.7,v,.6,.36,.45,1.4,lt);e('box',11.05,v,.85,.38,.4,1.9,st)}e('box',11.45,0,.8,19.6,.28,2.6,lt);e('box',11.73,0,1,20.6,.2,3.1,dk);e('box',11.93,0,.5,18.8,.3,1.9,st);
  e('box',14.75,0,.2,17.8,.25,.9,dk);e('box',15,0,.3,18.4,.28,1.3,lt);for(let k=0;k<28;k++)e('box',15.6,-8.2+k*.6,-.1,.42,.62,.34,k%2?dk:st)}
 // the middle: great arch right through, vaulted passage
 f.put('span',0,0,-9,11.9,15.1,18,st);for(const s of[-1,1])f.put('box',s*7.2,0,0,2.7,15.1,18,st);
 both((w,q)=>{q('rpar',0,B,9.02,8.7,11.7,.3,lt);for(const e of[-1,1]){q('disc',e*4.1,11.1,9.05,.42,.42,.25,lt);q('disc',e*4.1,11.1,9.15,.22,.22,.25,dk);q('box',e*4.75,B,9.1,.35,5.2,.35,lt)}q('box',0,12.05,9.05,11,.2,.4,lt);
  // balcony on tall brackets
  for(let k=0;k<8;k++){const u=-4.55+k*1.3;q('box',u,12.4,9.2,.42,.7,.7,dk);q('box',u,13.1,9.4,.44,.7,1.1,lt);q('box',u,13.8,9.65,.46,.6,1.6,st);q('box',u,14.4,9.85,.48,.35,2,lt);q('onion',u,11.95,9.3,.24,.5,.24,dk);if(k<7)q('box',u+.65,12.5,9.06,.75,1.9,.2,sh)}
  q('box',0,14.75,9.8,11.2,.3,2.5,lt);q('box',0,15.05,9.95,11.6,.22,2.9,dk);q('box',0,15.27,9.5,11,.5,1.8,st)});
 f.put('box',0,15.1,0,14.6,4.2,18,st);
 both((w,q)=>{for(const y of[15.95,18.95])q('box',0,y,9.05,10.4,.2,.35,lt);for(const e of[-1,1])q('box',e*5.1,15.95,9.05,.3,3.2,.35,lt);q('box',0,16.3,9.02,9.4,2.5,.14,'#a8926f');
  q('box',0,19.3,9.15,11.4,.25,.9,dk);q('box',0,19.55,9.2,11.6,.25,1.1,lt);for(let k=0;k<17;k++){q('box',-5.1+k*.64,19.8,9,.46,.95,.36,k%2?dk:st);q('pyr',-5.1+k*.64,20.75,9,.44,.32,.36,sh)}});
 for(const s of[-1,1]){f.put('box',s*7.35,19.3,0,.9,1.35,17,dk);f.put('box',s*7.4,19.1,0,1.2,.25,18.4,lt)}
 // four octagonal towers from flared feet to ribbed caps
 for(const s of[-1,1])for(const w of[-1,1]){const u=s*7.55,v=w*8.9,o=(y,R,h,c)=>f.put('oct',u,y,v,R,h,R,c);
  o(-1,2.75,2.1,lt);o(1.1,2.6,.3,dk);o(1.4,2.45,.6,lt);o(2,2.55,.25,dk);o(2.25,2.3,.7,st);o(2.95,2.4,.25,lt);o(3.2,1.98,8,st);for(let y=4.2;y<11;y+=1.06)o(y,2.01,.07,dk);
  o(11,2.15,.25,lt);o(11.25,2.4,.25,dk);o(11.5,2.6,.35,lt);o(11.85,2.35,.3,st);o(12.15,1.95,2.3,st);for(let i=0;i<8;i++){const a=i*PI/4+PI/8;f.row(u+sin(a)*1.78,v+cos(a)*1.78,a,.1,12.4,.6,1.5,1,lt,{p:1,g:sh})}
  o(14.4,2.2,.25,lt);o(14.65,2.45,.25,dk);o(14.9,2.65,.35,lt);o(15.25,2.3,.3,st);o(15.55,1.8,3.5,st);for(const y of[16.4,17.5,18.5])o(y,1.84,.08,dk);o(19,1.95,.2,lt);o(19.2,2.15,.25,dk);o(19.45,1.75,.3,lt);
  o(19.75,1.3,2.9,st);for(let i=0;i<8;i++){const a=i*PI/4+PI/8;f.row(u+sin(a)*1.19,v+cos(a)*1.19,a,.1,20.15,.5,1.75,1,lt,{p:1,g:vo});f.put('cyl',u+sin(a-PI/8)*1.3,19.75,v+cos(a-PI/8)*1.3,.1,2.9,.1,lt)}
  o(22.6,1.55,.2,lt);o(22.8,1.75,.2,dk);const D=[[1.42,.42],[1.36,.4],[1.22,.4],[1.02,.38],[.78,.34],[.52,.3]];let y=23;for(const[R,h]of D){o(y,R,h,dk);o(y+h-.08,R+.08,.1,lt);y+=h}for(let i=0;i<8;i++){const a=i*PI/4;f.put('box',u+sin(a)*1.05,23,v+cos(a)*1.05,.14,1.3,.5,lt,a)}
  f.put('onion',u,y,v,.34,.5,.34,dk);f.put('cyl',u,y+.45,v,.1,.3,.1,lt);f.put('onion',u,y+.7,v,.2,.45,.2,dk)}
 f.put('dome',0,19.3,0,5.6,1.5,5.6,'#857660');f.put('cyl',0,20.5,0,.09,8.4,.09,'#d9d9d6');
 sign(-1144,493,.649+PI,0,17.55,9.12,9,2.3,'#a8926f','#4f3f2a',['ERECTED TO COMMEMORATE THE LANDING','IN INDIA OF THEIR IMPERIAL MAJESTIES','KING GEORGE V AND QUEEN MARY','ON THE SECOND OF DECEMBER MCMXI']);
 // ---- the ground round it: dark stone setts, four lawns with light paths, low sea wall, lamp posts, launches
 const at=(u,v)=>[-1144+u*cos(.649)+v*sin(.649),493-u*sin(.649)+v*cos(.649)],sq=(u0,v0,u1,v1)=>[at(u0,v0),at(u1,v0),at(u1,v1),at(u0,v1)];
 const shore=[[-1244.3,511.8],[-1238.9,506.2],[-1229.7,501.4],[-1190.3,494.8],[-1190.7,498.4],[-1180.8,497.7],[-1156.2,527.8],[-1151.1,529],[-1148.2,526.4],[-1148.3,522.2],[-1137,513.7],[-1133.6,518.3],[-1122,509.6],[-1125.5,505],[-1115.4,497.5],[-1110.4,497.8],[-1107.4,495.1],[-1107.5,489.3],[-1132.3,456.9],[-1104.2,393]];
 flat(0,0,[...shore,[-1150,392],[-1176,398],[-1224,446],[-1236,476]]);flat(2,.05,sq(-27,-88,27,-31));
 for(const[a,b]of[[-25,-3.4],[3.4,25]])for(const[c,d]of[[-55,-33],[-85,-61]]){flat(1,.12,sq(a,c,b,d));const e=(u,v,w,D)=>{f.put('box',u,0,v,w,.62,D,'#8b7f6a');f.put('box',u,.62,v,w+.12,.1,D+.12,'#b5a88e')};for(const v of[c,d])e((a+b)/2,v,b-a,.35);for(const u of[a,b])e(u,(c+d)/2,.35,d-c);f.put('hemi',(a+b)/2,.1,(c+d)/2,2.6,.9,2.6,'#46632f');f.put('cyl',(a+b)/2,.1,(c+d)/2,3.1,.35,3.1,'#8c5a3c')
  for(const v of[c+3,d-3])palm(...at(a<0?a+1.6:b-1.6,v))}
 const L=FR(-1144,493,0);for(let i=0;i+1<shore.length;i++){const[a,b]=shore[i],[c,d]=shore[i+1],l=Math.hypot(c-a,d-b),r=-Math.atan2(d-b,c-a),x=(a+c)/2+1144,z=(b+d)/2-493;L.put('box',x,-2.5,z,l+.5,3.55,.75,'#6d675c',r);L.put('box',x,1.05,z,l+.7,.16,.95,'#99917f',r);for(let k=2;k<l-1;k+=3){const t=k/l;L.put('box',a+(c-a)*t+1144,1.2,b+(d-b)*t-493,.42,.35,.42,'#7d766a',r)}}
 for(const[u,v]of[[-32,-20],[32,-20],[-32,-45],[32,-45],[-32,-70],[32,-70],[-14,-26],[14,-26],[-58,-15],[-70,-38]]){f.put('cyl',u,0,v,.2,.9,.2,'#2c3330');f.put('cyl',u,.9,v,.08,4.2,.08,'#2c3330');f.put('box',u,4.7,v,1.5,.08,.08,'#2c3330');for(const e of[-.75,.75])f.put('hemi',u+e,4.35,v,.26,.4,.26,'#f3f0e2')}
 // launches: white hull with a red band, tyres, lower cabin, open upper deck under a canopy
 const boat=(x,z,a,k)=>{const b=FR(x,z,a),W='#e9e7df',R=['#b5342c','#1f5f8b','#2f7a4f'][k%3];b.put('box',0,.35,0,3.6,1.15,11,W);b.put('pyr',0,.35,6.6,3.4,1.15,4.6,W);b.put('box',0,1.35,0,3.72,.22,11.1,R);b.put('box',0,.3,0,3.5,.3,10.6,R);b.put('box',0,1.5,-.6,2.9,1.75,7.4,W);for(let i=-3;i<=3;i++)for(const s of[-1,1]){b.put('box',s*1.47,2.1,-.6+i*1.02,.06,.75,.75,'#27323a');b.put('disc',s*1.88,1,i*1.45,.34,.34,.16,'#1b1b1c',PI/2)}b.put('box',0,3.25,-.5,3.5,.14,8.6,W);for(const s of[-1,1]){b.put('box',s*1.7,4,-.5,.05,.06,8.4,R);b.put('box',s*1.7,3.65,-.5,.04,.05,8.4,R);for(let i=0;i<6;i++)b.put('cyl',s*1.65,3.35,-4.5+i*1.6,.045,2,.045,W)}b.put('box',0,5.3,-.5,3.6,.1,8.8,k%2?'#d9d4c4':R);b.put('box',0,3.4,2.6,1.7,1.5,1.3,W);b.put('cyl',0,5.3,1.5,.04,2.4,.04,W);b.put('box',.32,7.1,1.5,.6,.38,.03,['#e88b2c','#c8322b','#2d66a8'][k%3])};
 [[-28,24,.4],[-23,26,.4],[-17,27,.45],[27,22,-.3],[33,20,-.3],[39,19,-.25],[34,33,.1],[-36,30,.3],[-34,46,1],[-10,42,1.4],[12,48,1.2],[50,30,.6],[-62,52,1.3],[30,70,.9],[-20,78,1.5],[70,58,.4]].forEach(([u,v,a],k)=>{const[x,z]=at(u,v);boat(x,z,.649+a,k)});
}
{name('Taj Mahal Palace');hide(-1372,408,-1238,588);const f=FR(-1270,518,1.15),st='#b9ab93',tr='#e6dcc6',rf='#a4523f',o={step:3.4,w:1.7};
 f.block(-68,34,-20,0,0,25,6,st,tr,o);f.block(-68,-48,-62,-20,0,24,6,st,tr,o);f.block(14,34,-62,-20,0,24,6,st,tr,o);
 for(const u of[-68,-40,6,34])f.turret(u,0,3.2,0,30,'dome',5.2,st,tr,rf);for(const u of[-68,34])f.turret(u,-20,2.8,0,29,'dome',4.6,st,tr,rf);
 for(const[a,b]of[[-64,-44],[-36,-27],[-7,2],[10,30]]){f.put('hip',(a+b)/2,26,-10,b-a,5,17,rf);for(let i=0;i<5;i++)for(let u=a+2.5;u<b;u+=3.4){f.put('box',u,5+i*4.17,.65,2.6,.18,1.3,tr);f.put('box',u,5.2+i*4.17,1.2,2.6,.9,.1,'#8b7f6c')}}
 // middle bay and the great dome
 f.block(-29,-5,-24,2.5,0,30,7,st,tr,o);for(const[u,v]of[[-29,2.5],[-5,2.5],[-29,-24],[-5,-24]])f.turret(u,v,2,30,6,'dome',3.4,st,tr,rf);
 f.put('oct',-17,30,-11,10,6,10,st);f.put('oct',-17,35.8,-11,10.6,.6,10.6,tr);for(let i=0;i<8;i++){const a=i*PI/4+PI/8;f.row(-17+sin(a)*9.2,-11+cos(a)*9.2,a,5.6,31,1.6,3.6,2,tr)}f.put('dome',-17,36.4,-11,9.6,15,9.6,rf);for(let i=0;i<8;i++){const a=i*PI/4;for(let k=0;k<7;k++){const t=k/7,R=9.7*(1.02-t*t*.98);f.put('box',-17+sin(a)*R,36.5+15*t,-11+cos(a)*R,.5,2.3,.5,tr,a)}}
 f.put('oct',-17,51,-11,1.9,4,1.9,tr);f.put('onion',-17,55,-11,2,3,2,rf);f.put('cone',-17,57.8,-11,.2,4,.2,tr);
 for(let u=-66;u<34;u+=3.3)f.put('box',u,3.7,2.1,.25,.2,2.6,tr);f.put('box',-17,3.9,1.8,100,.18,3.4,'#cfc4ae');
 // the tower of 1973 beside it, with its rows of pointed balconies
 {const c='#d8cfbd',n=21;f.put('box',55,-1,-14,30,78,24,c);f.put('box',55,-1,-10,38,14,34,c);f.put('box',55,12.8,-10,39,.7,35,tr);for(let i=0;i<n;i++){const y=14+i*3;for(const[r,L,U,V]of[[0,30,55,-2],[PI,30,55,-26],[PI/2,24,70,-14],[-PI/2,24,40,-14]])f.row(U,V,r,L-.6,y,2.1,2.5,round_(L/3),tr,{p:1})}f.put('box',55,77,-14,31.5,1.2,25.5,tr);f.put('box',55,78,-14,18,4,12,c);f.row(55,7,0,36,2,3.6,8,7,tr,{p:1})}
 function round_(x){return Math.round(x)}}
{name('BMC Headquarters');hide(-1202,-1625,-1108,-1532);const st='#8d8064',tr='#b8ab8c',rf='#6d4a3e',o={p:1,step:3.7,w:1.9};
 {const f=FR(-1113,-1587,1.47);f.block(-34,30,-16,0,0,22,4,st,tr,o);f.put('gab',-2,22,-8,16.6,6,64.5,rf,PI/2);for(const u of[-34,-12,10])f.turret(u,0,1.7,0,25,'spire',7,st,tr,rf,{p:1});for(const u of[-23,-1,20]){f.put('gab',u,22,-.4,8,5.5,1.6,st);f.row(u,.5,0,.1,22.6,1.5,3,1,tr,{p:1})}f.put('box',-2,3.9,1.6,64,.3,3.2,tr);for(let u=-33;u<30;u+=3.7)f.put('cyl',u,0,2.9,.25,4,.25,tr)}
 {const f=FR(-1172,-1553.5,-.625);f.block(-33,31,-16,0,0,22,4,st,tr,o);f.put('gab',-1,22,-8,16.6,6,64.5,rf,PI/2);for(const u of[-33,-11,11])f.turret(u,0,1.7,0,25,'spire',7,st,tr,rf,{p:1});for(const u of[-22,0,21]){f.put('gab',u,22,-.4,8,5.5,1.6,st);f.row(u,.5,0,.1,22.6,1.5,3,1,tr,{p:1})}f.put('box',-1,3.9,1.6,64,.3,3.2,tr);for(let u=-32;u<31;u+=3.7)f.put('cyl',u,0,2.9,.25,4,.25,tr)}
 {const f=FR(-1131,-1543,.49);f.block(-9,9,-20,0,0,31,5,st,tr,{p:1,step:4.4,w:2.2});f.put('rpar',0,.4,.2,5,9,1.2,tr);f.put('parch',0,.4,1.3,5,9,1,'#23211e');f.put('gab',0,31,-.6,17,9,1.6,st);f.row(0,.3,0,.1,32.4,2.4,5,1,tr,{p:1});f.put('pyr',0,39.6,-.5,.8,3,.8,tr);
  for(const[u,v]of[[-9,0],[9,0],[-9,-20],[9,-20]])f.turret(u,v,1.9,0,36,'dome',4,st,tr,tr,{p:1});
  f.block(-5.8,5.8,-16,-4.4,31,20,2,st,tr,{p:1,step:4,w:1.8,wh:.7});for(const[u,v]of[[-5.8,-4.4],[5.8,-4.4],[-5.8,-16],[5.8,-16]])f.turret(u,v,1.05,31,23,'onion',2.6,st,tr,tr,{win:0});
  f.put('oct',0,51,-10.2,5.2,5,5.2,st);for(let i=0;i<8;i++){const a=i*PI/4+PI/8;f.row(sin(a)*4.8,-10.2+cos(a)*4.8,a,.1,51.6,1.7,3.6,1,tr,{p:1})}f.put('oct',0,55.8,-10.2,5.7,.5,5.7,tr);f.put('onion',0,56.3,-10.2,5.2,9.5,5.2,tr);f.put('cone',0,65,-10.2,.3,5.5,.3,rf)}}
{name('Bombay High Court');hide(-1604,-608,-1532,-440);const f=FR(-1594,-526,-1.722),st='#5f5a52',tr='#a89c85',rf='#7c4a3c',o={p:1,step:4,w:2.1};
 f.block(-78,78,-26,0,0,24,4,st,tr,o);for(const s of[-1,1]){f.put('gab',s*46,24,-13,27,10,62,rf,PI/2);f.block(s>0?56:-78,s>0?78:-56,-26,3,0,25,4,st,tr,o);f.put('gab',s*67,25,-11.5,23,9,30,rf);f.put('gab',s*67,25,3,22,9,.8,st);f.row(s*67,3.4,0,.1,26.4,2.4,4.6,1,tr,{p:1});f.turret(s*78,3,2,0,29,'spire',9,st,tr,rf,{p:1});f.turret(s*56,3,2,0,29,'spire',9,st,tr,rf,{p:1});
  // the two octagonal towers by the middle
  f.turret(s*17,2,4.2,0,36,'spire',14,st,tr,tr,{p:1});f.put('box',s*36,5,1.8,34,.35,3.8,tr);for(let u=20;u<54;u+=4)f.put('cyl',s*u,0,3.2,.32,5.2,.32,tr)}
 f.block(-13,13,-26,4,0,30,5,st,tr,o);f.block(-9,9,-24,-4,30,22,3,st,tr,{p:1,step:4.4,w:2.2});for(const[u,v]of[[-9,-4],[9,-4],[-9,-24],[9,-24]])f.turret(u,v,1.3,30,25,'spire',6,st,tr,tr,{win:0});f.put('hip',0,52.5,-14,18,9,20,rf);
 for(const s of[-1,1]){f.put('gab',s*13,30,4,5,5,1,st);f.put('cyl',s*13,35,4,.45,2.2,.45,tr);f.put('hemi',s*13,37.2,4,.4,.5,.4,tr)}f.put('rpar',0,.4,4.2,6,9.5,1.4,tr);f.put('parch',0,.4,5.5,6,9.5,1,'#22201d')}
{name('Rajabai Clock Tower and University Library');hide(-1612,-400,-1572,-266);const st='#b39d74',tr='#d8c8a2',o={p:1,step:3.6,w:1.9};
 {const f=FR(-1597,-377,-PI/2);f.block(-22,28,-19,-4,0,16,2,st,tr,{...o,wh:.7});f.put('gab',3,16,-11.5,16,7,51,'#8a5a47',PI/2);
  f.block(-7,7,-9,5,0,17,2,st,tr,{...o,step:7,w:3.4,wh:.75});for(const[u,v]of[[-7,5],[7,5],[-7,-9],[7,-9]])f.turret(u,v,1.2,0,20,'spire',5,st,tr,tr,{win:0});
  f.block(-5.2,5.2,-7.2,3.2,17,18,3,st,tr,{p:1,step:3.4,w:1.4,para:0});f.block(-4.7,4.7,-6.7,2.7,35,14,1,st,tr,{p:1,step:4,w:1.6,wh:.4,para:0});
  for(const[u,v,r]of[[0,2.95,0],[0,-6.95,PI],[4.95,-2,PI/2],[-4.95,-2,-PI/2]]){f.put('disc',u,45.6,v,2.3,2.3,.4,tr,r);f.put('disc',u+sin(r)*.2,45.6,v+cos(r)*.2,1.95,1.95,.3,'#f2eddc',r);f.put('box',u+sin(r)*.4,45.5,v+cos(r)*.4,.16,1.5,.08,'#1d1c1a',r);f.put('box',u+sin(r)*.4+cos(r)*.5,45.5,v+cos(r)*.4-sin(r)*.5,1.1,.15,.08,'#1d1c1a',r)}
  f.put('box',0,49,-2,11,.7,11,tr);for(const[u,v]of[[-4.7,2.7],[4.7,2.7],[-4.7,-6.7],[4.7,-6.7]])f.turret(u,v,.85,35,17.5,'spire',4.5,st,tr,tr,{win:0});
  f.turret(0,-2,3.9,49.7,13,'spire',18,st,tr,tr,{p:1})}}
{name('University Convocation Hall');hide(-1612,-296,-1576,-266);const f=FR(-1593,-268,0),st='#ab966f',tr='#d4c49e';
 f.block(-9,9,-30,0,0,17,2,st,tr,{p:1,step:4.2,w:2.2,wh:.72});f.put('gab',0,17,-15,19.6,10,31,'#8a5a47');f.put('gab',0,17,.2,18.5,10.5,1,st);f.put('disc',0,17.4,.75,3.4,3.4,.4,tr);f.put('disc',0,17.4,1,2.8,2.8,.3,'#3a4650');for(let i=0;i<6;i++)f.put('box',sin(i*PI/3)*1.4,17.4+cos(i*PI/3)*1.4-.1,1.35,.14,.2,.1,tr);for(const s of[-1,1])f.turret(s*9.4,0,1.9,0,26,'spire',9,st,tr,tr,{p:1});f.put('oct',0,-1,-30,8,17,8,st);f.put('cone',0,16,-30,8.6,8,8.6,'#8a5a47')}
{name('Chhatrapati Shivaji Maharaj Museum (CSMVS)');hide(-1378,-90,-1298,-18);const f=FR(-1345,-46,-.70),st='#8d7350',tr='#cbb084',o={step:3.8,w:2};
 f.block(-39,39,-28,0,0,17,3,st,tr,o);f.block(-12,12,-32,6,0,21,3,st,tr,{step:5,w:2.8});f.put('box',0,20.8,-13,26,.6,40,tr);
 f.put('oct',0,21,-13,10.5,5.5,10.5,st);for(let i=0;i<8;i++){const a=i*PI/4+PI/8;f.row(sin(a)*9.7,-13+cos(a)*9.7,a,6,21.6,1.6,3.6,2,tr)}f.put('oct',0,26.3,-13,11.2,.6,11.2,tr);f.put('dome',0,26.9,-13,9.6,11,9.6,'#d9d5c8');f.put('onion',0,37.6,-13,1.2,2,1.2,tr);f.put('cone',0,39.4,-13,.16,2.6,.16,tr);
 for(const[u,v]of[[-12,6],[12,6],[-12,-32],[12,-32]])f.turret(u,v,1.9,17,7,'onion',3.4,st,tr,'#d9d5c8');for(const s of[-1,1])for(const v of[0,-28])f.turret(s*39,v,2.2,0,20,'onion',3.6,st,tr,'#d9d5c8');
 for(const s of[-1,1])for(let i=0;i<4;i++){const u=s*(16.5+i*5.6);f.put('box',u,6.2,.9,3.2,.35,1.8,tr);f.put('box',u,6.5,1.7,3.2,1,.15,tr);for(const k of[-1,1])f.put('box',u+k*1.45,6.5,1.6,.2,3.4,.2,tr);f.put('hip',u,9.8,.9,3.8,1.1,2.2,tr)}
 f.put('rarch',0,.4,6.2,5,9,1.2,tr);f.put('arch',0,.4,7.3,5,9,1,'#241f19');for(let i=0;i<5;i++)f.put('box',0,-1,7.4+i*.6,9-i*.2,1.9-i*.32,1.2,tr)}
{name('Asiatic Library (Town Hall)');hide(-992,-645,-936,-550);const f=FR(-981,-600,-1.732),st='#d9d4c6',tr='#efebe0',o={step:4.6,w:1.7,sq:1,wh:.55,g:'#4a5a55'};
 f.block(-42,42,-34,0,0,16,2,st,tr,o);f.put('box',0,-1,4,30,5.6,8.5,st);f.cols(-13.2,13.2,7,4.6,10,.75,8,tr);f.put('box',0,14.6,4,30,1.7,8.4,tr);f.put('gab',0,16.2,4,30.5,4.6,8.6,tr);f.put('gab',0,16.6,8.2,25,3.4,.35,st);
 for(const s of[-1,1]){f.put('box',s*33,-1,2.5,15,5.6,5,st);f.cols(s*33-6,s*33+6,4,4.6,9.4,.62,4,tr);f.put('box',s*33,14,2.6,15,1.6,5.4,tr);f.put('gab',s*33,15.5,2.6,15.4,2.8,5.4,tr);f.put('box',s*21,3.4,.9,8,.3,2,tr)}
 for(let i=0;i<15;i++)f.put('box',0,-1,8.6+i*.42,26,5.4-i*.305,.6,i%2?'#cfc9ba':'#d8d3c6');for(const s of[-1,1])f.put('box',s*13.8,-1,11.6,1.6,4.6,7,tr);f.put('hip',0,16.6,-17,82,3,32,'#8d8a80')}
{name('Flora Fountain');const f=FR(-1448,-675,0),st='#ddd6c4',tr='#eee8d8';f.put('cyl',0,-.6,0,7.4,1.3,7.4,'#b7afa0');f.put('cyl',0,.62,0,7,.12,7,'#6fa0a4');f.put('oct',0,0,0,2.6,1.9,2.6,st);for(let i=0;i<4;i++){const a=i*PI/2+PI/4;f.put('box',sin(a)*3.5,0,cos(a)*3.5,1.5,1.3,1.5,st,a);f.put('hemi',sin(a)*3.5,1.3,cos(a)*3.5,.55,.9,.55,tr);f.put('hemi',sin(a)*3.5,2.1,cos(a)*3.5,.24,.4,.24,tr);f.put('arch',sin(a+PI/4)*2.5,.7,cos(a+PI/4)*2.5,1.2,1.1,1,'#8c8778',a+PI/4)}
 f.put('cyl',0,1.9,0,2.3,.3,2.3,tr);f.put('oct',0,2.2,0,1.2,1.7,1.2,st);f.put('cyl',0,3.9,0,1.8,.25,1.8,tr);f.put('oct',0,4.1,0,.7,1.1,.7,st);f.put('cone',0,5.2,0,.55,1.9,.55,tr);f.put('cyl',0,6.1,0,.24,.75,.24,tr);f.put('hemi',0,6.85,0,.17,.36,.17,tr);f.put('box',.32,6.5,.1,.5,.13,.13,tr)}
{name('Crawford Market');hide(-1122,-1956,-1090,-1868);const st='#a58a63',rd='#8c4d3c',tr='#d3c19a',rf='#7d4638';
 {const f=FR(-1114,-1911,-PI/2);f.block(-42,42,-20,0,0,11,2,st,tr,{step:4.6,w:2.6,p:1});for(let i=0;i<9;i++)f.put('box',0,1.4+i*1.2,-10,84.2,.28,20.2,rd);f.put('gab',0,11.4,-10,22,8,85,rf,PI/2);for(const u of[-28,0,28]){f.put('gab',u,11,0,13,8,1.4,st);f.put('disc',u,14.2,.8,1.6,1.6,.3,tr);f.put('disc',u,14.2,.95,1.25,1.25,.25,'#39434a');for(const k of[-1,0,1]){f.put('rpar',u+k*4,.3,.2,3,6.6,.7,tr);f.put('parch',u+k*4,.3,.85,3,6.6,1,'#26221d')}}}
 {const f=FR(-1117,-1950,-PI*.75);f.block(-4.5,4.5,-9,0,0,16,2,st,tr,{p:1,step:4.5,w:2.4});f.block(-3.7,3.7,-8.2,-.8,16,13,2,st,tr,{p:1,step:4,w:1.6,para:0});for(let i=0;i<8;i++)f.put('box',0,17+i*1.5,-4.5,7.5,.3,7.5,rd);for(const[u,v,r]of[[0,-.65,0],[3.85,-4.5,PI/2],[-3.85,-4.5,-PI/2],[0,-8.35,PI]]){f.put('disc',u,26.6,v,1.6,1.6,.35,tr,r);f.put('disc',u+sin(r)*.16,26.6,v+cos(r)*.16,1.3,1.3,.3,'#f0ead8',r)}f.put('box',0,29,-4.5,9,.6,9,tr);f.put('pyr',0,29.6,-4.5,8.4,10,8.4,rf);f.put('cone',0,39,-4.5,.15,2,.15,tr)}}
