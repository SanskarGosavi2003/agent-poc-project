# Inorbit's curved car-park entrance and Infiniti's front, from visitor photos
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("  cell('west',1024,1536,","""  cell('inb',0,1882,640,160,'#1f57a8',(x,y)=>{g.fillStyle='#f2c21b';g.fillRect(x,y,160,160);g.fillStyle='#17396e';g.beginPath();g.arc(x+80,y+80,62,0,7);g.fill();g.fillStyle='#f2c21b';g.beginPath();g.arc(x+92,y+80,44,0,7);g.fill();g.fillStyle='#17396e';g.beginPath();g.arc(x+100,y+80,22,0,7);g.fill();T('Inorbit',x+398,y+84,118,'#f4c93a')});
  cell('ms',650,1882,340,160,'#17181a',(x,y)=>{T('MARKS &',x+170,y+52,54,'#f4f2ec','400');T('SPENCER',x+170,y+112,54,'#f4f2ec','400')});cell('tz',1000,1882,340,160,'#cfd3d6',(x,y)=>{g.fillStyle='#d8412f';g.beginPath();g.ellipse(x+170,y+80,140,50,-.12,0,7);g.fill();T('TIMEZONE',x+170,y+84,50,'#ffd23a','800')});
  cell('hinf',1350,1882,400,160,'#f6f3ea',(x,y)=>T('इन्फिनिटी',x+200,y+88,92,'#c8321f','700'));
  cell('west',1024,1536,""")
r("E.A('a1',50.3,59.7,15.4,26.2,gw(55)+.25);","E.A('hinf',51.8,58.2,15.6,18.2,gw(55)+7.75);")
r("  // skylights: a ribbed dome","""  // car-park side: yellow render sweeping round the inner corner, grey-framed glass, thin wing canopy, blue name board
  {const YE='#d0c48a',FR='#8f959b',A=[-715.3,1486.7],D=[-730.4,1526.4],C=[-760.6,1516.6],N=30,bz=t=>[0,1].map(i=>(1-t)**2*A[i]+2*t*(1-t)*D[i]+t*t*C[i]),pts=Array.from({length:N+1},(_,i)=>bz(i/N)),fr=(a,b)=>[frame(a[0],a[1],b[0]-a[0],b[1]-a[1],y),hypot(b[0]-a[0],b[1]-a[1])];
   G.slab('plain','#a8a195',[...pts,D],0,13);
   for(let i=0;i<N;i++){const[F,l]=fr(pts[i],pts[i+1]),e=l+.12;if(i>=7&&i<23){F.B('metal',FR,-.1,e,9.2,10.5,-.6,.55);F.B('metal',FR,-.1,e,5,5.7,-.6,.4);F.Q(()=>.2,0,l,5.7,9.2,1);F.Q(()=>.2,0,l,.5,5,1);F.B('metal','#5a6066',l-.09,l+.03,.4,9.3,.1,.34);F.B('plain','#6d6a63',-.1,e,0,.5,-.6,.35);F.B('plain',YE,-.1,e,10.5,13.8,-.6,.3)}else F.B('plain',YE,-.1,e,0,13.8,-.6,.3);F.B('plain','#b59b4a',-.1,e,13.7,14,-.6,.42)}
   for(const i of[7,23]){const[F]=fr(pts[i],pts[min(i+1,N)]);F.B('metal',FR,-.7,.7,0,10.5,-.4,.6)}
   const m=bz(.5),[F]=fr(bz(.42),bz(.58)),q=(u,w)=>{const p=F.at(u,0,w);return[p.x,p.z]};
   F.A('inb',-1.2,9.6,10.7,13.4,1.6);F.A('door',1,7.4,.4,4.6,2.2,1);G.slab('metal','#9aa1a7',[q(-6,1.4),q(3.5,12.5),q(14.5,1.4)],5.35,5.75);for(const u of[0,7.6]){const p=F.at(u,0,6.4);G.G('metal','#c3c7c9',new THREE.CylinderGeometry(.16,.16,5.4,12).translate(p.x,2.7,p.z))}
   const[W1,l1]=fr([-679.4,1390],A);W1.B('plain',YE,0,l1,0,13.2,-.5,.3);W1.B('plain','#b59b4a',0,l1,13.1,13.4,-.5,.42);W1.A('b1',l1-15,l1-3,3.4,10,.42);W1.A('hm',l1-34,l1-24,6,10.6,.42);W1.B('metal','#8b8f92',20,32,0,5,.2,.45);
   const[W2,l2]=fr(C,[-769,1514]),[W3,l3]=fr([-769,1514],[-793,1575]);W2.B('plain',YE,0,l2+.3,0,15.6,-.6,.3);W2.A('ms',.4,4.3,8.4,10.6,.45);W2.A('ss',4.5,8.4,8.4,10.6,.45);W2.A('tz',.4,4.3,5.9,8.1,.45);W2.A('hm',4.5,8.4,5.9,8.1,.45);
   W3.B('plain',YE,-.3,l3,0,15.6,-1,.3);W3.B('plain','#b59b4a',-.3,l3,15.5,15.8,-1,.42);W3.A('a2',4,12,7,14.5,.45);W3.A('b1',13,31,8.4,14.5,.45);W3.B('metal',FR,33,44,0,6,.1,.5);W3.B('metal','#e8641f',34,43,0,5.2,.3,.8);W3.B('plain','#3c3836',34.8,42.2,0,4.6,.5,.86);
   // planters of bougainvillea, café umbrellas, tall double lamps on striped bases
   for(let u=2;u<32;u+=1.15){W3.B('plain','#8a4a35',u,u+.8,0,.55,2.6,3.4);bush(W3,u+.4,.95,3)}for(let u=0;u<9;u++){const p=pts[4+u*2];if(u>2&&u<6)continue;const[f]=fr(pts[4+u*2],pts[5+u*2]);bush(f,0,.7,2.4);bush(f,1,.7,2.6)}
   for(const[u,w,c]of[[-9,9,'#4d9a3c'],[-13,12,'#4d9a3c'],[13,8,'#9c4a3a'],[16.5,9.5,'#b9a48a']]){const p=F.at(u,0,w);G.G('metal','#d9d9d4',new THREE.CylinderGeometry(.04,.04,2.6,6).translate(p.x,1.3,p.z));G.G('plain',c,new THREE.ConeGeometry(1.7,.65,8).translate(p.x,2.65,p.z))}
   for(const[u,w]of[[-10,24],[18,20],[2,36],[26,38]]){const p=F.at(u,0,w);G.G('metal','#aeb4b7',new THREE.CylinderGeometry(.09,.14,9,10).translate(p.x,4.5,p.z));G.G('metal','#aeb4b7',new THREE.BoxGeometry(3.4,.08,.1).translate(p.x,9,p.z));for(const k of[-1,1])G.G('metal','#dfe2e0',new THREE.BoxGeometry(.75,.14,.3).translate(p.x+k*1.8,9,p.z));for(let k=0;k<3;k++)G.G('plain',k%2?'#1b1b1b':'#e0a81c',new THREE.CylinderGeometry(.36,.4,.3,14).translate(p.x,.15+k*.3,p.z))}}
  // skylights: a ribbed dome""")
open('app.html','w').write(s)
