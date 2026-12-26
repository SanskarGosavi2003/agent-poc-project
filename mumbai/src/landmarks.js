/* landmark stations, modelled from looking at pictures; each only in its own square. u runs along the front, v out of it */
const LMG=[];{const k0=SQ.join(','),P={},UP=(n,g,m)=>P[n]={p:new Pool,g,m};
if(['0,-7','0,-4'].includes(k0)){
 const pt=new THREE.Shape;pt.moveTo(-.5,0);pt.lineTo(.5,0);pt.lineTo(.5,.62);pt.quadraticCurveTo(.46,.88,0,1);pt.quadraticCurveTo(-.46,.88,-.5,.62);pt.closePath();
 const ring=new THREE.Shape;ring.moveTo(-.62,-.05);ring.lineTo(.62,-.05);ring.lineTo(.62,.64);ring.quadraticCurveTo(.57,1,0,1.14);ring.quadraticCurveTo(-.57,1,-.62,.64);ring.closePath();ring.holes.push(new THREE.Path(pt.getPoints(7)));
 const tri=new THREE.Shape;tri.moveTo(-.5,0);tri.lineTo(.5,0);tri.lineTo(0,1);tri.closePath();
 const pm=std({});pm.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 wp;').replace('#include <begin_vertex>','#include <begin_vertex>\n#ifdef USE_INSTANCING\nwp=(instanceMatrix*vec4(position,1.)).xyz;\n#else\nwp=position;\n#endif');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 wp;\n'+NOISE).replace('#include <color_fragment>','#include <color_fragment>\n{float h=wp.x*.8+wp.z,nr=1.-smoothstep(60.,220.,length(cameraPosition-wp));float r=floor(wp.y/.42);vec2 c=vec2(floor(h/.8+mod(r,2.)*.5),r);float j=smoothstep(.09,.0,min(abs(fract(wp.y/.42)-.5)*-1.+.5,abs(fract(h/.8+mod(r,2.)*.5)-.5)*-1.+.5));diffuseColor.rgb*=.8+.34*fbm(vec2(h*.35,wp.y*.22))+(h21(c)-.5)*.2*nr-j*.16*nr;diffuseColor.rgb*=mix(1.,.8,smoothstep(.5,.85,fbm(vec2(h*1.1,wp.y*.12))));}')};const gl=std({color:'#fff',roughness:.35,emissive:'#ffd9a0',emissiveIntensity:0});LMG.push(gl);
 UP('box',new THREE.BoxGeometry(1,1,1).translate(0,.5,0),pm);UP('glass',new THREE.ShapeGeometry(pt,6),gl);UP('ring',new THREE.ExtrudeGeometry(ring,{depth:1,bevelEnabled:false,curveSegments:6}),pm);
 UP('gab',new THREE.ExtrudeGeometry(tri,{depth:1,bevelEnabled:false}).translate(0,0,-.5),pm);UP('cone',new THREE.ConeGeometry(1,1,8).translate(0,.5,0),pm);UP('cyl',new THREE.CylinderGeometry(1,1,1,12).translate(0,.5,0),pm);
 UP('dome',new THREE.LatheGeometry([[1,0],[1.03,.16],[1,.36],[.88,.58],[.66,.78],[.38,.92],[.12,1],[0,1.02]].map(q=>new THREE.Vector2(...q)),20),pm);UP('disc',new THREE.CylinderGeometry(1,1,1,24).rotateX(PI/2),pm);
 {const g=new THREE.BufferGeometry,v=[[-.5,0,.5],[.5,0,.5],[.5,0,-.5],[-.5,0,-.5],[-.36,1,0],[.36,1,0]],f=[0,1,5,0,5,4,1,2,5,2,3,4,2,4,5,3,0,4],p=[];for(const i of f)p.push(...v[i]);g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(new Float32Array(f.length*2),2));g.computeVertexNormals();UP('hip',g,pm)}
 const FR=(X0,Z0,A)=>{const c=cos(A),s=sin(A),Y=ter(X0,Z0),put=(n,u,y,v,a,b,d,col,r=0)=>{mat(X0+u*c+v*s,Y+y,Z0-u*s+v*c,a,b,d,A+r);P[n].p.put(col)};
  /* a row of pointed windows with stone frames on one side of a block */
  const row=(u,v,r,L,y,w,h,n,tr,gc='#2b3036')=>{const e=cos(r),f=-sin(r);for(let i=0;i<n;i++){const t=((i+.5)/n-.5)*L;put('ring',u+e*t+sin(r)*.02,y,v+f*t+cos(r)*.02,w,h,.28,tr,r);put('glass',u+e*t+sin(r)*.06,y,v+f*t+cos(r)*.06,w,h,1,gc,r)}};
  const block=(u0,u1,v0,v1,h,fl,st,tr,sides='fblr',step=3.6)=>{const u=(u0+u1)/2,v=(v0+v1)/2,a=u1-u0,b=v1-v0,H=h/fl;put('box',u,-1,v,a,h+1,b,st);put('box',u,-1,v,a+.5,1.9,b+.5,'#6f6353');for(let i=1;i<=fl;i++){put('box',u,i*H-.32,v,a+.45,.32,b+.45,tr);if(i<fl)put('box',u,i*H+.75,v,a+.2,.16,b+.2,tr)}
   for(let i=0;i<fl;i++)for(const q of sides){const L=q=='f'||q=='b'?a:b,n=max(1,Math.round(L/step)),w=min(2.1,L/n*.52),hh=H*(i?.62:.68);row(q=='l'?u0:q=='r'?u1:u,q=='f'?v1:q=='b'?v0:v,{f:0,b:PI,r:PI/2,l:-PI/2}[q],L-.8,i*H+(i?1.05:1),w,hh,n,tr)}
   for(const q of sides){const L=q=='f'||q=='b'?a:b,n=Math.round(L/2.2);for(let i=0;i<=n;i++){const t=(i/n-.5)*L;put('box',q=='l'?u0:q=='r'?u1:u+t,h,q=='f'?v1:q=='b'?v0:v+t,.5,1.25,.5,tr)}put('box',q=='l'?u0:q=='r'?u1:u,h+1.1,q=='f'?v1:q=='b'?v0:v,q=='f'||q=='b'?a:.4,.25,q=='f'||q=='b'?.4:b,tr)}};
  const spire=(u,v,rd,h,c,st,tr,rf)=>{put('cyl',u,-1,v,rd,h+1,rd,st);for(let y=6;y<h;y+=6)put('cyl',u,y,v,rd*1.1,.3,rd*1.1,tr);put('cyl',u,h-.2,v,rd*1.22,.6,rd*1.22,tr);for(let i=0;i<8;i++){const a=i*PI/4;put('ring',u+sin(a)*rd*.96,h-4,v+cos(a)*rd*.96,rd*.42,2.9,.2,tr,a);put('glass',u+sin(a)*rd*1.03,h-4,v+cos(a)*rd*1.03,rd*.42,2.9,1,'#2b3036',a)}put('cone',u,h+.4,v,rd*1.08,c,rd*1.08,rf);for(let i=0;i<4;i++){const a=PI/4+i*PI/2;put('cone',u+sin(a)*rd*1.05,h+.4,v+cos(a)*rd*1.05,.34,2.6,.34,tr)}put('cyl',u,h+c-.2,v,.1,1.8,.1,'#c9b46a')};
  return{put,row,block,spire}};
 const sign=(X0,Z0,A,u,y,v,w,h,bg,fg,tx)=>{const c=cos(A),s=sin(A),m=std({roughness:.6,map:tex(1024,round_(1024*h/w),(g,W,H)=>{g.fillStyle=bg;g.fillRect(0,0,W,H);g.fillStyle=fg;g.textAlign='center';g.textBaseline='middle';tx.forEach((t,i)=>{g.font='800 '+(H/tx.length*.68)+'px "Noto Sans Devanagari","Kohinoor Devanagari",Arial,sans-serif';g.fillText(t,W/2,H*(i+.54)/tx.length,W*.94)})})}),o=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);o.position.set(X0+u*c+v*s,ter(X0,Z0)+y,Z0-u*s+v*c);o.rotation.y=A;scene.add(o)},round_=x=>max(16,Math.round(x));
 if(k0=='0,-7'){
  {const A=-1.401,X=-1069,Z=-1490,f=FR(X,Z,A),st='#80705a',st2='#786850',tr='#aaa08c',rf='#544842',dm='#857c6b';
   for(const s of[-1,1]){f.block(min(s*28,s*56),max(s*28,s*56),-29,0,22,3,st,tr,'fblr');const g=s*42;f.put('gab',g,22,-14,14,10,30.4,st2);f.put('gab',g,22,-14,15,10.7,29.4,rf);f.put('disc',g,26.2,.95,2.3,2.3,.3,tr);f.put('disc',g,26.2,1.02,1.8,1.8,.3,'#343a40');f.put('cone',g,32,1,.5,3,.5,tr);
    f.block(min(s*34,s*50),max(s*34,s*50),-1,1.1,23,3,st2,tr,'flr',3.1);
    for(const[e,h,c]of[[56,29,13],[28,27,11]])f.spire(s*e,0,2.5,h,c,st,tr,rf);f.spire(s*56,-29,2.3,26,9,st,tr,rf);
    /* octagonal corner of the court with its small dome */
    f.put('cyl',s*25,-1,-31,4.4,30,4.4,st);for(let y=7;y<30;y+=7.3)f.put('cyl',s*25,y,-31,4.7,.35,4.7,tr);for(let i=0;i<8;i++){const a=i*PI/4;for(const y of[9,16.4,24])f.row(s*25+sin(a)*4.3,-31+cos(a)*4.3,a,.1,y,1.3,3.4,1,tr)}f.put('dome',s*25,29,-31,4.3,5.4,4.3,dm);f.put('cone',s*25,34.2,-31,.35,3,.35,tr);
    f.block(min(s*11,s*28),max(s*11,s*28),-46,-28,21,3,st,tr,'fb',2.9);f.put('gab',s*19.5,21,-37,17,6,17,rf,PI/2);
    f.block(min(s*28,s*56),max(s*28,s*56),-82,-29,19,3,st,tr,'blr',4);f.put('gab',s*42,19,-55,28,7,53,rf)}
   /* centre: porch, clock, tower and the dome */
   f.block(-11,11,-50,-24,33,4,st,tr,'fblr',4.4);f.put('gab',0,33,-24.6,17,9.5,2.2,st2);f.row(0,-23.4,0,.1,34.4,2.6,5.6,1,tr);f.put('disc',0,29.4,-23.8,2.35,2.35,.3,tr);f.put('disc',0,29.4,-23.7,1.95,1.95,.3,'#f3efe2');f.put('box',0,29.4,-23.5,.16,1.5,.1,'#1d1d1d');f.put('box',.5,29.32,-23.5,1.1,.16,.1,'#1d1d1d');
   for(const[u,v]of[[-11,-24],[11,-24],[-11,-50],[11,-50]])f.spire(u,v,2,37,8.5,st,tr,dm);
   f.put('cyl',0,33,-37,9.6,9,9.6,st);f.put('cyl',0,41.6,-37,10.2,.8,10.2,tr);for(let i=0;i<8;i++){const a=i*PI/4;f.row(sin(a)*9.5,-37+cos(a)*9.5,a,.1,35,3,5.2,1,tr);f.put('cone',sin(a+PI/8)*10,42.2,-37+cos(a+PI/8)*10,.55,4.2,.55,tr)}
   f.put('dome',0,42.3,-37,9,13,9,dm);for(let i=0;i<8;i++){const a=i*PI/4;for(let k=0;k<7;k++){const t=k/7,R0=9*(1.02-t*t*.98);f.put('box',sin(a)*R0,42.4+13*t,-37+cos(a)*R0,.5,2,.5,tr,a)}}
   f.put('cyl',0,55,-37,1.5,1.7,1.5,tr);f.put('cyl',0,56.6,-37,.62,2.3,.62,dm);f.put('dome',0,58.8,-37,.42,.7,.42,dm);f.put('box',.75,58.2,-37,1.3,.26,.26,dm);f.put('cone',1.4,58.3,-37,.2,1.1,.2,dm);
   /* arched porch, railings and garden of the court */
   f.block(-14,14,-24,-19,8,1,st2,tr,'flr',4);for(let u=-26;u<=26;u+=1)if(abs(u)>3){f.put('box',u,0,2.5,.07,1.75,.07,'#23262a');f.put('cone',u,1.75,2.5,.09,.25,.09,'#c9a13c')}for(const s of[-1,1]){f.put('box',s*14.7,1.45,2.5,23,.08,.08,'#23262a');f.put('box',s*14.7,0,2.5,23.5,.45,.35,'#8b8171');f.put('box',s*3,0,2.5,.9,2.6,.9,tr);f.put('box',s*14,.02,-8,18,.1,16,'#54702f')}}
  {const A=-1.402,X=-1869,Z=-808,f=FR(X,Z,A),L=98,W=27,cc='#98948b',gl='#788b8c';f.put('box',0,-1,0,L,35,W,cc);f.put('box',0,34,0,L+.8,.9,W+.8,'#bdb6a8');
   for(let i=0;i<8;i++){const y=5+i*3.65;for(const r of[0,PI]){const v=r?-W/2:W/2,g=r?-1:1;f.put('box',0,y+.9,v+g*.05,L-1,1.75,.1,gl);f.put('box',0,y+2.75,v+g*.75,L,.13,1.5,'#cfc9bc');for(let u=-L/2+1.2;u<L/2;u+=2.45)f.put('box',u,y+.5,v+g*.55,.09,2.3,.95,'#c4bdaf')}
    for(const r of[-1,1]){const u=r*L/2;f.put('box',u+r*.05,y+.9,0,.1,1.75,W-1,gl);f.put('box',u+r*.75,y+2.75,0,1.5,.13,W,'#cfc9bc');for(let v=-W/2+1.2;v<W/2;v+=2.45)f.put('box',u+r*.55,y+.5,v,.95,2.3,.09,'#c4bdaf')}}
   /* the painted corner, as plain bands in the colours of the old coaches */
   {let y=4.6;for(const[h,c]of[[5,'#33605c'],[2.4,'#b8974a'],[1.6,'#8a4a40'],[8,'#33605c'],[1.5,'#b8974a'],[6,'#2d3a3c'],[4.4,'#33605c']]){f.put('box',L/2-4.2,y,W/2+.95,10.4,h,2.1,c);f.put('box',L/2+.95,y,W/2-3.6,2.1,h,9,c);y+=h}}
   for(const s of[-1,1]){f.put('box',0,3.4,s*(W/2+1.9),L+3,.8,3.8,'#8f2f28');for(let u=-L/2+3;u<L/2;u+=5.4){f.put('box',u,0,s*(W/2+3.3),.5,3.5,.5,'#b9b2a5');f.put('box',u+2.7,0,s*(W/2+.05),4,3.1,.2,'#2c2f31')}}
   for(const e of[0,PI/2])sign(X,Z,A,0,0,0,.01,.01,'#fff','#fff',['']);sign(X,Z,A,0,35.9,W/2+.5,30,2.2,'#eceae4','#a8231d',['WESTERN RAILWAY']);sign(X,Z,A,0,3.8,W/2+3.86,22,.74,'#6f403b','#fff',['चर्चगेट   CHURCHGATE'])}}
 if(k0=='0,-4'){const A=-1.268,X=-372,Z=-1896,f=FR(X,Z,A),st='#77716a',tr='#b3ab9e',rd='#6b403b',L=52,W=12.5;
  f.put('box',0,-1,0,L,6.6,W,st);f.put('box',0,5.4,0,L+1.6,.25,W+1.6,tr);f.put('hip',0,5.6,0,L+1.8,4.6,W+1.8,rd);
  for(const s of[-1,1]){f.row(s*15.5,W/2,0,20,1,1.5,3.1,7,tr);f.row(s*15.5,-W/2,PI,20,1,1.5,3.1,7,tr);f.row(s*L/2,0,s*PI/2,9,1,1.5,3.1,3,tr);
   /* gabled end bays and the lean-to over the footpath */
   f.put('box',s*21,-1,W/2+.8,8,7.4,1.8,st);f.put('gab',s*21,6.4,W/2-1.6,9.2,3.6,7,rd);f.put('gab',s*21,6.4,W/2+1.8,7.6,2.9,.2,tr);f.row(s*21,W/2+1.7,0,5.4,1.1,1.5,3.4,2,tr);
   for(let i=0;i<5;i++)f.put('box',s*11,4.35-i*.24,W/2+.6+i*.62,12,.14,.75,rd);for(let u=5.5;u<17.5;u+=3.6)f.put('box',s*u,0,W/2+3.2,.18,3.4,.18,'#6a5b4e')}
  f.put('box',0,-1,W/2+.9,10.4,9.4,4.4,st);f.put('ring',0,0,W/2+3,4.2,5.6,.5,tr);f.put('glass',0,0,W/2+3.14,4.2,5.6,1,'#1f2326');for(const s of[-1,1]){f.put('ring',s*3.9,.8,W/2+3,1.3,3.4,.4,tr);f.put('glass',s*3.9,.8,W/2+3.12,1.3,3.4,1,'#1f2326');f.put('box',s*5.2,-1,W/2+3,1,10.4,1,tr);f.put('cone',s*5.2,9.4,W/2+3,.7,1.5,.7,rd)}
  f.put('box',0,8.2,W/2+.9,10.9,.35,4.9,tr);f.put('gab',0,8.4,W/2+.9,8,2.6,4,rd);sign(X,Z,A,0,9.4,W/2+3.12,4.4,1.7,'#efece4','#a8231d',['वांद्रे','BANDRA']);
  f.put('box',0,8.4,0,4,3.6,4,st);for(const a of[-1,1])for(const b of[-1,1])f.put('box',a*1.75,12,b*1.75,.4,2.8,.4,tr);f.put('box',0,12,0,4.2,.3,4.2,tr);f.put('box',0,14.7,0,4.8,.25,4.8,tr);f.put('cone',0,14.9,0,3.5,3.4,3.5,rd,PI/8);f.put('cyl',0,18.1,0,.09,1.9,.09,tr);f.put('dome',0,12.6,0,.6,.9,.6,'#6b5a2e')}
 for(const q of Object.values(P))if(q.p.ref.length){const o=q.p.mesh(q.g,q.m);if(o){o.castShadow=o.receiveShadow=true;o.frustumCulled=false}}
}}
