# shop bays without a trustworthy listing: open or shut, with a plain painted board and no name
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("b.cl=new Map;for(let i=0;i<(b[6]?.length??0);i+=3)b.cl.set(b[6][i]*200+b[6][i+1],b[6][i+2]);","b.cl=new Map;b.un=new Set;for(let i=0;i<(b[6]?.length??0);i+=3){let v=b[6][i+2];const k=b[6][i]*200+b[6][i+1];if(v>=20){b.un.add(k);v-=20;if(v>8)continue}b.cl.set(k,v)}")
r("if(kn<7&&h2>.6&&road>1.6)q('awn',2+floor(h*6))}}","if(kn<7&&h2>.6&&road>1.6)q('awn',2+floor(h*6))}if(free&&b.un.has(i*200+a))q('board',2+floor(fr1(h*7.3+h2*3.1)*6))}")
r(" awn:[part("," board:[bx('#ffffff',0,.79,.07,.985,.2,.05),bx('#d9d4c8',0,.795,.1,.93,.015,.012),bx('#d9d4c8',0,.97,.1,.93,.012,.012),bx('#55504a',0,.785,.09,1,.012,.07)],\n awn:[part(")
r("const KN=Object.keys(KG),KMX={","const KN=Object.keys(KG),KMX={board:2600,shop:2600,awn:2000,stuff:2000,")
open('app.html','w').write(s)
