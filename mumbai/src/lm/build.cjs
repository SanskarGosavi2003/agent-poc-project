// lm/build.cjs: writes page/lm/<c_r>.json from lm/<c_r>.js: landmarks as lists of simple solids, which the running page can take in without a reload (up95.py).
// group: [X,Z,A,[prim,u,y,v,w,h,d,turn,colour index]…]; u runs along the front, v out of it, y from the ground at (X,Z). hide: boxes [x0,z0,x1,z1] whose map buildings make way
const fs=require('fs'),path=require('path'),PI=Math.PI,{sin,cos,max,min,round,abs}=Math,PR=['box','cyl','oct','cone','spire','dome','onion','hip','gab','arch','rarch','parch','rpar','disc','pyr','span','hemi'];
const O=path.join(__dirname,'../../work/page/lm');fs.mkdirSync(O,{recursive:true});
for(const f of fs.readdirSync(__dirname).filter(f=>/^-?\d+_-?\d+\.js$/.test(f))){const cols=[],ci=c=>{let i=cols.indexOf(c);if(i<0)i=cols.push(c)-1;return i},G=[],hide=[],signs=[],nm=[];
 const FR=(X,Z,A)=>{const L=[];G.push([X,Z,+A.toFixed(4),L]);const n=v=>+v.toFixed(2),put=(p,u,y,v,w,h,d,c,r=0)=>{const i=PR.indexOf(p);if(i<0||![u,y,v,w,h,d,r].every(isFinite))throw Error(f+' '+p);L.push(i,n(u),n(y),n(v),n(w),n(h),n(d),+r.toFixed(3),ci(c))};
  // a row of windows on a face: r = turn of the face (0 front, PI back, PI/2 right end, -PI/2 left end)
  const row=(u,v,r,L,y,w,h,n,tr,o={})=>{const e=cos(r),q=-sin(r),A=o.p?'parch':'arch',B=o.p?'rpar':'rarch';for(let i=0;i<n;i++){const t=((i+.5)/n-.5)*L;if(o.sq){put('box',u+e*t+sin(r)*.02,y-.12,v+q*t+cos(r)*.02,w+.36,h+.24,.3,tr,r);put('box',u+e*t+sin(r)*.06,y,v+q*t+cos(r)*.06,w,h,.32,o.g??'#2b3036',r)}else{put(B,u+e*t+sin(r)*.02,y,v+q*t+cos(r)*.02,w,h,.3,tr,r);put(A,u+e*t+sin(r)*.1,y,v+q*t+cos(r)*.1,w,h,1,o.g??'#2b3036',r)}}};
  const faces=(u0,u1,v0,v1)=>({f:[(u0+u1)/2,v1,0,u1-u0],b:[(u0+u1)/2,v0,PI,u1-u0],r:[u1,(v0+v1)/2,PI/2,v1-v0],l:[u0,(v0+v1)/2,-PI/2,v1-v0]});
  // a storeyed block with window rows, bands and parapet. o: sides, step, p pointed, sq square heads, para parapet kind
  const block=(u0,u1,v0,v1,y0,h,fl,st,tr,o={})=>{const u=(u0+u1)/2,v=(v0+v1)/2,a=u1-u0,b=v1-v0,H=h/fl,F=faces(u0,u1,v0,v1);put('box',u,y0-(y0?0:1),v,a,h+(y0?0:1),b,st);if(!y0)put('box',u,-1,v,a+.5,1.9,b+.5,o.base??tr);for(let i=1;i<=fl;i++)put('box',u,y0+i*H-.32,v,a+(i==fl?1:.45),i==fl?.5:.3,b+(i==fl?1:.45),tr);
   for(const q of o.sides??'fblr'){const[U,V,r,L]=F[q],n=max(1,round(L/(o.step??3.6))),w=min(o.w??1.9,L/n*.55);for(let i=0;i<fl;i++)row(U,V,r,L-.8,y0+i*H+(i||y0?1:.95),w,H*(o.wh??.62),n,tr,o)}
   if(o.para!==0)for(const q of'fblr'){const[U,V,r,L]=F[q];put('box',U,y0+h+.15,V,q=='f'||q=='b'?L:.3,.95,q=='f'||q=='b'?.3:L,tr)}};
  const turret=(u,v,R,y0,h,cap,ch,st,tr,rf,o={})=>{put('oct',u,y0-(y0?0:1),v,R,h+(y0?0:1),R,st);for(let y=y0+5;y<y0+h-1;y+=5)put('oct',u,y,v,R*1.1,.3,R*1.1,tr);put('oct',u,y0+h-.2,v,R*1.2,.5,R*1.2,tr);if(o.win!==0)for(let i=0;i<8;i++){const a=i*PI/4+PI/8;row(u+sin(a)*R*.93,v+cos(a)*R*.93,a,.1,y0+h-R*1.9,R*.42,R*1.35,1,tr,o)}put(cap,u,y0+h+.25,v,R*(cap=='spire'?1.1:1.08),ch,R*(cap=='spire'?1.1:1.08),rf);put('cone',u,y0+h+ch*.98,v,.14,1.6,.14,tr)};
  // columns in a line along u
  const cols_=(u0,u1,v,y,h,R,n,c)=>{for(let i=0;i<n;i++){const u=n==1?u0:u0+(u1-u0)*i/(n-1);put('cyl',u,y,v,R,h,R,c);put('box',u,y,v,R*2.6,.35,R*2.6,c);put('box',u,y+h-.4,v,R*2.7,.4,R*2.7,c)}};
  return{put,row,block,turret,cols:cols_,faces}};
 const sign=(X,Z,A,u,y,v,w,h,bg,fg,tx)=>signs.push([X,Z,A,u,y,v,w,h,bg,fg,tx]);
 new Function('FR','hide','sign','name','PI','sin','cos',fs.readFileSync(path.join(__dirname,f),'utf8'))(FR,(...b)=>hide.push(b),sign,s=>nm.push(s),PI,sin,cos);
 const o=JSON.stringify({names:nm,hide,cols,g:G,signs});fs.writeFileSync(path.join(O,f+'on'),o);console.log(f,nm.length,'places',G.reduce((a,g)=>a+g[3].length/9,0),'parts',(o.length/1024|0)+' KB')}
