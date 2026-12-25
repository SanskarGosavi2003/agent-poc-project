# up66: the settlement behind the east side of Khandwala Lane, z -408 to -300, traced roof by roof from the overhead picture; its two gallis open onto the lane (beside the temple at z -359 and under the concrete gate at z -329).
# Seen: roof outlines, roof kind and colour, the lines of the gallis, both mouths. Estimated: heights, doors, windows, paving and drains inside the gallis.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
r("BL[20822][5]=go.slice();","BL[20822][5]=go.slice();for(const i of[20759,20760,20761,20762,20763,20764,20766,20767,20788,20790,21010,21009,21016,40009])BL[i][5]=go.slice();BL[21011][5]=[11770,-4175,11870,-4200,11890,-4090,11785,-4060];")
r("k=LD.at(X,Z);if(!k)continue;","k=LD.at(X,Z);if(!k||X>1131&&X<1204&&Z>-410&&Z<-300)continue;")
r("of[[1105.6,-216.6,1.1,'#8c2323'],","of[[1135.2,-330.1,1.75,'#d8d5cc'],[1140.6,-330.3,1.5,'#1d1f22'],[1105.6,-216.6,1.1,'#8c2323'],")
# solid boxes for houses that are not in the building list
r("const bg=new Map;","const bg2=new Map,solidBox=(x0,x1,z0,z1,h)=>{const b=[0,h*10,0,0,'',[x0*10,z0*10,x1*10,z0*10,x1*10,z1*10,x0*10,z1*10]];b.bb=[x0,z0,x1,z1];for(let i=floor(x0/40);i<=floor(x1/40);i++)for(let j=floor(z0/40);j<=floor(z1/40);j++){const k=i+','+j;(bg2.get(k)??bg2.set(k,[]).get(k)).push(b)}};const bg=new Map;")
r("for(const b of bg.get(floor(x/400)+','+floor(z/400))??[]){const c=b[5];","for(const M of[bg,bg2])for(const b of M.get(floor(x/400)+','+floor(z/400))??[]){const c=b[5];")
r("let L=bg.get(a+','+c)??[];if(a!=b)L=L.concat(bg.get(b+','+c)??[]);if(c!=d){L=L.concat(bg.get(a+','+d)??[]);if(a!=b)L=L.concat(bg.get(b+','+d)??[])}return L};",
  "const G=k=>{const p=bg.get(k),q=bg2.get(k);return p?q?p.concat(q):p:q??[]};let L=G(a+','+c);if(a!=b)L=L.concat(G(b+','+c));if(c!=d){L=L.concat(G(a+','+d));if(a!=b)L=L.concat(G(b+','+d))}return L};")
# the galli beside the temple is open
r("road:1127.6,cut:26.9,walls:[[0,54.4]]","road:1127.6,cut:26.9,walls:[[0,25.7],[27.3,54.4]]")
# the guessed roofs of up63 make way
i=t.index("  for(let z=-403;z<-368;z+=4.4)for(let x=1137.2;");j=t.index("\n",i);t=t[:i]+t[j+1:]
r("MW.push([1170.3,-415.8,1181.9,-376.2],[1170.3,-415.8,1148.3,-409.3]);","MW.push([1170.3,-415.8,1148.3,-409.3]);")
# x0,x1,z0,z1,kind: G grey-brown sheet, T tan sheet, R rusty sheet, B blue tarpaulin, W white sheet or plastic
R='''1136.8,1144.5,-396.6,-391,W 1147.4,1153.5,-402,-399.4,T 1145.5,1149.5,-399,-391.3,G 1149.6,1154.3,-395.5,-390.5,G 1154.6,1158,-403,-394,G 1158.1,1161.5,-400,-395,W 1161.6,1168,-404,-390.3,G 1158.2,1161.5,-394.6,-390.3,T 1168.2,1177.5,-407,-397.5,G 1170,1178.3,-396.5,-383,B 1178.6,1187,-404.5,-400.5,G 1178.6,1187,-400,-395.4,W 1179.4,1187.6,-395,-384.7,G 1189,1196.5,-402,-394,W 1189.3,1199,-393,-385,G
1136.8,1143.8,-390.4,-381.5,B 1144,1147,-384.6,-379.4,B 1144,1147.2,-390.6,-385,G 1147.4,1153.4,-388.6,-385.2,B 1153.6,1158,-388.7,-385.2,B 1158.2,1167.8,-389.9,-385.9,G 1147.4,1155.4,-384.8,-380,G 1155.6,1162.8,-385.4,-380,G 1163,1169.2,-385.6,-381.7,B 1166.2,1170.2,-381.3,-376,B 1136.8,1141.8,-379.4,-372,G 1143.2,1153.4,-379.3,-373,T 1155.2,1159.9,-379.4,-369,T 1160.1,1165.9,-379.5,-375.8,T 1160.1,1163.2,-375.4,-370.6,G 1163.5,1169.6,-375.5,-370.5,B
1172.2,1181,-382.5,-376.4,W 1181.6,1186.8,-384,-377,G 1187,1195.4,-384.4,-377,B 1195.6,1202,-384,-378,G 1173,1178.8,-375.6,-369.4,G 1179,1185.6,-376,-369,W 1186,1195,-376.4,-369.8,R 1195.3,1202,-377,-370,G 1136.8,1141.4,-371.4,-360.2,G 1141.7,1153.4,-372,-365.6,B 1141.6,1153.4,-365.2,-360,G 1155.2,1161.4,-368.6,-363.5,G 1161.7,1164.6,-370,-364,B 1165,1170,-369.8,-364.4,G 1155.2,1162,-363,-357.7,T 1164.5,1168.4,-364,-359.8,W 1168.7,1171.4,-364,-357,G 1173.6,1178.8,-368.4,-356,B
1179,1184.5,-368,-354.6,T 1184.7,1190.4,-368,-354.8,G 1192.6,1197,-361.5,-354.6,R 1197.3,1202,-361.5,-356.5,R 1192.6,1202,-369,-362.6,G 1155.2,1158.8,-357.3,-352.8,W 1161.2,1164.3,-359.4,-353.6,G 1164.5,1168.4,-359.4,-353.6,G 1137,1153.8,-357,-350.4,R 1137,1146.8,-349,-342.2,B 1147,1153.8,-346,-342.4,G 1138.5,1146.8,-339.2,-334.5,B 1147,1153.8,-342,-336.4,T 1137,1153.8,-334.2,-330.9,G 1155.2,1158.8,-352.4,-344.2,B 1160.2,1167.8,-352.4,-342,W 1168.2,1175.8,-352.4,-345.4,G 1176,1179.5,-352.4,-346.2,B 1179.7,1184,-352.6,-346,G 1184.2,1190.6,-352.6,-346,G
1192.6,1200,-352.6,-346,G 1172,1181,-345,-341.2,R 1181.2,1184.6,-345.5,-339.7,W 1185,1190.4,-345.5,-339.3,G 1192,1196,-345,-339.6,G 1196.2,1200,-345,-339,B 1155.2,1160,-341,-336.5,T 1163.6,1169,-340.6,-337.3,G 1160.3,1163.4,-338,-328.4,W 1163.7,1168.8,-336.9,-330.2,R 1155.2,1160,-333.6,-328.4,T 1171.4,1174.7,-338,-330,G 1175,1185.8,-338,-330,G 1188,1196,-338,-331,G 1197.2,1203,-332.5,-322,B 1164.5,1167.4,-329.6,-320,W 1167.6,1172.6,-329.6,-318.8,G 1175,1181.8,-329,-315,R 1182,1185.8,-328,-317.6,B 1187.6,1191.3,-329,-319,G 1191.5,1195.2,-325,-320.6,B 1190.4,1195,-318.4,-314.6,B
1140,1147.2,-327.4,-319.3,B 1147.5,1152.8,-327.2,-319.3,G 1154.2,1160,-324.4,-319.6,W 1160.3,1163.3,-325,-320,G 1139,1146,-317,-303,W 1147.2,1153.8,-316.6,-311.6,G 1154,1160,-319,-313.4,T 1147.4,1153.6,-307.4,-302,B 1154,1163,-313,-306,B 1165,1168,-314.4,-308,B 1168.2,1174.8,-313.5,-306.6,W 1175,1180,-314,-306.6,G 1168.2,1180,-306.2,-300.6,G 1180.4,1183.2,-311.5,-306,G 1183.4,1187,-313,-304.8,B 1187.4,1195,-307,-300.6,B 1187.4,1195,-314,-307.4,T'''.split()
H=[]
for q in R:
    a=q.split(',');H.append([float(v) for v in a[:4]]+[a[4]])
# no two houses overlap by more than a hand
for i in range(len(H)):
    for j in range(i):
        a,b=H[i],H[j];ox=min(a[1],b[1])-max(a[0],b[0]);oz=min(a[3],b[3])-max(a[2],b[2])
        if ox>.15 and oz>.15:print('overlap',a,b)
import json
row=r"""
 // ---- the settlement east of the lane: one entry per roof seen from above
 {const HS=@@;const F=frame(1130,-400,1,0,0);let s=23;const n=()=>{s=s*16807%2147483647;return s/2147483647},hit=(x,z)=>x<1136.6||HS.some(q=>x>q[0]-.05&&x<q[1]+.05&&z>q[2]-.05&&z<q[3]+.05);
  const PAINT=['#c9b78f','#b9a99a','#a9b7b0','#c2a6a0','#b7b3a8','#9fb0bd','#cbbd9d','#bcae8c','#c4b3b8','#a8a294'],SH={G:['#77736b','#837c70','#6c675e','#7f776c'],T:['#8f7f66','#97866e'],R:['#7d6354','#846a5a'],B:['#4a6294','#546d9c','#435a86'],W:['#c9c8c2','#d2d0c8']};
  // concrete paving of the gallis, slab by slab, with a covered drain down the middle of the long ones
  for(let x=1136.6;x<1203;x+=3)for(let z=-404;z<-300;z+=3){const cx=x+1.5,cz=z+1.5;if(cz<-404.8-(cx-1133)*.297+8||cz>-303&&cx>1147&&cx<1168)continue;const y=ter(cx,cz);F.B('conc',['#8f8b82','#97928a','#89857d','#9b958a'][n()*4|0],x-1130,x+2.985-1130,y-.3,y+.1+n()*.012,z+400,z+2.985+400)}
  const drain=(x0,z0,x1,z1)=>{const L=hypot(x1-x0,z1-z0),m=Math.round(L/.62);for(let i=0;i<m;i++){const k=(i+.5)/m,x=lerp(x0,x1,k),z=lerp(z0,z1,k),y=ter(x,z),A=Math.abs(x1-x0)>Math.abs(z1-z0),a=A?.29:.2,b=A?.2:.29;F.B('conc',i%7==3?'#4b4842':i%2?'#a7a197':'#9f998f',x-a-1130,x+a-1130,y,y+.13+.01*(i%3),z-b+400,z+b+400)}};
  drain(1131,-358.6,1154,-358.6);drain(1154.5,-379,1154.5,-329.5);drain(1131.5,-329.3,1154,-329.3);drain(1171.4,-382,1172.3,-354);drain(1161.5,-353.2,1202,-353.4);drain(1191.5,-368,1191.5,-340);drain(1186.8,-338,1186.8,-316);
  for(const[x0,x1,z0,z1,k]of HS){const W=x1-x0,D=z1-z0,cx=(x0+x1)/2,cz=(z0+z1)/2,y=ter(cx,cz),two=n()<(W*D>22?.62:.35),h=two?5+n()*.7:2.85+n()*.5,P=PAINT[n()*10|0],P2=n()<.5?P:PAINT[n()*10|0],u0=x0-1130,u1=x1-1130,w0=z0+400,w1=z1+400;solidBox(x0,x1,z0,z1,h);
   F.B('conc',P,u0,u1,y-.3,y+min(h,2.8),w0,w1);if(two){F.B('conc','#8f897d',u0-.03,u1+.03,y+2.72,y+2.86,w0-.03,w1+.03);F.B('conc',P2,u0+.02,u1-.02,y+2.86,y+h,w0+.02,w1-.02)}F.B('conc','#6f6a60',u0-.02,u1+.02,y-.3,y+.42,w0-.02,w1+.02);
   // the roof: ridged sheet, or a tarpaulin held down with bricks and bamboo
   const e=.16,tilt=(n()-.5)*.35,ax=W>D?0:1,G=new THREE.BoxGeometry(W+2*e,.03,D+2*e,k=='B'?9:Math.round((ax?D:W)*(ax?0:6))||1,1,k=='B'?9:ax?Math.round(D*6):1),p=G.attributes.position,f=n()*9;for(let i=0;i<p.count;i++){const X=p.getX(i),Z=p.getZ(i),q=ax?X/W:Z/D;p.setY(i,p.getY(i)+.18+q*tilt+(k=='B'?.05*Math.sin(X*2.1+f)*Math.cos(Z*1.7+f)-.03*Math.sin(X*4.3+Z*3.1):.022*Math.sin((ax?Z:X)*18.85)))}G.computeVertexNormals();
   F.G(k=='B'?'leaf':k=='W'?'plain':'old',SH[k][n()*SH[k].length|0],G.translate(cx-1130,y+h,cz+400));F.B('conc',P2,u0+.06,u1-.06,y+h-.02,y+h+.1,w0+.06,w1-.06);
   for(let i=0;i<(k=='B'?7:3);i++){const X=u0+.4+n()*(W-.8),Z=w0+.4+n()*(D-.8),q=y+h+.18+(ax?(X+1130-cx)/W:(Z-400-cz)/D)*tilt;F.B('plain',['#8a5a44','#8f8b84','#7a4a3a'][i%3],X-.12,X+.12,q,q+.1,Z-.06,Z+.06)}
   if(n()<.24){const X=u0+W*(.25+n()*.5),Z=w0+D*(.25+n()*.5);F.G('plain','#1f2226',new THREE.CylinderGeometry(.46,.5,1,12).translate(X,y+h+.75,Z));F.B('conc','#8d877c',X-.55,X+.55,y+h,y+h+.26,Z-.55,Z+.55)}else if(n()<.2){const X=u0+W*.3,Z=w0+D*.6;F.B('metal','#8b8f92',X-.025,X+.025,y+h,y+h+.95,Z-.025,Z+.025);F.G('metal','#b9bcbc',new THREE.SphereGeometry(.36,12,5,0,2*PI,0,.8).rotateX(2.2).translate(X,y+h+1.12,Z+.24))}
   // the sides that face open ground get doors, windows, pipes and steps
   for(let sd=0;sd<4;sd++){const L=sd<2?W:D,dx=sd==2?-1:sd==3?1:0,dz=sd==0?-1:sd==1?1:0,at=a=>sd<2?[x0+a,sd?z1:z0]:[sd==2?x0:x1,z0+a];
    // a: along the wall, o: how far it stands out
    const bx=(m,c,a,b,ya,yb,oa,ob)=>{const A=at(a),B=at(b),X=[A[0]+dx*oa,B[0]+dx*ob],Z=[A[1]+dz*oa,B[1]+dz*ob];F.B(m,c,min(...X)-1130,max(...X)-1130,y+ya,y+yb,min(...Z)+400,max(...Z)+400)};
    for(let a=.25+n()*.4;a+1<L;){const [X,Z]=at(a+.5),free=!hit(X+dx*.65,Z+dz*.65),up=free||!hit(X+dx*.25,Z+dz*.25);if(!free){a+=1.1;continue}const q=n();
     if(q<.45){const c=['#3f5f6d','#6b4a35','#51604a','#7a7d80','#8c3f36','#4b4f57'][n()*6|0];bx('plain','#cfc8ba',a-.06,a+.94,.1,2.14,0,.035);bx('plain',n()<.3?'#17130f':c,a,a+.88,.12,2.08,.02,.05);bx('plain','#26211c',a+.1,a+.78,.3,1.05,.05,.056);bx('conc','#8a857b',a-.1,a+.98,0,.22,0,.34);if(n()<.5)bx('old','#7d776d',a-.25,a+1.15,2.24,2.29,0,.62);if(n()<.35){const[X,Z]=at(a+1.26);F.G('plain',['#2f5a9a','#7d3a34','#3a6a52','#33363a'][n()*4|0],new THREE.CylinderGeometry(.2,.17,.52,14).translate(X+dx*.26-1130,y+.38,Z+dz*.26+400))}a+=1.7+n()*.8}
     else if(q<.75){bx('plain','#c9c4b8',a-.05,a+.95,1.05,2.05,0,.04);bx('plain','#20262a',a,a+.9,1.1,2,.02,.05);for(let i=0;i<7;i++)bx('metal','#3a3835',a+.03+i*.14,a+.05+i*.14,1.08,2.02,.06,.08);for(const v of[1.08,1.55,2])bx('metal','#3a3835',a,a+.9,v,v+.02,.06,.08);a+=1.6+n()}
     else{bx('metal','#8d9195',a,a+.07,.1,h-.05,.03,.1);if(n()<.4)bx('metal','#6d7274',a+.25,a+.6,1.3,1.75,0,.14);a+=.8+n()}}
    if(two)for(let a=.4+n()*.6;a+1.1<L;a+=1.9+n()*1.2){const[X,Z]=at(a+.5);if(hit(X+dx*.65,Z+dz*.65))continue;bx('plain','#c4beb2',a-.05,a+1.05,3.55,4.6,0,.04);bx('plain','#1f262b',a,a+1,3.6,4.55,.02,.05);if(n()<.5){for(let i=0;i<8;i++)bx('metal','#34312e',a-.05+i*.15,a-.03+i*.15,3.45,4.65,.28,.3);for(const v of[3.45,4.05,4.63])bx('metal','#34312e',a-.05,a+1.05,v,v+.02,.05,.3);if(n()<.6)for(let i=0;i<3;i++)bx('leaf',['#b84a4a','#3f6fae','#d9d3c4','#c9a23a','#5b8f6a'][n()*5|0],a+.05+i*.33,a+.32+i*.33,3.05+n()*.2,3.7,.31,.325)}}}}
  // the concrete gate over the second galli: beam, pale board, posts, leaning planks, broken brick along the wall
  {const y=ter(1130.4,-329.8),B=(m,c,xa,xb,ya,yb,za,zb)=>F.B(m,c,xa-1130,xb-1130,y+ya,y+yb,za+400,zb+400);B('conc','#a39c8e',1130.2,1130.5,4,4.45,-331.7,-327.9);B('plain','#6a4c3c',1130.18,1130.52,4.42,4.47,-331.7,-327.9);B('plain','#c4c2ba',1130.12,1130.2,3.42,4.02,-331.65,-327.95);for(const z of[-331.62,-328.2])B('conc','#928b7e',1130.15,1130.45,-.1,4.2,z,z+.24);
   for(let i=0;i<9;i++){const z=i<5?-331.45+i*.03:-328.25-i*.03,x=i<5?1131.4+i*.24:1136.2+i*.22,L=2.2+n()*.7,l=i<5?1:-1;F.G('plain',['#8d7a62','#7a6a57','#9c8b74'][i%3],new THREE.BoxGeometry(.13,L,.03).rotateX(l*.2).rotateZ((n()-.5)*.1).translate(x-1130,y+L/2+.05,z+l*.32+400))}
   for(let i=0;i<150;i++){const x=1130.7+n()*5.2,q=n(),z=-328.25-q*.95,h=.42*(1-q)*(.6+.4*Math.sin(x*3)),a=.12+n()*.14;F.G('conc',['#8a5f4c','#9a8d7e','#7c5646','#a39a8c'][i%4],new THREE.BoxGeometry(a*1.5,a*.7,a).rotateY(n()*6).rotateX(n()-.5).translate(x-1130,y+.36+h*n(),z+400))}}
  // wires sagging across the gallis
  for(const[xa,za,xb,zb]of[[1137,-358.4,1154.5,-358.8],[1154.4,-378,1154.6,-359],[1154.4,-358,1154.6,-331],[1137,-329,1154,-329.6],[1171.2,-381,1172,-356],[1162,-353.2,1191,-353.2],[1191.5,-367,1191.5,-341]]){const Y=ter(xa,za)+4.4;for(let k=0;k<3;k++){let P=null;for(let i=0;i<=8;i++){const a=i/8,x=lerp(xa,xb,a)+(k-1)*.16,z=lerp(za,zb,a)+(k-1)*.12,Yh=Y+k*.18-1.4*a*(1-a)*(.7+k*.2);if(P)rod(F,[P[0]-1130,P[1],P[2]+400],[x-1130,Yh,z+400],.011,'#1f1e1d');P=[x,Yh,z]}}}
 }
""".replace('@@',json.dumps(H,separators=(',',':')))
a="\n /* teal curved glass front and white blade below the flats at z -89 */"
assert t.count(a)==1;t=t.replace(a,row.rstrip('\n')+a)
r('window.__city={PG,','window.__city={BL,PG,')
open(f,'w').write(t);print(len(H),'houses')
