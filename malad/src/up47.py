# up47: Khandwala Lane, building by building, from notes taken while looking along the lane (names, floors, colours, shop boards). Distances were estimated by eye, so shop widths are approximate.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]);t=t.replace(a,b)
r("const OBM=[",r"""{/* Khandwala Lane: stand-ins out, the big street trees in, generated shop boards off (the real ones are hung by hand) */
 const go=[-36300,-20900,-36298,-20900,-36298,-20898];for(const i of[47749,20807,20805,40759,47754,47755,20801,20789])BL[i][5]=go.slice();BL[20796][5]=[11030,-3500,11130,-3500,11150,-3610,11040,-3600];BL[20778][1]=42;BL[20787][5]=[11370,-3460,11290,-3465,11280,-3270,11365,-3265];
 for(const p of PLC)if(p[4]){const x=p[4][0]/10,z=p[4][1]/10;if(z<-178&&z>-366&&x>1062+(-173-z)*.2&&x<1106+(-173-z)*.24)p[4]=0}
 const tr=[[1095,-240],[1098.5,-250],[1106,-268],[1109,-284],[1113,-300],[1115.5,-318],[1116.5,-334],[1118.5,-356],[1104,-205],[1109,-222],[1122.5,-281],[1127,-298],[1128.5,-318],[1128,-350],[1086,-212]];for(let i=TR.length-1;i>=0;i--){const x=TR[i][0]/10,z=TR[i][1]/10;if(z<-178&&z>-362&&x>1082&&x<1130)TR.splice(i,1)}for(const[x,z]of tr)TR.push([x*10,z*10,5]);TR.push([11248,-3400,3]);LAND.items=LAND.items.filter(q=>q[0]==5||!(q[1]>10800&&q[1]<11600&&q[2]>-3650&&q[2]<-1760));LAND.plants=LAND.plants.filter(q=>!(q[0]>10800&&q[0]<11400&&q[1]>-3650&&q[1]<-1760))}
const OBM=[""")
# the buildings themselves use the Link Road builder
r("[10588,{h:31,st:'flat',c:'#a9cbe0',t:'#e8ecec',gl:'#1f2528',bw:3.6,age:1}]];",r"""[10588,{h:31,st:'flat',c:'#a9cbe0',t:'#e8ecec',gl:'#1f2528',bw:3.6,age:1}],
 /* Khandwala Lane, west side from Daftary Road */
 [20803,{h:12.8,st:'flat',c:'#cbc6b8',t:'#b4aea0',age:1,gr:1}],[20804,{h:12.9,st:'flat',c:'#bccfae',t:'#8494a0',stripe:'#cf9d2f',age:1,gr:1}],[20820,{h:12.6,st:'flat',c:'#aebac3',t:'#8494a0',age:1,gr:1}],[20806,{h:22,st:'bal',c:'#cf8a6d',t:'#e6d3b3',pc:'#e6d3b3',g:3.3}],
 [20802,{h:16.2,st:'flat',c:'#ece2b0',t:'#d9b44f',age:1,gr:1}],[20797,{h:16.4,st:'flat',c:'#e6d6c4',t:'#d3a79c',age:1,gr:1}],[20796,{h:10,st:'flat',c:'#dedad0',t:'#c9c4b8',age:1,gr:1}],
 /* east side */
 [20822,{e:1,h:12.4,st:'flat',c:'#cfc5b2',t:'#b5a88f',age:1,gr:1}],[20779,{e:1,h:22.4,st:'arc',c:'#efeeea',t:'#b3a6b8',pc:'#b79cc0',g:4.2}],[40545,{e:1,h:15.6,st:'raw',c:'#a3a29c',fh:3.4,g:4.4,bw:4.6}],[40460,{e:1,h:7.2,st:'flat',c:'#e8dfc4',t:'#cdbf9d',age:1}],[20787,{e:1,h:6.8,st:'old',c:'#b89d7c',t:'#8f7759',rail:'#c4ab8a',g:3.4,fh:3.2}],[20786,{e:1,h:6.6,st:'old',c:'#b59a79',t:'#8f7759',rail:'#bfa585',g:3.4,fh:3.2}]];""")
# more of the windows carry box grilles on these older blocks
r("if(h<.42){for(let t=0;t<=5;t++)F.B('metal','#4d4a45',","if(h<(o.gr?.86:.42)){for(let t=0;t<=5;t++)F.B('metal',o.gr&&h2<.4?'#d9d6cd':'#4d4a45',")
lane=r"""
 /* ---- Khandwala Lane: shop fronts, hoarding, gates ---- */
 {const LN=RD.filter(r=>r[4]=='Khandwala Road').flatMap(r=>{const o=[];for(let i=0;i<r.p.length;i+=3)o.push([r.p[i],r.p[i+2]]);return o}),at=z=>{for(let i=0;i<LN.length-1;i++){const a=LN[i],b=LN[i+1];if(a[1]>=z&&b[1]<z){const u=(z-a[1])/(b[1]-a[1]),dx=b[0]-a[0],dz=b[1]-a[1],l=hypot(dx,dz);return[lerp(a[0],b[0],u),dx/l,dz/l]}}return[LN[0][0],0,-1]};
  /* west fronts run south to north, east fronts north to south, so boards read the right way round */
  const KQ=[],strip=(x0,z0,x1,z1,A)=>{const L=hypot(x1-x0,z1-z0),s=A.reduce((a,q)=>a+q[0],0),F=frame(x0,z0,(x1-x0)/L,(z1-z0)/L,ter((x0+x1)/2,(z0+z1)/2));let u=0;for(const[k,bg,txt,col,o={}]of A){const w=k/s*L,a=u+.08,b=u+w-.08;u+=w;F.B('plain','#8f877a',a-.08,a+.1,-.5,4.1,-.3,.45);
    if(o.gap)continue;if(o.shut){F.B('metal',o.shut,a+.1,b,.1,2.9,-.1,.1);for(let v=.3;v<2.8;v+=.17)F.B('metal',dirtK(o.shut,.86),a+.1,b,v,v+.04,.1,.14)}else if(o.glass){F.Q(()=>.12,a+.1,b,.2,2.9,3,'gl','#5b6b70')}else{F.B('plain','#1f1c1a',a+.1,b,.1,2.9,-.2,.08);const k0=o.k??0,m=max(1,Math.round((w-.1)/3)),dx=(x1-x0)/L,dz=(z1-z0)/L,Y=ter((x0+x1)/2,(z0+z1)/2),p=(u,v,W=.1)=>[x0+dx*u-dz*W,Y+v,z0+dz*u+dx*W];for(let i=0;i<m;i++){const u0=lerp(a+.1,b,i/m),u1=lerp(a+.1,b,(i+1)/m);KQ.push([p(u0,.12),p(u1,.12),p(u1,2.95),p(u0,2.95),(k0%4)/4+.002,1-((k0>>2)+1)/2+.004,(k0%4+1)/4-.002,1-(k0>>2)/2-.004])}F.B('plain','#6b5a45',a+.3,b-.2,.1,.95,.12,.5);for(let i=0;i<w*2.2;i++){const u=a+.35+R()*(w-1.1),q=rr(.16,.36);F.B('plain',pick(o.goods??['#b98a4a','#d8d2c6','#8f6a42','#c9b79a','#7f8a86','#a8453a']),u,u+q,.95,.95+rr(.1,.3),.16,.16+q*.8)}}
    if(txt)sign(F,a,b,3,o.hi??4.05,.62,bg,typeof txt=='function'?txt:[txt,col,o.z??.5,o.f]);else F.B('plain',bg,a,b,3,4,0,.5);
    if(o.aw)F.G('metal',o.aw,new THREE.BoxGeometry(w,.05,1.8).rotateX(.3).translate((a+b)/2,2.95,1.4));if(o.strp)for(let i=0;i<w*2.5;i++)F.G('plain',i%2?'#3d8a4c':'#e5c437',new THREE.BoxGeometry(.4,.06,1.7).rotateX(.35).translate(a+.2+i*.4,2.95,1.4));
    if(o.tarp){const g=new THREE.PlaneGeometry(w+.8,2.8,6,3).rotateX(-1.2),p=g.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,p.getY(i)+rr(-.12,.12));g.computeVertexNormals();F.G('plain',o.tarp,g.translate((a+b)/2,2.8,1.7));for(const q of[a+.1,b-.1])F.B('metal','#6d6a64',q,q+.06,0,2.4,2.8,2.86)}}return F},dirtK=(k,a)=>'#'+new THREE.Color(k).multiplyScalar(a).getHexString();
  const BT='#2a6fc4';
  // west
  strip(1093,-235.3,1095.8,-252.5,[[4,'#d9d2c2','RAJESHWARI TRADERS','#8c2b22',{tarp:BT,z:.4}],[5,'#e4a52a',(g,x,y,w,h,T)=>{T('RAJDEEP SOCIETY',.5,.3,.34,'#7a1f16');T('Fortune Sunflower Oil',.5,.74,.3,'#1f5a34')},'',{tarp:BT}],[6,'#f3f1ea','VIVA FASHION','#1d1d20',{z:.56,k:3}]]);
  strip(1100.2,-254.5,1102.2,-271.5,[[6,'#2f8a48',"Kumar's Cafe",'#fff',{strp:1,z:.62,k:5}],[6,'#4a2145','SHREE AMBIKA GRAIN STORES','#f4e9c9',{z:.34}],[4,'#8a8478','','',{shut:'#7f8689'}]]);
  strip(1100.3,-279.5,1104.2,-293.5,[[7,'#f2e6c4',(g,x,y,w,h,T)=>{T('श्री कल्याण मित्र चौविहार हाउस',.5,.32,.32,'#a3231c','700');T('जैन भोजनालय',.5,.74,.32,'#1f4d8f','700')},'',{}],[5,'#8d877b','','',{shut:'#808a8e'}]]);
  strip(1110.4,-298.2,1110.4,-310,[[4,'#c4202a','EVOLVE Hair and Beauty Salon','#fff',{glass:1,z:.36}],[4,'#2458a6','श्री जी कंसल्टन्सी','#fff',{z:.5,k:4}],[4,'#6d675d','','',{shut:'#2c2e30'}]]);
  strip(1112.6,-311.5,1113.4,-324.5,[[4,'#77716a','','',{k:4,goods:['#8d8a84','#a7743f','#5e6468','#b9b1a2']}],[4,'#d9d5ca','','',{tarp:BT}],[5,'#c9c2b2','','',{tarp:BT}]]);
  // blue sheet hoarding round the empty plot, with the cement board at its far corner
  {let P=null;for(let z=-183;z>-231;z-=3){const[x,dx,dz]=at(z),q=[x+dz*4.9,z-dx*4.9];if(P){const l=hypot(q[0]-P[0],q[1]-P[1]),F=frame(P[0],P[1],(q[0]-P[0])/l,(q[1]-P[1])/l,ter(q[0],q[1])-.3);F.B('metal','#1f6fd0',0,l+.03,0,5.6,-.08,0);for(let u=0;u<l;u+=.32)F.B('metal','#1a5fb6',u,u+.09,0,5.6,0,.05);F.B('metal','#57606a',0,l,1.6,1.68,-.16,-.08);F.B('metal','#57606a',0,l,4.4,4.48,-.16,-.08);MW.push([P[0],P[1],q[0],q[1]]);if(z<-227)sign(F,.2,l-.1,3.2,5.1,.12,'#f0862a',['Ambuja Cement','#1b1b1d',.36])}P=q}}
  // Priti Apartment: arched name board over the gate, scalloped walls, watchman's cabin
  {const z=-348.4,[x]=at(z),X=x-4.6,F=frame(X,z+4.4,.02,-1,ter(X,z));F.B('stone','#23211f',1.1,1.8,0,3.6,-.35,.35);F.B('stone','#23211f',7,7.7,0,3.6,-.35,.35);for(const u of[1.1,7])for(let v=0;v<1.6;v+=.4)F.B('plain','#c4a578',u-.02,u+.72,v,v+.2,-.37,.37);
   const g=new THREE.CylinderGeometry(3.3,3.3,.5,40,1,false,0,PI).rotateZ(PI/2).rotateY(PI/2);F.B('stone','#23211f',1.1,7.7,3.3,4.7,-.25,.25);const h=new THREE.Shape;h.absarc(0,0,3.3,0,PI);F.G('stone','#23211f',new THREE.ExtrudeGeometry(h,{depth:.5,bevelEnabled:false,curveSegments:24}).scale(1,.42,1).translate(4.4,4.7,-.25));F.G('plain','#f6f3e6',new THREE.SphereGeometry(.24,14,10).translate(4.4,6.35,0));
   sign(F,1.5,7.3,3.4,5.3,.3,'#23211f',(g,x,y,w,h,T)=>{T('MALAD PRITI APARTMENTS CO.OP.HSG.SOCY.LTD',.5,.24,.15,'#e9dfc6','600');T('PRITI APARTMENT',.5,.54,.32,'#f5ecd2');T('199, KHANDWALA LANE, MALAD',.5,.84,.15,'#e9dfc6','600')},false);
   for(const s of[-1,1])for(let k=0;k<5;k++){const u=s<0?1-k*1.5-1.5:7.8+k*1.5;F.B('plain','#d9cdb6',u,u+1.5,0,1.5,-.12,.12);const c=new THREE.Shape;c.absarc(0,0,.72,0,PI);F.G('plain','#d9cdb6',new THREE.ExtrudeGeometry(c,{depth:.24,bevelEnabled:false,curveSegments:10}).scale(1,.6,1).translate(u+.75,1.5,-.12))}
   F.B('plain','#e9e7e1',-1.6,.6,0,2.6,-3,-.6);F.B('plain','#8c8779',-1.9,.9,2.6,2.75,-3.3,-.3);F.B('gl','#3b474c',-1.2,.2,1,2,-.62,-.56)}
  // east: Khandwala Arcade's shop row, flat slab over it
  {const F=strip(1123.8,-266.8,1113.3,-225.6,[[3,'#efe9dd','Kirti S.K. DRESSES','#7a2350',{z:.4,k:7}],[4,'#f2f1ec','DAMANIA TRADERS','#1d3f7a',{shut:'#2f8f8c',z:.46}],[4,'#121315',(g,x,y,w,h,T)=>{T('KOHLER',.5,.36,.46,'#fff');T('DAMANIA TRADERS',.5,.78,.24,'#d9d9d6')},'',{glass:1}],[3.4,'#e2562a','ऑप्शन','#fff',{z:.62,k:3}],[3.4,'#f3f3ef','Vinamra','#1d2f66',{z:.6,k:7}],[4,'#2565b8',(g,x,y,w,h,T)=>{T('MADS',.5,.36,.5,'#fff');T('Dance · Fitness · Events',.5,.8,.24,'#e6eefb')},'',{glass:1}],[3.6,'#f4f3ee','VIVA FASHION','#1b1b1d',{z:.5,k:3}],[3,'#e98a25','UNISEX SALON','#fff',{glass:1,z:.42}],[3.6,'#f0d9e2','SHREE MAYA DRESSES','#8a1d4d',{z:.36,k:7}],[3.4,'#f5efe2','Riya FASHION','#b3243a',{z:.5,k:3}],[2.4,'#1d2f66','ATM','#fff',{glass:1,z:.62}],[6.4,'#f4f4f1',(g,x,y,w,h,T)=>{T('THE COSMOS CO-OP. BANK LTD.',.5,.36,.34,'#1d2f66');T('Malad (East) Branch',.5,.78,.24,'#1d2f66','600')},'',{glass:1}]]);F.B('plain','#d9d7d0',-.2,42.6,4.15,4.4,-1.2,1.5);F.B('plain','#e6a3b5',.4,4,4.9,5,-.3,1.5);F.B('metal','#8b9196',36,42.4,.9,.96,2.4,2.46);F.B('stone','#c9c5bb',36,42.4,0,.5,2.3,2.6)}
  // unfinished frame behind a rusted sheet fence, school board on its far end
  {const F=frame(1124.4,-290.8,0,1,ter(1124,-285));for(let u=0;u<12.4;u+=.34)F.B('metal',pick(['#7a4a34','#6b4231','#86553b','#5f3c2e']),u,u+.34,0,2.8,-.05,.03);MW.push([1124.4,-290.8,1124.4,-278.4]);sign(F,.2,6.4,4.6,6,.5,'#f4f4f0',(g,x,y,w,h,T)=>{T('FATIMADEVI',.5,.32,.42,'#c2242b');T('ENGLISH SCHOOL',.5,.76,.34,'#1f3f8a')});F.B('metal','#4b5054',-6,-.4,0,1.5,-.05,.05)}
  // stair to the little cream house, then the two-storey row
  {const F=frame(1130.6,-302,0,1,ter(1130,-300));for(let k=0;k<11;k++)F.B('plain','#a39f96',k*.3,k*.3+.32,0,.3+k*.28,0,1.1);sign(F,3.6,6.4,3.2,3.9,.3,'#f0e3e6',['Sarang','#a02a52',.6]);F.B('metal','#b32a24',7.2,8.1,0,1.3,.7,1.2)}
  strip(1128.2,-346.4,1127.6,-327.6,[[4,'#b9322b','RAKESH SHETTY','#fff',{shut:'#7f8689',z:.42}],[4,'#1c2f63','NIRMAL BANG','#f3b62a',{z:.46}],[4,'#1b1c1f','RAJ BIKE POINT','#f2c21b',{tarp:BT,z:.44,k:4,goods:['#22252a','#8b1f1a','#3b4a59','#9aa0a4']}],[4,'#e9e3d2','रद्दी पेपर मार्ट','#a3231c',{tarp:BT,z:.5,k:6,goods:['#c9bfa6','#b8ad93','#e2dac6']}],[4,'#2c64b4','कृष्णा स्पोर्ट्स','#ffe14a',{z:.52,k:3}]]);
  {for(const[x,z]of[])0;const p=[1124.8,-340],y=ter(...p),G=frame(p[0],p[1],1,0,y);G.G('plain','#e9e7e0',cy(.9,.7,0,0,0,18))}
  {const g=new THREE.BufferGeometry,P=[],U=[];for(const[a,b,c,d,u0,v0,u1,v1]of KQ){P.push(...a,...b,...c,...a,...c,...d);U.push(u0,v0,u1,v0,u1,v1,u0,v0,u1,v1,u0,v1)}g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.computeVertexNormals();const o=new THREE.Mesh(g,std({map:shopT,emissiveMap:shopT,emissive:new THREE.Color(.22,.2,.17)}));o.receiveShadow=true;scene.add(o)}}
"""
a="\n const E_=(x,z,y=ter(x,z))=>frame(x,z,0,-1,y)"
i=t.index("\n /* teal curved glass front and white blade below the flats at z -89 */");t=t[:i]+lane.rstrip('\n')+t[i:]
r("['Oberoi Mall',1930,1400,32]","['Oberoi Mall',1930,1400,32],['Khandwala Lane',1112,-262,10]")
# paved up to the shop fronts on both sides
i=t.index('\nqPave.mesh(')
t=t[:i]+r'''
for(const r of RD)if(r[4]=='Khandwala Road'){const p=r.p,w=r.w/2+2;for(let i=0;i<p.length-3;i+=3){const dx=p[i+3]-p[i],dz=p[i+5]-p[i+2],l=hypot(dx,dz),n=Math.ceil(l/2),X=dx/l,Z=dz/l;for(let k=0;k<n;k++)for(const s of[-1,1])for(let o=w;o<w+13;o+=1){const q=(d,o)=>{const x=p[i]+dx*d-Z*o*s,z=p[i+2]+dz*d+X*o*s;return[x,ter(x,z)+.5,z]},A=q(k/n,o),B=q((k+1)/n,o),C=q((k+1)/n,o+1),D=q(k/n,o+1),mx=(A[0]+C[0])/2,mz=(A[2]+C[2])/2;if(inside(mx,mz))break;if(nearSeg(mx,mz,z=>z!==r&&z[4]!='Khandwala Road'&&z[2]<7)?.d<.6)continue;s>0?qPave.add(A,D,C,B,o/1.6,(o+1)/1.6,2/1.6):qPave.add(D,A,B,C,o/1.6,(o+1)/1.6,2/1.6)}}}'''+t[i:]
r("the ","the ",t.count("the ")) if 0 else None
open(f,'w').write(t)
