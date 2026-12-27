/* Fort and Colaba. Proportions from general knowledge of the buildings and the map's outlines; not measured from photos unless said */
{/* Gateway of India: every height and width read off Wikimedia Commons "Mumbai 03-2016 30 Gateway of India.jpg" (front, square on) and "Gateway of India aerial view.jpg"; scale from the published 26 m and the mapped outline. The two long faces are alike */
 name('Gateway of India');hide(-1172,470,-1116,518);hide(-1112,380,-1098,395);const f=FR(-1144,493,.649),st='#8f7a5c',lt='#9d8767',dk='#66553f',sh='#43372a',ja='#a28c6c',vo='#1d1914';
 const both=g=>{for(const w of[-1,1])g(w,(p,u,y,v,W,H,D,c)=>f.put(p,u,y,w*v,W,H,D,c,w<0?PI:0))};
 // stepped plinth
 f.put('box',0,-1,0,46.5,1.45,22.5,'#746a58');f.put('box',0,-1,0,45,1.75,21,'#83765f');const B=.75;
 // the tall sunk panel of a side bay, on the fronts and (Commons: "Gateway of India from Taj front road") on the short ends
 const panel=(q,c)=>{
  // the tall sunk panel: raised frame round it, two mouldings
  for(const e of[-1,1]){q('box',c+e*3.45,B+.8,8.6,.42,9,.5,lt);q('box',c+e*3,B+.8,8.52,.2,8.7,.3,dk)}q('box',c,10.1,8.6,7.3,.42,.5,lt);q('box',c,9.85,8.52,6.2,.2,.3,dk);
  for(const e of[-1,1]){q('disc',c+e*2.35,9.2,8.6,.3,.3,.2,lt);q('disc',c+e*2.35,9.2,8.7,.15,.15,.2,dk)}
  // upper pointed arch with its stone lattice
  q('rpar',c,5.6,8.56,4.1,3.75,.42,lt);q('parch',c,5.6,8.62,4.1,3.75,1,vo);for(let k=-6;k<=6;k++){const x=k*.29,H=3.45*Math.sqrt(Math.max(0,1-(x/2.05)**2))*.96;q('box',c+x,5.6,8.68,.085,Math.max(.3,H),.12,ja)}for(let k=0;k<11;k++){const y=k*.31,W=3.95*Math.min(1,Math.sqrt(Math.max(0,1-((y-1.2)/2.4)**2*(y>1.2?1:0))));q('box',c,5.62+y,8.7,W,.085,.12,ja)}
  q('box',c,5.25,8.62,5.6,.35,.6,lt);
  // door: carved square frame, cusped arch, dark inside, strips of pierced stone beside it
  q('box',c,B,8.55,4,4.35,.5,lt);q('box',c,B,8.62,3.5,4.05,.5,st);q('box',c,B,8.7,2.9,3.75,.5,dk);q('rpar',c,B,8.75,2.05,3.35,.45,lt);q('parch',c,B,9.05,2.05,3.35,1,vo);
  for(const e of[-1,1]){q('box',c+e*2.5,B+.9,8.6,.62,7.6,.35,sh);for(let y=1.9;y<9;y+=.62){q('pyr',c+e*2.5,y,8.78,.42,.34,.16,ja);q('box',c+e*2.5,y+.44,8.78,.56,.07,.16,ja)}}
 };
 // side halls, solid behind their carved fronts
 for(const s of[-1,1]){f.put('box',s*14.2,0,0,11.8,16,17,st);
  // stone courses
  for(let y=1.9;y<10.4;y+=1.06)f.put('box',s*14.2,y,0,11.86,.07,17.06,dk);
  f.put('box',s*14.2,B,0,12.2,.8,17.5,lt);f.put('box',s*14.2,B+.8,0,12,.25,17.3,dk)}
 both((w,q)=>{for(const s of[-1,1]){const c=s*13.4;
  panel(q,c);
  // heavy cornice on carved brackets
  for(let k=0;k<9;k++){const u=s*(9.35+k*1.27);q('box',u,10.35,8.95,.34,.45,.9,dk);q('box',u,10.7,9.2,.36,.45,1.4,lt);q('box',u,11.05,9.45,.38,.4,1.9,st);q('hemi',u,10.1,8.95,.2,-.25,.2,dk)}
  q('box',s*14.6,11.45,9.4,13.4,.28,2.6,lt);q('box',s*14.8,11.73,9.6,13.8,.2,3.1,dk);q('box',s*14.5,11.93,9.1,13,.3,1.9,st);
  // attic: pierced band, carved frieze, cornice, cresting
  q('box',s*14.2,12.2,8.6,11.9,.22,.5,lt);for(let k=0;k<17;k++)q('pyr',s*(8.7+k*.69),12.45,8.62,.5,.5,.2,ja);q('box',s*14.2,13,8.6,11.9,.15,.45,lt);
  q('box',c,13.25,8.56,6.6,1.25,.3,sh);for(let k=0;k<12;k++){const u=c-3.02+k*.55;q('onion',u,13.32,8.74,.2,.62,.1,ja);q('pyr',u,13.95,8.74,.4,.45,.12,ja);q('disc',u+.27,13.6,8.72,.12,.12,.12,ja)}for(const y of[13.18,14.5])q('box',c,y,8.68,6.9,.12,.3,lt);
  q('box',s*14.3,14.75,8.75,12.4,.25,.9,dk);q('box',s*14.35,15,8.9,12.8,.28,1.3,lt);q('box',s*14.2,15.28,8.45,12,.35,.5,st);for(let k=0;k<20;k++)q('box',s*(8.6+k*.6),15.6,8.45,.42,.62,.34,k%2?dk:st);q('box',s*14.2,16.2,8.45,12,.12,.5,dk)}});
 for(const s of[-1,1]){// short ends: three arches, the same bands carried round
  const e=(p,y,v,o,W,H,D,c)=>f.put(p,s*(20.1+o),y,v,W,H,D,c,s*PI/2);
  panel((p,u,y,v,W,H,D,c)=>e(p,y,u,v-8.5,W,H,D,c),0);
  e('box',13.25,0,.08,6.6,1.25,.3,sh);for(let k=0;k<12;k++){const v=-3.02+k*.55;e('onion',13.32,v,.26,.2,.62,.1,ja);e('pyr',13.95,v,.26,.4,.45,.12,ja);e('disc',13.6,v+.27,.24,.12,.12,.12,ja)}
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
 flat(0,0,[...shore,[-1150,392],[-1176,398],[-1226,444],[-1229.5,458],[-1236,476]]);flat(2,.05,sq(-27,-88,27,-31));
 for(const[a,b]of[[-25,-3.4],[3.4,25]])for(const[c,d]of[[-55,-33],[-85,-61]]){flat(1,.12,sq(a,c,b,d));const e=(u,v,w,D)=>{f.put('box',u,0,v,w,.62,D,'#8b7f6a');f.put('box',u,.62,v,w+.12,.1,D+.12,'#b5a88e')};for(const v of[c,d])e((a+b)/2,v,b-a,.35);for(const u of[a,b])e(u,(c+d)/2,.35,d-c);f.put('hemi',(a+b)/2,.1,(c+d)/2,2.6,.9,2.6,'#46632f');f.put('cyl',(a+b)/2,.1,(c+d)/2,3.1,.35,3.1,'#8c5a3c')
  for(const v of[c+3,d-3])palm(...at(a<0?a+1.6:b-1.6,v))}
 const L=FR(-1144,493,0);for(let i=0;i+1<shore.length;i++){const[a,b]=shore[i],[c,d]=shore[i+1],l=Math.hypot(c-a,d-b),r=-Math.atan2(d-b,c-a),x=(a+c)/2+1144,z=(b+d)/2-493;L.put('box',x,-2.5,z,l+.5,3.55,.75,'#6d675c',r);L.put('box',x,1.05,z,l+.7,.16,.95,'#99917f',r);for(let k=2;k<l-1;k+=3){const t=k/l;L.put('box',a+(c-a)*t+1144,1.2,b+(d-b)*t-493,.42,.35,.42,'#7d766a',r)}}
 for(const[u,v]of[[-32,-20],[32,-20],[-32,-45],[32,-45],[-32,-70],[32,-70],[-14,-26],[14,-26],[-58,-15],[-70,-38]]){f.put('oct',u,0,v,.32,.5,.32,'#23292a');f.put('cyl',u,.5,v,.13,.9,.13,'#23292a');f.put('cyl',u,1.4,v,.07,3.4,.07,'#23292a');for(let i=0;i<4;i++){const a=i*PI/2,x=u+sin(a)*.62,z=v+cos(a)*.62;f.rod([u,4.3,v],[x,4.75,z],.035,'#23292a');f.put('oct',x,4.75,z,.15,.42,.15,'#f3f0e2');f.put('cone',x,5.17,z,.2,.22,.2,'#23292a')}f.put('oct',u,4.8,v,.17,.5,.17,'#f3f0e2');f.put('cone',u,5.3,v,.23,.3,.23,'#23292a')}
 for(const s of[-1,1])for(let k=0;k<16;k++){const u=-26+k*3.47;if(s<0&&Math.abs(u)<7)continue;const v=s*14.2;f.put('cyl',u,0,v,.09,1,.09,'#23292a');if(k<15&&!(s<0&&Math.abs(u+3.47)<7)){f.rod([u,.92,v],[u+1.73,.62,v],.03,'#d8d3c4');f.rod([u+1.73,.62,v],[u+3.47,.92,v],.03,'#d8d3c4')}}
 // the promenade south along the Taj: stone paving, wall on the water, lamps
 flat(0,0,[[-1244.3,511.8],[-1410.1,890.6],[-1416,888],[-1250,509]]);{const a=[-1244.3,511.8],b=[-1410.1,890.6],l=Math.hypot(b[0]-a[0],b[1]-a[1]),r=-Math.atan2(b[1]-a[1],b[0]-a[0]),P=t=>[a[0]+(b[0]-a[0])*t+1144,a[1]+(b[1]-a[1])*t-493];for(let i=0;i<20;i++){const[x,z]=P((i+.5)/20);L.put('box',x,-2.5,z,l/20+.1,3.55,.75,'#6d675c',r);L.put('box',x,1.05,z,l/20+.1,.16,.95,'#99917f',r)}for(let k=6;k<l;k+=24){const[x,z]=P(k/l);L.put('cyl',x-1.6,0,z-.7,.17,.9,.17,'#2c3330');L.put('cyl',x-1.6,.9,z-.7,.07,4.2,.07,'#2c3330');L.put('hemi',x-1.6,5,z-.7,.3,.45,.3,'#f3f0e2')}}
 // launches: white hull with a red band, tyres, lower cabin, open upper deck under a canopy
 const boat=(x,z,a,k)=>{const b=FR(x,z,a),W='#e9e7df',R=['#b5342c','#1f5f8b','#2f7a4f'][k%3];b.put('box',0,.35,0,3.6,1.15,11,W);b.put('pyr',0,.35,6.6,3.4,1.15,4.6,W);b.put('box',0,1.35,0,3.72,.22,11.1,R);b.put('box',0,.3,0,3.5,.3,10.6,R);b.put('box',0,1.5,-.6,2.9,1.75,7.4,W);for(let i=-3;i<=3;i++)for(const s of[-1,1]){b.put('box',s*1.47,2.1,-.6+i*1.02,.06,.75,.75,'#27323a');b.put('disc',s*1.88,1,i*1.45,.34,.34,.16,'#1b1b1c',PI/2)}b.put('box',0,3.25,-.5,3.5,.14,8.6,W);for(const s of[-1,1]){b.put('box',s*1.7,4,-.5,.05,.06,8.4,R);b.put('box',s*1.7,3.65,-.5,.04,.05,8.4,R);for(let i=0;i<6;i++)b.put('cyl',s*1.65,3.35,-4.5+i*1.6,.045,2,.045,W)}b.put('box',0,5.3,-.5,3.6,.1,8.8,k%2?'#d9d4c4':R);b.put('box',0,3.4,2.6,1.7,1.5,1.3,W);b.put('cyl',0,5.3,1.5,.04,2.4,.04,W);b.put('box',.32,7.1,1.5,.6,.38,.03,['#e88b2c','#c8322b','#2d66a8'][k%3])};
 [[-28,24,.4],[-23,26,.4],[-17,27,.45],[27,22,-.3],[33,20,-.3],[39,19,-.25],[34,33,.1],[-36,30,.3],[-34,46,1],[-10,42,1.4],[12,48,1.2],[50,30,.6],[-62,52,1.3],[30,70,.9],[-20,78,1.5],[70,58,.4]].forEach(([u,v,a],k)=>{const[x,z]=at(u,v);boat(x,z,.649+a,k)});
}
{/* Taj Mahal Palace: sea front read off Wikimedia Commons "Taj Mahal Palace Hotel Seaside View.jpg" (order and number of bays, storeys, colours), fitted to the mapped outline (111 m of front). Heights scaled from the same photo. Sides carry the same bays; the back is plain */
 name('Taj Mahal Palace');hide(-1372,408,-1238,588);const A0=1.147,f=FR(-1270,518,A0),S=FR(-1296.7,583.4,A0-PI/2),st='#6f675a',cr='#cbb688',c2='#b39d70',rf='#8c4236',dm='#9c342d',wf='#d9d4c4',gl='#39444b',dk='#2b2723';
 // body and roofs
 f.put('box',-15,-1,-10.7,111,32,26.6,st);f.put('box',-57.2,-1,-46,27,32,53,st);f.put('box',-15,-1,-10.6,111.6,1.9,27.2,'#5d564b');f.put('hip',-15,31,-10.7,109,4.6,24,rf);f.put('hip',-57.2,31,-47,24.5,4.6,50,rf);
 // one window: cream surround, white frame, dark glass; round-headed or square
 const win=(q,u,y,w,h,r=1)=>{q(r?'rarch':'box',u,y,.06,w+.5,r?h+.3:h+.45,.3,cr);if(r)q('arch',u,y,.2,w,h,1,wf);else q('box',u,y,.12,w,h,.32,wf);const n=w>1.7?3:2,W=(w-.12*(n+1))/n;for(let i=0;i<n;i++)q('box',u+(i-(n-1)/2)*(W+.12),y+.12,.2,W,h*(r?.62:.9),.34,gl)};
 const bal=(q,u,y,L,d)=>{q('box',u,y-.22,d/2,L,.22,d,cr);q('box',u,y+.85,d-.08,L,.13,.18,cr);const n=Math.max(3,Math.round(L/.42));for(let i=0;i<n;i++)q('box',u-L/2+(i+.5)*L/n,y,d-.08,.13,.86,.12,cr)};
 // an ordinary bay: arcade, a pair of arched windows, three oriels one above the other each under its own tiled hood, an arched window, the attic with a small gable
 const bay=(q,u,p)=>{q('rarch',u,0,.1,p*.76,4.35,.5,cr);q('arch',u,0,.3,p*.76,4.35,1,dk);
  for(const e of[-1,1])win(q,u+e*p*.2,5.5,1.25,2.7);bal(q,u,5.35,p*.86,.75);
  for(let k=0;k<3;k++){const y=9.9+k*4.55;for(const e of[-.9,.9]){q('box',u+e,y-.9,.4,.22,.5,.8,c2);q('box',u+e,y-.45,.55,.22,.45,1.1,cr)}q('box',u,y,.75,2.7,2.95,1.5,cr);q('box',u,y,.78,2.9,.18,1.66,c2);for(let i=-1;i<2;i++)q('box',u+i*.8,y+1.15,1.38,.62,1.5,.3,gl);for(let i=-1;i<2;i++)q('box',u+i*.8,y+.3,1.4,.62,.65,.24,c2);for(const e of[-1,1])q('box',u+e*1.36,y+1.15,.75,.06,1.5,.85,gl);q('hip',u,y+2.95,.75,3.5,.85,2.5,rf);for(const e of[-1,1])q('box',u+e*p*.38,y+.9,.1,.5,1.7,.3,wf)}
  win(q,u,23.7,1.9,2.7);q('gab',u,27.1,.5,2.6,.9,1.1,cr);for(let i=-1;i<2;i++)q('box',u+i*p*.3,28.85,.12,p*.2,1.5,.35,gl);q('gab',u,30.9,.1,2.9,1.7,.9,cr);q('cone',u,32.4,.1,.12,1.3,.12,dk)};
 // courses that run along a whole front
 const bands=(q,u,L)=>{for(const[y,h,d,c]of[[4.75,.32,.7,cr],[8.9,.22,.35,c2],[23,.28,.5,cr],[27.95,.3,1,cr],[30.55,.45,1.3,cr]])q('box',u,y,.1,L,h,d,c);q('box',u,28.25,.5,L,.6,.12,cr);for(let y=6;y<27;y+=1.45)q('box',u,y,.02,L,.09,.12,'#7d735f')};
 const F=(o,v=2.6)=>(p,u,y,w,W,H,D,c,r=0)=>o.put(p,u,y,v+w,W,H,D,c,r),q=F(f),s=F(S,0);
 for(const[a,b]of[[-50.5,-23.5],[-6.5,20.5]]){const p=(b-a)/6;bands(q,(a+b)/2,b-a);for(let i=0;i<6;i++)bay(q,a+(i+.5)*p,p)}
 // open loggias next to the corner towers: big glazed arches below, four tiers of cream balconies, gable on top
 for(const u of[-56.6,26.8]){q('box',u,0,.35,11.6,31.6,.9,st);bands((...z)=>{z[3]+=.5;q(...z)},u,11.6);for(const e of[-1,1]){const x=u+e*2.75;q('rarch',x,0,.9,4.5,4.4,.5,cr);q('arch',x,0,1.1,4.5,4.4,1,dk);q('rarch',x,5.4,.9,4.1,3.3,.4,cr);q('arch',x,5.4,1.05,4.1,3.3,1,'#2f6f86');for(let i=-1;i<2;i++)q('box',x+i*.95,5.4,1.12,.14,2.9,1.05,wf)}
  for(let k=0;k<5;k++){const y=9.7+k*4.3;q('box',u,y,.95,5.8,3.3,.5,k?'#332d27':st);if(!k)for(let i=-1;i<2;i++)win((...z)=>{z[3]+=.9;q(...z)},u+i*2,y+.2,1.35,2.5);else{bal((...z)=>{z[3]+=.7;q(...z)},u,y,6.3,1.5);for(let i=0;i<5;i++)q('box',u-3+i*1.5,y,2.05,.2,3.4,.2,cr);for(let i=0;i<4;i++)q('rarch',u-2.25+i*1.5,y+2.1,2.05,1.25,1.05,.16,cr);q('box',u,y+3.3,1.4,6.5,.3,1.6,cr)}for(const e of[-1,1])win((...z)=>{z[3]+=.75;q(...z)},u+e*4.5,y+.2,1.4,2.5,k%2)}
  q('gab',u,31.4,1,7.4,3.4,1.6,cr);q('gab',u,31.6,1.2,5.4,2.4,1.6,rf);q('cone',u,34.6,1,.14,1.7,.14,dk)}
 // the middle: three bays, tall traceried window, gable
 {const u=-15;q('box',u,0,.5,17.4,35,3.2,st);const m=(...z)=>{z[3]+=2.1;q(...z)};bands(m,u,17.4);for(const e of[-1,0,1]){const x=u+e*5.5;m('rarch',x,0,.1,4.4,4.4,.5,cr);m('arch',x,0,.3,4.4,4.4,1,dk);m('box',x,5.3,.1,4.3,3.3,.3,cr);for(let i=-1;i<2;i++)m('box',x+i*1.3,5.6,.2,1.1,2.6,.3,gl);
   for(let k=0;k<4;k++){const y=9.7+k*4.4;if(!e&&k==3)continue;for(const i of e?[-.95,.95]:[-1.35,0,1.35])win(m,x+i,y+.3,1.1,2.6);bal(m,x,y,4.7,1.1)}m('box',x+(e||1)*2.75,5,.2,.55,26,.6,c2)}
  m('rpar',u,22.6,.15,4.9,7.6,.4,cr);m('parch',u,22.6,.4,4.9,7.6,1,wf);for(const i of[-1.35,0,1.35])m('parch',u+i,22.7,.55,1.1,i?4:5.4,1,gl);m('disc',u,28.3,.75,.6,.6,.3,gl);bal(m,u,22.5,5.4,1.2);
  m('gab',u,33.4,-.6,8,4.2,2,cr);m('gab',u,33.8,-.35,5.6,2.7,2,st);for(const e of[-1,1]){m('hip',u+e*6.3,34.6,-1,5.4,3,5,rf);m('box',u+e*6.3,31.6,-.8,4.6,3,4,cr);for(let i=-1;i<2;i++)m('box',u+e*6.3+i*1.3,32.2,1.25,.95,1.7,.2,gl)}}
 // drum, great dome, lantern and four small domed turrets
 {const u=-15,v=-9;f.put('box',u,31,v,21,6,21,st);f.put('hip',u,36.8,v,23,3.4,23,rf);f.put('oct',u,37.6,v,9.2,11,9.2,st);for(const[y,R,h]of[[39,9.6,.4],[44.8,9.5,.3],[47.6,9.9,.5],[48.1,10.3,.35]])f.put('oct',u,y,v,R,h,R,cr);
  for(let i=0;i<8;i++){const a=i*PI/4+PI/8;f.row(u+sin(a)*8.55,v+cos(a)*8.55,a,6.2,40.2,1.45,4,3,cr,{g:gl});for(const e of[-1,1])f.put('cyl',u+sin(a)*8.8+cos(a)*3.3*e,39,v+cos(a)*8.8-sin(a)*3.3*e,.3,8.8,.3,cr)}
  f.put('dome',u,48.4,v,8.2,11,8.2,dm);for(let i=0;i<8;i++){const a=i*PI/4;let P=null;for(let k=0;k<=8;k++){const g=k/8*PI/2*.96,p=[u+sin(a)*8.26*cos(g),48.4+11.05*sin(g),v+cos(a)*8.26*cos(g)];if(P)f.rod(P,p,.13,'#a8433b');P=p}}
  f.put('oct',u,58.8,v,1.9,.6,1.9,cr);f.put('oct',u,59.4,v,1.15,3.6,1.15,gl);for(let i=0;i<8;i++){const a=i*PI/4;f.put('cyl',u+sin(a)*1.45,59.4,v+cos(a)*1.45,.16,3.6,.16,cr)}f.put('oct',u,63,v,2,.45,2,cr);f.put('onion',u,63.4,v,1.6,2.6,1.6,dm);f.put('cone',u,65.7,v,.16,3,.16,cr);
  for(const a of[-1,1])for(const b of[-1,1]){const x=u+a*8.6,z=v+b*8.6;f.put('oct',x,36,z,2.4,9.8,2.4,st);for(let i=0;i<8;i++){const g=i*PI/4+PI/8;f.row(x+sin(g)*2.2,z+cos(g)*2.2,g,.1,40.6,.95,3.3,1,cr,{g:gl})}for(const y of[39.6,44.8,45.8])f.put('oct',x,y,z,2.75,.35,2.75,cr);f.put('dome',x,46.1,z,2.35,3.4,2.35,dm);f.put('cone',x,49.3,z,.18,2.6,.18,cr)}}
 // round corner towers: shaft, balcony on brackets, tall upper arcade, ribbed onion dome, gilt spike
 for(const[u,v]of[[-67.4,-.4],[37.2,-.4]]){const c=(y,R,h,k)=>f.put('cyl',u,y,v,R,h,R,k),ring=(n,y,R,w,h,k)=>{for(let i=0;i<n;i++){const a=(i+.5)*2*PI/n;f.row(u+sin(a)*R,v+cos(a)*R,a,.1,y,w,h,1,cr,{g:k??gl})}};
  c(-1,5.4,16.5,st);for(const y of[4.75,9,13.2])c(y,5.6,.32,cr);ring(10,.1,5.15,2.1,4.1,dk);ring(12,5.5,5.2,1.35,2.6);ring(12,9.8,5.2,1.25,2.4);
  c(14.7,5.7,.5,c2);c(15.2,6.1,.5,cr);c(15.7,6.4,.35,cr);for(let i=0;i<44;i++){const a=i*2*PI/44;f.put('box',u+sin(a)*6.2,16.05,v+cos(a)*6.2,.16,.95,.14,cr,a)}for(let i=0;i<16;i++){const a=(i+.5)*2*PI/16;f.put('box',u+sin(a)*6.2,17,v+cos(a)*6.2,2.5,.15,.22,cr,a)}
  c(15.5,4.3,13,st);ring(10,16.6,4.1,1.2,2.6);ring(10,21,4.1,1.1,2.4);for(const y of[20,24.3])c(y,4.5,.28,cr);c(25.2,4.7,.4,cr);c(25.6,4,6.6,cr);ring(10,26.4,3.85,1.4,4.4);c(31.6,4.6,.4,cr);c(32,4.9,.35,c2);
  const D=[[4.05,.75],[4.45,.8],[4.6,.8],[4.45,.8],[4.05,.75],[3.4,.65],[2.5,.55],[1.5,.45]];let y=32.35;for(const[R,h]of D){c(y,R,h,dm);c(y+h-.1,R+.07,.1,'#b04a40');y+=h}c(y,.8,.4,cr);f.put('onion',u,y+.3,v,.6,1,.6,cr);f.put('cone',u,y+1.1,v,.2,3.6,.2,'#c9a24a')}
 // south side, 75 m back from the sea: the same bays; a round tower at its far end
 bands(s,-39,62);for(let i=0;i<11;i++)bay(s,-67.5+i*5.65,5.65);S.turret(-73.5,-1.6,3.6,0,30,'dome',5,st,cr,dm);
 // back and court sides: plain rows
 f.block(-43.6,40.4,-24.2,-23.6,0,30.6,7,st,cr,{sides:'b',step:4.2,w:1.7,para:0});f.block(-43.8,-43.2,-72,-24.5,0,30.6,7,st,cr,{sides:'r',step:4.2,w:1.7,para:0});f.block(-70,-44,-72.9,-72.3,0,30.6,7,st,cr,{sides:'b',step:4.2,w:1.7,para:0});f.block(40,40.6,-23,-3,0,30.6,7,st,cr,{sides:'r',step:4.2,w:1.7,para:0});
 // the tower of 1973 beside it: pale, rows of pointed windows, tall open arches at the foot, flaring crown
 {const c='#cfc4b0',c3='#e0d6c3',U=60.5,V=-13;f.put('box',U,-1,V,19,76,22,c);f.put('box',43+14.5,-1,-38,29,14,46,c);f.put('box',57.5,12.6,-38,30,.7,47,c3);f.put('box',U,-1,-3,19.6,11,8,c);f.put('box',U,9.6,-2.6,20.6,.8,9,c3);for(let i=0;i<5;i++){q('rpar',U-7.6+i*3.8,.1,-1.5,2.9,8.4,.4,c3);q('parch',U-7.6+i*3.8,.1,-1.3,2.9,8.4,1,gl)}
  for(let i=0;i<19;i++){const y=12.4+i*3.12;for(const[r,L,a,b,n]of[[0,18.6,U,V+11,6],[PI,18.6,U,V-11,6],[PI/2,21.6,U+9.5,V,7],[-PI/2,21.6,U-9.5,V,7]]){f.row(a,b,r,L,y,1.75,2.35,n,c3,{p:1,g:gl});f.put('box',a+sin(r)*.35,y-.35,b+cos(r)*.35,L,.22,.8,c3,r)}}
  for(const[r,L,a,b,n]of[[0,18.6,U,V+11,6],[PI,18.6,U,V-11,6],[PI/2,21.6,U+9.5,V,7],[-PI/2,21.6,U-9.5,V,7]])f.row(a,b,r,L,71.6,2,3.2,n,c3,{p:1,g:gl});for(let k=0;k<4;k++)f.put('box',U,75+k*.7,V,19.6+k*1.1,.7,22.6+k*1.1,k%2?c:c3);f.put('box',U,77.8,V,10,3.6,9,c)}
}
{/* Royal Bombay Yacht Club, residential chambers: seen on Wikimedia Commons "Royal Bombay Yacht Club outside view.jpg" and "Yacht Club Mumbai.jpg" (round corner tower with gallery and cone, grey bands and arch rings on brown brick, two-storey arcaded porch). Which corner has the tower is worked out from the chamfer in the mapped outline and the light in the photos; the other three sides are plain rows */
 name('Royal Bombay Yacht Club');hide(-1282,324,-1267,340);const f=FR(-1253,318.5,2.198),st='#85674e',tr='#c3bdae',rf='#6d6a66',gl='#333c43',wf='#dcd8cc',H=4.5;
 f.put('box',0,-1,-24.5,20,24,49,st);f.put('box',0,-1,-24.5,20.5,1.9,49.5,'#8f897c');
 // window: grey ring, brick reveal, white frame
 const win=(P,u,y,w,h)=>{P('rarch',u,y,.05,w+.75,h+.4,.3,tr);P('arch',u,y,.2,w,h,1,wf);for(const e of[-1,1])P('box',u+e*w*.23,y+.1,.21,w*.36,h*.72,.3,gl);P('box',u,y-.25,.2,w+.7,.22,.5,tr)};
 const side=(P,L,n)=>{for(let k=1;k<5;k++)P('box',0,k*H+.05,.05,L,.28,.35,tr);for(let k=0;k<5;k++)P('box',0,k*H+2.55,.02,L,.16,.2,tr);for(let i=0;i<n;i++){const u=((i+.5)/n-.5)*L;for(let k=0;k<5;k++){if(k==4)for(const e of[-1,1])win(P,u+e*.75,k*H+.95,1,2.5);else win(P,u,k*H+1,1.5,2.7)}}
  P('box',0,22.6,.1,L+.4,.35,1,tr);P('box',0,22.95,.2,L+.6,.25,1.3,tr);for(let i=0;i<L/1.1;i++)P('box',-L/2+.55+i*1.1,22.25,.25,.35,.38,.6,tr);P('box',0,24.05,.1,L,.2,.4,tr);for(let i=0;i<L/.62;i++)P('box',-L/2+.3+i*.62,23.2,.1,.24,.85,.24,tr)};
 side((p,u,y,v,w,h,d,c)=>f.put(p,u,y,v,w,h,d,c),20,4);side((p,u,y,v,w,h,d,c)=>f.put(p,-10-v,y,-24.5+u,w,h,d,c,-PI/2),49,10);side((p,u,y,v,w,h,d,c)=>f.put(p,10+v,y,-24.5-u,w,h,d,c,PI/2),49,10);side((p,u,y,v,w,h,d,c)=>f.put(p,-u,y,-49-v,w,h,d,c,PI),20,4);
 f.put('hip',0,24,-28,17,4.2,38,rf);f.put('box',2,23,-6,6.5,2.6,6.5,st);f.put('pyr',2,25.6,-6,7.4,4,7.4,rf);f.put('cone',2,29.4,-6,.12,1.6,.12,tr);
 // the round tower
 {const u=-9.2,v=-1.2,c=(y,R,h,k)=>f.put('cyl',u,y,v,R,h,R,k),W=(P,n,y,R,w,h)=>{for(let i=0;i<n;i++){const a=(i+.5)*2*PI/n;P(a,u+sin(a)*R,v+cos(a)*R,y,w,h)}};
  c(-1,4.6,23.5,st);for(let k=1;k<5;k++)c(k*H+.05,4.75,.3,tr);for(let k=0;k<5;k++)c(k*H+2.55,4.66,.16,tr);
  for(let k=0;k<5;k++)for(let i=0;i<9;i++){const a=(i+.5)*2*PI/9;f.row(u+sin(a)*4.42,v+cos(a)*4.42,a,.1,k*H+.95,1.15,k==4?2.9:2.4,1,tr,{g:gl,sq:k==0||k==3})}
  for(let i=0;i<26;i++){const a=i*2*PI/26;f.put('box',u+sin(a)*4.8,22.1,v+cos(a)*4.8,.32,.8,.8,tr,a)}c(22.9,5.3,.35,tr);c(23.25,4.9,2.3,tr);for(let i=0;i<22;i++){const a=i*2*PI/22;f.row(u+sin(a)*4.78,v+cos(a)*4.78,a,.1,23.6,.75,1.45,1,tr,{g:gl})}c(25.5,5.5,.3,tr);c(25.8,5.2,.25,'#a9a396');f.put('cone',u,26,v,4.7,5.6,4.7,rf);f.put('cone',u,31.4,v,.14,2,.14,tr)}
 // the porch, two storeys, three wide arches each
 {const u=4.2;f.put('box',u,-1,2.6,11,10.3,5.2,st);for(const y of[4.4,9])f.put('box',u,y,2.7,11.4,.35,5.8,tr);for(let k=0;k<2;k++)for(let i=-1;i<2;i++){f.put('rarch',u+i*3.4,k*4.75+.1,5.12,2.9,3.7,.35,tr);f.put('arch',u+i*3.4,k*4.75+.1,5.3,2.55,3.5,1,k?gl:'#24201c');if(k)for(const e of[-.5,.5])f.put('box',u+i*3.4+e,4.9,5.34,.1,3,1,wf)}for(const s of[-1,1])for(let k=0;k<2;k++){f.put('rarch',u+s*5.42,k*4.75+.1,2.6,2.9,3.7,.35,tr,s*PI/2);f.put('arch',u+s*5.6,k*4.75+.1,2.6,2.55,3.5,1,'#24201c',s*PI/2)}
  for(let i=0;i<18;i++)f.put('box',u-5.4+i*.635,9.35,5.3,.24,.85,.24,tr);f.put('box',u,10.2,5.3,11.4,.2,.4,tr)}
 // paved yard round the building
 {const Y=(u,v)=>[-1253-u*.587+v*.81,318.5-u*.81-v*.587];flat(0,.06,[Y(-17.5,-53),Y(17.5,-53),Y(17.5,9.5),Y(-17.5,9.5)])}
 // low wall and gate posts on the road
 for(let i=0;i<9;i++)if(i!=4)f.put('box',-16+i*4,-.5,9.5,3.7,1.6,.35,'#8f897c');for(const s of[-1,1]){f.put('box',s*2.2,-.5,9.5,.7,2.8,.7,tr);f.put('pyr',s*2.2,2.3,9.5,.9,.5,.9,tr)}
}
{/* Regal Cinema: front read off Wikimedia Commons "Front view of Regal Cinema, Colaba, Mumbai.jpg", the Shivaji Marg side off "Side view of Regal Cinema, Colaba, Mumbai.jpg", on the mapped outline. Film posters are left as plain coloured panels */
 name('Regal Cinema');hide(-1362,190,-1352,208);const A=2.251,f=FR(-1340.2,195,A),g=FR(-1369.5,181,A+PI/2),c='#d6b26a',c2='#c39c55',dk='#8a6a38',gl='#4a565c',wf='#e4dfd0',sl='#77736c';
 f.put('box',6.5,-1,-16,40,16,30,c);f.put('box',24,-1,-6.2,8,16,8,c,PI/4);f.put('box',27,-1,-14,5,17,13.4,c);f.put('box',6.5,15,-.95,40.4,.5,.5,c2);f.put('box',6.5,15,-31,40.4,.5,.5,c2);
 const win=(o,u,y,v,w,h,n=3)=>{o.put('box',u,y-.12,v,w+.24,h+.24,.2,c2);o.put('box',u,y,v+.06,w,h,.2,gl);for(let i=0;i<=n;i++)o.put('box',u-w/2+i*w/n,y,v+.12,.07,h,.16,wf);for(let i=0;i<=3;i++)o.put('box',u,y+i*h/3-.03,v+.12,w,.07,.16,wf)};
 // main front: stepped top, two vertical fins, tall name, marquee and foyer
 for(const[w,h]of[[13.4,16.4],[10.6,17.5],[6.6,18.3],[3.2,18.8]])g.put('box',0,-1,-.4,w,h+1,1.2,c);for(let y=8;y<18;y+=1.2)g.put('box',0,y,.22,6.4,.05,.1,c2);
 for(const s of[-1,1]){g.put('box',s*4.4,7.6,.3,.5,8,.35,c2);g.put('box',s*4.4,15.2,.38,.95,.6,.45,dk);g.put('box',s*4.4,14.4,.36,.65,.6,.4,dk);win(g,s*4.4,6.8,.4,.7,3,1)}
 sign(-1369.5,181,A+PI/2,.9,14.3,.34,1.15,7.4,'#d6b26a','#6e3a22',['R','E','G','A','L']);sign(-1369.5,181,A+PI/2,.9,9.7,.36,2.8,1.15,'#d6b26a','#6e3a22',['रिगल']);g.put('box',.8,6,.35,6.2,3.1,.25,'#27466b');g.put('box',.8,6.15,.5,5.8,2.8,.06,'#c8743a');
 g.put('box',.2,4.2,2.3,13.6,1.5,4.6,'#d8c88c');g.put('box',.2,4.1,2.3,13.9,.16,4.9,dk);g.put('box',.2,5.7,2.3,13.9,.16,4.9,dk);for(let i=0;i<4;i++)g.put('box',.2,4.45+i*.33,4.66,13.2,.04,.06,'#9c8c58');sign(-1369.5,181,A+PI/2,.2,4.95,4.72,3.4,.6,'#efe6bd','#3a2f22',['REGAL']);
 g.put('box',0,.1,.24,11.6,4,.2,'#2a211b');for(let i=-2;i<3;i++){g.put('box',i*2.3,.1,.4,1.9,2.9,.12,'#54362a');g.put('box',i*2.3,.9,.48,1.3,1.6,.06,gl)}for(let i=0;i<4;i++)g.put('box',0,-.2+i*.13,2.6-i*.5,12,.14,.6,'#a39a8b');for(const s of[-1,1])g.put('box',s*6.3,0,.5,.8,4.2,1,c2);g.put('cyl',.6,18.8,-.4,.05,5,.05,'#7d7f80');
 // the tall slab tower and the poster strip beside it
 g.put('box',-9.4,-1,-3.4,4.1,22.6,5,c);g.put('box',-9.4,21.6,-3.1,4.9,.45,6.4,c2);g.put('box',-7.6,6,.35,1.8,9.6,.25,'#1f2430');for(let i=0;i<3;i++)g.put('box',-7.6,6.4+i*3.1,.5,1.5,2.7,.06,['#b4532d','#8c3f28','#c47a35'][i]);
 // the bank's corner: open loggia on top, banded frieze, wide steel windows, shutter
 {const k=FR(-1355.2,178.6,2.79),q=k.put;q('box',0,-1,-1.2,7.6,16,2.6,c);q('box',0,15,-1,8,.4,3.2,c2);for(let i=0;i<4;i++)q('box',-2.4+i*1.6,11.6,.16,1.15,1.9,.1,'#2a2620');q('box',0,11.2,.2,6.8,.25,.35,c2);q('box',0,13.7,.2,6.8,.25,.35,c2);win(k,0,7.3,.15,4,2.9,4);q('box',0,5,.35,7.8,1.4,.4,'#1d3f7c');sign(-1355.2,178.6,2.79,0,5.7,.58,6,.95,'#1d3f7c','#ffffff',['HDFC BANK']);q('box',0,.1,.15,3.4,4,.2,sl);for(let i=0;i<9;i++)q('box',0,.3+i*.42,.26,3.3,.06,.06,'#5d5a55');for(const s of[-1,1]){q('box',s*2.2,.1,.2,.8,3.9,.3,'#dcd8ce');q('box',s*2.2,2.2,.24,.82,.6,.3,'#b03a33')}}
 // Shivaji Marg side
 f.put('box',-10.3,-1,-.75,6.6,18,.6,c);f.put('box',-10.3,17,-.75,4.4,.7,.6,c);f.put('box',-10.3,5,-.6,7,.35,.8,c2);win(f,-10.3,7,-.42,2.7,2.7,4);win(f,-10.3,11.6,-.42,2.7,2.1,4);f.put('box',-10.3,.1,-.5,6.2,4.8,.3,'#26262e');f.put('box',-11.2,.9,-.32,2.4,2.4,.1,'#5d6a70');sign(-1340.2,195,A,-9.2,4.1,-.3,2.6,.8,'#26262e','#efece4',['shaze']);
 for(const u of[-5.4,-.6]){win(f,u,7,-.95,1.5,2.7,3)}for(const u of[1.7,4,6.4]){win(f,u,6.9,-.95,1.25,2.6,3);win(f,u,11,-.95,1.1,1.9,2)}f.put('box',-5.4,.1,-.9,1.4,4.4,.2,'#3c4043');f.put('box',-1.6,.1,-.9,1.4,4.4,.2,'#3c4043');
 sign(-1340.2,195,A,2.85,8.9,-.82,.6,4.6,'#d6b26a','#6e3a22',['R','E','G','A','L']);f.put('box',4,4.4,.4,8.6,1.3,2.8,'#b9c4c9');f.put('box',4,4.3,.4,8.9,.14,3,'#5d4636');f.put('box',4,5.7,.4,8.9,.14,3,'#5d4636');for(let i=-1;i<2;i++)f.put('box',4+i*2.6,.1,-.88,1.9,3.8,.2,i?'#3a2620':'#1f1a17');for(const s of[-1,1])f.put('box',4+s*3.9,.1,-.8,.8,4.1,.3,'#7c2f2a');
 for(const u of[11.5,16,20.4])win(f,u,7.4,-.95,2.3,2.4,4);f.put('box',13.6,4.9,-.7,9.4,1.3,.35,'#b5261e');sign(-1340.2,195,A,13.6,5.55,-.5,5,.85,'#b5261e','#ffffff',['ICICI Bank']);f.put('box',11,.1,-.88,1.7,3,.2,'#7f98a6');f.put('box',15.8,.1,-.88,4.6,4.4,.2,'#6b2f33');for(let i=0;i<10;i++)f.put('box',15.8,.3+i*.42,-.76,4.5,.06,.06,'#54252a');f.put('box',20.6,.1,-.88,2.2,4.4,.2,sl);f.put('box',20.6,4.9,-.7,3.6,1.3,.35,'#1d3f7c');for(let y=6.6;y<15;y+=2.1)f.put('box',8.5,y,-.92,35,.06,.06,c2);
 // Causeway side and back
 {const k=FR(-1367.1,211.2,A+PI);k.put('box',0,5,.2,35,.35,.8,c2);for(let i=0;i<8;i++){win(k,-15.2+i*4.35,7,.06,1.9,2.6);win(k,-15.2+i*4.35,11,.06,1.9,2);k.put('box',-15.2+i*4.35,.1,.1,3.2,4.2,.25,i%3?sl:'#4b4640')}}
}
{/* Dhanraj Mahal: front read off Wikimedia Commons "Dhanraj Mahal Front View.jpg" and "Dhanraj Mahal Entry Gate.jpg"; plan from the mapped outline; the back wings are plain. The gateway is open and can be walked through */
 name('Dhanraj Mahal');hide(-1240,215,-1205,245);bare(-1385,125,-1130,480);bare(-1286,175,-1160,290,1);bare(-1300,290,-1225,370,1);bare(-1385,165,-1322,232,2);const W2=(u,v)=>[-1253.7+u*.623-v*.782,256.6+u*.782+v*.623];flat(0,.06,[W2(-31,-27),W2(30,-27),W2(30,14),W2(-31,14)]);flat(0,.06,[W2(-15,-41),W2(1,-41),W2(1,-27),W2(-15,-27)]);const f=FR(-1253.7,256.6,-.898),st='#a39a84',mr='#56393a',gr='#5d7a66',hd='#8d8672',wf='#e6e3da',gl='#46525a',rf='#55655c',B=(u0,u1,v0,v1,y,h,c)=>f.put('box',(u0+u1)/2,y,(v0+v1)/2,u1-u0,h,v1-v0,c);
 B(-30,-3.3,-10.5,0,-1,21.6,st);B(3.3,29.2,-10.5,0,-1,21.6,st);B(-3.3,3.3,-10.5,0,7.2,13.4,st);B(15.3,29.2,-40,7,-1,21.6,st);B(-30,-14,-10.5,7,-1,21.6,st);B(-27,15.3,-41,-27.5,-1,21.6,st);B(-15.6,1.3,-80,-41,-1,21.6,st);B(-26.5,-15.6,-66.3,-54.6,-1,21.6,st);B(-26,25.8,-93.3,-80,-1,21.6,st);
 const wing=(a,b,c,d)=>{const L=Math.hypot(c-a,d-b),r=-Math.atan2(d-b,c-a);return[(a+c)/2,(b+d)/2,r,L]};
 // solid behind the splayed corners
 for(const s of[-1,1])f.put('box',s*12.2,-1,1.6,4.6,21.6,3.2,st);
 // one stretch of front: maroon ribs, hooded windows, banded top floor, shops and grilles below, tiled eaves on brackets
 const face=(U,V,r,L,n,gate)=>{const P=(p,u,y,v,w,h,d,c)=>f.put(p,U+u*cos(r)+v*sin(r),y,V-u*sin(r)+v*cos(r),w,h,d,c,r),S=L/n;P('box',0,7.35,.12,L,1.05,.45,mr);for(let i=0;i<n;i++)P('box',-L/2+(i+.5)*S,7.65,.3,S*.62,.42,.2,gr);P('box',0,16.9,.1,L,.75,.35,mr);for(let i=0;i<n;i++)P('box',-L/2+(i+.5)*S,17.1,.24,S*.6,.3,.14,gr);
  for(let i=0;i<=n;i++){const u=-L/2+i*S,g=gate&&Math.abs(u)<3.2;P('box',u,g?7.3:-.5,.16,.62,g?13.2:21,.62,mr);P('box',u,20.2,.55,.34,.55,1.3,mr);g||P('pyr',u,7,.4,.6,-.9,.6,mr)}
  for(let i=0;i<n;i++){const u=-L/2+(i+.5)*S,w=Math.min(1.65,S*.55);for(let k=0;k<4;k++){const y=k==3?17.95:8.75+k*2.75,h=k==3?1.6:1.55;P('box',u,y-.1,.06,w+.26,h+.2,.22,wf);for(const e of[-1,1]){P('box',u+e*w*.25,y,.12,w*.44,h,.2,gl);P('box',u+e*w*.25,y+h*.6,.17,w*.44,.06,.16,wf)}if(k<3){P('box',u,y+h+.22,.42,w+.55,.1,.85,hd);for(const e of[-1,1])P('box',u+e*(w/2+.2),y+h-.12,.3,.08,.4,.55,hd)}}
   if(gate&&Math.abs(u)<3.3)continue;P('box',u,-.3,.05,S-.6,4,.25,(i*7+n)%3?'#2c2b2b':'#6d6a66');P('box',u,3.75,.3,S-.5,.6,.5,mr);P('box',u,4.75,.12,S*.62,2.1,.2,wf);P('box',u,4.85,.2,S*.52,1.85,.2,gate&&Math.abs(u)<7?'#3d2b28':gl);if(gate&&Math.abs(u)<7)for(let a=0;a<4;a++){P('box',u,5+a*.45,.32,S*.52,.09,.1,mr);P('box',u+(a-1.5)*S*.12,4.85,.32,.09,1.85,.1,mr)}}
  P('box',0,20.6,.75,L+1.2,.18,2.1,rf);P('box',0,20.78,.45,L+.9,.22,1.5,rf);P('box',0,21,.1,L+.4,.2,.9,rf)};
 {const W=15.4;face(0,0,0,W+4.8,9,true)}
 for(const s of[-1,1]){const[U,V,r,L]=s>0?wing(10,.1,15.2,7):wing(-15.2,7,-10,.1);face(U,V,r,L,3)}
 face(22.2,7,0,14,5);face(-22.6,7,0,14.8,5);face(29.2,-16.5,PI/2,47,14);face(-30,-1.75,-PI/2,17.5,5);
 // gateway: chamfered head, dark soffit, name over it, open iron gates, passage walls
 for(const s of[-1,1]){f.put('box',s*3.35,-.5,-5.2,.5,7.8,11,mr);f.put('box',s*2.75,6.45,-5.2,1.5,.35,10.9,mr,0);f.put('box',s*3,5.9,-5.2,.7,1.2,10.9,mr);f.put('box',s*3.4,-.5,.35,1.1,7.9,.9,mr);for(let i=0;i<7;i++)f.put('box',s*2.95,.1,-1-i*.36,.05,3.4,.05,'#1d1d1f');for(const y of[.4,2,3.3])f.put('box',s*2.95,y,-2.1,.06,.06,2.4,'#1d1d1f')}f.put('box',0,7,-5.2,6.4,.3,10.9,'#2b2020');f.put('box',0,7.15,.4,7.9,.95,.8,mr);sign(-1253.7,256.6,-.898,0,7.55,.84,5,.62,'#56393a','#1f1616',['DHANRAJ MAHAL']);
 // penthouse over the gate
 f.put('box',0,20.6,-4.6,11.6,5.7,8,st);for(const s of[-1,1]){f.put('box',s*5.6,20.6,-.5,.5,5.6,.5,mr);f.put('box',s*3,20.6,-.5,.45,5.6,.45,mr);f.put('box',s*4.3,21.4,-.55,1.9,1.5,.2,'#b6b8b2')}for(const y of[21.2,23.7]){f.put('box',0,y,-.55,5.2,1.45,.2,wf);for(let i=0;i<8;i++)f.put('box',-2.2+i*.63,y+.12,-.46,.46,1.2,.16,gl)}f.put('box',0,23,-.4,11.8,.35,.8,mr);f.put('box',0,26.3,-4.2,13.4,.3,10,rf);
 for(const[u0,u1,v0,v1]of[[-29.6,28.8,-10.2,-1],[15.6,28.9,-39.6,-10],[-26.6,15,-40.6,-28],[-15.2,1,-79.6,-41],[-25.6,25.4,-93,-80.4]])B(u0,u1,v0,v1,20.6,.5,'#8b8779');
 const bk=(u,v,r,L,n)=>{for(let k=0;k<6;k++)f.row(u,v,r,L,1+k*3.3,1.5,1.7,n,wf,{sq:1,g:gl})};bk(9.4,-10.5,PI,11.6,3);bk(-16.7,-10.5,PI,26,8);bk(-6,-27.5,0,40,11);bk(-15.6,-48,-PI/2,12,4);bk(1.3,-60,PI/2,38,11);bk(0,-93.3,PI,50,14);
 // steel posts before the gate
 for(const s of[-1,1]){for(let i=0;i<4;i++)f.put('cyl',s*(3.9+i*.9),-.2,8.6,.09,1.15,.09,'#a9acae')}
}
{/* BMC Headquarters: apex front read off Wikimedia Commons "BMC office opposite to CSMT Mumbai.jpg" and "BMC building view from the footpath near CSMT, Mumbai.jpg", west end off "Mumbai 03-2016 65 BMC Building.jpg"; plan from the mapped outline. The north end is taken as the mirror of the west end; the courtyard side is plain */
 name('BMC Headquarters');hide(-1160,-1590,-1130,-1560);bare(-1215,-1640,-960,-1400);const st='#a08562',s2='#8a7152',tr='#cdb68d',rf='#a0644a',dm='#8b8678',gl='#2f343a',wd='#5b4330',o={p:1,g:gl};
 // pairs of pointed lights under one arch; carved band; corbelled cornice; pierced parapet
 const pair=(f,u,y,v,r,w,h)=>{const c=cos(r),s=sin(r),P=(p,a,yy,b,ww,hh,d,k)=>f.put(p,u+a*c+b*s,yy,v-a*s+b*c,ww,hh,d,k,r);P('rpar',0,y,.03,w+.5,h+.45,.35,tr);P('parch',0,y,.12,w,h,1,s2);for(const e of[-1,1]){P('parch',e*w*.24,y+.1,.2,w*.4,h*.78,1,gl);P('box',e*w*.24,y+.1,.26,.07,h*.6,.1,wd)}P('box',0,y-.2,.15,w+.8,.24,.55,tr)};
 const lights=(f,U,V,r,L,y,w,h,n)=>{for(let i=0;i<n;i++){const t=((i+.5)/n-.5)*L;pair(f,U+t*cos(r),y,V-t*sin(r),r,w,h)}};
 const corn=(f,U,V,r,L,y,k=1)=>{const P=(a,yy,b,ww,hh,d,c)=>f.put('box',U+a*cos(r)+b*sin(r),yy,V-a*sin(r)+b*cos(r),ww,hh,d,c,r);P(0,y,.2,L,.35,.7,tr);const n=round(L/1.05);for(let i=0;i<n;i++)P(((i+.5)/n-.5)*L,y-.75,.25,.42,.8,.75,s2);P(0,y+1.15,.35,L+.4,.22,.5,tr);const m=round(L/.75);for(let i=0;i<m;i++)P(((i+.5)/m-.5)*L,y+.35,.35,.3,.8,.35,tr)};
 const round=Math.round,sq=(f,u,v,w,y0,h,c)=>f.put('box',u,y0-(y0?0:1),v,w,h+(y0?0:1),w,c),four=(u,v,w)=>[[u,v+w/2,0],[u+w/2,v,PI/2],[u,v-w/2,PI],[u-w/2,v,-PI/2]];
 // square tower with a two-stage tiled spire
 const tiled=(f,u,v,w,H,n)=>{sq(f,u,v,w,0,H,st);for(const k of[5.4,10.6,15.8,21])if(k<H-2)f.put('box',u,k,v,w+.5,.38,w+.5,tr);for(const[a,b,r]of four(u,v,w)){for(let k=0;k<4;k++)lights(f,a,b,r,w-1.4,1+k*5.2+.4,k==3?1:1.25,3.3,n);if(H>27)lights(f,a,b,r,w-1.2,22,.95,3.6,n+1);corn(f,a,b,r,w+.4,H)}
  for(const[a,b]of[[-1,-1],[1,-1],[1,1],[-1,1]])f.turret(u+a*w*.53,v+b*w*.53,.62,H-3.5,5.6,'dome',1.1,s2,tr,s2,{win:0});f.put('box',u,H+1.2,v,w*.8,.3,w*.8,s2);
  f.put('pyr',u,H+.8,v,w*.96,w*1.05,w*.96,rf);f.put('box',u,H+w*.5,v,w*.62,1.5,w*.62,'#2b2622');f.put('box',u,H+w*.5+1.5,v,w*.78,.25,w*.78,dm);f.put('pyr',u,H+w*.5+1.7,v,w*.76,w*1.02,w*.76,rf);f.put('cone',u,H+w*1.33+1.7,v,w*.12,2.2,w*.12,dm);f.put('cone',u,H+w*1.5+2.4,v,.12,2.6,.12,'#3d3b38')};
 // gabled bay with a rose window
 const gable=(f,u,v,w,H,h)=>{f.put('gab',u,H,v-.7,w,h,1.5,st);f.put('disc',u,H+h*.34,v+.1,w*.17,w*.17,.3,tr);f.put('disc',u,H+h*.34,v+.2,w*.135,w*.135,.3,gl);for(const s of[-1,1])f.turret(u+s*w/2,v-.6,.5,H-2,5,'cone',2.2,s2,tr,s2,{win:0});f.put('box',u,H+h-.3,v-.5,.7,1.8,.7,tr);f.put('hemi',u,H+h+1.5,v-.5,.5,.9,.5,s2)};
 // a wing: s = the end away from the apex, D = depth of the return block
 const wing=(f,s,E,D,W)=>{f.put('box',0,-1,-8,2*E,20.5,16,st);f.put('hip',0,19.5,-8,2*E-2,7.5,17.4,rf);f.put('box',s*(E-W/2),-1,-D/2,W,20.5,D,st);f.put('hip',s*(E-W/2),19.5,-D/2,W+1.2,7,D+1,rf);
  for(const k of[5.4,10.6,15.8])f.put('box',0,k,.05,2*E,.32,.5,tr);const seg=(a,b)=>{const u=s*(a+b)/2,L=Math.abs(b-a),n=max1(L/3.4);for(let k=0;k<3;k++)lights(f,u,0,0,L,1+k*5.2+.4,1.9,3.4,n);lights(f,u,0,0,L,16.4,1,2.3,round(L/2));corn(f,u,0,0,L,19.4);for(let i=0;i<=n;i++)f.put('box',u-L/2+i*L/n,-1,.25,.5,15,.8,s2)},max1=q=>q<1?1:round(q);
  seg(-E+3,-E+12);seg(-E+22,E-27);
  // projecting gabled bay near the apex
  f.put('box',s*(-E+17),-1,-1,10,22.5,5,st);for(let k=0;k<4;k++)lights(f,s*(-E+17),1.5,0,9,1.4+k*5.2,1.7,k==3?3:3.4,3);corn(f,s*(-E+17),1.5,0,10.2,21.4);gable(f,s*(-E+17),1.5,9.6,21.6,7.5);
  // end group: small tiled tower, rose gable over an arcade, tall tiled tower, carriage porch
  const T=s*(E-4.2),G=s*(E-13.6),K=s*(E-22);f.put('box',G,-1,-1,10.2,22.5,4,st);for(let i=-2;i<3;i++)pair(f,G+i*1.85,16.2,1,0,1.25,3.1);for(let i=-1;i<2;i++){f.put('rpar',G+i*3.1,9.4,1.05,2.9,4.9,.4,tr);f.put('parch',G+i*3.1,9.4,1.2,2.4,4.4,1,gl)}corn(f,G,1,0,10,21.2);gable(f,G,1,10,21.4,8.4);tiled(f,K,-1.6,6.6,25.4,2);tiled(f,T,-3.2,9,30.6,3);
  f.put('box',G,6.2,5.4,11,.9,8.8,tr);for(const a of[-1,1])for(const b of[1.8,9])f.put('box',G+a*4.8,-1,b,1.3,7.4,1.3,st);for(let i=-1;i<2;i++){f.put('rpar',G+i*3.1,.1,9.3,2.7,5.2,.5,tr);f.put('parch',G+i*3.1,.1,9.5,2.2,4.7,1,'#221d18')}for(const a of[-1,1]){f.put('rpar',G+a*5.1,.1,5.4,5.6,5.9,.5,tr,a*PI/2);f.put('parch',G+a*5.3,.1,5.4,4.9,5.4,1,'#221d18',a*PI/2)}corn(f,G,9.7,0,11,7);for(const a of[-1,1])corn(f,G+a*5.4,5.4,a*PI/2,8.8,7);for(const a of[-1,1]){f.put('box',G+a*5,8,9.4,1,1.3,1,tr);f.put('hemi',G+a*5,9.3,9.4,.6,1.5,.9,s2)}
  // return block at the end
  for(const k of[5.4,10.6,15.8])f.put('box',s*(E+.05),k,-D/2,.5,.32,D,tr);const n=round((D-9)/3.6);for(let k=0;k<4;k++)lights(f,s*E,-(D+8.5)/2,s*PI/2,D-9.5,1+k*5.2+.4,k==3?1.4:1.9,k==3?2.6:3.4,n);corn(f,s*E,-(D+8.5)/2,s*PI/2,D-9.5,19.4);
  // plain rows to the courtyard
  for(let k=0;k<4;k++)f.row(-s*W/2,-16,PI,2*E-W-2,1.2+k*5,1.8,3.2,round((2*E-W)/4),tr,o)};
 wing(FR(-1172.2,-1553.8,-.624),-1,33,42,18);wing(FR(-1114.6,-1587.9,1.677),1,34.8,33.7,15);
 // the apex: broad gabled front under the great tower, a domed square tower each side
 {const f=FR(-1128.1,-1543.8,.498);f.put('box',0,-1,-11,38,24,20,st);f.put('hip',0,23,-13,36,5,18,rf);f.put('box',0,-1,-4,18.6,25,12,st);for(const k of[5.4,10.6,15.8])f.put('box',0,k,2.05,18.8,.36,.5,tr);
  for(let k=0;k<2;k++)lights(f,0,2,0,17,1.4+k*5.2,1.9,3.4,5);for(let i=0;i<9;i++){f.put('rpar',(i-4)*1.85,11.6,2.05,1.7,3.6,.4,tr);f.put('parch',(i-4)*1.85,11.6,2.2,1.25,3.2,1,gl)}f.put('box',0,16.9,2.2,14.5,1.5,.35,'#234b86');sign(-1128.1,-1543.8,.498,0,17.65,2.42,13.6,1.2,'#234b86','#f3f0e6',['बृहन्मुंबई महानगरपालिका मुख्यालय']);
  for(let i=-1;i<2;i++)pair(f,i*2.6,19.2,2,0,1.7,3.2);f.put('gab',0,23.6,1.2,17,8,1.8,st);f.put('disc',0,26.2,2.1,1.1,1.1,.3,tr);f.put('disc',0,26.2,2.25,.85,.85,.25,gl);f.put('box',0,31.2,1.2,.9,1.6,.9,tr);f.put('cyl',0,32.7,1.2,.32,1.9,.3,'#d9d2c0');f.put('hemi',0,34.5,1.2,.24,.4,.24,'#d9d2c0');
  f.put('rpar',0,.1,2.1,3.6,5.4,.6,tr);f.put('parch',0,.1,2.4,3,4.9,1,'#221d18');
  // side towers
  for(const s of[-1,1]){const u=s*15,v=-3;sq(f,u,v,8,0,28,st);for(const k of[5.4,10.6,15.8,21])f.put('box',u,k,v,8.4,.36,8.4,tr);for(const[a,b,r]of four(u,v,8)){for(let k=0;k<4;k++)lights(f,a,b,r,6.8,1.4+k*5.2,1.3,3.2,3);lights(f,a,b,r,6.6,22.6,1,3.6,4);corn(f,a,b,r,8.3,27.6)}for(const[a,b]of[[-1,-1],[1,-1],[1,1],[-1,1]])f.turret(u+a*4.2,v+b*4.2,.6,25,6,'dome',1.2,s2,tr,dm,{win:0});f.put('oct',u,28,v,3.5,2.6,3.5,st);for(let i=0;i<8;i++){const a=i*PI/4+PI/8;f.row(u+sin(a)*3.25,v+cos(a)*3.25,a,.1,28.7,.9,1.5,1,tr,o)}f.put('oct',u,30.5,v,3.9,.4,3.9,tr);f.put('onion',u,30.8,v,3.5,5.6,3.5,dm);f.put('cone',u,36,v,.28,3,.28,dm);f.put('cyl',u,37.5,v,.05,3,.05,'#3d3b38')}
  // the great tower: two window stages, balcony, octagon with tall lights, ribbed dome and finial
  const V=-9.4,W=17.4;sq(f,0,V,W,20,25,st);for(const k of[30.8,37.6])f.put('box',0,k,V,W+.5,.4,W+.5,tr);for(const[a,b,r]of four(0,V,W)){lights(f,a,b,r,12.6,32,1.8,4.3,4);lights(f,a,b,r,12.6,38.9,1.8,4,4);if(r)lights(f,a,b,r,12.6,25,1.8,4,4);corn(f,a,b,r,W+.6,45)}
  for(const[a,b]of[[-1,-1],[1,-1],[1,1],[-1,1]]){const u=a*W*.5,v=V+b*W*.5;f.turret(u,v,1.55,22,31.5,'dome',2.4,st,tr,dm,{p:1});f.put('onion',u,53.4,v,1.5,2.6,1.5,dm)}
  f.put('oct',0,45,V,7.6,13.2,7.6,st);for(let i=0;i<8;i++){const a=i*PI/4+PI/8,c=6.95;f.row(sin(a)*c,V+cos(a)*c,a,.1,47,3.4,7.2,1,tr,o);f.put('parch',sin(a)*(c+.2),47.2,V+cos(a)*(c+.2),1.1,5.4,1.1,s2,a);f.put('cyl',sin(a+PI/8)*7.6,45.4,V+cos(a+PI/8)*7.6,.4,11.6,.4,tr)}f.put('oct',0,55.6,V,8,.45,8,tr);for(let i=0;i<40;i++){const a=i*2*PI/40;f.put('box',sin(a)*7.6,56.1,V+cos(a)*7.6,.5,1.2,.5,tr,a)}f.put('oct',0,57.3,V,8.1,.5,8.1,tr);f.put('cyl',0,57.8,V,7.1,1.8,7.1,dm);f.put('onion',0,59.4,V,7,12.6,7,dm);f.put('cyl',0,59.2,V,7.4,.4,7.4,tr);f.put('cone',0,71,V,.7,2.6,.7,dm);f.put('cyl',0,72.6,V,.09,5,.09,'#3d3b38');for(const a of[0,PI/2])f.put('box',0,75.4,V,1.8,.09,.09,'#3d3b38',a);
  // the statue before the door, on its stepped base
  for(let i=0;i<3;i++)f.put('box',0,-.6+i*.35,13,5-i*.9,.5+.35,5-i*.9,'#a59c8a');f.put('box',0,.9,13,1.7,3.2,1.7,'#8f877a');f.put('box',0,4,13,2,.25,2,'#a59c8a');f.put('cyl',0,4.2,13,.5,2.2,.42,'#2b2d2c');f.put('hemi',0,6.3,13,.28,.55,.28,'#2b2d2c')}
 // paving round the building
 flat(0,.05,[[-1150,-1528],[-1134,-1526],[-1112,-1536],[-1104,-1550],[-1111,-1627],[-1123,-1627],[-1116.5,-1555],[-1135,-1545]]);flat(0,.05,[[-1150,-1528],[-1135,-1545],[-1148,-1537],[-1199.5,-1574.5],[-1177,-1606],[-1180,-1609.5],[-1206,-1574]]);
}
{/* Chhatrapati Shivaji Maharaj Terminus: plan from OpenStreetMap way 107441516 (C-shaped, 103.8 x 73.8 m); heights and widths read off Mapillary street photos (CC BY-SA 4.0) 950444049049796, 462604358289886, 4022237087994910, forecourt off 2165263840312482 and 5559257354163377. The outer long sides repeat the court side's bays and the back is plain: no photo of either yet */
 name('Chhatrapati Shivaji Maharaj Terminus');hide(-1079,-1549,-985,-1430);bare(-1086,-1552,-1034,-1424,1);bare(-1142,-1547,-1079,-1424,3);bare(-1090,-1440,-1040,-1424,3);const A=-1.484,X=-1067.8,Z=-1484,f=FR(X,Z,A),{round:rn,min,max}=Math,at=(u,v)=>[X+u*cos(A)+v*sin(A),Z-u*sin(A)+v*cos(A)];
 const st='#947549',s2='#775d3a',tr='#978d78',gy='#645e50',rd='#7c4c39',rf='#79604f',dm='#69655a',lt='#a59d8a',gl='#2f363c',dk='#17130f',ir='#1b1c1e',go='#c39a3a';
 const{F,pin,tur,rail}=KIT(f,{st,s2,tr,gy,rd,lt,gl,dk});
 /* ---- the two wings ---- */
 for(const s of[-1,1]){const uc=s*38.9,iu=s*25.9,ou=s*51.9,fr=F(uc,0),T=5.8;
  f.put('box',uc,-1,-37.2,26,17.5,73.2,st);f.put('box',uc,-1,-37,26.7,2.1,74.4,s2);f.put('gab',uc,16.6,-39.5,24.8,7.4,68,rf,0);f.put('box',uc,23.8,-39.5,.35,.35,68,gy);
  // middle of the front, up into the big gable
  f.put('box',uc,16,-1.9,14.6,3.3,3,st);fr.gb(0,19.2,14.6,5.1,3.2,st,8);for(const[R,d,k]of[[2.15,.1,rd],[1.72,.18,tr],[1.45,.24,'#4b4a45'],[.62,.3,tr],[.42,.34,'#4b4a45']])fr.P('disc',0,20.4,d,R,R,.12,k);for(let i=0;i<8;i++){const a=i*PI/4;fr.P('disc',sin(a)*1.03,20.4+cos(a)*1.03,.28,.34,.34,.12,tr);fr.P('disc',sin(a)*1.03,20.4+cos(a)*1.03,.32,.22,.22,.12,'#33342f')}
  for(let i=-2;i<=2;i++)fr.P('parch',i*.42,22.5-Math.abs(i)*.12,.18,.22,.85-Math.abs(i)*.2,1,dk);fr.P('box',0,24,-.4,1.8,1.2,1.6,gy);fr.P('box',0,25.2,-.4,2.1,.22,1.8,gy);
  // the seated group on the apex
  fr.P('hemi',0,25.4,-.4,.62,1.5,.5,gy);fr.P('cyl',0,26.2,-.4,.32,1.1,.28,gy);fr.P('hemi',0,27.2,-.4,.2,.42,.2,gy);for(const e of[-1,1]){fr.P('hemi',e*.8,25.4,-.3,.38,.95,.4,gy);fr.P('hemi',e*.8,26.2,-.3,.16,.32,.16,gy);fr.P('box',e*3.4,17.8,.35,.5,1.3,.5,gy);fr.P('hemi',e*3.4,19.1,.35,.22,.6,.22,gy)}
  // projecting middle bay with its balcony
  f.put('box',uc,-1,-1,7.4,18.3,2.9,st);const mb=F(uc,.45);mb.sc(0,17.2,7.5,1.5);mb.pa(0,17.5,7.2,.95);for(const e of[-1,1])mb.P('box',e*3.6,17.4,.05,.6,1.3,.6,tr);mb.ga(0,12.4,6.4,3.5,5,{k:lt});for(let i=0;i<10;i++)mb.P('box',((i+.5)/10-.5)*6.2,16.1,.08,.36,.3,.2,i%2?rd:tr);
  mb.P('box',0,7.6,.05,5.6,3.6,.2,tr);for(let i=0;i<4;i++){const a=(i-1.5)*1.32;mb.P('parch',a,7.8,.18,.98,2.1,1,gl);mb.P('cyl',a+.66,7.7,.28,.1,1.6,.1,rd);mb.P('disc',a,10.35,.18,.36,.36,.06,dk);if(i<3)mb.P('disc',a+.66,9.95,.18,.24,.24,.06,dk);mb.P('box',a,8.7,.2,.98,.07,.06,lt)}
  // pairs beside it, and the wide arched windows below them
  for(const e of[-1,1]){fr.ga(e*5.45,12.4,2.9,3.4,2,{k:rd,c:rd});fr.P('rarch',e*5.45,7.6,.02,2.9,3.1,.26,rd);fr.P('rarch',e*5.45,7.6,.05,2.5,2.8,.28,tr);fr.P('arch',e*5.45,7.6,.12,2.5,2.8,1,gl);for(const q of[-.5,0,.5])fr.P('box',e*5.45+q,7.6,.16,.1,2.5,.08,lt);fr.P('box',e*5.45,9.2,.16,2.4,.1,.08,lt)}
  for(const y of[11.6,16.5]){fr.sc(0,y,26.2);F(iu,-37,-s*PI/2).sc(0,y,73.6);F(ou,-37,s*PI/2).sc(0,y,73.6)}
  // corner towers: square, four round turrets, stone spire with gablets
  for(const e of[-1,1])for(const bk of e==s?[0]:[0]){const u=uc+e*(13-T/2),v=-T/2;f.put('box',u,-1,v,T+.25,23,T+.25,st);for(const y of[5.9,11.6,16.5])f.put('box',u,y,v,T+.75,.26,T+.75,tr);for(const[a,b,r]of[[u,v+T/2+.12,0],[u+T/2+.12,v,PI/2],[u-T/2-.12,v,-PI/2],[u,v-T/2-.12,PI]]){const q=F(a,b,r);q.sc(0,21.9,T+.2,1.3);q.pa(0,22.1,T-.6,.95);q.tw(0,17.6,2.2,3.7);if(r==PI)continue;q.tw(0,12.6,2,3.2);
     q.P('rarch',0,6.5,.02,3.3,4.6,.26,tr);q.P('arch',0,6.5,.1,3.3,4.6,1,s2);q.P('disc',0,9.75,.13,1.05,1.05,.12,tr);q.P('disc',0,9.75,.19,.6,.6,.12,s2);for(const z of[-1,1]){q.P('box',z*.5,6.6,.2,.72,2.1,.06,gl);q.P('box',z*.5,7.7,.22,.72,.07,.08,lt)}q.P('box',0,8.75,.15,2.9,.2,.3,tr);
     q.P('rarch',0,.7,.02,3,4.1,.26,rd);q.P('arch',0,.7,.1,3,4.1,1,s2);q.P('disc',0,3.5,.14,.85,.85,.12,tr);q.P('disc',0,3.5,.2,.42,.42,.12,dk);for(const z of[-1,1])q.P('box',z*.55,.8,.2,.75,1.7,.06,gl);for(const z of[-1,1])q.bu(z*(T/2-.3),4.6,.9)}
    for(const a of[-1,1])for(const b of[-1,1])tur(u+a*(T/2+.05),v+b*(T/2+.05),.72,16.9,24,2.7);
    f.put('box',u,21.8,v,T,.4,T,gy);f.put('oct',u,22.1,v,1.95,1.9,1.95,s2);f.put('spire',u,23.9,v,2,6,2,s==1?'#9b927f':'#857b6a');f.put('oct',u,26.2,v,1.35,.16,1.35,gy);for(let i=0;i<4;i++){const a=i*PI/2;f.put('box',u+sin(a)*1.7,22.1,v+cos(a)*1.7,1,2,.6,gy,a);f.put('gab',u+sin(a)*1.7,24.1,v+cos(a)*1.7,1.15,1.1,.7,gy,a);f.put('parch',u+sin(a)*2.02,22.4,v+cos(a)*2.02,.5,1.5,1,dk,a)}
    f.put('box',u,29.4,v,.3,.8,.3,gy);f.put('box',u,29.9,v,.95,.16,.2,gy);f.put('cyl',u,30.1,v,.04,1.9,.04,rd)}
  // porch: five open arches under little gables, balcony on top, pinnacled piers
  {const D=4.6,p=F(uc,D-.6),W=[3.45,3.45,4,3.45,3.45];let a=-8.9;W.forEach((w,i)=>{a+=w/2;p.P('span',a,-.4,0,w,i==2?5.6:5.1,.8,st);p.P('box',a,i==2?5.1:4.6,.4,w,i==2?.9:1.4,.8,st);p.gb(a,i==2?4.5:4.3,w*.98,i==2?2.7:2.3,.5,s2,0);const o=F(uc+a,D+.12);o.gb(0,i==2?4.4:4.2,w*.96,i==2?2.6:2.2,.25,s2,5);o.P('rpar',0,-.1,.05,w*.74,i==2?4.6:4.2,.2,rd);o.P('disc',0,i==2?5.5:5.15,.2,.42,.42,.12,tr);a+=w/2;for(const x of i<4?[0]:[])for(const z of[-.24,.24]){p.P('cyl',a+z,-.4,.9,.17,2.7,.17,s2);p.P('box',a,2.2,.85,1.1,.3,.55,tr)}});
   for(const e of[-1,1]){const q=F(uc+e*8.7,D/2,e*PI/2);q.P('span',0,-.4,-.4,D-1,5.1,.7,st);q.P('box',0,4.6,-.05,D-1,1.4,.7,st);q.P('rpar',0,-.1,.32,(D-1)*.74,4.2,.2,rd);q.pa(0,6.7,D-.6,.85);
    const u=uc+e*9.35,v=D-.2;f.put('box',u,-1,v,1.5,4.4,1.5,lt);f.put('box',u,3.4,v,1.2,3.4,1.2,tr);for(const y of[3.3,5,6.8])f.put('box',u,y,v,1.6,.24,1.6,gy);f.put('oct',u,7,v,.62,1.5,.62,tr);pin(u,8.4,v,.5,3)}
   f.put('box',uc,5.95,D/2,18.6,.7,D+.3,gy);F(uc,D-.1).pa(0,6.65,17.6,.9);f.put('box',uc,-.4,D/2,18.4,.55,D+.6,'#8c8473');f.put('box',uc,-.4,D+.6,18.4,.3,.7,'#a39a86');fr.P('box',0,-.2,.3,17,5.9,.1,'#3a2d1e');for(let i=-1;i<2;i++){fr.P('rpar',i*5,.1,.36,2.2,4.2,.12,tr);fr.P('parch',i*5,.1,.42,2.2,4.2,1,dk)}}
  /* long sides: gallery, gabled bay, gallery... d = distance back from the front */
  const side=(U,r,g,out)=>{const S=F(U,0,r),gal=(d0,d1)=>{const L=d1-d0,c=g*(d0+d1)/2,n=rn(L/1.85),m=rn(L/4.3);S.ga(c,12.4,L-.7,3.5,n,{});for(let i=0;i<rn(L/.45);i++)S.P('box',c+((i+.5)/rn(L/.45)-.5)*L,16,.08,.3,.26,.16,i%2?rd:tr);S.pa(c,16.8,L,.95);for(let i=0;i<m;i++){const a=c+((i+.5)/m-.5)*L;S.P('rpar',a,6.9,.02,2.8,3.9,.26,tr);S.P('parch',a,6.9,.1,2.8,3.9,1,out?s2:dk);for(const z of[-1,1])S.li(a+z*.65,7,.95,2.4,gl);S.P('disc',a,9.75,.2,.42,.42,.1,dk);S.P('box',a,6.9,.24,2.9,.85,.12,tr);S.tw(a,1.1,2.5,3.6)}for(let i=0;i<=m;i++)S.bu(c+(i/m-.5)*L,4.6,.7);
    for(let i=0;i<m;i++){const a=c+((i+.5)/m-.5)*L;S.P('box',a,17,-1.6,1.3,1.7,1.2,s2);S.P('gab',a,18.7,-1.5,1.6,1.2,1.5,s2);S.P('parch',a,17.3,-.98,.7,1.5,1,gl);for(const z of[-1,1])S.P('cone',a+z*.75,18.5,-.95,.14,1.4,.14,gy)}},
   bay=(d,w)=>{const c=g*d;S.P('box',c,-1,.2,w,17.8,1.6,st);const B=F(U+sin(r)*1,-g*d*sin(r),r);B.gb(0,16.7,w,5.6,2.4,st,6);B.sc(0,11.6,w+.2,1.2);B.sc(0,16.5,w+.2,1.2);B.ga(0,12.4,w*.62,3.6,3,{});for(const e of[-1,1]){B.li(e*w*.4,12.7,.7,2.7);B.P('box',e*w/2,-1,-.1,.75,20.3,1,st);B.P('box',e*w/2,19.2,-.1,1,.3,1.1,gy);B.P('hemi',e*w/2,19.5,-.1,.38,1.3,.38,gy)}for(const e of[-1,0,1])B.li(e*1.05,17.4,.72,e?2:2.6);B.P('box',0,17.2,.2,3.4,.2,.4,tr);
     B.P('box',0,7,.05,w*.5,4,.2,tr);for(const e of[-1,1]){B.P('parch',e*w*.12,7.2,.2,w*.17,2.5,1,gl);B.P('disc',e*w*.12,10.3,.2,.4,.4,.08,dk)}B.tw(0,1,2.8,3.9);B.P('box',0,22.2,-.4,.7,.9,.7,gy);B.P('hemi',0,23,-.4,.36,1.2,.36,gy)};return{gal,bay}};
  {const c=side(iu,-s*PI/2,-s,0);c.gal(6.4,15.2);c.bay(19,7.4);const o=side(ou,s*PI/2,s,1);o.gal(6.4,15.2);o.bay(19,7.4);o.gal(23,36.6);o.bay(40.4,7.4);o.gal(44.4,58);o.bay(61.8,7.4);o.gal(65.7,73.6)}
  // round stair tower in the corner of the court, under a ribbed white dome
  {const u=s*23.2,v=-31,R=4.15;f.put('cyl',u,-1,v,R,22.4,R,st);for(const[y,h,e]of[[5.9,.26,.2],[11.6,.26,.25],[12.1,.2,.12],[16.5,.3,.3],[20.8,.3,.25],[21.1,.35,.5]])f.put('cyl',u,y,v,R+e,h,R+e,tr);for(let i=0;i<16;i++){const a=i*PI/8,c=sin(a)*-s+cos(a);const q=F(u+sin(a)*R,v+cos(a)*R,a);if(i%2==0){q.tw(0,17.2,1.15,3);if(c>-.45){q.P('rpar',0,12.4,-.05,1.9,3.5,.3,rd);q.P('parch',0,12.4,.12,1.9,3.5,1,dk);q.P('box',0,12.4,.12,2,.85,.2,tr);q.P('rpar',0,6.9,-.05,2,3.8,.3,rd);q.P('parch',0,6.9,.12,2,3.8,1,dk);q.P('box',0,6.9,.12,2,.85,.2,tr);q.li(0,1.4,1.3,3.2)}}else{q.P('cyl',0,17,.05,.2,3.8,.2,rd);if(c>-.45){q.P('cyl',0,12.3,.1,.18,2.4,.18,s2);q.P('cyl',0,6.8,.1,.18,2.6,.18,s2)}}}
   for(let i=0;i<26;i++){const a=i*PI/13;f.put('box',u+sin(a)*(R+.3),21.45,v+cos(a)*(R+.3),.62,.95,.22,tr,a);f.put('hemi',u+sin(a)*(R+.3),22.4,v+cos(a)*(R+.3),.3,.3,.12,tr)}f.put('cyl',u,21.4,v,3.75,1,3.75,tr);f.put('dome',u,22.4,v,3.75,4.7,3.75,lt);for(let k=1;k<6;k++)f.put('cyl',u,22.4+k*.62,v,3.8*[1,1.02,1.0,.965,.9,.8][k],.07,3.8*[1,1.02,1.0,.965,.9,.8][k],gy);f.put('cone',u,26.7,v,.75,1,.75,lt);f.put('cyl',u,27.5,v,.12,2.2,.12,lt);for(const[y,w]of[[28,.95],[28.6,.75],[29.2,.5]])f.put('box',u,y,v,w,.18,.25,lt)}}
 /* ---- range at the back of the court ---- */
 f.put('box',0,-1,-53.4,52,17.5,40,st);f.put('gab',0,16.6,-42.4,17.6,5.4,52,rf,PI/2);f.put('gab',0,16.6,-62,20,5.6,52,rf,PI/2);
 {const c=F(0,-33.4);for(const s of[-1,1]){for(const[a,w]of[[9.6,5.9],[16,6.1]]){const u=s*a;c.ga(u,12.4,w-.8,3.4,4,{});for(let i=0;i<13;i++)c.P('box',u+((i+.5)/13-.5)*w,15.9,.08,.3,.28,.16,i%2?rd:tr);c.ga(u,6.9,w-.7,3.8,2,{k:tr});c.P('disc',u,10.8,.12,.42,.42,.1,tr);for(const e of[-1,1]){c.P('rarch',u+e*1.4,.6,.02,2,3.2,.26,rd);c.P('arch',u+e*1.4,.6,.1,2,3.2,1,dk)}c.P('disc',u,4.6,.12,.45,.45,.1,tr);c.sc(u,5.9,w);c.sc(u,11.6,w);c.sc(u,16.5,w,1.3);c.pa(u,16.8,w,.9);
     c.P('box',u,17,-1.5,1.5,1.7,1.2,s2);c.P('gab',u,18.7,-1.4,1.8,1.3,1.4,s2);c.P('parch',u,17.4,-.88,.75,1.5,1,gl);for(const e of[-1,1])pin(u+e*.95,17,-34.3,.22,3)}
    for(const a of[12.7,19.2]){c.P('box',s*a,-1,.15,.75,18.4,.6,st);c.P('gab',s*a,15,.5,.8,1.1,.3,tr);pin(s*a,17.3,-33.3,.3,2.6)}}}
 /* ---- the clock bay ---- */
 {const v=-24.2,c=F(0,v);f.put('box',0,-1,v-7,12,20.8,14,st);f.put('box',0,-1,v-7,12.8,2,14.8,s2);c.gb(0,19.8,11.6,4.5,9,st,7);f.put('gab',0,19.8,v-9,11.4,4.3,14,rf);for(const y of[5.9,11.4])for(const[a,b,r,L]of[[0,v,0,12.2],[6,v-4.6,PI/2,9.2],[-6,v-4.6,-PI/2,9.2]])F(a,b,r).sc(0,y,L,1.2);
  for(const[R,d,k]of[[1.72,.1,rd],[1.38,.18,tr],[1.2,.24,'#efece2']])c.P('disc',0,19.1,d,R,R,.12,k);for(let i=0;i<12;i++){const a=i*PI/6;c.P('box',sin(a)*.95,19.1+cos(a)*.95-.12,.32,.09,.24,.04,'#1c1c1c')}f.rod([0,19.1,v+.36],[.55,18.75,v+.36],.05,'#141414');f.rod([0,19.1,v+.36],[-.35,18.3,v+.36],.045,'#141414');c.P('box',0,17.4,.05,11,.16,.2,tr);for(let i=-3;i<4;i++)c.P('parch',i*.4,22-Math.abs(i)*.1,.16,.2,.95-Math.abs(i)*.2,1,dk);c.P('box',0,24.2,-.3,.9,.8,.8,gy);c.P('hemi',0,25,-.3,.5,1.5,.5,gy);
  for(const s of[-1,1]){c.gb(s*2.9,15.4,3.6,2.4,.5,tr,5);c.P('disc',s*2.9,16.2,.16,.36,.36,.08,s2);for(const e of[-1,1]){c.li(s*2.9+e*.8,12.2,1.05,3,gl,rd);c.P('box',s*2.9+e*.8,13.5,.2,1.05,.08,.06,lt);pin(s*2.9+e*1.75,14.5,v+.1,.18,3.2)}c.P('box',s*2.9,11.7,.15,3.6,.4,.5,tr);c.P('disc',s*1.75,10.4,.14,.52,.52,.12,tr);c.P('hemi',s*1.75,10.2,.2,.24,.4,.2,lt)}
  c.P('box',0,11.6,.3,1.3,1,1,tr);c.P('cyl',0,12.6,.4,.3,2,.26,lt);c.P('hemi',0,14.5,.4,.2,.4,.2,lt);c.P('spire',0,15.6,.3,.7,1.6,.7,tr);c.P('oct',0,15.3,.3,.75,.3,.75,tr);
  for(const e of[-1,0,1]){c.P('rarch',e*3.3,6.5,.02,2.9,3.5,.3,rd);c.P('rarch',e*3.3,6.5,.05,2.5,3.2,.3,tr);c.P('arch',e*3.3,6.5,.12,2.5,3.2,1,s2);for(const z of[-1,1])c.P('box',e*3.3+z*.6,6.6,.2,.85,1.7,.06,gl);c.P('disc',e*3.3,8.85,.16,.55,.55,.08,tr);c.P('box',e*3.3,6.2,.2,2.8,.3,.5,tr)}
  for(const e of[-1,1])c.P('cyl',e*1.65,6.4,.25,.22,2.2,.22,s2);c.P('rarch',0,.1,.02,3.4,4.6,.35,rd);c.P('arch',0,.1,.12,3.4,4.6,1,dk);for(let i=-2;i<3;i++)c.P('box',i*.62,.2,.16,.07,2.6,.06,s2);for(const s of[-1,1]){c.li(s*4,.9,1.3,3);c.P('disc',s*2.9,4.9,.14,.45,.45,.12,tr)}
  for(const s of[-1,1])for(const r of[0]){const q=F(s*6,v-4.6,s*PI/2);q.tw(0,12.2,2.4,3.6);q.tw(0,6.4,2.4,3.6);q.li(0,1,1.8,3.4)}
  for(const s of[-1,1]){tur(s*5.9,v-.1,1,13.4,22.3,2.5,st);f.put('oct',s*5.9,22.3,v-.1,.8,1.1,.8,lt);for(let i=0;i<4;i++){const a=i*PI/2+PI/4;f.put('gab',s*5.9+sin(a)*.62,22.9,v-.1+cos(a)*.62,.8,1,.35,lt,a)}for(let i=0;i<8;i++){const a=i*PI/4;f.put('box',s*5.9+sin(a)*.94,17.4,v-.1+cos(a)*.94,.36,2.7,.06,dk,a)}}}
 /* ---- tower and dome ---- */
 {const V=-41.6;f.put('box',0,10,V,16.4,14.7,16.4,st);f.put('box',0,24.5,V,16.7,.35,16.7,tr);for(const a of[-1,1])for(const b of[-1,1]){f.put('pyr',a*7,24.8,V+b*7,3.6,3.4,3.6,gy);pin(a*7.7,24.7,V+b*7.7,.35,3.4)}
  f.put('oct',0,24.6,V,7.9,13.2,7.9,st);for(const y of[24.8,29,36.9])f.put('oct',0,y,V,8.2,.35,8.2,gy);f.put('oct',0,37.5,V,8.35,.45,8.35,gy);
  for(let i=0;i<8;i++){const a=i*PI/4,q=F(sin(a)*7.3,V+cos(a)*7.3,a);
   q.P('rarch',0,29.4,.02,4.1,7.3,.45,rd);q.P('rarch',0,29.4,.12,3.6,6.9,.45,tr);q.P('rarch',0,29.4,.2,3,6.4,.4,gy);q.P('arch',0,29.4,.25,3,6.4,1,'#3c3a35');for(const e of[-1,1]){q.P('parch',e*.62,29.6,.34,1,4.4,1,'#3f4d57');q.P('cyl',e*1.75,29.4,.35,.14,4.6,.14,tr);q.P('cyl',e*1.35,29.4,.45,.11,4.4,.11,tr);q.P('box',e*.62,31.6,.36,1,.08,.06,tr)}q.P('cyl',0,29.4,.42,.12,4.2,.12,tr);q.P('disc',0,34.5,.32,.72,.72,.1,tr);q.P('disc',0,34.5,.38,.48,.48,.1,'#333a3e');
   for(const e of[-1,0,1])q.li(e*1.05,25.5,.7,2.7,dk,gy);q.gb(0,36.6,4.6,3.2,.7,gy,5);q.P('disc',0,37.6,.16,.45,.45,.08,s2);q.P('box',0,39.6,-.1,.12,.9,.12,gy);
   // buttress, pinnacle and spout at each angle
   const b=a+PI/8,B=F(sin(b)*7.9,V+cos(b)*7.9,b);B.P('box',0,24.6,0,1.25,4.6,1.7,st);B.P('box',0,29.2,-.1,1.05,8.3,1.4,s2);for(const y of[26.9,29.1,33.2,37.3])B.P('box',0,y,-.05,1.45,.24,1.8,gy);B.P('gab',0,33.4,.55,1.1,1.2,.5,gy);pin(sin(b)*8.1,37.5,V+cos(b)*8.1,.46,5);f.rod([sin(b)*8.3,36.2,V+cos(b)*8.3],[sin(b)*10.7,36.5,V+cos(b)*10.7],.18,gy);f.put('hemi',sin(b)*10.7,36.35,V+cos(b)*10.7,.28,.34,.28,gy);
   // ribs of the dome with their crockets
   const pr=[[1,0],[1.02,.14],[1,.34],[.9,.55],[.7,.76],[.4,.92],[.14,1]],R=6.5,H=7.4;for(let k=0;k<6;k++){const p=pr[k],n=pr[k+1],P3=q=>[sin(b)*q[0]*R*1.01,37.9+q[1]*H,V+cos(b)*q[0]*R*1.01];f.rod(P3(p),P3(n),.2,gy);for(const t of[.25,.75]){const m=[p[0]+(n[0]-p[0])*t+.05,p[1]+(n[1]-p[1])*t+.02],c=P3(m);f.put('box',c[0],c[1],c[2],.2,.42,.42,gy,b);f.put('box',c[0]+sin(b)*.16,c[1]+.34,c[2]+cos(b)*.16,.2,.22,.36,gy,b)}}
   const D=F(sin(a)*6.2,V+cos(a)*6.2,a);D.P('box',0,40,-.2,.75,1.6,.7,gy);D.P('spire',0,41.6,-.2,.5,1.4,.5,gy)}
  f.put('dome',0,37.9,V,6.5,7.4,6.5,'#7d786a');for(let k=0;k<5;k++)f.put('cyl',0,38.6+k*1.05,V,[6.62,6.62,6.5,6.1,5.5][k],.08,[6.62,6.62,6.5,6.1,5.5][k],dm);
  for(let i=0;i<8;i++){const a=i*PI/4;f.put('hemi',sin(a)*1.05,44.8,V+cos(a)*1.05,.3,.7,.3,gy)}f.put('oct',0,44.7,V,.95,.9,.95,gy);f.put('cyl',0,45.4,V,.6,.7,.6,lt);f.put('cyl',0,46,V,.8,.2,.8,lt);
  // Progress, torch raised
  f.put('cone',0,46.2,V,.78,4.4,.62,lt);f.put('cyl',0,47.9,V,.4,1.5,.32,lt);f.put('hemi',0,49.3,V,.45,.35,.32,lt);f.put('hemi',0,49.75,V,.23,.52,.24,lt);f.rod([-.4,49.3,V],[-.75,50.8,V],.12,lt);f.put('cone',-.76,50.7,V,.12,.9,.12,lt);f.rod([.4,49.2,V],[.72,48,V+.2],.12,lt)}
 /* ---- plain back to the concourse ---- */
 f.row(0,-73.9,PI,102,1.2,2.2,3.6,24,tr,{g:gl});f.row(0,-73.9,PI,102,6.9,2,3.6,24,tr,{g:gl});f.row(0,-73.9,PI,102,12.4,1.8,3.2,24,tr,{g:gl});F(0,-73.8,PI).sc(0,11.6,103.8);F(0,-73.8,PI).sc(0,16.5,103.8);
 /* ---- forecourt: railings, gate with the lion and the tiger, garden ---- */
 for(const s of[-1,1]){rail([s*7.6,0],[s*25.6,0],2.3,'#3b2e1f',go,.4);f.put('box',s*16.6,-.5,0,18,1.25,.5,tr);f.put('box',s*16.6,2.1,0,18,.34,.09,'#7a5c28');
  // gate leaves
  rail([s*.9,0],[s*5.2,0],2.6,'#3b2e1f',go,.36);f.put('disc',s*3,1.9,.1,.42,.42,.08,go);
  // pier with the beast lying on it
  f.put('box',s*6.4,-.5,0,2,3,2,st);f.put('box',s*6.4,-.5,0,2.4,1.1,2.4,tr);f.put('box',s*6.4,2.4,0,2.5,.3,2.5,tr);f.put('box',s*6.4,2.7,0,2,.35,2,gy);f.put('box',s*6.4,3.05,0,2.2,.2,2.2,tr);const b='#a79d88',k=s*6.4;f.put('hemi',k,3.25,-.35,.45,.8,1,b);f.put('hemi',k,3.25,.45,.4,1.15,.42,b);f.put('hemi',k,4.1,.6,s<0?.42:.32,.62,.36,b);f.put('box',k,4.15,.92,.24,.24,.26,b);for(const e of[-1,1]){f.put('box',k+e*.27,3.25,.95,.18,.2,.7,b);f.put('hemi',k+e*.42,3.25,-.75,.24,.55,.42,b)}}
 f.put('oct',0,-.5,0,.75,3.4,.75,st);f.put('oct',0,2.8,0,.95,.3,.95,tr);f.put('oct',0,3.1,0,.7,.7,.7,lt);f.put('spire',0,3.8,0,.7,1.5,.7,lt);
 {const q=(u0,v0,u1,v1)=>[at(u0,v0),at(u1,v0),at(u1,v1),at(u0,v1)];flat(0,.02,q(-25.6,-33,25.6,.3));for(const s of[-1,1]){flat(1,.1,q(min(s*10,s*21.5),-25.5,max(s*10,s*21.5),-4));const a=min(s*10,s*21.5),b=max(s*10,s*21.5);for(const[u,v,w,d]of[[(a+b)/2,-4,11.7,.25],[(a+b)/2,-25.5,11.7,.25],[a,-14.75,.25,21.6],[b,-14.75,.25,21.6]])f.put('box',u,.1,v,w,.45,d,tr)}
  // the setts from the walls to the railing at the road
  flat(0,0,q(-53,.3,53,11.6))}
 for(const s of[-1,1]){palm(...at(s*8.6,-20));for(const[u,v,k]of[[13,-21,0],[19,-22,0],[19,-8,0],[12,-9,0]])palm(...at(s*u,v),k);
  // spear railing at the kerb, with the gap for the drive and the crossings
  rail([s*9,11.3],[s*30,11.3],1.25,ir,go,.32);rail([s*33.5,11.3],[s*52.5,11.3],1.25,ir,go,.32);
  // lamp standards with two lanterns
  for(const u of[20,45]){const U=s*u,V=10.4;f.put('oct',U,0,V,.34,1,.34,ir);f.put('cyl',U,1,V,.11,6.6,.11,ir);f.put('box',U,7.1,V,2.1,.09,.09,ir);for(const e of[-1,1]){f.put('cyl',U+e*.95,6.2,V,.03,.95,.03,ir);f.put('cone',U+e*.95,6.1,V,.34,.35,.34,ir);f.put('hemi',U+e*.95,5.95,V,.24,.2,.24,'#f0e7c8')}f.put('spire',U,7.6,V,.12,.6,.12,go)}}
 for(const[u,v]of[[-22.5,8.6],[23.5,8.6],[50,9]])palm(...at(u,v),0);
 /* ---- the junction before the station: asphalt between the lanes, black and white kerbs round the two islands ---- */
 flat(3,-.06,[[-1080,-1545],[-1080,-1490],[-1077,-1440],[-1079,-1426],[-1100,-1426],[-1112,-1432],[-1120,-1455],[-1140,-1466],[-1150,-1477],[-1130,-1497.5],[-1113.4,-1483.2],[-1109,-1486.9],[-1141,-1516.2],[-1152,-1524.5],[-1150,-1528],[-1135,-1526],[-1112,-1535],[-1104,-1549]]);
 const kerb=(P,shut)=>{const g=FR(P[0][0],P[0][1],0),X0=P[0][0],Z0=P[0][1];let n=0;for(let i=0;i<P.length-(shut?0:1);i++){const a=P[i],b=P[(i+1)%P.length],L=Math.hypot(b[0]-a[0],b[1]-a[1]),r=Math.atan2(-(b[1]-a[1]),b[0]-a[0]),m=rn(L/.95);for(let k=0;k<m;k++){const t=(k+.5)/m;g.put('box',a[0]+(b[0]-a[0])*t-X0,.1,a[1]+(b[1]-a[1])*t-Z0,L/m*.98,.95,.42,n++%2?'#1d1d1c':'#b9b5aa',r)}}};
 // island outlines: what the mapped lanes leave free
 const I1=[[-1109.6,-1486.9],[-1113.4,-1483.7],[-1130,-1498.1],[-1176,-1541.4],[-1141.1,-1515.7]],I2=[[-1102.1,-1495],[-1102.6,-1508],[-1103,-1516.4],[-1109.8,-1511.1],[-1117.2,-1508.8]],I3=[[-1108.8,-1470.3],[-1101.6,-1436],[-1100.9,-1436],[-1100.9,-1467.8]];
 for(const P of[I1,I2,I3])kerb(P,1);flat(1,.2,I2);flat(1,.2,[...I3].reverse());flat(0,-.02,[at(52.3,11),at(52.3,-74),at(64,-74),at(63,11)]);
}
{/* Bombay High Court: plan from OpenStreetMap way 206805811; roofs, spires and heights of the south-west side read off Mapillary photo 1434126245151359, masonry, openings and fence off 2607460583089619 (both ruslan_fat, CC BY-SA 4.0), scale from the published 178 ft of the central tower. The north half mirrors the south; window rows behind the trees, and the courts, are estimated */
 name('Bombay High Court');hide(-1607,-609,-1532,-440);bare(-1642,-612,-1530,-424,1);const A=-1.7304,X=-1597,Z=-529,f=FR(X,Z,A),{min,max,round:rn}=Math,at=(u,v)=>[X+u*cos(A)+v*sin(A),Z-u*sin(A)+v*cos(A)];
 const st='#6b645a',s2='#575148',tr='#a8946c',gy='#6b6558',rd='#80574a',rf='#7d5a4c',lt='#b9a988',gl='#2b3239',dk='#14110e',{F,pin,tur,rail}=KIT(f,{st,s2,tr,gy,rd,lt,gl,dk});
 // stepped tile roof with a flat top: w x d at the foot, w1 x d1 at the head
 const roof=(u,v,w,d,w1,d1,y,h)=>{const n=rn(h/.36);for(let i=0;i<n;i++){const t=i/n;f.put('box',u,y+h*t,v,w+(w1-w)*t,h/n+.02,d+(d1-d)*t,rf)}};
 // walls of a block with floors of a given pattern; g galleries on floors 1 and 2
 const H=6.2,wall=(U,V,r,L,top,g)=>{const q=F(U,V,r),n=max(1,rn(L/4.3)),w=L/n,fl=rn(top/H);for(let i=0;i<n;i++){const a=((i+.5)/n-.5)*L;for(let k=0;k<fl;k++){const y=k*H+1;if(k==0)q.tw(a,y+.1,min(2.4,w*.62),3.9);else if(g&&(k==1||k==2))q.ga(a,y,w*.86,3.9,2,{c:rd,k:tr});else for(const e of[-1,1])q.li(a+e*w*.2,y+.2,min(1,w*.27),3.1)}}for(let k=1;k<fl;k++)q.sc(0,k*H,L);q.sc(0,top-.5,L+.3,1.4);q.pa(0,top,L,1);for(let i=0;i<=n;i++)q.P('box',(i/n-.5)*L,-1,.15,.55,top*.62,.7,s2)};
 const mass=(u0,u1,v0,v1,h)=>{f.put('box',(u0+u1)/2,-1,(v0+v1)/2,u1-u0,h+1,v1-v0,st);f.put('box',(u0+u1)/2,-1,(v0+v1)/2,u1-u0+.7,1.9,v1-v0+.7,s2)};
 // eight-sided tower with a stone spire and gablets
 const oct=(u,v,R,y1,tip,win=1)=>{f.put('oct',u,-1,v,R,y1+1,R,st);for(let y=H;y<y1-1;y+=H)f.put('oct',u,y,v,R*1.06,.3,R*1.06,tr);f.put('oct',u,y1-.4,v,R*1.12,.6,R*1.12,tr);for(let i=0;i<8;i++){const a=i*PI/4,q=F(u+sin(a)*R*.925,v+cos(a)*R*.925,a);if(win){q.li(0,y1-5.2,R*.34,3.9,dk,tr);for(let k=0;k<4;k++)if((k+i)%2)q.P('box',0,k*H+2.6,.05,.4,2,.1,dk)}q.P('gab',0,y1,-.2,R*.7,R*.85,.5,tr);q.P('parch',0,y1+.1,.1,R*.28,R*.45,1,dk)}f.put('spire',u,y1,v,R*1.02,tip-y1-1.4,R*1.02,lt);for(const t of[.3,.55])f.put('oct',u,y1+(tip-y1)*t,v,R*1.07*(1-t),.22,R*1.07*(1-t),gy);f.put('box',u,tip-1.6,v,.22,1.8,.22,gy);f.put('box',u,tip-.7,v,1,.2,.22,gy)};
 // front and rear ranges
 mass(-46.7,46.7,-32.3,-11.5,25);mass(-39,39,-48.5,-42.6,18.6);mass(-52,50,-55.8,-48.2,18.6);mass(-4.4,4.4,-43,-26,18.6);roof(0,-21.9,93,20,86,1,25.2,8.4);roof(-1,-52,101,7,97,.6,18.8,3.6);
 for(const s of[-1,1]){wall(s*30.7,-11.5,0,32,25,1);wall(s*13,-32.3,PI,51,25,0);wall(s*21.5,-42.6,0,34,18.6,0);wall(s*30,-55.8,PI,42,18.6,0);
  // chimney-like gablets on the long roof
  for(let i=0;i<4;i++){const u=s*(19+i*7.6);f.put('gab',u,25.4,-13.6,3.4,3.6,3.4,rf);f.put('gab',u,25.4,-11.9,3,3.1,.3,st);f.put('parch',u,25.7,-11.65,.9,1.7,1,gl)}
  // pavilions: a forward one with its spire at the outer corner, a deeper one behind it
  mass(min(s*46.7,s*66),max(s*46.7,s*66),-32.3,-6.6,30.5);mass(min(s*57.6,s*79.1),max(s*57.6,s*79.1),-46.7,-16.5,30.5);
  wall(s*56.3,-6.6,0,19,30.5,1);wall(s*46.7,-9,-s*PI/2,4.6,30.5,0);wall(s*72.5,-16.5,0,12.8,30.5,1);wall(s*79.1,-31.6,s*PI/2,30,30.5,1);wall(s*68.3,-46.7,PI,21,30.5,0);wall(s*57.5,-39.5,-s*PI/2,14,30.5,0);wall(s*66,-11.6,s*PI/2,9,30.5,0);
  roof(s*56.3,-18,18.6,22.5,2,6,30.7,7.4);roof(s*68.4,-31.6,20.8,29.4,2,10,30.7,7.2);
  for(const[u,v,r]of[[56.3,-7.6,0],[72.4,-17.6,0],[78,-31.6,PI/2],[78,-24,PI/2],[78,-39,PI/2]]){const q=F(s*u,v,s*r);q.P('gab',0,31,-1.6,3.4,3.8,3.6,rf);q.P('gab',0,31,.15,3,3.3,.3,st);q.P('parch',0,31.3,.4,.9,1.8,1,gl)}
  oct(s*66,-6.8,3.2,32,47.4);oct(s*79,-16.6,1.7,31.5,40.5,0);oct(s*79,-46.5,1.7,31.5,40.5,0);
  // the towers either side of the entrance, each with its figure
  oct(s*14.2,-2.6,2.9,28,44);f.put('hemi',s*14.2,43.8,-2.6,.42,1.5,.4,lt);f.put('hemi',s*14.2,45.2,-2.6,.2,.42,.2,lt)}
 // the middle: entrance block, carriage porch, great tower
 mass(-14.7,14.7,-26.3,-2.2,28);wall(0,-2.2,0,22.8,28,1);for(const s of[-1,1])wall(s*14.7,-7,s*PI/2,8.6,28,0);
 {const p=F(0,7.2);for(const e of[-1,1]){const q=F(e*4.4,2.9,e*PI/2);q.P('span',0,-.5,-.7,9.4,8.4,.8,st);q.P('rpar',0,-.2,.12,6.5,6.9,.2,tr);q.pa(0,8.6,9.6);f.put('oct',e*4.4,-1,7.4,.95,11.4,.95,st);f.put('oct',e*4.4,10.2,7.4,1.1,.35,1.1,tr);f.put('spire',e*4.4,10.5,7.4,.95,3,.95,lt)}p.P('span',0,-.5,0,8.2,8.4,.8,st);p.P('rpar',0,-.2,.85,5.8,6.9,.2,tr);p.pa(0,8.6,7.4);f.put('box',0,7.9,2.9,9,.6,10,gy);F(0,-2.2).P('parch',0,.1,.3,4.4,6.4,1,dk);f.put('box',0,-.6,2.6,9.4,.7,11,gy)}
 {const V=-14.2,W=18;f.put('box',0,26,V,W,11,W,st);for(const[a,b,r]of[[0,V+W/2,0],[W/2,V,PI/2],[0,V-W/2,PI],[-W/2,V,-PI/2]]){const q=F(a,b,r);q.P('box',0,26.8,.04,12.4,7,.2,tr);for(let i=0;i<8;i++){const x=(i-3.5)*1.48;q.P('parch',x,27.4,.16,.98,5.6,1,dk);for(const e of[-1,1])q.P('cyl',x+e*.68,27.4,.28,.13,4,.13,lt)}q.P('box',0,26.9,.2,12.6,.6,.5,lt);for(let i=0;i<14;i++)q.P('gab',(i-6.5)*1.02,34.3,.15,.95,1.3,.3,lt);q.P('box',0,33.9,.15,14.6,.4,.6,lt);q.P('box',0,35.6,.2,W-1,.5,.9,lt);q.P('box',0,36.1,.3,W-1,.9,1,tr);
   // dormers, two rows of two
   for(const[y,o,x,k]of[[40.4,2.1,3,1],[45.8,4.3,1.9,.85]])for(const e of[-1,1]){q.P('gab',e*x,y,-o-.9,2.5*k,4*k,3,rf);q.P('gab',e*x,y,-o+.62,2.2*k,3.6*k,.2,s2);q.P('parch',e*x,y+.2,-o+.76,.8*k,1.9*k,1,dk);const m=[a,b];f.rod([a+cos(r)*(e*x-1.25*k)+sin(r)*(-o+.7),y,b-sin(r)*(e*x-1.25*k)+cos(r)*(-o+.7)],[a+cos(r)*e*x+sin(r)*(-o+.7),y+4*k,b-sin(r)*e*x+cos(r)*(-o+.7)],.12,lt);f.rod([a+cos(r)*(e*x+1.25*k)+sin(r)*(-o+.7),y,b-sin(r)*(e*x+1.25*k)+cos(r)*(-o+.7)],[a+cos(r)*e*x+sin(r)*(-o+.7),y+4*k,b-sin(r)*e*x+cos(r)*(-o+.7)],.12,lt)}}
  roof(0,V,W+.4,W+.4,5,5,37,16.7);f.put('box',0,53.6,V,5.3,.25,5.3,gy);for(let i=0;i<4;i++){const r=i*PI/2,q=F(sin(r)*2.5,V+cos(r)*2.5,r);for(let k=-3;k<=3;k++)q.P('box',k*.8,53.8,0,.07,2.6,.07,gy);for(const y of[54.8,56.3])q.P('box',0,y,0,5,.07,.07,gy)}
  for(const a of[-1,1])for(const b of[-1,1]){const u=a*W/2,v=V+b*W/2;f.put('oct',u,24,v,1.55,14.6,1.55,st);for(const y of[27,33.6,37.6])f.put('oct',u,y,v,1.72,.4,1.72,tr);f.put('spire',u,38.6,v,1.6,7,1.6,gy);f.put('box',u,45.3,v,.16,1.1,.16,gy);f.put('box',u,45.8,v,.6,.14,.16,gy)}}
 /* rubble-based railing round the grounds, with its gates on the road */
 {const V=22.5,go='#b08d3c',ir='#17181a',ru='#7a705e',base=(a,b)=>{const L=Math.hypot(b[0]-a[0],b[1]-a[1]),r=Math.atan2(-(b[1]-a[1]),b[0]-a[0]),m=[(a[0]+b[0])/2,(a[1]+b[1])/2];f.put('box',m[0],-.6,m[1],L,1.45,.55,ru,r);f.put('box',m[0],.8,m[1],L,.16,.7,lt,r);f.put('box',m[0],1.85,m[1],L,.06,.06,ir,r);rail(a,b,3.1,ir,go,.42)};
  const pier=(u,v)=>{f.put('box',u,-.6,v,1.05,3,1.05,ru);f.put('box',u,2.3,v,1.25,.25,1.25,lt);f.put('hemi',u,2.5,v,.45,.5,.45,ru)};
  for(const[a,b]of[[[99,V],[50.5,V]],[[43.5,V],[-55.5,V]],[[-62.5,V],[-66,V]],[[99,V],[99,-32]]])base(a,b);for(let u=-50;u<98;u+=12.5)if(Math.abs(u-47)>5)palm(...at(u,19.6));for(const u of[99,50.5,43.5,-55.5,-62.5])pier(u,V);pier(99,-32)}
}
{/* Rajabai Clock Tower: place and size from OpenStreetMap way 1466720480, stages and heights read off Mapillary photo 1434126245151359 (ruslan_fat, CC BY-SA 4.0), scale from the published 280 ft. Everything under 24 m, hidden by trees in it, and the library are estimated on the mapped outline */
 name('Rajabai Clock Tower and University Library');hide(-1618,-400,-1574,-345);bare(-1636,-412,-1572,-318,1);const f=FR(-1610.3,-364.8,-PI/2),rn=Math.round;
 const st='#86684a',s2='#6f5339',tr='#c0ab82',gy='#80725f',rd='#8c4f38',lt='#cdbd98',gl='#2d343a',dk='#16120f',rf='#7d5a4c',{F,pin,tur}=KIT(f,{st,s2,tr,gy,rd,lt,gl,dk});
 const sides=(h,v0=0)=>[[0,v0+h,0],[h,v0,PI/2],[0,v0-h,PI],[-h,v0,-PI/2]];
 // two lights under a pale pointed arch
 const tl=(q,a,y,w,h)=>{q.P('rpar',a,y,.02,w+.5,h+.35,.3,lt);q.P('rpar',a,y,.05,w,h,.34,tr);q.P('parch',a,y,.12,w,h,1,s2);for(const e of[-1,1])q.P('parch',a+e*w*.24,y,.2,w*.36,h*.74,1,gl);q.P('disc',a,y+h*.77,.2,w*.12,w*.12,.1,dk);q.P('cyl',a,y,.26,.09,h*.62,.09,lt)};
 // foot: carriage porch with an arch on each side, then a closed stage
 for(const[a,b,r]of sides(6.6)){const q=F(a,b,r);q.P('span',0,-.6,-1.4,13.2,13.4,1.4,st);q.P('rpar',0,-.3,.02,9.24,11.1,.35,lt);q.P('box',0,12.7,-.6,13.2,11.6,1.3,st);q.sc(0,12.8,13.6,1.4);for(const e of[-1,1])tl(q,e*2.7,15.2,2.2,5.6);q.sc(0,22.6,13.6,1.4)}
 f.put('box',0,12.2,0,12.6,11.8,12.6,st);for(const a of[-1,1])for(const b of[-1,1]){f.put('oct',a*6.4,-1,b*6.4,1.75,24.6,1.75,st);for(const y of[4,12.8,18,22.6])f.put('oct',a*6.4,y,b*6.4,1.95,.4,1.95,tr)}
 // balcony at 24 m
 f.put('box',0,23.7,0,15,.6,15,tr);for(const[a,b,r]of sides(7.3)){const q=F(a,b,r);q.P('box',0,24.3,0,14.6,.25,.45,lt);q.P('box',0,25.45,0,14.6,.25,.5,lt);for(let i=0;i<20;i++)q.P('cyl',(i-9.5)*.74,24.4,0,.14,1.15,.14,lt)}
 // shaft: 10.2 m square with eight-sided corner piers
 f.put('box',0,24,0,10.2,37,10.2,st);for(const a of[-1,1])for(const b of[-1,1]){f.put('oct',a*4.9,24,b*4.9,1.3,37,1.3,st);for(const[y,h]of[[32.4,.35],[39.4,.45],[46,.25]])f.put('oct',a*4.9,y,b*4.9,1.42,h,1.42,lt);for(let i=0;i<8;i++){const t=i*PI/4;f.put('box',a*4.9+sin(t)*1.45,59.2,b*4.9+cos(t)*1.45,.5,1.7,.5,lt,t)}f.put('oct',a*4.9,60.8,b*4.9,1.95,.5,1.95,gy);f.put('oct',a*4.9,61.3,b*4.9,1.85,1,1.85,gy)}
 for(const[a,b,r]of sides(5.12)){const q=F(a,b,r);for(const y of[32.4,39.4])q.P('box',0,y,.1,8.4,.4,.45,lt);for(const e of[-1,1]){tl(q,e*1.85,26.9,1.75,4.7);tl(q,e*1.85,33.1,1.6,4.5);tl(q,e*1.45,40.7,2.3,9.3);for(const z of[-1.35,1.35])q.P('cyl',e*1.45+z,40.7,.25,.12,6.6,.12,lt)}
  q.P('box',0,40.1,.2,6.4,.45,.6,lt);
  // little balcony, dial, gable with its rose
  q.P('box',0,51.3,.55,6,.3,1.2,gy);q.P('box',0,52.5,1.05,6,.25,.3,lt);for(let i=0;i<11;i++){q.P('box',(i-5)*.56,51.5,1.05,.22,1.05,.2,lt);q.P('box',(i-5)*.56,50.4,.35,.26,.95,.7,gy)}
  for(const[R,d,k]of[[2.6,.12,s2],[2.45,.2,lt],[2.02,.28,'#1f1d1a'],[1.92,.33,'#eeeadb']])q.P('disc',0,55.8,d,R,R,.12,k);for(let i=0;i<12;i++){const t=i*PI/6;q.P('box',sin(t)*1.5,55.8+cos(t)*1.5-.2,.42,.13,.4,.04,'#1c1c1c')}q.P('disc',0,55.8,.4,.3,.3,.06,'#2a2826');q.P('box',.42,55.55,.44,1,.14,.05,'#141414');q.P('box',-.62,55.6,.46,1.4,.11,.05,'#141414');
  for(const e of[-1,1])q.P('gab',0,56.6,-.05,.01,.01,.01,st);q.P('gab',0,56,-.02,6.4,7.2,.35,tr);q.P('gab',0,56.4,.02,5.3,6.1,.36,s2);q.P('disc',0,59.2,.25,.95,.95,.12,lt);for(let i=0;i<6;i++){const t=i*PI/3;q.P('disc',sin(t)*.6,59.2+cos(t)*.6,.32,.2,.2,.08,dk)}q.P('disc',0,55.8,.18,2.45,2.45,.12,lt);q.P('disc',0,55.8,.28,2.02,2.02,.12,'#1f1d1a');q.P('disc',0,55.8,.33,1.92,1.92,.12,'#eeeadb');
  // corbelled head of the shaft
  for(let i=0;i<13;i++)if(Math.abs(i-6)>2)q.P('box',(i-6)*.72,59.2,.2,.42,1.7,.6,lt);for(const e of[-1,1]){q.P('box',e*3.2,60.8,.3,3.6,.5,1,gy);q.P('box',e*3.2,61.3,.55,3.6,1,.3,gy)}}
 f.put('box',0,60.8,0,11,.7,11,gy);for(const a of[-1,1])for(const b of[-1,1])f.rod([a*6.2,60.6,b*6.2],[a*7.6,60.8,b*7.6],.16,gy);
 // open eight-sided lantern
 f.put('oct',0,61.5,0,3.95,11.4,3.95,s2);for(let i=0;i<8;i++){const a=i*PI/4,b=a+PI/8,q=F(sin(a)*3.7,cos(a)*3.7,a);q.P('rpar',0,62.9,.02,2.3,7.5,.4,lt);q.P('parch',0,62.9,.14,2.1,7.2,1,rd);for(const e of[-1,1]){q.P('parch',e*.5,63,.22,.78,5.4,1,dk);for(let k=0;k<6;k++)q.P('box',e*.5,63.5+k*.72,.26,.76,.1,.08,rd)}q.P('disc',0,68.9,.25,.42,.42,.1,dk);q.gb(0,69.6,2.7,3.6,.45,gy,4);
  const B=F(sin(b)*4.15,cos(b)*4.15,b);B.P('box',0,61.5,0,.75,9.6,1.1,gy);for(const y of[63.6,66,68.4]){B.P('gab',0,y,.45,.8,.9,.5,gy);B.P('hemi',0,y-1.3,.6,.22,.9,.2,lt)}pin(sin(b)*4.3,71,cos(b)*4.3,.36,5.6);
  // ribs of the spire, set with crockets
  const p0=[sin(b)*3.55,72.8,cos(b)*3.55],p1=[sin(b)*.25,83.6,cos(b)*.25];f.rod(p0,p1,.17,gy);for(let k=1;k<14;k++){const t=k/14,m=(c)=>p0[c]+(p1[c]-p0[c])*t;f.put('box',m(0)+sin(b)*.16,m(1),m(2)+cos(b)*.16,.2,.26,.34,gy,b)}
  const D=F(sin(a)*2.75,cos(a)*2.75,a);if(i%2==0){D.P('gab',0,73,-.1,1.7,2.6,.8,gy);D.P('parch',0,73,.34,.85,1.5,1,dk)}}
 f.put('oct',0,72.6,0,3.9,.4,3.9,gy);f.put('spire',0,72.9,0,3.5,11,3.5,'#8c7d68');f.put('oct',0,83.2,0,.5,.35,.5,gy);f.put('box',0,83.5,0,.2,1.6,.2,gy);f.put('box',0,84.3,0,.9,.18,.2,gy);
 /* the library behind it, on its mapped outline: u -30.7..16.7, 19 m deep */
 {const h=17,c=-7,L=47.4,v0=-5.4,v1=-24.2,vm=(v0+v1)/2;f.put('box',c,-1,vm,L,h+1,18.8,'#a58a62');f.put('box',c,-1,vm,L+.7,1.9,19.5,tr);f.put('gab',c,h+.1,vm,18.4,7.6,L-1,rf,PI/2);f.put('box',-4,-1,-29,10.2,h+1,9.8,'#a58a62');f.put('hip',-4,h,-29,10.8,5,10.4,rf);
  for(const[u,l]of[[-19.6,22],[11.9,9]]){const q=F(u,v0,0);q.ga(0,1.2,l-1,5.6,rn(l/3.1),{c:lt,k:tr});q.ga(0,9.2,l-1,5.4,rn(l/3.1),{c:lt,k:tr});q.sc(0,8.2,l);q.sc(0,h-.6,l,1.3);q.pa(0,h-.2,l,1)}
  for(const[a,b,r,l]of[[c,v1,PI,L],[16.7,vm,PI/2,18.8],[-30.7,vm,-PI/2,18.8]]){const q=F(a,b,r),n=rn(l/4);for(let i=0;i<n;i++)for(const y of[1.3,9.3])tl(q,((i+.5)/n-.5)*l,y,1.9,5);q.sc(0,8.2,l);q.sc(0,h-.6,l,1.3);q.pa(0,h-.2,l,1)}
  for(const[a,r]of[[16.7,PI/2],[-30.7,-PI/2]]){const q=F(a,vm,r);q.gb(0,h,17,8,.8,'#a58a62',7);q.P('disc',0,h+2.9,.18,1.5,1.5,.12,lt);q.P('disc',0,h+2.9,.25,1.2,1.2,.12,gl)}
  // corner stairs in open stone cages under spires
  for(const u of[-30.7,16.7]){f.put('cyl',u,-1,v0,1.75,h+4,1.75,'#a58a62');for(let i=0;i<10;i++){const a=i*PI/5,q=F(u+sin(a)*1.74,v0+cos(a)*1.74,a);for(let k=0;k<4;k++)q.P('parch',0,1+k*4.6+(i%5)*.35,.06,.62,2.8,1,dk)}for(const y of[5.6,10.2,14.8,19.6])f.put('cyl',u,y,v0,1.95,.35,1.95,lt);f.put('spire',u,20.2,v0,1.85,6.4,1.85,lt);f.put('box',u,26.4,v0,.16,1.2,.16,lt)}}
}
{name('University Convocation Hall');hide(-1612,-296,-1576,-266);const f=FR(-1593,-268,0),st='#ab966f',tr='#d4c49e';
 f.block(-9,9,-30,0,0,17,2,st,tr,{p:1,step:4.2,w:2.2,wh:.72});f.put('gab',0,17,-15,19.6,10,31,'#8a5a47');f.put('gab',0,17,.2,18.5,10.5,1,st);f.put('disc',0,17.4,.75,3.4,3.4,.4,tr);f.put('disc',0,17.4,1,2.8,2.8,.3,'#3a4650');for(let i=0;i<6;i++)f.put('box',sin(i*PI/3)*1.4,17.4+cos(i*PI/3)*1.4-.1,1.35,.14,.2,.1,tr);for(const s of[-1,1])f.turret(s*9.4,0,1.9,0,26,'spire',9,st,tr,tr,{p:1});f.put('oct',0,-1,-30,8,17,8,st);f.put('cone',0,16,-30,8.6,8,8.6,'#8a5a47')}
/* CSMVS museum: outline, drives and paths from OpenStreetMap; walls, windows, porch, towers, palms and drive posts read off Mapillary photos 1676666047290897 and 2388270171923006 (ruslan_fat), CC BY-SA 4.0. The big dome shows only in part there: its height and the back are estimated */
{name('Chhatrapati Shivaji Maharaj Museum (CSMVS)');hide(-1378,-90,-1298,-18);const X=-1344.5,Z=-47,A=-.703,f=FR(X,Z,A),ba='#6d6b63',b2='#57564f',tr='#a98657',t2='#86693f',lt='#c2a272',wh='#e2e0d8',gl='#3b4448',dk='#1d1a16',bk='#17181a',dm='#d3d0c6',rn=Math.round,B=(...a)=>f.put('box',...a),W=(u,v)=>[X+u*cos(A)+v*sin(A),Z-u*sin(A)+v*cos(A)],K=KIT(f,{st:ba,s2:t2,tr,gy:t2,rd:t2,lt,gl,dk}),F=(u,v,r=0)=>K.F(u,v,r).P;
 // eave: slab on carved brackets, small arches between them
 const eave=(P,a,y,L,d=1.05)=>{const n=rn(L/.92);for(let i=0;i<=n;i++){const t=a+(i/n-.5)*(L-.3);P('box',t,y-.85,.16,.2,.3,.34,t2);P('box',t,y-.58,.3,.22,.3,.6,tr);P('box',t,y-.3,.46,.24,.3,.92,t2);if(i<n)P('arch',t+L/n/2,y-.86,.05,.42,.62,1,dk)}P('box',a,y,d/2-.05,L+.5,.14,d+.2,tr);P('box',a,y+.14,d/2-.12,L+.3,.12,d,t2);P('box',a,y-1.02,.06,L,.16,.2,tr)};
 // window with white bars under a round-pointed head, yellow stone frame
 const win=(P,a,y,w,h,k=1)=>{P('rarch',a,y,.03,w+.28,h+.24,.22,tr);P('arch',a,y,.08,w,h,1,gl);const n=rn(w/.32);for(let i=0;i<=n;i++){const x=(i/n-.5)*w*.94,m=h-w/2+Math.sqrt(Math.max(0,w*w/4-x*x));P('box',a+x,y,.13,.05,m,.05,wh)}for(let q=.42;q<h-w*.3;q+=.42)P('box',a,y+q,.13,w*.96,.045,.05,wh);P('box',a,y+h-w/2,.14,w,.1,.07,wh);if(k)P('box',a,y-.16,.12,w+.5,.16,.36,tr)};
 // wide pointed arch with alternating yellow and grey stones around it
 const big=(P,a,y,w,h,g)=>{const R=w/2;P('box',a-R-.22,y,.05,.42,h-R*1.06,.2,tr);P('box',a+R+.22,y,.05,.42,h-R*1.06,.2,tr);for(let i=0;i<13;i++){const t=(i-6)*.262,c=cos(t),s=sin(t),r=R+.45,yy=y+h-R*1.06;P('box',a+s*r,yy+c*r*1.06-.3,.05,.5,.72,.2+.02*(i%2),i%2?ba:tr)}P('parch',a,y,.12,w,h,1,g)};
 // jali of white lattice in a wide shallow arch
 const jali=(P,a,y,w,h)=>{P('rarch',a,y,.05,w+.5,h+.4,.3,lt);P('arch',a,y,.12,w,h,1,'#5d574b');const n=rn(w/.34);for(let i=0;i<=n;i++){const x=(i/n-.5)*w*.94,m=h-w/2+Math.sqrt(Math.max(0,w*w/4-x*x));if(m>.1)P('box',a+x,y,.18,.07,m,.06,wh)}for(let q=.12;q<h;q+=.3){const e=q<h-w/2?w:2*Math.sqrt(Math.max(0,w*w/4-(q-h+w/2)**2));P('box',a,y+q,.18,e*.96,.06,.06,wh)}P('box',a,y-.2,.2,w+.6,.2,.5,tr)};
 // balcony window on four carved brackets, own little roof
 const balc=(P,a,y)=>{for(const e of[-.9,-.3,.3,.9]){P('box',a+e,y-1.05,.2,.18,.35,.3,t2);P('box',a+e,y-.75,.34,.2,.35,.6,tr);P('box',a+e,y-.42,.5,.22,.3,.95,t2)}P('box',a,y-.12,.55,2.6,.16,1.2,tr);P('box',a,y+.04,1.06,2.5,.62,.1,t2);for(let i=0;i<9;i++)P('box',a+(i-4)*.27,y+.1,1.12,.1,.48,.06,tr);for(const e of[-1,1]){P('box',a+e*1.2,y+.04,.6,.1,.62,1,t2);P('cyl',a+e*.95,y,.3,.13,2.6,.13,lt);P('box',a+e*.95,y+2.5,.3,.36,.18,.4,tr);P('cone',a+e*1.05,y+3.5,.35,.14,.5,.14,tr)}win(P,a,y+.1,1.25,2.35,0);P('box',a,y+2.7,.35,2.7,.14,.95,tr);P('box',a,y+2.84,.3,2.4,.55,.5,t2);for(let i=0;i<6;i++)P('disc',a+(i-2.5)*.38,y+3.1,.57,.14,.14,.05,tr)};
 // round-shouldered corner tower: moulded foot, tapering shaft, ribbed bulb
 const tow=(u,v,R,h)=>{f.put('oct',u,-1,v,R*1.5,2,R*1.5,b2);f.put('oct',u,1,v,R*1.55,.24,R*1.55,tr);f.put('oct',u,1.24,v,R*1.36,1.1,R*1.36,t2);f.put('oct',u,2.3,v,R*1.46,.24,R*1.46,tr);for(let i=0;i<5;i++){const y=2.5+i*(h-2.5)/5;f.put('oct',u,y,v,R*(1.22-i*.055),(h-2.5)/5+.02,R*(1.22-i*.055),i%2?ba:'#66655e')}f.put('oct',u,h-1.7,v,R*1.08,.18,R*1.08,tr);f.put('oct',u,h,v,R*1.16,.3,R*1.16,tr);f.put('oct',u,h+.3,v,R*.86,1.15,R*.86,t2);for(let i=0;i<8;i++){const a=i*PI/4;B(u+sin(a)*R*.86,h+.45,v+cos(a)*R*.86,.22,.7,.12,dk,a)}f.put('oct',u,h+1.4,v,R*1.02,.2,R*1.02,tr);f.put('onion',u,h+1.6,v,R*.82,1.7,R*.82,'#8d7c60');for(let i=0;i<8;i++){const a=i*PI/4;f.put('hemi',u+sin(a)*R*.72,h+1.55,v+cos(a)*R*.72,.14,.7,.14,tr)}f.put('cone',u,h+3.1,v,.09,.8,.09,tr)};
 // white dome on a many-sided drum
 const dome=(u,v,R,y,big)=>{f.put('oct',u,y,v,R*1.12,R*.42,R*1.12,ba);f.put('oct',u,y+R*.42,v,R*1.2,.24,R*1.2,tr);const n=big?16:8;for(let i=0;i<n;i++){const a=i*2*PI/n,P=F(u+sin(a)*R*1.03,v+cos(a)*R*1.03,a);P('arch',0,y+.3,.02,R*1.25/n*2.6,R*.32,1,dk)}f.put('cyl',u,y+R*.42+.24,v,R*1.02,R*.12,R*1.02,dm);for(let i=0;i<24;i++){const a=i*PI/12;f.put('hemi',u+sin(a)*R*.99,y+R*.44,v+cos(a)*R*.99,R*.1,R*.2,R*.07,'#c4bfb2',a)}f.put('dome',u,y+R*.54+.2,v,R,R*1.08,R,dm);const T=y+R*1.62;f.put('cyl',u,T-.1,v,R*.14,R*.1,R*.14,tr);f.put('onion',u,T,v,R*.12,R*.24,R*.12,'#b59a5c');f.put('cone',u,T+R*.2,v,R*.03,R*.34,R*.03,'#b59a5c')};
 for(const s of[-1,1]){
  // wing: arcade below, a row of windows, eave, parapet, upper wall set back, second eave
  B(s*24.8,-1,-9.2,27.6,12.4,18.4,ba);B(s*24.8,-1,-9.2,28,2,18.8,b2);B(s*24.8,1,-9.2,28.1,.2,18.9,tr);B(s*24.8,11.4,-10.4,27,4.1,16,ba);B(s*24.8,15.5,-10.4,27.4,.5,16.4,tr);B(s*24.8,15.95,-10.4,26,.1,15,'#9a9384');
  for(const[V,r]of[[0,0],[-18.4,PI]]){const Q=F(0,V,r),e=r?-s:s,P=(p,a,...o)=>Q(p,a,...o);P('box',e*21,6.7,.04,19.2,.22,.24,tr);P('box',e*21,7.2,.04,19.2,3.2,.12,t2);
   for(let i=0;i<4;i++){const a=e*(13.8+i*4.8);big(P,a,1.25,3.5,4.7,dk);for(let k=0;k<5;k++)P('box',a,1.95+k*.62,.17,3.1-(k>3?.9:0),.3,.05,k%2?'#4c4b45':'#cfcab8');P('box',a,1.95,.2,3.4,.07,.06,wh);for(let k=0;k<12;k++)P('box',a+(k-5.5)*.29,1.25,.2,.05,.72,.05,wh);
    for(let k=0;k<3;k++){win(P,a+(k-1)*1.3,7.95,.95,2.05,0);P('box',a+(k-1)*1.3,7.25,.12,1,.6,.12,tr);for(let q=0;q<4;q++)P('box',a+(k-1)*1.3+(q-1.5)*.23,7.35,.19,.1,.4,.05,dk);if(k)P('cyl',a+(k-1.5)*1.3,7.2,.18,.11,2.8,.11,lt)}}
   for(let i=0;i<5;i++){const a=e*(11.5+i*4.8);P('box',a,-1,.25,.95,8,.8,ba);P('box',a,-1,.3,1.15,2.3,1,t2);P('box',a,7,.2,.8,4.6,.6,ba);P('box',a,6.8,.28,1.1,.24,.85,tr);P('oct',a,11.6,.4,.42,1.2,.42,t2);P('oct',a,12.8,.4,.52,.16,.52,tr);P('onion',a,12.95,.4,.38,.95,.38,'#8d7c60')}
   eave(P,e*21,11.2,19.4);P('box',e*21,11.45,.25,19.2,1.05,.3,t2);for(let k=0;k<32;k++)P('disc',e*(11.8+k*.6),11.98,.42,.17,.17,.05,tr);P('box',e*21,12.5,.25,19.4,.16,.46,tr);const U=F(0,r?-18.4:-2.4,r);eave((p,a,y,b,...o)=>U(p,a,y,b,...o),e*21,15.4,19.4,.9)}
  // end pavilion under a white dome
  {const u=s*34.9;B(u,-1,-9.2,8,18.2,19.4,ba);B(u,-1,-9.2,8.4,2,19.8,b2);B(u,1,-9.2,8.5,.22,19.9,tr);B(u,17.1,-9.2,8.6,.3,20,tr);for(const[U,V,r,L]of[[u,.5,0,8],[u,-18.9,PI,8]]){const P=F(U,V,r);big(P,0,1.2,3.6,5,gl);for(let k=0;k<9;k++)P('box',(k-4)*.4,1.2,.18,.06,4.6-Math.abs(k-4)*.42,.05,wh);for(let k=0;k<9;k++)P('box',0,1.5+k*.45,.18,k>6?1.7:3.4,.05,.05,wh);balc(P,0,8.4);eave(P,0,16.9,8.2);P('box',0,14,.05,1.5,1.6,.14,tr);P('box',0,14.2,.12,1.1,1.2,.08,dk)}
   const P=F(s*38.9,-9.2,s*PI/2);for(let k=0;k<4;k++){big(P,(k-1.5)*4.6,1.2,2.9,4.4,gl);win(P,(k-1.5)*4.6,8.2,1.4,2.7);for(let j=0;j<7;j++)P('box',(k-1.5)*4.6+(j-3)*.4,1.2,.18,.05,3.7-Math.abs(j-3)*.4,.05,wh)}eave(P,0,16.9,19.6);P('box',0,6.8,.06,19.4,.24,.24,tr);
   for(const v of[.1,-18.5])f.put('oct',s*38.5,-1,v,.95,19.4,.95,'#66655e'),f.put('onion',s*38.5,18.4,v,.7,1.6,.7,'#8d7c60'),f.put('oct',s*31.3,16.8,v,.7,1.5,.7,t2),f.put('onion',s*31.3,18.3,v,.62,1.4,.62,'#8d7c60');dome(u,-9.2,3.5,17.3)}
 }
 // centre block and the bay that stands forward of it
 B(0,-1,-14,22.4,20.6,35.2,ba);B(0,-1,-14,22.8,2,35.6,b2);B(0,1,-14,22.9,.22,35.7,tr);B(0,19.6,-14,23,.4,35.8,tr);B(0,20,-14,21,.12,33.6,'#9a9384');B(0,-1,4.6,11.6,20.6,3.2,ba);B(0,19.6,4.6,12.2,.4,3.8,tr);
 for(const s of[-1,1]){const P=F(s*8.4,3.6);win(P,0,2.4,1.45,4.4);P('box',0,6.95,.05,2.1,.75,.12,tr);balc(P,0,9.5);jali(P,0,14.2,3.2,2.5);eave(P,0,19.2,5.4);P('box',0,1.5,.12,3.6,.9,.12,t2);
  const S=F(s*5.8,4.9,s*PI/2);win(S,0,2.4,.9,4.2,0);eave(S,0,19.2,2.6);
  const Q=F(s*11.2,-5,s*PI/2);for(let k=0;k<3;k++){win(Q,s*(k-1)*-4.6,13.2,1.5,3.2)}eave(Q,0,19.2,17);
  tow(s*11.1,3.4,1.15,19.6);tow(s*5.8,6,1.2,19.8);tow(s*11.1,-31.4,1.15,19.6)}
 {const P=F(0,6.2);jali(P,0,14.5,5.6,3.6);for(const a of[-1.75,0,1.75])win(P,a,10.4,1.3,2.9,0);for(const a of[-2.65,-.88,.88,2.65])P('cyl',a,10.2,.2,.15,3.2,.15,lt);P('box',0,9.9,.3,6.2,.24,.8,tr);P('box',0,13.6,.25,6.2,.2,.7,tr);eave(P,0,19.2,10.2);
  const R=F(0,-31.6,PI);for(let k=0;k<5;k++){win(R,(k-2)*4,2,1.7,4.2);win(R,(k-2)*4,9,1.7,3.4);jali(R,(k-2)*4,14.4,2.4,2.2)}eave(R,0,19.2,22)}
 // porch: striped round-headed arch, dark vault, steps up to the door
 {const V=9.8,P=F(0,V);for(const s of[-1,1]){B(s*4.35,-1,8,1.7,6.2,3.8,ba);B(s*4.35,-1,8,1.95,1.9,4.05,t2);B(s*4.35,5,8,1.9,.22,4,tr);const Q=F(s*5.2,8,s*PI/2);big(Q,0,.9,1.9,3.5,dk)}
  for(let i=0;i<=30;i++){const t=(i-15)*.105,s=sin(t),c=cos(t);f.rod([s*4.75,5.1+c*4.4,6],[s*4.75,5.1+c*4.4,10.15],.3,i%2?t2:tr);if(i<30){const q=t+.0525,S=sin(q),C=cos(q);for(const z of[V-.12,V-.5])f.rod([S*2.95,5.1+C*2.7,z],[S*4.6,5.1+C*4.25,z],.25,i%2?ba:lt);f.rod([S*4.5,5.1+C*4.1,V+.25],[S*4.85,5.1+C*4.45,V+.5],.13,t2)}}
  P('parch',0,.1,.16,5.6,7,1,dk);for(const e of[-1,1]){P('box',e*.95,.1,.24,1.8,3.9,.06,'#4a3524');for(let k=0;k<4;k++)P('box',e*.95,.4+k*.9,.29,1.3,.62,.05,'#5d4430')}P('box',0,4,.26,3.9,.18,.12,tr);P('rpar',0,.1,.1,5.6,7,.4,t2);for(const s of[-1,1])for(let k=0;k<3;k++)P('cyl',s*(2.9-k*.22),.1,.3-k*.16,.13,4.4,.13,k%2?tr:t2);P('cone',0,9.6,-1.8,.2,1,.2,tr);for(let i=0;i<5;i++)B(0,-1,9.9+i*.36,6.2+i*.3,1.85-i*.18,.4,i%2?'#9c8f78':'#b0a289');for(const s of[-1,1]){f.put('cyl',s*3.9,0,11.3,.34,.75,.34,'#a99a63');f.put('hemi',s*3.9,.7,11.3,.75,1.5,.75,'#3f5d33')}}
 // great dome over the middle with four small ones
 f.put('oct',0,20,-13,10.2,3.4,10.2,ba);f.put('oct',0,23.3,-13,10.8,.3,10.8,tr);for(let i=0;i<8;i++){const a=i*PI/4+PI/8,P=F(sin(a)*9.45,-13+cos(a)*9.45,a);for(const k of[-2.2,0,2.2])win(P,k,20.6,1.25,2.2,0);P('box',0,23.6,-.4,7.6,.8,.24,t2)}dome(0,-13,8.6,23.6,1);for(const[u,v]of[[-8.7,-3.4],[8.7,-3.4],[-8.7,-24],[8.7,-24]]){f.put('oct',u,20,v,1.7,2.8,1.7,ba);for(let i=0;i<4;i++){const a=i*PI/2;F(u+sin(a)*1.58,v+cos(a)*1.58,a)('arch',0,20.5,.05,.9,1.8,1,dk)}f.put('oct',u,22.8,v,2,.25,2,tr);f.put('dome',u,23.05,v,1.65,2.1,1.65,dm);f.put('cone',u,25,v,.12,1,.12,'#b59a5c')}
 // garden in front: lawns with red edges, clipped shrubs, flower beds, bronzes on stands
 for(const s of[-1,1]){const q=[W(s*13,.6),W(s*38,.6),W(s*38,6.4),W(s*13,6.4)];flat(1,.04,s>0?q:q.reverse());B(s*25.5,-.2,6.5,25,.42,.16,'#8c3b33');for(let i=0;i<30;i++)f.put('hemi',s*(13.6+i*.83),0,5.7+(i%2)*.25,.5,.55+(i%3)*.12,.42,['#4f6e37','#d07c93','#6b7f3a','#b8b040','#5b2f3a'][rn(i/5)%5]);for(const u of[15.5,20.5,25,30.5,35.5])f.put('hemi',s*u,0,3.4,1,1.35,1,'#3c5a2f');for(const u of[18,28]){f.put('cyl',s*u,0,4,.42,.5,.42,'#3a3632');f.put('cyl',s*u,.5,4,.3,.6,.3,'#4a443d');f.put('cyl',s*u,1.1,4,.24,1.1,.2,'#2b2825');f.put('cyl',s*u,1.9,4,.32,.5,.22,'#2b2825');f.put('hemi',s*u,2.45,4,.17,.36,.17,'#2b2825')}
  B(s*8.4,-.2,6.9,4.6,.4,.16,'#8c3b33');for(let i=0;i<9;i++)f.put('hemi',s*(6.8+i*.4),0,6.4,.34,.6,.32,i%3?'#d98aa0':'#4f6e37')}
 let G,ox,oz;const at=([x,z])=>[x-ox,z-oz],line=(a,b,g)=>{ox=(a[0]+b[0])/2;oz=(a[1]+b[1])/2;G=FR(ox,oz,0);const[p,q]=at(a),[r,s]=at(b),L=Math.hypot(r-p,s-q);g(L,Math.atan2(-(s-q),r-p),t=>[p+(r-p)*t,q+(s-q)*t])};
 // mown lawn inside the drives, the round path and the walks that meet it
 flat(1,.05,[[-1401,-43.5],[-1384,-46.6],[-1372.5,-45.6],[-1363,-41.6],[-1355,-35.5],[-1343,-21],[-1335,-8],[-1333,3],[-1338.6,25.5],[-1344,32],[-1355,37],[-1367.5,35],[-1381.5,29.3],[-1398.6,18.8],[-1410.6,7.6],[-1421,-6.5],[-1425.6,-17],[-1423,-25],[-1414,-36]]);
 flat(0,.03,[W(-13,3.7),W(13,3.7),W(13,13),W(-13,13)]);
 {const pa=(a,b,w=.9)=>{const l=Math.hypot(b[0]-a[0],b[1]-a[1]),n=[-(b[1]-a[1])/l*w,(b[0]-a[0])/l*w];flat(0,.08,[[a[0]+n[0],a[1]+n[1]],[b[0]+n[0],b[1]+n[1]],[b[0]-n[0],b[1]-n[1]],[a[0]-n[0],a[1]-n[1]]])};pa([-1382,-11],[-1417,-39]);pa([-1382,-2],[-1401,20]);pa([-1373,-11],[-1354,-35]);pa([-1372,-2],[-1336,26]);for(let i=0;i<12;i++){const c=k=>[-1377.3+sin(k*PI/6)*6.6,-6.5+cos(k*PI/6)*6.6];pa(c(i),c(i+1),1)}
  const g=FR(-1377.3,-6.5,0);g.put('cyl',0,-.3,0,3.2,.75,3.2,tr);g.put('cyl',0,.4,0,2.9,.1,2.9,'#5f7d4a');for(let i=0;i<18;i++)g.put('hemi',sin(i*.349)*2.4,.4,cos(i*.349)*2.4,.5,.7,.5,i%2?'#d07c93':'#4f6e37');g.put('box',0,.4,0,1.5,1.9,1.5,'#8f8570');g.put('box',0,2.3,0,1.8,.2,1.8,tr);g.put('cyl',0,2.5,0,.42,1.7,.36,'#2b2825');g.put('cyl',0,3.9,0,.5,.7,.32,'#2b2825');g.put('hemi',0,4.7,0,.24,.48,.25,'#2b2825')}
 // both edges of the drives: posts with a chain on one side, a clipped hedge on the other; royal palms and lamps
 const D=[[[-1404,-47],[-1384,-50],[-1372,-49],[-1361,-45],[-1351,-38],[-1339,-23],[-1331,-9],[-1329,2]],[[-1430,-17],[-1425,-5],[-1414,10],[-1401,22],[-1383,33],[-1368,39],[-1356,41]]];
 D.forEach((L,di)=>{for(let i=0;i+1<L.length;i++){const a=L[i],b=L[i+1],dx=b[0]-a[0],dz=b[1]-a[1],l=Math.hypot(dx,dz),n=[-dz/l,dx/l],o=k=>[[a[0]+n[0]*k,a[1]+n[1]*k],[b[0]+n[0]*k,b[1]+n[1]*k]];const mid=di==0&&i>=3&&i<=4;
  if(!mid)line(...o(-2.6),(len,r,T)=>{const m=Math.max(1,rn(len/2));for(let j=0;j<m;j++){const[u,v]=T((j+.5)/m);G.put('cyl',u,0,v,.07,.95,.07,bk);G.put('hemi',u,.95,v,.09,.12,.09,bk)}const p=T(.5/m),q=T(1-.5/m);G.rod([p[0],.72,p[1]],[q[0],.72,q[1]],.018,bk)});
  if(!mid||di)line(...o(2.9),(len,r,T)=>{const[u,v]=T(.5);G.put('box',u,-.2,v,len*.94,.34,1.3,'#8c3b33',r);const m=rn(len/.9);for(let j=0;j<m;j++){const[p,q]=T(.05+(j+.5)/m*.9);G.put('box',p,.1,q,.95,.8+(j%3)*.05,1.02,j%2?'#3f6a2c':'#4a7533',r)}});
  if(!mid){for(const k of[-4.6,4.6]){const[p,q]=o(k);palm((p[0]+q[0])/2,(p[1]+q[1])/2)}if(i%2==0){const[p]=o(4);ox=p[0];oz=p[1];G=FR(ox,oz,0);const[u,v]=[0,0];G.put('cyl',u,0,v,.16,1,.16,bk);G.put('cyl',u,1,v,.08,3,.08,bk);G.rod([u,3.9,v],[u+.45,4.35,v],.04,bk);G.rod([u+.45,4.35,v],[u+.9,4,v],.04,bk);G.put('cone',u+.9,3.65,v,.42,.4,.42,bk);G.put('hemi',u+.9,3.4,v,.22,.26,.22,'#efe6c8')}}}});
 for(const[x,z]of[[-1412,-20],[-1404,-8],[-1396,4],[-1398,-33],[-1386,20],[-1372,24],[-1356,27],[-1348,8],[-1356,-6],[-1366,14],[-1389,-36]])palm(x,z,5);
 // street edge: stone wall with piers and iron rails, open at the gates
 [[[-1447,-1],[-1437,12],[-1421,28.5],[-1405,36],[-1390.5,43],[-1376,49],[-1356,52.8]],[[-1346,54.6],[-1335,55],[-1318,56],[-1295,52]]].forEach(L=>{for(let i=0;i+1<L.length;i++)line(L[i],L[i+1],(len,r,T)=>{const[u,v]=T(.5);G.put('box',u,-.6,v,len,1.5,.42,ba,r);G.put('box',u,.9,v,len,.14,.56,tr,r);G.put('box',u,2.15,v,len,.06,.06,bk,r);G.put('box',u,1.2,v,len,.05,.05,bk,r);const m=rn(len/.3);for(let j=0;j<=m;j++){const[p,q]=T(j/m);G.put('box',p,1,q,.035,1.35,.035,bk,r)}for(const t of[0,1]){const[p,q]=T(t);G.put('box',p,-.6,q,.75,3.1,.75,ba,r);G.put('box',p,2.5,q,.95,.18,.95,tr,r);G.put('hemi',p,2.68,q,.34,.5,.34,tr)}})})}
/* The Mahatma Gandhi Road row at Kala Ghoda: outlines from OpenStreetMap; fronts read off Mapillary photos 808068288934190, 3737247326405560 (UN_G8_b), 1372445241043508 (UN_G9a), 1200617108669467, 3776748742626198 (UN_G6b), 851697891163559 (UN_G7a), CC BY-SA 4.0. Storey heights, sides and backs estimated */
{hide(-1530,-216,-1495,-70);const A=PI/2,X=-1491,rn=Math.round,gl='#46505f',dk='#1c1a17',bk='#17181a';
 const kit=(Z,C)=>{const f=FR(X,Z,A),K=KIT(f,{st:C.st,s2:C.s2,tr:C.tr,gy:C.tr,rd:C.s2,lt:C.tr,gl,dk});return{f,K,B:(...a)=>f.put('box',...a),
  // radial stones round an arch, light and dark by turns
  vo:(u,yc,r0,r1,v,a,b,n=13,k=1.12)=>{for(let i=0;i<n;i++){const t=(i-(n-1)/2)*PI/n,s=sin(t),c=cos(t)*k;f.rod([u+s*r0,yc+c*r0,v],[u+s*r1,yc+c*r1,v],r1*PI/n/2*.98,i%2?a:b)}}}};
 // footpath in front, only the trees the photos show, painted kerb
 bare(-1492,-238,-1477.5,-40,3);
 flat(0,.05,[[-1490.8,-238],[-1481,-238],[-1481,-137],[-1490.8,-137]]);flat(0,.05,[[-1490.8,-125],[-1481,-125],[-1481,-41],[-1490.8,-41]]);for(const z of[-197.5,-154.5,-116,-107,-97,-71,-60,-50])palm(-1484.6,z,5);
 for(const[a,b]of[[-233,-137.5],[-124.5,-41]]){const g=FR(-1480.8,(a+b)/2,A),n=rn((b-a)/.95);for(let i=0;i<n;i++)g.put('box',(i+.5-n/2)*.95,-.3,0,.95,.5,.3,i%2?'#26282a':'#dcd9d0')}
 {name('Army and Navy Building');const wt='#dedcd3',w2='#c6c3b7',st='#8d7c5f',{f,B,vo}=kit(-178.5,{st,s2:w2,tr:wt});
  B(0,-1,-27.8,36,19.2,55.4,st);B(0,18.2,-27.8,36.4,.3,55.8,wt);B(0,18.5,-27.8,35.4,.1,54.6,'#8f8b80');for(const s of[-1,1])B(s*17.8,18.5,-27.8,.4,.9,55,wt);B(0,18.5,-55.2,35.4,.9,.4,wt);B(0,-1,-7.6,15.6,20.8,16,st);
  const bal=(a,y,v,L)=>{B(a,y,v,L,.14,.34,wt);B(a,y+.78,v,L,.14,.4,wt);const n=rn(L/.3);for(let i=0;i<n;i++)f.put('cyl',a+((i+.5)/n-.5)*L,y+.12,v,.075,.68,.075,wt);for(const e of[-1,1])B(a+e*L/2,y,v,.34,.98,.42,wt)};
  const sash=(a,y,v,w,h,r)=>{B(a,y-.12,v+.02,w+.7,.16,.5,wt);if(r){f.put('rarch',a,y,v,w+.6,h+.32,.34,wt);f.put('arch',a,y,v+.12,w,h,1,gl)}else{B(a,y,v,w+.6,h+.34,.3,wt);B(a,y,v+.14,w,h,.06,gl)}for(const e of[-1,0,1])B(a+e*w*.33,y,v+.2,.07,r?h-w*.16*(1+Math.abs(e)):h,.06,wt);for(const t of[.33,.62])B(a,y+h*t,v+.2,w,.08,.06,wt)};
  const cor=(a,y,v,L,k=1)=>{B(a,y,v,L,.3,.5*k,wt);B(a,y+.3,v+.12*k,L+.2,.18,.8*k,wt);B(a,y+.48,v+.2*k,L+.36,.14,1.05*k,w2);const n=rn(L/.5);for(let i=0;i<n;i++)B(a+((i+.5)/n-.5)*L,y+.1,v+.3*k,.2,.2,.3*k,wt)};
  const col=(a,y,v,h,R=.27)=>{B(a,y,v,R*2.7,.5,R*2.7,wt);f.put('cyl',a,y+.5,v,R,h-1,R,wt);f.put('cyl',a,y+h-.62,v,R*1.25,.14,R*1.25,wt);f.put('cyl',a,y+h-.46,v,R*1.15,.3,R*1.15,w2);B(a,y+h-.18,v,R*2.9,.2,R*2.9,wt)};
  const arc=(a,v,w)=>{f.put('rarch',a,0,v,w+.75,4.35,.5,wt);f.put('arch',a,0,v+.2,w,4,1,dk);B(a,.05,v+.3,w*.92,2.6,.04,'#2b2620');for(const e of[-1,0,1])B(a+e*w*.3,.05,v+.34,.06,3.1,.05,'#4a4034');f.put('gab',a,3.75,v+.35,.42,.6,.24,wt);for(const e of[-1,1]){B(a+e*(w/2+.2),0,v+.18,.42,.55,.42,w2);B(a+e*(w/2+.2),2.35,v+.2,.5,.22,.46,wt)}};
  // centre: four arches, big shop windows, Venetian window, pediment
  const V=1.2;B(0,-1,V-.4,15.8,6.3,1.6,wt);B(0,4.45,V+.45,13.6,.62,.12,'#25262a');sign(X,-178.5,A,0,4.76,V+.56,7.4,.42,'#25262a','#d9d6cb',['ARMY & NAVY BUILDING']);for(let i=0;i<4;i++)arc((i-1.5)*3.5,V+.32,2.55);
  cor(0,5.1,V+.2,16);bal(0,5.72,V+.42,14.4);for(let i=0;i<4;i++){sash((i-1.5)*3.5,6.2,V-.55,2.2,3.1);B((i-1.5)*3.5,9.7,V-.4,2.4,.6,.2,wt);for(let k=0;k<5;k++)f.put('disc',(i-1.5)*3.5+(k-2)*.42,9.95,V-.26,.16,.16,.08,w2)}
  cor(0,10.5,V-.3,16);for(const s of[-1,1]){bal(s*5.3,11.1,V-.1,2.6);sash(s*5.3,11.7,V-.6,1.85,2.5);f.put('gab',s*5.3,14.75,V-.45,2.7,.6,.4,wt);bal(s*5.3,16.35,V-.1,2.5);sash(s*5.3,16.7,V-.6,1.7,2.3,1)}
  B(0,11,V-.35,6.6,8.6,.7,wt);bal(0,11.1,V+.75,6.4);bal(0,16.35,V+.6,6.4);B(0,10.7,V+.4,6.8,.4,1.1,wt);B(0,15.95,V+.3,6.8,.4,1,wt);for(const s of[-1,1]){sash(s*2.15,11.8,V+.1,1.25,2.4);sash(s*2.15,16.7,V+.1,1.2,2.2,1);for(const k of[1.15,3.1]){col(s*k,11.1,V+.35,4.6,.17);col(s*k,16.35,V+.3,3.3,.17)}}sash(0,11.8,V+.1,1.7,3.2,1);sash(0,16.7,V+.1,1.6,2.1,1);f.put('gab',0,19.5,V+.3,3.8,.9,.6,wt);
  cor(0,19.4,V-.3,16.2,1.2);f.put('gab',0,20,-3.2,16.8,3.5,9,wt);f.put('gab',0,20.45,V+.12,12.6,2.3,.9,w2);f.put('gab',0,20.6,V+.22,11.4,1.9,.9,wt);for(const e of[-1,1]){f.rod([e*8.6,20.05,V+.6],[0,23.6,V+.6],.2,wt);f.rod([e*8.4,20.3,V+.35],[0,23.85,V+.35],.16,w2)}
  // giant columns either side of the centre, a canted bay, then the two-window wings
  for(const s of[-1,1]){for(const k of[7.35,8.25]){col(s*k,5.75,V+.05,4.7,.3);col(s*k,11.05,V-.1,4.6,.28);col(s*k,15.9,V-.2,3.5,.25)}B(s*7.8,-1,V-.2,1.9,6.2,1.3,wt);for(const y of[5.7,11,15.9])B(s*7.8,y,V-.6,2,4.6-(y>15?1.2:0),.5,w2);
   f.put('oct',s*9.7,-1,-.3,1.5,6.2,1.5,wt);f.put('oct',s*9.7,5.1,-.3,1.8,.5,1.8,wt);f.put('oct',s*9.7,5.6,-.4,1.35,5,1.35,wt);f.put('oct',s*9.7,10.5,-.3,1.8,.6,1.8,wt);f.put('oct',s*9.7,11.1,-.4,1.35,4.3,1.35,wt);f.put('oct',s*9.7,15.3,-.3,1.75,.5,1.75,wt);f.put('arch',s*9.7,0,1.06,1.5,3.7,1,dk);for(const[y,h]of[[6.3,3],[11.8,2.5]]){B(s*9.7,y,.88,1.1,h,.08,gl);B(s*9.7,y,.94,.07,h,.05,wt);B(s*9.7,y+h*.6,.94,1.1,.07,.05,wt)}bal(s*9.7,5.7,1.3,1.9);bal(s*9.7,11.1,1.3,1.9);bal(s*9.7,15.8,1.2,1.9);
   const c=s*14.6;B(c,-1,0,6.8,6.2,.9,wt);for(const k of[-1.6,1.6]){arc(c+k,.42,2.3);sash(c+k,6.2,.1,1.7,3);B(c+k,9.6,.15,2.1,.5,.3,wt);sash(c+k,11.7,.1,1.6,2.5);f.put('gab',c+k,14.6,.2,2.4,.5,.4,wt);for(const e of[-.48,.48])sash(c+k+e,16.3,.1,.62,1.1);bal(c+k,11.1,.45,2.3)}
   bal(c,5.72,.5,6.6);cor(c,5.1,.3,7);cor(c,10.5,.1,7);cor(c,15.2,.1,7);cor(c,17.9,.1,7,1.1);B(c,18.5,-.1,7,.7,.4,wt);for(const k of[-3.3,3.3]){B(c+k,5.6,.1,.75,12.6,.5,wt);col(c+k,5.75,.5,4.7,.24);col(c+k,11.05,.45,4.1,.22);B(c+k,18.4,0,.8,1.2,.8,wt);f.put('cyl',c+k,19.6,0,.2,.25,.2,wt);f.put('hemi',c+k,19.95,0,.42,.45,.42,w2);f.put('hemi',c+k,19.75,0,.36,.7,.36,wt)}}
  for(const s of[-1,1])for(const[y,h]of[[1,2.8],[6.2,3],[11.7,2.5],[16.2,1.3]])f.row(s*18.05,-30,s*PI/2,46,y,1.5,h,12,wt);for(const[y,h]of[[1,2.8],[6.2,3],[11.7,2.5]])f.row(0,-55.6,PI,32,y,1.5,h,8,wt)}
 {name('Esplanade Mansion');const st='#94815f',ir='#54483a',{f,B}=kit(-210.8,{st,s2:ir,tr:'#a8966f'}),bl=['#23479c','#2b55ae','#1d3c88','#2f5cb8'];
  B(0,-1,-29,26.4,23.4,54,st);B(0,22.3,-28.4,28.4,.3,56.6,ir);B(0,22.6,-28.4,27.6,.1,55.8,'#7d776a');
  // cast iron frame with open galleries on the street sides
  for(const[u,v,r,L]of[[0,0,0,28.4],[14.2,-28.4,PI/2,56.8],[-14.2,-28.4,-PI/2,56.8]]){const P=(p,a,y,b,w,h,d,c)=>{const cc=cos(r),s=sin(r);f.put(p,u+a*cc+b*s,y,v-a*s+b*cc,w,h,d,c,r)},n=rn(L/3.55);for(let k=0;k<5;k++){const y=4.6+k*4.35;P('box',0,y,-.35,L,.34,.8,ir);if(k<4){P('box',0,y+1.25,.02,L,.09,.09,ir);for(let i=0;i<n*5;i++)P('box',((i+.5)/n/5-.5)*L,y+.3,.02,.05,.98,.05,ir)}}
   for(let i=0;i<=n;i++){const a=(i/n-.5)*L;P('cyl',a,-1,-.1,.17,23.3,.17,ir);if(i<n)for(let k=0;k<5;k++){const y=k?4.95+(k-1)*4.35:.2;P('box',a+L/n/2,y,-.92,1.5,3,.12,k==4||r?'#2a2620':'#332d25');P('box',a+L/n/2,y+3,-.9,1.9,.2,.2,'#a8966f')}}
   // scaffold in two rows with a crest above the roof
   for(let i=0;i<=n*2;i++){const a=(i/n/2-.5)*(L+1);for(const b of[1,2])P('cyl',a,0,b,.045,25-(b-1)*1,.045,'#7f7b74')}for(let y=2;y<25;y+=2)for(const b of[1,2])P('cyl',0,y,b,.01,.01,.01,ir),P('box',0,y,b,L+1,.08,.08,'#7f7b74');
   // blue sheets in uneven strips, slack at the top
   if(r!=-PI/2)for(let i=0;i<n*3;i++){const a=((i+.5)/n/3-.5)*(L+.6),t=17.4+sin(i*1.7)*.7+sin(i*.6)*.8;for(let k=0;k<5;k++)P('box',a,3+k*(t-3)/5,1.18+.09*sin(i*2.1+k*1.3),L/n/3+.12,(t-3)/5+.03,.05,bl[(i*3+k*2+(i>>2))%4])}
   P('box',0,-.2,2.6,L+3,2.9,.08,'#2a74c4');for(let i=0;i<rn(L/.6);i++)P('box',((i+.5)/rn(L/.6)-.5)*(L+3),-.2,2.66,.1,2.9,.06,'#3d86d2')}
}
 {name('David Sassoon Library');const st='#b08f5c',tr='#d8c9a6',s2='#8f7146',wh='#e3dccb',bl='#3a3733',rf='#9a5a41',{f,B,K,vo}=kit(-149.2,{st,s2,tr});
  const L=21.4,H=11.2;B(0,-1,-8.2,L,H+1,14.6,st);B(0,-1,-.55,L,5.9,1.1,st);B(0,H,-7.4,L+.5,.3,15.6,tr);f.put('gab',0,H+.3,-10,13,5,L-.6,rf,PI/2);for(let i=0;i<40;i++)B((i-19.5)*.52,H+5.25,-10,.06,.7,.06,bl);B(0,H+5.55,-10,20.8,.06,.05,bl);
  // ground floor: striped arches each side of a gabled porch
  for(const s of[-1,1])for(const k of[4.9,8.5]){f.put('parch',s*k,0,.08,2.3,3.5,1,dk);vo(s*k,2.15,1.2,1.85,.12,bl,wh,13);for(const e of[-1,1])B(s*k+e*1.45,1.75,.1,.6,.3,.3,tr)}K.F(0,.05).sc(0,4.95,L);B(0,5.2,.1,L+.3,.18,.7,tr);
  // loggia above: three arches a side on short columns, iron rail
  for(const s of[-1,1]){const c=s*7;B(c,5.5,.02,6.6,4,.1,dk);for(let i=0;i<3;i++){const u=c+(i-1)*2.1;f.put('parch',u,5.5,.1,1.7,3.9,1,'#151310');vo(u,8,.85,1.45,.2,bl,wh,11)}for(let i=0;i<4;i++){const u=c+(i-1.5)*2.1;f.put('cyl',u,5.5,.24,.17,2.3,.17,s2);B(u,7.75,.24,.5,.35,.5,tr);B(u,5.4,.24,.46,.3,.46,tr)}B(c,9.6,.06,6.8,1.6,.24,st);for(let i=0;i<22;i++)B(c+(i-10.5)*.29,5.6,.3,.04,.95,.04,bl);B(c,6.5,.3,6.4,.07,.07,bl);
   B(s*10.2,-1,.25,.95,H+1.2,1.1,tr);K.pin(s*10.2,H+.2,.25,.42,5);K.F(s*6.9,.1).sc(0,H-.35,6.6);for(let i=0;i<20;i++)f.put('cone',s*4.3+s*i*.29,H+.35,.1,.09,.75,.09,bl);B(s*7.1,H+.75,.1,5.6,.05,.05,bl)}
  // tower: name band, paired lights with roundels, clock in a crocketed gable
  const V=.75;B(0,5.4,-3.6,8,12.6,8.7,st);for(const u of[-1.3,1.3]){f.put('parch',u,5.5,V+.06,1.7,3.8,1,dk);vo(u,8,.9,1.45,V+.12,bl,wh,11)}B(0,10.3,V+.1,8.2,1.1,.3,tr);sign(X,-149.2,A,0,10.98,V+.28,6.2,.42,'#d8c9a6','#5b4526',['DAVID SASSOON LIBRARY']);sign(X,-149.2,A,0,10.55,V+.28,4.6,.32,'#d8c9a6','#5b4526',['AND READING ROOM']);B(0,11.4,V+.15,8.5,.25,.7,tr);
  for(const u of[-1.85,1.85]){f.put('rpar',u,12,V+.02,2.9,4.1,.3,tr);for(const e of[-.62,.62]){f.put('parch',u+e,12.1,V+.2,.95,2.4,1,gl);for(let k=0;k<5;k++)B(u+e,12.4+k*.4,V+.26,.9,.04,.04,wh)}f.put('disc',u,15,V+.2,.52,.52,.1,wh);f.put('disc',u,15,V+.27,.38,.38,.1,gl);vo(u,14.3,1.45,2,V+.12,bl,wh,13);f.put('cyl',u,12,V+.3,.12,1.7,.12,s2)}for(const u of[-3.6,0,3.6]){f.put('cyl',u,11.9,V+.3,.2,2.3,.2,tr);B(u,14.1,V+.28,.55,.3,.5,tr)}
  for(const s of[-1,1]){const Q=K.F(s*4,-3.6,s*PI/2);Q.P('parch',0,12.1,.06,2,3.3,1,gl);for(let i=0;i<4;i++)Q.P('box',(i-1.5)*1.9,17.4,.1,.4,.4,.3,tr)}
  B(0,17.8,-3.6,8.4,.3,9,tr);f.put('gab',0,18.1,-3.7,8.2,7.4,8.4,rf);f.put('gab',0,18.1,V-.1,8.2,7.6,.6,tr);K.F(0,V).gb(0,18.1,8.4,7.7,.3,tr,9);for(const[R,c]of[[1.9,st],[1.55,tr],[1.25,'#f1eee6']])f.put('disc',0,20.6,V+.22+(1.9-R)*.1,R,R,.12,c);for(let i=0;i<12;i++){const a=i*PI/6;B(sin(a)*1,20.6+cos(a)*1-.1,V+.36,.1,.2,.05,dk)}f.rod([0,20.6,V+.42],[-.5,21.2,V+.42],.05,dk);f.rod([0,20.6,V+.42],[.15,21.5,V+.42],.04,dk);for(let i=0;i<13;i++){const t=(i-6)*.24;B(sin(t)*2.25,20.6+cos(t)*2.25-.15,V+.25,.32,.32,.1,i%2?s2:wh)}f.put('box',0,25.6,V,.08,1.8,.08,bl);for(let i=0;i<14;i++)B(0,25.4,V-.6-i*.55,.05,.8,.05,bl);
  for(const s of[-1,1]){B(s*4,5.3,V,.95,13,.95,tr);K.pin(s*4,18.2,V,.44,5.6);B(s*4,11,-7.8,.8,7,.8,tr);K.pin(s*4,18,-7.8,.4,4.6)}
  // porch
  B(0,-1,1.9,5.2,5.2,3,st);f.put('gab',0,3.6,1.9,5.6,4,3.2,s2);f.put('gab',0,3.7,3.45,5.4,4,.2,tr);K.F(0,3.45).gb(0,3.7,5.6,4.1,.2,tr,6);f.put('parch',0,0,3.52,2.7,4.4,1,dk);vo(0,2.7,1.45,1.95,3.6,tr,s2,15,1.25);vo(0,2.7,1.95,2.25,3.58,bl,wh,17,1.3);f.put('disc',0,6.3,3.62,.42,.42,.1,s2);for(const s of[-1,1]){B(s*2.6,-1,3.3,.7,5,.7,tr);K.pin(s*2.6,4,3.3,.28,2.4)}for(let i=0;i<3;i++)B(0,-1,3.9+i*.35,3.6,1.45-i*.15,.4,tr);
  for(const s of[-1,1])for(const y of[1.2,6.4])f.row(s*10.75,-8,s*PI/2,12,y,1.3,2.9,4,tr)}
 {name('Elphinstone College');const st='#957452',s2='#7a5c40',tr='#bfa67e',rf='#5f4b40',{f,B,K,vo}=kit(-82.3,{st,s2,tr}),L=73.4,H=15.6,F=K.F;
  B(0,-1,-11,L,H+1,19.6,st);B(0,-1,-.6,L,5.6,1.2,st);f.put('gab',0,H+.4,-11,17.6,5,L-4,rf,PI/2);for(const s of[-1,1])B(s*30.6,-1,-36,12,H,32,st),f.put('gab',s*30.6,H-1,-36,12.4,4,32.4,rf);
  const Q=F(0,.05);for(const s of[-1,1]){const c=s*17.4,W=22.8;for(let i=0;i<6;i++){const u=c+(i-2.5)*3.8;f.put('parch',u,0,.1,2.5,4.1,1,dk);vo(u,2.55,1.3,1.75,.14,s2,tr,11,1.2);Q.tw(u,5.9,2.4,3.6);for(const e of[-.75,.75]){f.put('rarch',u+e,11,.02,1.35,2.9,.3,tr);f.put('arch',u+e,11,.16,1,2.6,1,gl);B(u+e,11,.24,.06,2.5,.05,tr);B(u+e,12.6,.24,1,.06,.05,tr)}f.put('cyl',u,11,.26,.12,2.1,.12,tr)}
   for(let i=0;i<=6;i++){const u=c+(i-3)*3.8;B(u,-1,.2,.6,H+1,.7,st);for(const y of[4.9,10.2])B(u,y,.28,.8,.3,.8,tr);f.put('oct',u,H+.1,.2,.36,1.3,.36,tr)}Q.sc(c,5,W);Q.sc(c,10.2,W);Q.sc(c,H-.4,W,1.3);Q.pa(c,H+.1,W,1.1)}
  // a square tower with round corner turrets and a steep tiled roof
  const tower=(u,W,D,v,E,R,mid)=>{B(u,-1,v-D/2,W,E+1,D,st);const G=[[u,v,0,W],[u-W/2,v-D/2,-PI/2,D],[u+W/2,v-D/2,PI/2,D]];for(const[a,b,r,w]of G){const q=F(a,b,r);for(const y of[5,10.2,H-.4])q.sc(0,y,w);if(!r){q.P('parch',0,0,.08,w*.42,4.3,1,dk);q.P('rpar',0,0,.02,w*.52,4.8,.3,tr);for(const e of[-1,1]){q.tw(e*w*.2,5.9,2.3,3.7);q.tw(e*w*.2,11,2.2,3.4)}}
     if(mid){q.ga(0,H+.6,w-1.6,3.4,rn((w-1.6)/1.35),{c:tr,k:tr});q.sc(0,H+4.6,w);const n=rn((w-1)/.85);for(let i=0;i<n;i++){const x=((i+.5)/n-.5)*(w-1);q.P('rarch',x,H+5.3,.02,.72,3.6,.26,tr);q.P('arch',x,H+5.3,.1,.42,3.3,1,dk)}q.sc(0,E-.9,w,1.4)}else{for(const e of[-1,0,1])q.P('parch',e*2,H+.5,.08,1.2,2.6,1,dk),q.P('rpar',e*2,H+.5,.02,1.6,3,.24,tr);q.sc(0,E-.7,w,1.3)}q.P('box',0,E,.1,w+.5,.35,.7,tr)}
   f.put('hip',u,E+.3,v-D/2,W+.3,R,D+.3,rf);if(mid){B(u,E+R-.5,v-D/2,.1,1.2,.1,bk)}else{f.put('pyr',u,E+.3,v-D/2,W+.2,R+.6,D+.2,rf);B(u,E+R,v-D/2,.1,2.6,.1,bk);B(u,E+R+1.6,v-D/2,.6,.1,.1,bk)}
   for(const a of[-1,1])for(const b of[0,-D]){const x=u+a*W/2,z=v+b;for(let i=0;i<4;i++)f.put('cyl',x,E-5.2+i*.3,z,.4+i*.17,.32,.4+i*.17,i%2?tr:s2);f.put('oct',x,E-4,z,.9,5.2,.9,st);for(const y of[E-4,E-1.4,E+1.1])f.put('oct',x,y,z,1.04,.22,1.04,tr);for(let i=0;i<8;i++){const t=i*PI/4;f.put('box',x+sin(t)*.88,E-3.4,z+cos(t)*.88,.2,1.7,.08,dk,t)}f.put('spire',x,E+1.3,z,1.05,mid?3.4:2.9,1.05,rf);const y=E+(mid?4.6:4.1);B(x,y,z,.1,1.1,.1,tr);B(x,y+.6,z,.55,.12,.12,tr)}};
  tower(0,11.6,11,1.6,26.4,6.6,1);for(const s of[-1,1])tower(s*32.2,8.8,9,1.2,20.6,7,0);
  for(const s of[-1,1])for(const[y,h]of[[1.2,3],[6,3.2],[11,2.8]])f.row(s*36.85,-20,s*PI/2,24,y,1.3,h,8,tr);
  // low wall with an iron rail before the college
  for(const s of[-1,1]){B(s*21,-.4,2.9,30,1,.35,st);B(s*21,.6,2.9,30.1,.12,.45,tr);K.rail([s*6.2,2.9],[s*36,2.9],1.6,bk,bk,.22)}}
 {name('Kala Ghoda');flat(0,.05,[[-1456.8,-200],[-1412,-170],[-1412,-166.5],[-1456.8,-138.5]]);const g=FR(-1422,-168.5,-1.2),k='#191a1c',R=(a,b,w,c=k)=>g.rod(a,b,w,c);
  g.put('oct',0,-.4,0,3.4,.6,3.4,'#8e8a80');g.put('oct',0,.2,0,3,.2,3,'#b5b0a3');g.put('box',0,.4,0,1.7,.4,3.6,'#77736a');g.put('box',0,.8,0,1.35,1.9,3.2,'#a19b8d');g.put('box',0,2.7,0,1.6,.2,3.5,'#77736a');
  // the black horse, riderless, head raised and one foreleg lifted
  const y=2.9;g.rod([0,y+1.75,-.95],[0,y+1.8,.8],.46,k);g.put('hemi',0,y+1.65,-1.05,.5,.72,.55,k);g.put('hemi',0,y+1.55,.85,.48,.75,.5,k);R([0,y+1.95,.95],[0,y+2.85,1.5],.27);R([0,y+2.7,1.4],[0,y+2.95,1.62],.24);R([0,y+2.95,1.55],[0,y+2.55,2.15],.15);for(const e of[-1,1])g.put('cone',e*.1,y+3.1,1.5,.06,.24,.06,k);for(let i=0;i<6;i++)g.put('box',0,y+2+i*.17,.78+i*.11,.08,.3,.22,'#26272a');
  for(const e of[-1,1]){R([e*.24,y+1.5,-1.1],[e*.25,y+.8,-1.35],.17);R([e*.25,y+.8,-1.35],[e*.25,y+.05,-1.2],.09);g.put('cyl',e*.25,y,-1.17,.13,.12,.13,k)}R([.23,y+1.4,.9],[.23,y+.75,1],.14);R([.23,y+.75,1],[.23,y+.05,.95],.085);g.put('cyl',.23,y,.97,.12,.12,.12,k);R([-.23,y+1.4,.95],[-.23,y+1.15,1.55],.14);R([-.23,y+1.15,1.55],[-.23,y+.6,1.4],.085);R([0,y+2,-1.4],[0,y+1.5,-1.85],.12);R([0,y+1.5,-1.85],[0,y+.6,-1.75],.1);
  for(let i=0;i<16;i++){const a=i*PI/8;g.put('cyl',sin(a)*3.2,0,cos(a)*3.2,.05,1,.05,k)}for(let i=0;i<16;i++){const a=i*PI/8,b=a+PI/8;R([sin(a)*3.2,.9,cos(a)*3.2],[sin(b)*3.2,.9,cos(b)*3.2],.025)}}}
/* Asiatic Library: outline from OpenStreetMap; front, steps, palms and railing read off Mapillary photos 950008860299390, 1318534232775886, 1351026452882994 and 1590159221606647 (PM_1), CC BY-SA 4.0; heights from the person on the top step. Sides and back estimated */
{name('Asiatic Library (Town Hall)');hide(-1000,-645,-936,-550);bare(-1004,-650,-972,-552,2);const X=-983.5,Z=-600,A=-1.747,f=FR(X,Z,A),st='#d8d0bd',tr='#e4ddcc',s2='#c3baa5',s3='#a89f8b',sh='#cdc3ae',gl='#2f322f',lv='#b9ad93',bk='#1b1c1e',rn=Math.round,B=(...a)=>f.put('box',...a),W=(u,v)=>[X+u*cos(A)+v*sin(A),Z-u*sin(A)+v*cos(A)],FL=4.4,TOP=12.7;
 // body, ground floor in heavy blocks, cornice and parapet
 B(0,-1,-17.6,85,16.4,34.4,st);for(let i=0;i<6;i++)B(0,-.2+i*.74,-17.6,85.24,.66,34.64,i%2?st:sh);B(0,FL-.12,-17.5,85.7,.3,35.1,tr);
 for(const[y,h,g]of[[TOP,.75,.3],[TOP+.75,.12,.6],[TOP+.87,.75,.35],[TOP+1.62,.2,.9],[TOP+1.82,.24,1.5],[TOP+2.06,.12,1.7]])B(0,y,-17.6,85+g,h,34.4+g,y>TOP+1.5?tr:st);for(const[u,v,w,d]of[[0,-.55,85,.5],[0,-34.6,85,.5],[-42.2,-17.6,.5,34],[42.2,-17.6,.5,34]])B(u,TOP+2.1,v,w,1,d,st);B(0,TOP+2.1,-17.6,84,.12,33.4,'#8f8b80');f.put('hip',0,TOP+2.2,-18,70,2.2,22,'#86827a');
 for(let u=-41;u<=41;u+=.95)B(u,TOP+1.44,.02,.42,.2,.4,s2);
 // fluted Doric column: base, shaft in two drums, capital and square slab
 const col=(u,v,R,y0,y1,n=14)=>{const H=y1-y0;f.put('cyl',u,y0,v,R*1.03,H*.5,R*1.03,s2);f.put('cyl',u,y0+H*.5,v,R*.94,H*.5,R*.94,s2);for(let k=0;k<n;k++){const a=k*2*PI/n;B(u+sin(a)*R*.97,y0,v+cos(a)*R*.97,R*.27,H*.52,R*.2,tr,a);B(u+sin(a)*R*.89,y0+H*.5,v+cos(a)*R*.89,R*.25,H*.46,R*.2,tr,a)}f.put('cyl',u,y1-.5,v,R*1.1,.1,R*1.1,tr);f.put('cyl',u,y1-.36,v,R*1.2,.16,R*1.2,tr);f.put('cyl',u,y1-.22,v,R*1.36,.12,R*1.36,tr);B(u,y1-.1,v,R*2.85,.3,R*2.85,tr)};
 // tall window: architrave, louvred shutters or open dark leaf, sloping shade on brackets
 const win=(u,v,o=0,w=1.7,fan=0)=>{const y=FL+.35,h=3.5;B(u,y-.1,v+.06,w+.6,h+.35,.2,tr);B(u,y,v+.13,w,h,.12,o?'#1d1a16':lv);if(!o)for(let k=0;k<11;k++)B(u,y+.15+k*.2,v+.2,w*.9,.06,.05,s3);B(u,y,v+.21,.09,h,.06,tr);B(u,y+2.5,v+.21,w,.09,.06,tr);for(const e of[-1,1])B(u+e*w*.5,y,v+.2,.08,h,.08,tr);if(o)for(const e of[-1,1])B(u+e*w*.36,y,v+.3,w*.24,2.5,.06,lv,e*.7);
  B(u,y+h+.95,v+.15,w+.8,.16,.45,tr);B(u,y+h+.75,v+.1,w+.5,.2,.3,st);for(let k=0;k<8;k++)B(u,y+h+.62-k*.2,v+.2+k*.15,w+.55,.22,.17,k%2?sh:s2);if(fan)for(const e of[-1,1])for(let k=0;k<4;k++)f.rod([u+e*(w/2+.25),y+h-.75,v+.2],[u+e*(w/2+.25),y+h+.55-k*.42,v+.25+k*.35],.025,bk)};
 // round arches in the ground floor with ringed stones and iron gates
 const arc=(u,v,w=2.6)=>{f.put('arch',u,-.1,v+.12,w,3.1,1,'#231f1a');for(let k=0;k<9;k++){const a=(k-4)*.36,R=w/2+.28;B(u+sin(a)*R,3.1-w/2+cos(a)*R-.24,v+.12,.4,.5,.2,k%2?tr:st)}for(let k=0;k<7;k++)B(u+(k-3)*w/7.5,0,v+.2,.05,2.1,.05,bk);B(u,2.05,v+.2,w*.9,.06,.06,bk)};
 // iron railing between two points, top at y+h; straight or down a stair
 const rl=(a,b,h=1)=>{const L=Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2]),n=rn(L/.24);for(const y of[.12,h-.18,h])f.rod([a[0],a[1]+y,a[2]],[b[0],b[1]+y,b[2]],.026,bk);for(let i=0;i<=n;i++){const t=i/n,q=j=>a[j]+(b[j]-a[j])*t;B(q(0),q(1),q(2),i%8?.03:.07,h+(i%8?0:.12),i%8?.03:.07,bk)}};
 // portico
 const PV=5;B(0,-1,PV/2,28.6,FL+1,PV+.9,st);B(0,FL-.12,PV/2,28.9,.14,PV+1.1,tr);for(let i=0;i<8;i++)col(-13+i*26/7,PV-.45,.6,FL,TOP);for(const s of[-1,1]){B(s*13,FL,.35,1.25,TOP-FL,.7,tr);B(s*13,FL,2.2,1.05,TOP-FL,.3,tr)}
 for(let i=0;i<7;i++){const u=-13+(i+.5)*26/7;win(u,-.05,i==4||i==1,1.6,1);B(u,FL+5.4,.05,2.2,1.6,.1,tr);B(u,FL+5.55,.1,1.9,1.3,.06,s2)}B(0,TOP-.12,PV/2,27,.14,PV,sh);
 B(0,TOP+.18,PV/2,27.7,.85,PV+.4,st);B(0,TOP+1.03,PV/2,27.9,.1,PV+.6,tr);B(0,TOP+1.13,PV/2,27.7,.66,PV+.4,st);B(0,TOP+1.79,PV/2+.1,28.7,.2,PV+1.3,tr);B(0,TOP+1.99,PV/2+.1,29.2,.16,PV+1.8,tr);for(let u=-13.6;u<=13.61;u+=.8)B(u,TOP+1.6,PV+.35,.36,.2,.4,s2);
 {const y=TOP+2.15,H=3.5,V=PV+.25;f.put('gab',0,y,V-9,28.6,H,18.4,st);for(const e of[-1,1]){f.rod([e*14.7,y+.08,V+.45],[0,y+H+.22,V+.45],.2,tr);f.rod([e*14.5,y-.02,V+.3],[0,y+H,V+.3],.16,s2);f.rod([e*14.7,y+.2,V+.15],[0,y+H+.32,V+.15],.2,tr)}
  sign(X,Z,A,0,y+1.62,V+.24,9.4,.62,st,'#6b5a3e',['THE ASIATIC SOCIETY, MUMBAI   1804']);sign(X,Z,A,0,y+1.02,V+.24,6.6,.5,st,'#6b5a3e',['STATE CENTRAL LIBRARY']);sign(X,Z,A,0,y+.54,V+.24,4,.42,st,'#6b5a3e',['TOWN HALL'])}
 for(const s of[-1,1]){
  // two bays, a pavilion of four columns, two end bays
  for(const u of[16.4,19.6])win(s*u,0,u<17==s>0);for(const u of[35.6,39.6]){win(s*u,0,u>37,1.9);arc(s*u,0)}arc(s*18,0,2.2);
  B(s*27.4,-1,.75,12.6,FL+1,1.6,sh);for(let i=0;i<5;i++)B(s*27.4,-.1+i*.86,.78,12.7,.76,1.66,i%2?st:sh);B(s*27.4,FL-.12,.8,13,.16,1.9,tr);for(let i=0;i<4;i++)col(s*(27.4+(i-1.5)*3.75),.85,.55,FL,TOP);
  for(let i=0;i<3;i++){win(s*(27.4+(i-1)*3.75),0,i==1==s>0||i==2,1.6);B(s*(27.4+(i-1)*3.75),FL+5.2,.05,2.3,1.9,.12,tr);B(s*(27.4+(i-1)*3.75),FL+5.35,.1,2,1.6,.08,s2)}arc(s*27.4,1.5,2.7);for(const e of[-1,1])arc(s*27.4+e*3.9,1.5,2.1);
  B(s*27.4,TOP+.18,.5,12.7,.75,1.9,st);B(s*27.4,TOP+.93,.5,12.9,.1,2.1,tr);B(s*27.4,TOP+1.03,.5,12.7,.7,1.9,st);B(s*27.4,TOP+1.73,.5,13.7,.2,2.9,tr);B(s*27.4,TOP+1.93,.5,14.1,.18,3.3,tr);B(s*27.4,TOP+2.1,-1.3,12.4,2,4.6,st);B(s*27.4,TOP+4,-1.3,12.8,.2,5,tr);
  // iron balcony the length of the bays
  B(s*24.2,FL-.2,1.9,19.6,.2,1.7,tr);for(let u=15.2;u<34;u+=2.35)B(s*u,FL-.75,1.7,.25,.56,1.1,s2);rl([s*14.6,FL,2.65],[s*34,FL,2.65]);rl([s*34,FL,2.65],[s*34,FL,.1]);rl([s*14.45,FL,2.65],[s*14.45,FL,PV+.3]);
  // sloped railing and a line of red pots beside the steps
  const e0=[s*14.2,FL,PV+.6],e1=[s*16.7,.1,PV+9.9];rl(e0,e1,.95);for(let k=0;k<9;k++){const t=(k+.5)/9,q=j=>e0[j]+(e1[j]-e0[j])*t;const u=q(0)-s*.55,y=q(1)+.12,v=q(2);f.put('cyl',u,y,v,.2,.34,.2,'#a8492f');f.put('hemi',u,y+.3,v,.36,.5+.2*(k%3),.36,k%2?'#4d6b35':'#5c7a3a')}
 }
 // thirty steps, wider toward the street
 for(let i=0;i<30;i++){const y=FL-(i+1)*FL/30;B(0,-1,PV+.62+i*.31,28.2+i*.17,y+1,.33,i%2?'#cfc7b5':'#bfb7a4')}
 // sides and back
 for(const s of[-1,1]){f.row(s*42.62,-17.6,s*PI/2,32,FL+.4,1.8,4.2,8,tr);f.row(s*42.7,-17.6,s*PI/2,32,.8,1.5,2.1,8,tr)}f.row(0,-34.9,PI,82,FL+.4,1.8,4.2,18,tr);f.row(0,-34.98,PI,82,.8,1.5,2.1,18,tr);
 // forecourt: footpath, planted strips behind an iron fence on a low wall, painted kerb, coconut palms
 flat(0,.03,[W(-44,14.4),W(44,14.4),W(44,17),W(-44,17)]);flat(0,.03,[W(-18,5.5),W(18,5.5),W(18,14.6),W(-18,14.6)]);
 for(const s of[-1,1]){const P=[W(s*18.2,2),W(s*43,2),W(s*43,13.9),W(s*18.2,13.9)];flat(1,.05,s>0?P:P.reverse());
  B(s*30.6,-.4,14.1,25,1,.4,'#cfc5b0');B(s*30.6,.58,14.1,25.1,.1,.5,tr);rl([s*18.2,.66,14.1],[s*43,.66,14.1],1.15);rl([s*18.2,.1,14.1],[s*18.2,.1,3],1.2);
  for(let k=0;k<17;k++)f.put('hemi',s*(19.5+k*1.42),0,12.6-(k%3)*.7,.8+.25*(k%2),1+.35*(k%3),.75,['#3f5a2c','#53703a','#47632f'][k%3]);for(let k=0;k<6;k++){const u=s*(20+k*4);f.put('cyl',u,0,8.2+(k%2)*2,.09,1.5,.09,'#6b5a45');f.put('hemi',u,1.2,8.2+(k%2)*2,1.15,1.5,1.05,k%2?'#4a6832':'#5a7740')}
  for(const[u,v]of s>0?[[20.5,11.5],[24.8,11.8],[30.5,11],[36,11.8],[41,9]]:[[24,11],[33,10.5],[40,11.6]]){const[x,z]=W(s*u,v);palm(x,z);f.put('cyl',s*u,0,v,.3,.75,.3,'#c8452c');f.put('cyl',s*u,.75,v,.29,.75,.29,'#e8e4da')}}
 for(let i=0;i<92;i++)B(-43.7+i*.95,-.3,17.15,.95,.52,.32,i%2?'#26282a':'#dcd9d0')}
/* Flora Fountain and Hutatma Chowk: plan of the pool and the garden from OpenStreetMap; shapes and heights read off Mapillary photos 1706899901138607 and 1871970060499306 (ruslan_fat), 1115452146927851 and its neighbours (jayvaidya), CC BY-SA 4.0; scale from the person at the railing. The backs and the garden's far side are estimated */
{name('Flora Fountain');hide(-1462,-660,-1437,-647);bare(-1470,-745,-1405,-645,2);const S=.88,X=-1452.6,Z=-676.8,f=FR(X,Z,-1.94),st='#a79c85',s2='#8a7f69',tr='#b9ae97',lt='#c3baa6',dk='#3d392f',bk='#17181a',go='#b08f45',rn=Math.round,D=Math.SQRT1_2;
 const p=(n,u,y,v,w,h,d,c,r=0)=>f.put(n,u*S,y*S,v*S,w*S,h*S,d*S,c,r),rod=(a,b,R,c)=>f.rod(a.map(q=>q*S),b.map(q=>q*S),R*S,c),F4=g=>{for(let i=0;i<4;i++){const r=i*PI/2,c=cos(r),s=sin(r);g((a,b)=>[a*c+b*s,-a*s+b*c],r,i)}},C4=g=>{for(let i=0;i<4;i++){const r=PI/4+i*PI/2;g(b=>[b*sin(r),b*cos(r)],r,i)}};
 flat(0,.02,[[-1465,-690.5],[-1462,-706],[-1458.6,-714.4],[-1446.5,-724],[-1426,-738],[-1409.5,-728.5],[-1410.5,-678],[-1420.5,-683.5],[-1410,-727],[-1424,-732],[-1441.5,-723.5],[-1462.4,-694.6]]);flat(0,.02,[[-1464,-690.8],[-1412.6,-678],[-1417.4,-660.6],[-1466.6,-665.6]]);
 // pool: marble wall, water, iron railing with gilded posts and scroll panels
 f.put('cyl',0,-.6,0,8.4,.98,8.4,'#8f9a92');f.put('cyl',0,.38,0,8.4,.2,8.4,'#5b7f7d');const ring=(g,x,y,z,R,a,w,c,n=7)=>{const q=i=>{const b=i*2*PI/n,e=sin(b)*R;return[x+cos(a)*e,y+cos(b)*R,z-sin(a)*e]};for(let i=0;i<n;i++)g.rod(q(i),q(i+1),w,c)};const NW=48;for(let i=0;i<NW;i++){const a=i*2*PI/NW,w=2*PI*8.75/NW+.03,q=(R,y,ww,h,d,c)=>f.put('box',sin(a)*R,y,cos(a)*R,ww,h,d,c,a);q(8.75,-.5,w,1.22,.5,'#cfccc4');q(8.75,.72,w,.1,.68,'#dedbd3');q(8.75,.98,w,.05,.05,bk);q(8.75,1.72,w,.05,.05,bk);
  if(i%6==3){for(const y of[1.12,1.42,1.76])for(const e of[-1,1])ring(f,sin(a)*8.75+cos(a)*e*.17,y,cos(a)*8.75-sin(a)*e*.17,.14,a,.022,bk);q(8.75,.8,.05,1.45,.05,bk);f.put('hemi',sin(a)*8.75,2.2,cos(a)*8.75,.1,.2,.1,bk)}
  else for(let k=0;k<4;k++){const b=a+(k-1.5)*2*PI/NW/4;f.put('box',sin(b)*8.75,.8,cos(b)*8.75,.035,1.22,.035,bk,b);f.put('cone',sin(b)*8.75,2.02,cos(b)*8.75,.05,.17,.05,bk)}
  if(i%6==0){const b=a+PI/NW;for(const g of[a-PI/NW,b]){const x=sin(g)*8.75,z=cos(g)*8.75;f.put('cyl',x,.8,z,.085,.34,.085,bk);f.put('cyl',x,1.14,z,.05,.95,.05,go);for(const y of[1.24,1.56,1.9])f.put('cyl',x,y,z,.09,.07,.09,go);f.put('hemi',x,2.08,z,.09,.2,.09,go)}}}
 // rocks, short columns, lower ledge
 for(let i=0;i<34;i++){const a=i*2*PI/34;p('hemi',sin(a)*4.35,.35,cos(a)*4.35,.34+.12*(i%3),.3+.1*(i%2),.4,i%2?'#bdb9ae':'#a5a196',i)}
 for(let i=0;i<28;i++){const a=(i+.5)*2*PI/28;p('cyl',sin(a)*3.75,.2,cos(a)*3.75,.17,1.35,.17,s2)}p('oct',0,.2,0,3.35,1.4,3.35,dk);p('oct',0,1.5,0,4.1,.24,4.1,st);p('oct',0,1.72,0,4.2,.1,4.2,tr);
 p('box',0,1.7,0,4.7,1.5,4.7,st);p('box',0,3.02,0,4.95,.2,4.95,tr);
 C4((P,r)=>{const[u,v]=P(3.15);p('cyl',u,1.2,v,1.12,.5,1.12,st);p('cyl',u,1.7,v,1.05,.14,1.05,tr);p('cyl',u,1.8,v,.88,1.3,.88,st);p('cyl',u,2.2,v,.93,.1,.93,s2);p('cyl',u,3,v,.98,.2,.98,tr)});
 // open arcade: four corner piers, an arch with carved border on each side, a drum in the middle
 p('cyl',0,3,0,.62,2.6,.62,s2);C4((P,r)=>{const[u,v]=P(2.25);p('box',u,3.2,v,1.3,2.5,1.3,st);const[a,b]=P(2.92);p('box',a,3.25,b,.95,2.1,.08,dk,r);p('disc',a,5.32,b,.475,.3,.08,dk,r)});
 F4((P,r)=>{const q=(n,a,y,b,w,h,d,c)=>{const[u,v]=P(a,b);p(n,u,y,v,w,h,d,c,r)};q('box',0,5.18,1.98,2.2,.55,.6,st);for(const e of[-1,1]){q('box',e*.98,4.72,1.98,.4,.6,.6,st);q('box',e*1.12,3.2,2.24,.3,1.15,.2,tr);q('box',e*1.12,4.3,2.27,.42,.14,.28,lt);q('disc',e*1.32,3.42,2.36,.2,.2,.14,tr)}
  q('rarch',0,3.2,2.12,1.85,1.98,.34,s2);q('rarch',0,3.2,2.2,2.15,2.16,.22,tr);for(let k=0;k<7;k++){const a=(k-3)*.42;q('disc',sin(a)*1.32,4.2+cos(a)*1.2,2.3,.075,.075,.08,s2)}
  // carved frieze, fluted basin rim
  q('box',0,5.72,2.24,3,.55,.12,s2);for(let k=0;k<13;k++)q('disc',(k-6)*.225,5.99,2.32,.085,.13,.06,k%2?tr:st)});
 p('box',0,5.66,0,4.45,.68,4.45,st);p('box',0,6.28,0,4.8,.12,4.8,tr);[[4.9,6.4],[5.25,6.58],[5.6,6.76],[5.85,6.94]].forEach(([w,y])=>p('box',0,y,0,w,.2,w,st));p('box',0,7.1,0,6,.14,6,lt);
 F4((P,r)=>{for(let k=0;k<17;k++){const[u,v]=P((k-8)*.21,2.78);p('box',u,6.44,v,.085,.62,.24,tr,r)}});
 C4((P,r)=>{const[u,v]=P(2.95);p('cyl',u,5.66,v,.78,.66,.78,st);p('cyl',u,5.42,v,.62,.26,.62,s2);[[.9,6.36],[1.1,6.54],[1.28,6.72],[1.42,6.9]].forEach(([R,y])=>p('cyl',u,y,v,R,.22,R,st));p('cyl',u,7.1,v,1.5,.14,1.5,lt);for(let k=0;k<20;k++){const a=k*PI/10;p('box',u+sin(a)*1.27,6.45,v+cos(a)*1.27,.1,.6,.22,tr,a)}for(const a of[-.9,0,.9]){p('hemi',u+sin(r+a)*1.48,6.92,v+cos(r+a)*1.48,.17,.3,.17,s2);p('hemi',u+sin(r+a)*1.6,6.95,v+cos(r+a)*1.6,.09,.16,.09,lt)}});
 // seated figures of the seasons in the corner niches
 C4((P,r,i)=>{const q=(n,a,y,b,w,h,d,c)=>{const u=b*sin(r)+a*cos(r),v=b*cos(r)-a*sin(r);p(n,u,y,v,w,h,d,c,r)},R=(a,b,w)=>{const m=([x,y,z])=>[z*sin(r)+x*cos(r),y,z*cos(r)-x*sin(r)];rod(m(a),m(b),w,lt)};
  q('box',0,3.2,3.05,.95,.72,.55,s2);q('hemi',0,3.72,3.1,.44,.36,.4,lt);for(const e of[-1,1]){R([e*.17,3.95,3.1],[e*.2,3.9,3.55],.17);R([e*.2,3.9,3.52],[e*.17,3.22,3.62],.15);q('box',e*.17,3.2,3.68,.16,.1,.3,lt);R([e*.3,4.72,3.08],[e*.36,4.3,3.2],.09);R([e*.36,4.3,3.2],[e*.1,4.15,3.5],.08)}
  q('cyl',0,3.95,3.05,.27,.55,.22,lt);q('cyl',0,4.4,3.05,.31,.36,.22,lt);q('hemi',0,4.74,3.05,.3,.14,.2,lt);q('cyl',0,4.8,3.05,.09,.14,.09,lt);q('hemi',0,5.02,3.07,.15,.2,.16,lt);if(i%2){q('cone',0,4.5,2.98,.34,.75,.24,lt)}q('hemi',0,4.12,3.5,.22,.16,.18,tr)});
 // upper stage: roundels, scrolls and shell basins
 p('box',0,7.2,0,4,.24,4,st);p('box',0,7.42,0,3.3,.2,3.3,tr);p('box',0,7.6,0,2.5,1.4,2.5,st);p('box',0,8.95,0,2.9,.14,2.9,tr);p('box',0,9.08,0,3.05,.12,3.05,lt);
 F4((P,r)=>{const[u,v]=P(0,1.27);p('box',u,7.72,v,1.3,1.12,.1,tr,r);const[a,b]=P(0,1.33);p('disc',a,8.28,b,.52,.52,.1,s2,r);const[c,d]=P(0,1.38);p('disc',c,8.28,d,.4,.4,.1,lt,r)});
 C4((P,r)=>{const[u,v]=P(2.25);p('cyl',u,7.42,v,.42,.2,.42,tr);p('cyl',u,7.6,v,.26,.4,.26,st);[[.42,7.95],[.62,8.1],[.78,8.25],[.88,8.4]].forEach(([R,y])=>p('cyl',u,y,v,R,.18,R,st));p('cyl',u,8.55,v,.95,.08,.95,lt);for(let k=0;k<14;k++){const a=k*PI/7;p('box',u+sin(a)*.8,8,v+cos(a)*.8,.12,.56,.18,tr,a);p('hemi',u+sin(a)*.92,8.55,v+cos(a)*.92,.13,.14,.13,lt)}const[a,b]=P(1.72);p('disc',a,8.75,b,.26,.26,.3,tr,r+PI/2);
  // dolphins, head outward and tail curled up
  const m=(b,y)=>[b*sin(r),y,b*cos(r)];const[h,k]=P(1.72);p('hemi',h,9.18,k,.36,.42,.36,lt);rod(m(1.7,9.42),m(1.15,9.55),.3,lt);rod(m(1.15,9.55),m(.85,9.95),.24,lt);rod(m(.85,9.95),m(1.02,10.35),.15,tr);const[c,d]=P(1.12);p('hemi',c,10.3,d,.26,.14,.16,lt,r);const[e,g]=P(2.02);p('hemi',e,9.2,g,.16,.2,.16,tr)});
 F4((P,r)=>{const[u,v]=P(0,1.2);p('hemi',u,9.18,v,.4,.4,.3,st,r);const[a,b]=P(0,.85);p('hemi',a,9.55,b,.34,.4,.28,tr,r)});p('oct',0,9.15,0,1.05,.5,1.05,st);p('oct',0,9.6,0,.72,.6,.72,s2);p('cyl',0,10.1,0,.55,.45,.55,st);p('cyl',0,10.5,0,.72,.1,.72,tr);p('cyl',0,10.6,0,.84,.12,.84,lt);p('hemi',0,10.7,0,.55,.14,.55,st);
 // Flora
 {const w=(a,b)=>[a,b];[[.4,10.8],[.37,11],[.34,11.2],[.3,11.4],[.27,11.6],[.23,11.78]].forEach(([R,y],i)=>p('cyl',w(0)[0]||0,y,.02*i,R,.24,R*.85,lt));for(let k=0;k<7;k++){const a=k*.9;rod([sin(a)*.39,10.82,cos(a)*.34],[sin(a)*.24,11.8,cos(a)*.2],.05,tr)}p('cyl',0,11.98,.08,.26,.34,.19,lt);p('hemi',0,12.28,.08,.28,.12,.17,lt);p('cyl',0,12.34,.08,.075,.16,.075,lt);p('hemi',0,12.55,.1,.14,.18,.15,lt);p('cyl',0,12.6,.1,.155,.09,.16,tr);rod([-.26,12.3,.08],[-.46,12,.2],.07,lt);rod([-.46,12,.2],[-.34,12.12,.46],.06,lt);p('disc',-.34,12.12,.5,.16,.16,.06,tr);rod([.26,12.3,.08],[.38,11.9,.02],.07,lt);rod([.38,11.9,.02],[.36,11.5,.1],.06,lt)}
 // martyrs' memorial: stepped base, shaft of five curved drums between two slabs, two bronze men holding one torch
 {const g=FR(-1453.4,-701.4,-2.84),ms='#b9b4a6',m2='#a29d8f',gv='#6d6a62',br='#25262a';for(let i=0;i<4;i++)g.put('box',0,-1+i*.24,0,8-i*1,1.24,7.6-i*1,i%2?'#d0ccc1':'#55554f');for(let i=0;i<3;i++)g.put('box',0,.95+i*.28,0,4.3-i*.28,.3,3.9-i*.28,ms);
  for(let i=0;i<5;i++){const y=1.8+i*.94;g.put('cyl',0,y,.1,1.12,.94,1.22,ms);g.put('cyl',0,y+.84,.1,1.15,.09,1.26,gv)}for(const e of[-1,1]){for(let i=0;i<6;i++)g.put('box',e*(1.17+i*.045),1.75+i*.76,0,.46,.77,2.5,m2);g.put('box',e*.93,1.75,0,.12,4.9,2.1,ms)}g.put('box',0,1.75,-.75,2.3,4.9,.9,ms);g.put('box',0,6.45,0,2.15,.62,2.3,ms);g.put('box',0,7.02,0,1.7,.12,1.7,gv);
  for(const e of[-1,1]){const u=e*.3,y=7.1,R=(a,b,w)=>g.rod([u+a[0],y+a[1],a[2]],[u+b[0],y+b[1],b[2]],w,br);g.put('box',u,y,0,.62,.14,1,br);for(const k of[-1,1]){R([k*.14,0,k*.16+.05],[k*.13,.72,k*.1+.08],.12);R([k*.13,.72,k*.1+.08],[k*.09,1.35,0],.15)}g.put('cyl',u,y+1.25,0,.25,.4,.2,br);g.put('cyl',u,y+1.55,0,.31,.5,.21,br);g.put('hemi',u,y+2,0,.32,.16,.2,br);g.put('cyl',u,y+2,0,.1,.3,.1,br);g.put('cyl',u,y+2.22,.02,.145,.14,.16,br);g.put('hemi',u,y+2.34,.02,.15,.17,.17,br);R([-e*.26,1.98,0],[-e*.3,2.6,.12],.1);R([-e*.3,2.6,.12],[-e*.28,3.15,.1],.08);R([e*.3,1.98,0],[e*.42,1.5,.06],.1);R([e*.42,1.5,.06],[e*.34,1.12,.2],.08)}
  g.put('cyl',0,10.15,.1,.09,.5,.09,br);g.put('cyl',0,10.62,.1,.17,.1,.17,br);g.put('hemi',.05,10.72,.1,.2,.34,.16,br);g.put('hemi',.16,10.85,.1,.13,.22,.1,br)}
 // garden: lawns in low terraces with pale stone edges, railing on a red kerb, painted road kerb
 {const G=FR(-1440,-705,0),at=([x,z])=>[x+1440,z+705],O=[[-1461.6,-694.6],[-1421.5,-684.8],[-1411.4,-726.6],[-1424,-731],[-1441,-722.8]],C=[-1421,-710],sc=k=>O.map(([x,z])=>[C[0]+(x-C[0])*k,C[1]+(z-C[1])*k]),line=(A,B,g)=>{const[a,b]=at(A),[c,d]=at(B),L=Math.hypot(c-a,d-b);g((a+c)/2,(b+d)/2,L,Math.atan2(-(d-b),c-a),t=>[a+(c-a)*t,b+(d-b)*t])};
  [[1,.06],[.72,.3],[.54,.54],[.37,.78],[.21,1.02]].forEach(([k,y],i)=>{const P=sc(k);flat(1,y,i?P:sc(.965));P.forEach((A,j)=>line(A,P[(j+1)%5],(u,v,L,r)=>{if(i){G.put('box',u,-.4,v,L+1.7,y+.86,1.7,'#a9a598',r);G.put('box',u,y+.05,v,L+1.85,.1,1.85,'#77746b',r)}}))});
  // a straight walk from the memorial up through the terraces
  line([-1449,-702.4],[-1427,-709],(u,v,L,r,T)=>{for(let i=0;i<5;i++){const[a,b]=T((i+.5)/5);G.put('box',a,-.4,b,L/5+.1,.8+i*.24,2.2,'#aaa699',r)}});
  O.forEach((A,j)=>line(A,O[(j+1)%5],(u,v,L,r,T)=>{if(j==1)return;const gap=0;G.put('box',u,-.3,v,L,.78,.34,'#8e4a3a',r);for(const y of[.62,1.16])G.put('box',u,y,v,L,.05,.05,'#c3c7ca',r);const n=rn(L/.55);for(let i=0;i<=n;i++){const[a,b]=T(i/n);G.put('box',a,.4,b,.06,i%4==0?1.1:.95,.06,'#ccd0d3',r);if(i<n&&i%2){const[c,d]=T((i+.5)/n);ring(G,c,.89,d,.2,r,.02,'#b9bdc0',6)}}}));
  [[[-1465.6,-690],[-1462.4,-706]],[[-1462.4,-706],[-1459,-714.6]],[[-1459,-714.6],[-1446.8,-724.4]],[[-1446.8,-724.4],[-1426,-738.4]]].forEach(([A,B])=>line(A,B,(u,v,L,r,T)=>{const n=rn(L/.95);for(let i=0;i<n;i++){const[a,b]=T((i+.5)/n);G.put('box',a,-.3,b,L/n,.72,.34,i%2?'#2a2b2c':'#dcd9d0',r)}}));
  // black and yellow bollards between plaza and road, twin lantern posts
  line([-1466.4,-667.5],[-1464.9,-689],(u,v,L,r,T)=>{for(let i=0;i<=11;i++){const[a,b]=T(i/11);for(let k=0;k<4;k++)G.put('cyl',a,.2+k*.25,b,.075,.25,.075,k%2?'#d9a92a':'#1b1c1e')}});
  for(const[x,z]of[[-1463.5,-693.4],[-1440,-683.5],[-1437.6,-666],[-1463.4,-664.4]]){const[a,b]=at([x,z]);G.put('cyl',a,0,b,.26,.9,.26,bk);G.put('cyl',a,.9,b,.2,.12,.2,go);G.put('cyl',a,1,b,.13,.5,.13,bk);G.put('cyl',a,1.5,b,.17,.1,.17,go);G.put('cyl',a,1.5,b,.07,5.6,.07,bk);for(const e of[-1,1]){G.rod([a,6.7,b],[a+e*.7,6.95,b],.035,bk);G.put('cone',a+e*.7,6.6,b,.26,.35,.26,bk);G.put('hemi',a+e*.7,6.42,b,.2,.2,.2,'#f3e6bd')}G.put('cone',a,7.1,b,.08,.4,.08,go)}}}
{name('Crawford Market');hide(-1122,-1956,-1090,-1868);const st='#a58a63',rd='#8c4d3c',tr='#d3c19a',rf='#7d4638';
 {const f=FR(-1114,-1911,-PI/2);f.block(-42,42,-20,0,0,11,2,st,tr,{step:4.6,w:2.6,p:1});for(let i=0;i<9;i++)f.put('box',0,1.4+i*1.2,-10,84.2,.28,20.2,rd);f.put('gab',0,11.4,-10,22,8,85,rf,PI/2);for(const u of[-28,0,28]){f.put('gab',u,11,0,13,8,1.4,st);f.put('disc',u,14.2,.8,1.6,1.6,.3,tr);f.put('disc',u,14.2,.95,1.25,1.25,.25,'#39434a');for(const k of[-1,0,1]){f.put('rpar',u+k*4,.3,.2,3,6.6,.7,tr);f.put('parch',u+k*4,.3,.85,3,6.6,1,'#26221d')}}}
 {const f=FR(-1117,-1950,-PI*.75);f.block(-4.5,4.5,-9,0,0,16,2,st,tr,{p:1,step:4.5,w:2.4});f.block(-3.7,3.7,-8.2,-.8,16,13,2,st,tr,{p:1,step:4,w:1.6,para:0});for(let i=0;i<8;i++)f.put('box',0,17+i*1.5,-4.5,7.5,.3,7.5,rd);for(const[u,v,r]of[[0,-.65,0],[3.85,-4.5,PI/2],[-3.85,-4.5,-PI/2],[0,-8.35,PI]]){f.put('disc',u,26.6,v,1.6,1.6,.35,tr,r);f.put('disc',u+sin(r)*.16,26.6,v+cos(r)*.16,1.3,1.3,.3,'#f0ead8',r)}f.put('box',0,29,-4.5,9,.6,9,tr);f.put('pyr',0,29.6,-4.5,8.4,10,8.4,rf);f.put('cone',0,39,-4.5,.15,2,.15,tr)}}
