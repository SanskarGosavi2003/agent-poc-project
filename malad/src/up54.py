# up54: new two-wheelers (Bajaj Pulsar 135, Yamaha RX, Honda Dio; see credits.txt), stands up, wheels that turn. Models made by vehicles/conv2.js and pack2.py.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]);t=t.replace(a,b)
r("[['bike',.62],['scoot',.38]]","[['bike',.4],['rx',.2],['scoot',.4]]")
# wheels are separate parts in the close model and are found by their circle in the distant one
r("t=wheelTag(g,L&&g!==v.hi.geometry?v.ax:ax);done.set(g,t)}","t=wheelTag(g,L&&g!==v.hi.geometry?v.ax:ax);if(v.t==2){const j=VJ[v.k],P=g.attributes.position,T=g.attributes.aW,nb=atob(j.body.p).length/6;let m=0;for(let i=0;i<P.count;i++){T.setXYZ(i,0,0,0);j.wh.forEach(([x,z,R],q)=>{if((L||i>=nb)&&abs(P.getX(i))<.08&&hypot(P.getY(i)-R,P.getZ(i)-z)<R*(L?1.04:1.2)){T.setXYZ(i,R,z,1);m++}})}t=[j.wh.map(([x,z,R])=>[R,z,R]),m]}done.set(g,t)}")
r("bike:170,scoot:150}","bike:170,rx:150,scoot:150}")
open(f,'w').write(t)
