# up58: Priti Apartment gate moved to its real place and the watchman's cabin built.
# Position worked out from three views of the gate (same sight lines crossed): name pillar z -317.1 to -319.5, double pillar z -320.6 to -323.7, block corner z -322.7, cabin z -310.3 to -314.5.
# Seen: pillars, cabin front and side, corner of the block. Estimated: the cabin's back.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
r("walls:[[8.5,52],[3.3,5.7,3.4],[9.3,12.4,3.4]]","walls:[[12.7,52],[7.1,9.5,1.9],[10.95,14.05,1.9],[.3,4.5,1.9]]")
r("const A=3.3,W=2.35,Hb=1.35,Rr=W/2,w=3.4","const A=7.1,W=2.35,Hb=1.35,Rr=W/2,w=1.9")
r("const D=9.3;","const D=10.95;")
r("body(-645,1146,TOP,WH,9.5);wall(WH,-645,","body(-174,1146,TOP,WH,7);wall(WH,-174,")
r("body(70,1200,TOP,WH,9.5)","body(70,1200,TOP,WH,7)");r("body(192,1100,TOP,WH,9.5)","body(192,1100,TOP,WH,7)")
r("win(-360,-190,60,205,3,'#4a4640');win(0,140,60,205,2,'#4a4640');pipe(-470,","win(12,212,138,284,3,'#4a4640');pipe(-160,")
r("flat(-645,1146);cages([[-370,-180,50,215,","flat(-174,1146);cages([[5,225,128,292,")
r(".translate(u(-420),v(195),.55)",".translate(u(-150),v(212),.75)")
r("roof(-640,40,","roof(-165,40,");r("B('plain','#2f5f9a',-640,40,","B('plain','#2f5f9a',-165,40,")
# Priti's corner: dish, arched grille, rag-and-sheet roof with rubble on it, crates, drum, knotted tarpaulin, scalloped wall behind the pillar
i=t.index("  F.G('metal','#b9b3a4',new THREE.SphereGeometry(.48,");j=t.index("B('plain','#2f5f9a',-165,40,",i);j=t.index(";",j)+1
t=t[:i]+"""  F.G('leaf','#cfc4b4',new THREE.SphereGeometry(.62,26,8,0,7,0,.72).rotateX(-PI/2-.3).rotateY(-.5).translate(u(-62),v(258),.95));rod(F,[u(-62),v(272),.42],[u(-62),v(306),.05],.022,'#4a4641');rod(F,[u(-62),v(278),.42],[u(-66),v(248),.98],.012,'#4a4641');
  for(const h of[0,3.3,6.6,9.9])for(let k=0;k<4;k++)for(const s of[1,.6])F.G('metal','#3f3b37',new THREE.TorusGeometry(.29*s,.012,5,14,PI).translate(u(5)+(k+.5)*(u(225)-u(5))/4,v(160)+h,.51));B('plain','#6e5a50',11,105,228,284,.4,.46);B('plain','#6e5a50',155,219,228,284,.4,.46);B('plain','#c9c9c4',115,147,254,282,.3,.44);
  const RG=(a,b)=>lerp(v(362),v(448),b)-.06*Math.sin(a*2.7)*b-.05*Math.sin(a*9+b*5);{const G=new THREE.PlaneGeometry(1,1,44,12),p=G.attributes.position,a0=u(-172),a1=u(132);for(let i=0;i<p.count;i++){const a=lerp(a0,a1,p.getX(i)+.5),b=.5-p.getY(i);p.setXYZ(i,a,RG(a,b),b*2.7)}G.computeVertexNormals();F.G('leaf','#a89c8b',G);for(let i=0;i<46;i++){const a=qr(a0+.15,a1-.15),b=qr(.08,.9),s=qr(.05,.16);F.G(i%4?'old':'plain',['#8d7f70','#6b5f55','#b7ab9c','#b06a5c','#6d86a0'][i%5],new THREE.BoxGeometry(s*1.7,s*.4,s).rotateY(qr(0,6)).translate(a,RG(a,b)+s*.2,b*2.7))}
   const E=new THREE.PlaneGeometry(1,1,60,3),q0=E.attributes.position;for(let i=0;i<q0.count;i++){const a=lerp(a0,a1,q0.getX(i)+.5),b=.5-q0.getY(i);q0.setXYZ(i,a,RG(a,1)-b*(.13+.05*Math.sin(a*5.3)+.04*Math.sin(a*13)),2.7+.05*Math.sin(a*17))}E.computeVertexNormals();F.G('leaf','#7d8791',E);
   const C=new THREE.CylinderGeometry(1,1,1.9,26,22,true),c=C.attributes.position;for(let i=0;i<c.count;i++){const y=c.getY(i)/1.9+.5,A=Math.atan2(c.getZ(i),c.getX(i)),r=(.2+.17*Math.abs(y-.52)*2)*(1+.16*Math.sin(A*7+y*3)+.07*Math.sin(A*13));c.setXYZ(i,a0+.85+Math.cos(A)*r,y*1.9+.05,2.45+Math.sin(A)*r*.6)}C.computeVertexNormals();F.G('leaf','#4d79a8',C);rod(F,[a0+.6,0,2.6],[a0+.6,2.1,2.6],.035,'#c4683a');
   for(let k=0;k<3;k++)for(let h=0;h<4-k%2;h++){const a=a0+1.75+k*.58,c=['#2f3a4a','#7a3036','#2b3f55'][(h+k)%3];F.B('plain',c,a,a+.52,h*.31,h*.31+.29,1.3,1.75);for(let s=0;s<3;s++)F.B('plain','#1c1e22',a+.04,a+.48,h*.31+.05+s*.08,h*.31+.085+s*.08,1.75,1.756)}F.G('plain','#4a7393',new THREE.CylinderGeometry(.27,.27,.75,20).translate(a0+2.2,.38,2.2))}
"""+t[j:]
i=t.index("   F.B('plain','#d3d0c6',.1,1.9,0,2.5,.2,2.4);");j=t.index("   for(const x of[2.35,2.95]){",i)
t=t[:i]+"""   // watchman's cabin: cement front with a second pair of tiled arches, white tiled side with a window and a rail facing the drive
   {const C0=.3,C1=4.5;solid('conc','#a9a69d',C0,C1,-.2,2.75,-1.6,1.86);F.B('conc','#a9a69d',C0,C1,0,2.75,1.8,1.9);roof(px(C0-.1),px(C1+1.5),py(2.95),py(2.72),-1.8,2.3,'#a3a19a',.03);
    band(C0,C0+3.1,1.25);for(const a of[C0,C0+1.55]){rect('#2d3234',px(a),px(a+1.55),py(2.03),py(1.25));rect('#b98f5c',px(a),px(a+1.55),py(1.62),py(1.42));layS(new THREE.ShapeGeometry(arch(a,1.55,1.25,.775),20),2);solid1(arch(a,1.55,1.25,.775))}
    F.B('plain','#d9d8d2',C1,C1+.03,.05,2.7,-1.6,1.8);for(let y=.2;y<2.7;y+=.2)F.B('plain','#bdbbb4',C1+.03,C1+.034,y,y+.012,-1.6,1.8);F.B('gl','#2f383b',C1+.03,C1+.05,.95,1.85,-.5,.8);F.B('plain','#e4e2dc',C1+.03,C1+.12,1.85,1.95,-.6,.9);for(let k=0;k<9;k++)F.B('metal','#8d8a84',C1+.06,C1+.075,.95,1.85,-.45+k*.15,-.435+k*.15);
    rail(C1+.05,C1+1.5,1.85,1.85,1.05,'#8d9093',7);rod(F,[C1+1.5,0,1.85],[C1+1.5,2.75,1.85],.035,'#8d9093');rod(F,[C1+1.5,0,-1.5],[C1+1.5,2.8,-1.5],.035,'#8d9093')}
"""+t[j:]
r("for(const x of[2.35,2.95]){F.B('plain','#8a5f55',x,x+.45,.42,.47,1.2,1.65);F.B('plain','#8a5f55',x,x+.45,.47,.9,1.2,1.25);for(const a of[0,.4])for(const b of[1.2,1.6])","for(const x of[4.75,5.35]){F.B('plain','#8a5f55',x,x+.45,.42,.47,-1.2,-.75);F.B('plain','#8a5f55',x,x+.45,.47,.9,-1.2,-1.15);for(const a of[0,.4])for(const b of[-1.2,-.8])")
r("const solid=(s,c)=>F.G('plain',c,new THREE.ExtrudeGeometry","const solid1=s=>F.G('plain','#4a4f51',new THREE.ExtrudeGeometry(s,{depth:.09,bevelEnabled:false,curveSegments:20}).translate(0,0,1.9)),pil=(s,c)=>F.G('plain',c,new THREE.ExtrudeGeometry")
r("w);solid(arch(","w);pil(arch(",2)
r("({limb,wire,litter,F,","({limb,wire,litter,solid,F,")
open(f,'w').write(t)
