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
