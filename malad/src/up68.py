# up68: compounds of Khandwala Lane: Priti Apartment's rear building at the end of the drive, and the compound walls, gates and small structures inside the plots.
# Rear building: colours, bands, piers, sheet eaves and four levels from a photo on the society's NoBroker page (looked at only, not copied); red corrugated roof from the overhead.
# Walls: W entries marked s are lines seen in the overhead picture, e are estimated plot edges. The yellow and maroon wall by the galli is seen from Daftary Road.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
# rear building: the old front, two storeys of grey bands, makes way
i=t.index("  pic('c');solid('plain','#c3a07e',0,16.6,-.4,8.8,-20.6,-.03);");j=t.index("\n });",i)
t=t[:i]+r"""  const H=3.05,BR='#96694f',CR='#cbb491',N=4,TOP=N*H;solid('conc',CR,0,16.6,-.4,TOP,-20.6,-.03);
  // each side: bays of open grille or louvres between brown bands, cream piers, a recess with the stair windows
  const side=(len,put,sd)=>{let s=sd;const n=()=>{s=s*16807%2147483647;return s/2147483647};const bays=Math.max(2,Math.round(len/5.2)),W=len/bays;
   for(let b=0;b<bays;b++){const a=b*W,stair=b%3==1;put('conc',CR,a-.35,a+.35,-.3,TOP+.2,0,.62);if(stair){for(let i=0;i<N;i++)for(const x of[a+W*.3,a+W*.68]){put('plain','#8d8478',x-.5,x+.5,i*H+1,i*H+2.2,0,.04);put('gl','#2c3438',x-.42,x+.42,i*H+1.07,i*H+2.13,.04,.05);put('conc',BR,x-.62,x+.62,i*H+2.3,i*H+2.38,0,.45)}put('metal','#6b655d',a+W*.5,a+W*.5+.1,0,TOP,0,.1);continue}
    for(let i=0;i<N;i++){const y=i*H;put('conc',BR,a+.35,a+W-.35,y+(i?-.25:0),y+.95,i?0:-.02,i?.75:.05);put('plain','#23211f',a+.4,a+W-.4,y+.95,y+H-.25,0,.02);
     if(n()<.5)for(let k=0;k<9;k++)put('metal','#b3aa9c',a+.4,a+W-.4,y+1.02+k*.2,y+1.12+k*.2,.5,.56);
     else{for(let k=0;k<=12;k++)put('metal','#3b3633',a+.4+k*(W-.8)/12-.012,a+.4+k*(W-.8)/12+.012,y+.95,y+H-.3,.7,.725);for(const v of[1.4,1.95,2.5])put('metal','#3b3633',a+.4,a+W-.4,y+v,y+v+.025,.7,.725);if(n()<.7)for(let k=0;k<5;k++)put('leaf',['#a84848','#c98a4a','#456da0','#d9d4c6','#6a4a6a'][n()*5|0],a+.7+k*.6,a+1.2+k*.6,y+1.1+n()*.3,y+2,.6,.62)}}
    put('conc',BR,a+.35,a+W-.35,TOP-.25,TOP+.55,0,.75)}put('conc',CR,len-.35,len+.35,-.3,TOP+.2,0,.62)};
  if(!det_()){side(16.6,(m,c,a,b,y0,y1,d0,d1)=>solid(m,c,a,b,y0,y1,d0,d1),5);side(20.6,(m,c,a,b,y0,y1,d0,d1)=>solid(m,c,-d1,-d0,y0,y1,-20.6+a,-20.6+b),7);side(20.6,(m,c,a,b,y0,y1,d0,d1)=>solid(m,c,16.6+d0,16.6+d1,y0,y1,-20.6+a,-20.6+b),11);side(16.6,(m,c,a,b,y0,y1,d0,d1)=>solid(m,c,a,b,y0,y1,-20.6-d1,-20.6-d0),13)}"""+t[j:]
row=r"""
 // ---- Priti Apartment's rear building: red corrugated sheets in two ridges with deep dark eaves
 {const y=ter(1083.8,-332)+.34,l=hypot(.9,-16.6),F=frame(1083.4,-324.3,.9/l,-16.6/l,y),T0=12.75;for(const[a,b]of[[-1.5,8.3],[8.3,18.1]])for(const s of[-1,1]){const m=(a+b)/2,G=new THREE.PlaneGeometry(23.6,1,150,4),p=G.attributes.position;for(let i=0;i<p.count;i++){const k=p.getY(i)+.5,x=p.getX(i);p.setXYZ(i,lerp(s<0?a:b,m,k),T0+k*1.5+.035*Math.sin(x*21),-10.3+(s<0?x:-x))}G.computeVertexNormals();F.G('old','#93655a',G);const U=G.clone();U.translate(0,-.07,0);U.setIndex([...U.index.array].reverse());U.computeVertexNormals();F.G('old','#3b3532',U)}
  for(let u=-1.3;u<18;u+=2.4){F.B('plain','#4a3a30',u,u+.08,T0-.12,T0-.02,-22,1.4)}F.B('conc','#8d877c',5.2,6.8,T0-.3,T0+2.1,-12.4,-10.6)}
 // ---- compound walls. kind: w white plaster, g grey, y yellow over maroon, b bare brick, c cream; height; line
 {const KD={w:['#cfccc2','#8f8b82'],g:['#a09b90','#6f6a61'],y:['#c9ae66','#6e4038'],b:['#8f6350','#7a5344'],c:['#c9bb98','#8a7c66']};let s=41;const n=()=>{s=s*16807%2147483647;return s/2147483647},F=frame(0,0,1,0,0);
  const slab=(m,c,x,z,a,L,y0,y1,T)=>F.G(m,c,new THREE.BoxGeometry(L,y1-y0,T).rotateY(a).translate(x,(y0+y1)/2,z));
  const wall=(k,h,P)=>{const[c,b]=KD[k];for(let i=1;i<P.length;i++){const[x0,z0]=P[i-1],[x1,z1]=P[i],L=hypot(x1-x0,z1-z0),m=max(1,Math.round(L/1.5)),l=L/m,a=-Math.atan2(z1-z0,x1-x0);let run=null;for(let j=0;j<=m;j++){const t=(j+.5)/m,x=lerp(x0,x1,t),z=lerp(z0,z1,t),bad=j==m||inside(x,z)||(nearSeg(x,z)?.d??9)<.35;
     if(bad){if(run!=null){const p=[lerp(x0,x1,run/m),lerp(z0,z1,run/m)],q=[lerp(x0,x1,j/m),lerp(z0,z1,j/m)];MW.push([...p,...q]);for(const e of[p,q]){const y=ter(e[0],e[1]);slab('conc',b,e[0],e[1],a,.34,y-.2,y+h+.22,.34);slab('conc',c,e[0],e[1],a,.42,y+h+.22,y+h+.3,.42)}}run=null;continue}
     run??=j;const y=ter(x,z);slab('conc',c,x,z,a,l+.01,y-.3,y+h,.16);slab('conc',b,x,z,a,l+.01,y-.3,y+(k=='y'?.75:.35),.2);slab('conc',b,x,z,a,l+.01,y+h,y+h+.07,.24);if(n()<.4)slab('conc','#5d574d',x,z,a,.15+n()*.5,y+h-.3-n()*.6,y+h,.168)}}};
  // a pair of iron gate leaves standing open between two posts
  const gate=(x,z,a,W,c)=>{const y=ter(x,z),ca=Math.cos(a),sa=-Math.sin(a);for(const d of[-1,1]){const X=x+ca*d*W/2,Z=z+sa*d*W/2;slab('conc','#a59d8d',X,Z,a,.42,y-.2,y+2.1,.42);slab('conc','#6f6a61',X,Z,a,.54,y+2.1,y+2.2,.54);const A=a-d*1.35,cx=Math.cos(A),sz=-Math.sin(A);for(let i=0;i<=9;i++){const q=.25+i*(W/2-.4)/9;slab('metal',c,X-d*cx*q,Z-d*sz*q,A,.03,y+.12,y+1.75+(i%2?.08:0),.03)}for(const v of[.18,.95,1.68]){const q=.25+(W/2-.4)/2;slab('metal',c,X-d*cx*q,Z-d*sz*q,A,W/2-.35,y+v,y+v+.05,.035)}}};
  for(const[k,h,P]of[
   // Priti Apartment: kerb wall behind the drive (s), west edge to the tower's plot (s), path wall by the red shed (s)
   ['w',1.5,[[1079.4,-342.6],[1082.6,-338.2]]],['g',1.7,[[1058.5,-385.5],[1062.5,-375.5],[1069,-366],[1071.5,-356],[1073,-346.5],[1079.2,-343]]],['c',1.6,[[1063,-319.5],[1067.3,-312.5],[1069.8,-304.5],[1070.5,-296]]],
   // Malad Jatan: north edge to the main road (e), low wall of the open patch (s)
   ['c',1.8,[[1059,-386.5],[1078,-391],[1100,-397.5]]],['g',1,[[1102.8,-380.5],[1107.5,-377.5],[1111.2,-372],[1112.3,-366]]],
   // west plots between the lane's rows and the towers behind (e)
   ['g',1.8,[[1071,-294.5],[1088,-296],[1099,-298.6]]],['c',1.7,[[1088.5,-262],[1088,-274.5],[1097.5,-277.5]]],['w',1.7,[[1071.5,-255.5],[1086.5,-257.5]]],['g',1.8,[[1067.5,-245.5],[1068.3,-236],[1067.6,-229]]],['b',1.8,[[1068,-227.5],[1093,-229.8]]],
   // Khandwala Arcade: north edge to the school (e), edge along the back galli (s), south edge (e)
   ['w',1.9,[[1127.5,-271.5],[1140,-272.6],[1155,-272.2]]],['w',1.9,[[1155.2,-271],[1155.6,-262],[1156.4,-243]]],['w',1.8,[[1133,-222.5],[1140,-222],[1141,-238]]],
   // school yard (s, dark line round the red roof)
   ['c',1.7,[[1139.5,-275.5],[1153.6,-274.3],[1154,-283],[1154.2,-293.5]]],
   // the yellow and maroon walls of the galli to Daftary Road (s)
   ['y',1.9,[[1159.7,-233],[1162.6,-225],[1166.6,-213.5],[1169.6,-205]]],['y',1.9,[[1167.2,-224],[1170.3,-214.5],[1173.6,-205.5]]],
   // plots east of the back galli (e)
   ['c',1.7,[[1163,-268],[1163.2,-292.5]]],['g',1.7,[[1175.5,-268],[1175.8,-292]]],['w',1.6,[[1163,-243.5],[1163,-261.5]]],['w',1.6,[[1165,-262],[1185,-262.6]]],['b',1.8,[[1164,-238.5],[1188,-239.3]]],
   // clinic and Bata plots: side walls (s, grey wall with pipes in the Daftary Road view)
   ['g',1.7,[[1126.6,-191],[1127.6,-203],[1129,-213]]],['g',1.7,[[1129,-213.5],[1141,-217]]]
  ])wall(k,h,P);
  for(const g of[[1171.7,-204.6,.35,3.4,'#7a3a34'],[1156,-240.5,.05,3.6,'#3a3835'],[1100.8,-275.8,1.45,3.2,'#3a3835']])if(!inside(g[0],g[1]))gate(...g);
  // inside the plots: watchmen's cabins, pump rooms with a tank, meter cupboards, benches, bins (places estimated)
  const cabin=(x,z,a,c)=>{if(inside(x,z)||(nearSeg(x,z)?.d??9)<1.4)return;const y=ter(x,z);slab('conc',c,x,z,a,1.5,y-.2,y+2.25,1.5);slab('conc','#8a857a',x,z,a,1.95,y+2.25,y+2.35,1.95);slab('gl','#38424a',x,z,a,1.1,y+1.05,y+1.85,1.53);solidBox(x-.8,x+.8,z-.8,z+.8,2.3)},pump=(x,z,a)=>{if(inside(x,z)||(nearSeg(x,z)?.d??9)<1.8)return;const y=ter(x,z);slab('conc','#b3aa98',x,z,a,2.8,y-.2,y+1.9,2.1);slab('conc','#837d72',x,z,a,3,y+1.9,y+2,2.3);slab('plain','#4d5a52',x,z,a,.8,y+.05,y+1.7,2.13);F.G('plain','#1f2226',new THREE.CylinderGeometry(.55,.58,1.2,14).translate(x+.4,y+2.6,z));solidBox(x-1.3,x+1.3,z-1.2,z+1.2,2)},
   bench=(x,z,a)=>{if(inside(x,z))return;const y=ter(x,z);slab('conc','#a8a297',x,z,a,1.5,y+.42,y+.5,.42);for(const d of[-.55,.55])slab('conc','#8d877c',x+Math.cos(a)*d,z-Math.sin(a)*d,a,.12,y,y+.42,.36);slab('conc','#a8a297',x+Math.sin(a)*.2,z+Math.cos(a)*.2,a,1.5,y+.5,y+.95,.07)},bin=(x,z,c)=>{if(inside(x,z))return;const y=ter(x,z);F.G('plain',c,new THREE.CylinderGeometry(.27,.22,.85,12).translate(x,y+.43,z));F.G('plain','#2a2d2c',new THREE.CylinderGeometry(.29,.29,.06,12).translate(x,y+.88,z))};
  cabin(1154,-240.2,0,'#cfc6ae');cabin(1101.6,-279.6,.1,'#c9c2b2');cabin(1141.5,-273.8,0,'#c4ad84');pump(1137.5,-262.8,0);pump(1091,-259.8,0);pump(1073.5,-300,0);pump(1173.4,-271,0);pump(1099.5,-364,.3);
  for(const[x,z,a]of[[1136,-240,1.5],[1136,-245,1.5],[1089.8,-256,0],[1073.5,-348,.5],[1160.2,-284,1.6],[1104.5,-370,.6]])bench(x,z,a);for(const[x,z,c]of[[1154,-243.6,'#2f6a45'],[1154,-244.4,'#2a4f86'],[1099.8,-279,'#2f6a45'],[1070.6,-300,'#2a4f86'],[1162,-262.6,'#2f6a45']])bin(x,z,c)}
"""
a="\n /* teal curved glass front and white blade below the flats at z -89 */"
assert t.count(a)==1;t=t.replace(a,row.rstrip('\n')+a)
# solid() already does nothing in the detailed pass, so the sides are only built once
r("if(!det_()){side(16.6","{side(16.6")
open(f,'w').write(t)
