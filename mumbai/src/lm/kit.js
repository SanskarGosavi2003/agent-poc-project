/* carved-stone parts shared by the Gothic buildings; first used on CSMT. f: a frame from FR; C: colours st stone, s2 darker stone, tr trim, gy weathered, rd red stone, lt pale, gl glass, dk open arch */
const KIT=(f,C)=>{const{st,s2,tr,gy,rd,lt,gl,dk}=C,rn=Math.round;
 // a face: a runs along it, b out of it
 const F=(U,V,r=0)=>{const c=cos(r),s=sin(r),P=(p,a,y,b,w,h,d,k,t=0)=>f.put(p,U+a*c+b*s,y,V-a*s+b*c,w,h,d,k,r+t);const q={P,
  // one pointed light
  li:(a,y,w,h,g=gl,k=tr)=>{P('rpar',a,y,.02,w,h,.24,k);P('parch',a,y,.12,w,h,1,g)},
  // two lights and a roundel under one banded arch
  tw:(a,y,w,h,k=tr)=>{P('rarch',a,y,.02,w+.35,h+.3,.26,rd);P('rarch',a,y,.04,w,h,.3,k);P('arch',a,y,.1,w,h,1,s2);for(const e of[-1,1]){P('parch',a+e*w*.24,y,.2,w*.36,h*.68,1,gl);P('box',a+e*w*.24,y+h*.3,.2,w*.36,.07,.06,lt)}P('disc',a,y+h*.8,.14,w*.17,w*.17,.14,k);P('disc',a,y+h*.8,.2,w*.12,w*.12,.14,gl);P('cyl',a,y,.2,.09,h*.58,.09,k);P('box',a,y-.22,.16,w+.7,.22,.5,k)},
  // an open gallery: dark arches with banded heads on short columns, a pierced breast wall below
  ga:(a,y,L,h,n,o={})=>{const w=L/n;for(let i=0;i<n;i++){const t=a+((i+.5)/n-.5)*L;P(o.r?'rarch':'rpar',t,y,.02,w*.8,h,.26,o.k??rd);P(o.r?'arch':'parch',t,y,.1,w*.8,h,1,dk);P('box',t,y,.2,w*.8,h*.24,.12,tr);for(const e of[-.25,0,.25])P('box',t+e*w*.8,y+h*.05,.25,w*.09,h*.13,.08,s2)}for(let i=0;i<=n;i++){const t=a+(i/n-.5)*L;P('cyl',t,y,.26,.13,h*.62,.13,o.c??s2);P('box',t,y+h*.6,.26,.42,.2,.42,tr);P('box',t,y,.26,.4,h*.26,.36,tr)}},
  // string course with a row of small blocks under it
  sc:(a,y,L,k=1)=>{P('box',a,y,.1,L,.26,.42*k,tr);const n=rn(L/.62);for(let i=0;i<n;i++)P('box',a+((i+.5)/n-.5)*L,y-.24,.1,.26,.22,.3*k,tr)},
  // pierced parapet
  pa:(a,y,L,h=.95)=>{P('box',a,y,.05,L,.2,.34,gy);P('box',a,y+h-.16,.05,L,.17,.38,gy);const n=rn(L/.5);for(let i=0;i<n;i++)P('box',a+((i+.5)/n-.5)*L,y+.18,.05,.2,h-.32,.22,gy)},
  // steep gable with crockets up both slopes
  gb:(a,y,w,h,d,k=st,m=0)=>{P('gab',a,y,-d/2+.1,w,h,d,k);const l=Math.hypot(w/2,h);for(const e of[-1,1]){f.rod([U+(a+e*w/2)*c+.12*s,y,V-(a+e*w/2)*s+.12*c],[U+a*c+.12*s,y+h,V-a*s+.12*c],m?.24:.12,gy);for(let i=1;i<m;i++){const t=i/m;P('box',a+e*w/2*(1-t),y+h*t+.12,.1,.16,.55,.2,gy);P('box',a+e*(w/2*(1-t)+.12),y+h*t+.5,.1,.36,.24,.24,gy)}}},
  // sloping foot buttress
  bu:(a,y,w)=>{for(let i=0;i<5;i++)P('box',a,-1,.25+.18*(4-i),w,y+1-(4-i)*.75,.4,i%2?lt:tr)}};return q};
 const pin=(u,y,v,R,h,k=gy)=>{f.put('oct',u,y,v,R,h*.4,R,k);f.put('oct',u,y+h*.4,v,R*1.3,h*.05,R*1.3,k);f.put('spire',u,y+h*.45,v,R*1.05,h*.45,R*1.05,k);f.put('box',u,y+h*.86,v,R*.24,h*.18,R*.24,k);f.put('box',u,y+h*.94,v,R*.9,h*.03,R*.24,k)};
 // round corner turret on a corbel
 const tur=(u,v,R,y0,y1,cone,k=st)=>{for(let i=0;i<4;i++)f.put('cyl',u,y0-1.1+i*.3,v,R*(.45+i*.18),.32,R*(.45+i*.18),i%2?tr:rd);f.put('oct',u,y0,v,R,y1-y0,R,k);for(const y of[y0,y0+(y1-y0)*.46,y1-1.2])f.put('oct',u,y,v,R*1.12,.2,R*1.12,tr);for(let i=0;i<8;i++){const a=i*PI/4;f.put('box',u+sin(a)*R*.93,y0+.5,v+cos(a)*R*.93,.11,(y1-y0)-2,.1,tr,a);f.put('box',u+sin(a+PI/8)*R*1.14,y1+.15,v+cos(a+PI/8)*R*1.14,.24,.5,.2,gy,a+PI/8)}f.put('oct',u,y1-.15,v,R*1.25,.35,R*1.25,gy);f.put('spire',u,y1+.15,v,R*.92,cone,R*.92,gy);f.put('box',u,y1+cone,v,.1,1,.1,gy);f.put('box',u,y1+cone+.45,v,.42,.12,.12,gy)};
 const rail=(a,b,h,k,g,step)=>{const L=Math.hypot(b[0]-a[0],b[1]-a[1]),r=Math.atan2(-(b[1]-a[1]),b[0]-a[0]),m=[(a[0]+b[0])/2,(a[1]+b[1])/2],n=rn(L/step);for(const y of[.35,h-.25])f.put('box',m[0],y+.3,m[1],L,.07,.06,k,r);for(let i=0;i<=n;i++){const t=i/n,u=a[0]+(b[0]-a[0])*t,v=a[1]+(b[1]-a[1])*t,p=i%8==0;f.put('box',u,.1,v,p?.11:.045,h+.2,p?.11:.045,k,r);f.put('cone',u,h+.3,v,p?.1:.06,.24,p?.1:.06,g)}};
 return{F,pin,tur,rail}};
/* parts shared by the rough models */
const dome=(f,u,y,v,R,c,o={})=>{const d=o.drum??R*.45;f.put('oct',u,y,v,R*1.02,d,R*1.02,o.dc??c);f.put('oct',u,y+d-.1,v,R*1.1,.3,R*1.1,o.tr??c);if(o.win)for(let i=0;i<8;i++){const a=i*PI/4+PI/8;f.row(u+sin(a)*R*.95,v+cos(a)*R*.95,a,.1,y+d*.2,R*.3,d*.55,1,o.tr??c)}f.put(o.k??'hemi',u,y+d+.15,v,R,R*(o.t??.95),R,c);f.put('cyl',u,y+d+R*(o.t??.95),v,Math.max(.08,R*.03),R*.4,Math.max(.08,R*.03),o.fin??'#c9a64a')};
const minar=(f,u,v,h,R,c,cap,o={})=>{f.put('oct',u,-1,v,R*1.3,h*.12+1,R*1.3,c);f.put('oct',u,0,v,R,h*.86,R,c);for(const t of o.b??[.45,.8])f.put('oct',u,h*t,v,R*1.55,.4,R*1.55,o.tr??c);f.put('onion',u,h*.86,v,R*1.1,h*.12,R*1.1,cap);f.put('cyl',u,h*.96,v,.07,h*.05+.6,.07,'#c9a64a')};
/* temple tower: shrinking tiers under a ribbed top and a flag */
const shikhar=(f,u,y,v,w,h,c,tr,o={})=>{const n=o.n??9;for(let i=0;i<n;i++){const t=i/n,s=w*(1-t*t*.45-t*.3);f.put('box',u,y+h*t*.86,v,s,h*.86/n+.05,s,c);f.put('box',u,y+h*t*.86,v,s*1.06,h*.02,s*1.06,tr);for(let e=0;e<4;e++)f.put('box',u+sin(e*PI/2)*s*.5,y+h*t*.86,v+cos(e*PI/2)*s*.5,s*.34,h*.86/n,.3,tr,e*PI/2)}f.put('cyl',u,y+h*.86,v,w*.2,h*.05,w*.2,tr);f.put('hemi',u,y+h*.9,v,w*.13,h*.06,w*.13,o.gold??'#d2a63a');f.put('cone',u,y+h*.95,v,w*.05,h*.09,w*.05,o.gold??'#d2a63a');f.rod([u,y+h*.9,v],[u,y+h*1.12,v],.05,'#8b8f8c');f.put('box',u+.7,y+h*1.06,v,1.3,.7,.05,'#e07b1a')};
const porch=(f,u,v,w,d,h,n,c,tr,o={})=>{f.put('box',u,-1,v+d/2,w+1,1.5,d+1,tr);for(let i=0;i<n;i++)f.put('cyl',u+(i/(n-1)-.5)*(w-1),.5,v+d-.5,o.R??.45,h-.5,o.R??.45,c);f.put('box',u,h,v+d/2,w,1.1,d,tr);if(o.ped)f.put('gab',u,h+1.1,v+d/2,w,w*.17,d,c)};
const tree=(f,X,Z,A,L,k=5)=>{for(const[u,v]of L)palm(X+u*cos(A)+v*sin(A),Z-u*sin(A)+v*cos(A),k)};
const statue=(f,u,v,h,c='#4a4338')=>{f.put('box',u,-1,v,h*.8,h*.55+1,h*.8,'#a2978a');f.put('box',u,h*.55,v,h*.6,.2,h*.6,'#c6bba9');f.put('cyl',u,h*.55,v,h*.1,h*.33,h*.1,c);f.put('hemi',u,h*.88,v,h*.055,h*.1,h*.055,c)};
/* a name board on the longest wall that looks forward */
const lab=(f,S,y,w,h,bg,fg,...tx)=>{const e=S.face,[X,Z,A]=f.o,c=cos(A),s=sin(A);sign(X+e.u*c+e.v*s,Z-e.u*s+e.v*c,A+e.r,0,y,.75,Math.min(w,e.L*.9),h,bg,fg,tx)};
/* a bowl of stands round a field a by b (half lengths), T deep, h high, with a roof ring; o.gap: angles without a stand */
const bowl=(f,a,b,T,h,seat,o={})=>{const n=44,P=(t,k,y)=>[sin(t)*(a+k),y,cos(t)*(b+k)];for(let i=0;i<n;i++){const t=i/n*2*PI,q=(i+1)/n*2*PI;if(o.gap?.(t))continue;const L=[[0,1.6],[T*.42,h*.36],[T*.42,h*.5],[T*.95,h*.92]];
  f.quad(P(t,0,-1),P(q,0,-1),P(q,0,1.6),P(t,0,1.6),'#e9e6dd');f.quad(P(t,0,1.6),P(q,0,1.6),P(q,T*.42,h*.36),P(t,T*.42,h*.36),i%4?seat:'#e6e2d6');f.quad(P(t,T*.42,h*.36),P(q,T*.42,h*.36),P(q,T*.42,h*.5),P(t,T*.42,h*.5),'#d9d5ca');f.quad(P(t,T*.42,h*.5),P(q,T*.42,h*.5),P(q,T,h*.92),P(t,T,h*.92),i%4?seat:'#e6e2d6');
  f.quad(P(t,T,-2),P(q,T,-2),P(q,T,h*.92),P(t,T,h*.92),o.wall??'#d3cec2');for(const y of[.25,.5,.75])f.quad(P(t,T+.12,h*y-1),P(q,T+.12,h*y-1),P(q,T+.12,h*y),P(t,T+.12,h*y),'#4a5058');if(o.roof){f.quad(P(t,T*.25,h*1.22),P(q,T*.25,h*1.22),P(q,T+2,h*1.1),P(t,T+2,h*1.1),o.roof);const p=P(t,T,0),r=P(t,T*.4,0);f.rod([p[0],h*.9,p[2]],[p[0],h*1.5,p[2]],.3,'#e6e6e2');f.rod([p[0],h*1.5,p[2]],[r[0],h*1.21,r[2]],.08,'#cfd2d2')}}};
/* cricket strips on a maidan: [u,v,turn] */
const strips=(f,L)=>{for(const[u,v,r=0]of L){f.put('box',u,-.35,v,3.2,.42,21,'#c7b083',r);for(const e of[-1,1])for(const q of[-.11,0,.11])f.put('cyl',u+sin(r)*e*10+cos(r)*q,.05,v+cos(r)*e*10-sin(r)*q,.025,.72,.025,'#e8dcc0')}};
/* a pitched roof over a rectangle, ridge along v (or along u) */
const ridge=(f,u,y,v,w,h,d,c,al)=>f.put('gab',u,y,v,w,h,d,c,al?PI/2:0);
