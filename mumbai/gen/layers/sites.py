"""sites: building sites: a concrete frame going up floor by floor, a tower crane over it, blue sheets round the edge."""
import math,shapely,shapely.affinity
from core import Fr,item,h01,HX,HZ
def frame(f,w,d,t):
    n=3+int(t*9);H=3.3;c='#a9a59c';f.put('box',0,-1.6,0,w,1.8,d,'#8f8b82');nx=max(2,round(w/6)+1);nz=max(2,round(d/6)+1)
    for i in range(n):
        y=.2+i*H;f.put('box',0,y+H-.25,0,w,.25,d,c)
        for a in range(nx):
            for b in range(nz):
                if 0<a<nx-1 and 0<b<nz-1:continue
                f.put('box',(a/(nx-1)-.5)*(w-.7),y,(b/(nz-1)-.5)*(d-.7),.5,H-.25,.5,'#b4b0a6')
        if i<n-3:                                     # lower floors are walled in already
            for e in(-1,1):f.put('box',0,y,e*(d/2-.3),w-1.2,H*.45,.2,'#a0563c');f.put('box',e*(w/2-.3),y,0,.2,H*.45,d-1.2,'#a0563c')
    y=.2+n*H
    for a in range(nx):
        for b in range(nz):f.put('box',(a/(nx-1)-.5)*(w-.7),y,(b/(nz-1)-.5)*(d-.7),.12,1.1,.12,'#7a4a34')
    for e in(-1,1):f.put('box',0,.2+(n-2)*H,e*(d/2+.25),w,H*1.7,.06,'#3f7f5c')      # green netting on the top floors
    return y
def crane(f,u,v,h,t):
    c='#e3b71f';J=26+t*10;a=t*math.tau;s,k=math.sin(a),math.cos(a);f.put('box',u,-1.6,v,3.4,2,3.4,'#9a968c');m=6
    for i in range(m):
        for e in(-1,1):
            for g in(-1,1):f.put('box',u+e*.75,.4+h*i/m,v+g*.75,.16,h/m,.16,c)
        for q in(.0,.5):
            y=.4+h*(i+q)/m
            for e in(-1,1):f.put('box',u+e*.75,y,v,.1,.1,1.6,c);f.put('box',u,y,v+e*.75,1.6,.1,.1,c)
    y=h+.4;f.put('box',u,y,v,1.9,.5,1.9,c);f.put('box',u+1.3*k,y+.4,v-1.3*s,1.3,1.9,1.3,'#e9e7e0');f.put('box',u,y+.5,v,.5,6,.5,c)
    for g in(-.5,.5):f.put('box',u+s*J/2+k*g,y+.6,v+k*J/2-s*g,.14,.14,J,c,a)
    f.put('box',u+s*J/2,y+1.6,v+k*J/2,.14,.14,J,c,a);f.put('box',u-s*5,y+.6,v-k*5,1,.3,10,c,a);f.put('box',u-s*8.6,y-1.2,v-k*8.6,1.6,2,2,'#8d8a82',a);f.put('box',u+s*J*.6,y-h*.3,v+k*J*.6,.05,h*.3+.6,.05,'#33363a')
def make(A):
    items,skip,n=[],{},0
    def no(r):skip[r]=skip.get(r,0)+1
    for q in sorted((q for q in A.raw.cut('land_use',A.k) if q['class']=='construction'),key=lambda q:(round(q['g'].centroid.x,1),round(q['g'].centroid.y,1))):
        g=q['g'];n+=1
        if g.area<350:no('too small a plot');continue
        i=g.buffer(-4);c=i.representative_point() if not i.is_empty else None
        if c is None:no('too narrow a plot');continue
        ang=0;r=shapely.minimum_rotated_rectangle(g);F=A.front(g)
        if not F:no('too narrow a plot');continue
        a=F[4];best=None
        pts=[c]+[shapely.Point(x,z) for x in(g.bounds[0]+(g.bounds[2]-g.bounds[0])*k/6 for k in range(1,6)) for z in(g.bounds[1]+(g.bounds[3]-g.bounds[1])*k/6 for k in range(1,6))]
        for w,d in((34,22),(26,18),(20,16),(15,13)):
            for p in pts:
                if not i.contains(p):continue
                R=shapely.affinity.translate(shapely.affinity.rotate(shapely.box(-w/2-4.4,-d/2-.6,w/2+.6,d/2+.6),-math.degrees(a),origin=(0,0)),p.x,p.y)
                if g.contains(R) and not A.why(R,(),4):best=(p,w,d,R);break
            if best:break
        if not best:no('no free ground: built up already');continue
        p,w,d,R=best;t=h01(A.k,round(p.x),round(p.y));f=Fr(p.x,p.y,a);y=frame(f,w,d,t);y0=A.ter(p.x,p.y);top=max([A.B[j][1]/10+A.ter(A.bg[j].centroid.x,A.bg[j].centroid.y) for j in A.bt.query(p.buffer(58),'intersects')],default=0)-y0;h=max(y+11+t*6,top+4)
        if h<72 and max(abs(p.x)-HX,abs(p.y)-HZ)<-58:crane(f,-w/2-2.4,0,h,h01(round(p.x),round(p.y)))   # over every roof its arm can reach; none where a tower stands too near
        A.seat(f,R);A.taken.append(R);items.append(item('site','land_use',f,(),q['name']))
    return {'set':{},'items':items,'skip':skip,'src':n}
