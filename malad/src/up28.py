# road tone, divider, palms, street trees, traffic and station sheets tuned against the drive footage
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("speck(g,w,h,'#66666a',['#646468'],10);g.fillStyle='rgba(120,105,85,.35)'","speck(g,w,h,'#4c5059',['#4a4e57'],10);g.fillStyle='rgba(112,104,92,.3)'")
r("g.fillStyle='#dcd9d0';for(const q of[1,2])g.fillRect(w*q/3-1.2,0,2.4,h*.28);g.globalAlpha=.75","g.fillStyle='#b4b3ae';for(const q of[1,2])g.fillRect(w*q/3-.9,0,1.8,h*.26);g.globalAlpha=.6")
r("speck(g,w,h,'#68676a',['#666568'],10)","speck(g,w,h,'#5a5c62',['#585a60'],10)")
r("'#a7a096',['#9a9389','#b1aba0','#8b857c'],2600,3)","'#928e87',['#8c8881','#98948d','#86827b'],2600,3)")
r("g.globalAlpha=[.55,.5,.5,.25][i];g.fillStyle=k?'#a99a62':'#35332f'","g.globalAlpha=[.3,.12,.22,.08][i];g.fillStyle=k?'#a99a62':'#35332f'")
r("w=s*.62*(1-.45*t)","w=s*.46*(1-.5*t)");r("return part(g,'#5c7540')};","return part(g,'#4f6338')};")
r("[240,520,.45,.2],[520,590,.35,.3]","[240,310,.12,.3],[310,425,.4,.2],[425,500,.12,.3],[500,520,.4,.2],[520,590,.35,.3]")
r("[20,230,.3,.95]","[20,150,.3,.95],[150,240,.12,.95]")
r("&&e.k<6&&e.L>6});let c=0;","&&e.k<6&&e.L>6});{const q=nearE.filter(e=>LKD(e.r));for(let i=0;i<3;i++)nearE.push(...q)}let c=0;")
r("[0,28,112,'#2e8fc9',2.6,0,4.2],","[0,28,112,'#2e8fc9',2.6,0,4.2],[1,196,232,'#2b6f94',3,0,2.6],[0,150,222,'#2e8fc9',2.6,0,3.4],")
r("const vpick=t=>","for(const G of new Set([VM.auto.hi.geometry,VM.auto.mid.geometry,VM.auto.g,VM.auto.pg]))if(G){G.computeBoundingBox();const P=G.attributes.position,C=G.attributes.color,b=G.boundingBox,h=b.max.y-b.min.y;for(let i=0;i<P.count;i++){const r=C.getX(i),g=C.getY(i),B=C.getZ(i);if((P.getY(i)-b.min.y)/h<.56&&r>g&&g>B*1.7&&r>.12){const k=.05;C.setXYZ(i,k,k,k*1.05)}}C.needsUpdate=true}\nconst vpick=t=>")
open('app.html','w').write(s)
