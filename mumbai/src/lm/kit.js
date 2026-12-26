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
