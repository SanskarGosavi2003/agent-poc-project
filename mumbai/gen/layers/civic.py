"""civic: hospitals, schools, police and fire stations told apart from the street: a cross on the roof, the flag on its mast in the yard, a banded porch in the colours of the service. The building itself stays."""
import math,re,shapely,shapely.affinity
from core import Fr,item,h01
K={'hospital':'hospital','specialty_hospital':'hospital','high_school':'school','elementary_school':'school','middle_school':'school','college_university':'school','police_station':'police','fire_station':'fire'}
def flag(f):
    f.put('box',0,-1.6,0,1.8,1.9,1.8,'#b9b0a0');f.put('box',0,.3,0,1.1,.4,1.1,'#d9d2c2');f.put('cyl',0,.7,0,.06,9.3,.06,'#d7d9da')
    for i,c in enumerate(('#138808','#f4f4f0','#ff9933')):f.put('box',.95,8.1+i*.42,0,1.8,.42,.05,c)
    f.put('cyl',.95,8.56,0,.14,.28,.14,'#1a2f7a')
def porch(f,kind):
    a,b={'hospital':('#f3f3ef','#c8202c'),'police':('#1f3f8f','#c8202c'),'fire':('#c8202c','#f4c522')}[kind];w,d,h=7,3.4,3.3
    f.put('box',0,-1.6,0,w,1.8,d,'#b7b0a2')
    for e in(-1,1):f.put('box',e*(w/2-.4),.2,d/2-.4,.4,h-.2,.4,'#dcd6c8');f.put('box',e*(w/2-.4),.2,-d/2+.4,.4,h-.2,.4,'#dcd6c8')
    f.put('box',0,h,0,w+.4,.75,d+.4,a);f.put('box',0,h+.25,0,w+.46,.24,d+.46,b)
    if kind=='hospital':f.put('box',0,h+.8,d/2-.2,.5,1.7,.2,b);f.put('box',0,h+1.4,d/2-.2,1.7,.5,.2,b)
def make(A):
    items,skip,n=[],{},0
    def no(r):skip[r]=skip.get(r,0)+1
    for q in sorted((q for q in A.raw.cut('place',A.k) if q['basic_category'] in K and (q['confidence'] or 0)>=.8 and q['operating_status']!='permanently_closed'),key=lambda q:(round(q['g'].x,1),round(q['g'].y,1))):
        n+=1;c=q['g'];k=K[q['basic_category']]
        if re.search(r'clinic|dr\.? |dental|class|tuition|tutor|coaching|academy|institute|eye|homeo|physio|vet',q['name'],re.I):no('a practice or class inside another building');continue
        if any(math.dist((c.x,c.y),(o['x'],o['z']))<60 and o['name']==q['name'] for o in items) or any(math.dist((c.x,c.y),(o['x'],o['z']))<35 for o in items):no('the same place twice');continue
        b=[(A.bg[j].distance(c),int(j)) for j in A.bt.query(c.buffer(14)) if A.ba[j]>140];b=[x for x in b if x[0]<14]
        if not b:no('no building at that point');continue
        i=min(b)[1];w,d=(2,2) if k=='school' else(7.4,3.8);best=None;e=shapely.get_exterior_ring(max(getattr(A.bg[i],'geoms',[A.bg[i]]),key=lambda g:g.area));P=shapely.get_coordinates(e);m=A.bg[i].centroid
        for u,v in zip(P[:-1],P[1:]):
            L=math.dist(u,v)
            if L<w+1:continue
            nx,nz=(v[1]-u[1])/L,-(v[0]-u[0])/L
            if A.bg[i].contains(shapely.Point((u[0]+v[0])/2+nx*.3,(u[1]+v[1])/2+nz*.3)):nx,nz=-nx,-nz
            for t in(.5,.3,.7):
                for o in((d/2+.15,) if k!='school' else(6,4,9)):
                    x=u[0]+(v[0]-u[0])*t+nx*o;z=u[1]+(v[1]-u[1])*t+nz*o;a=math.atan2(nx,nz);s=A.rg[A.rt.nearest(shapely.Point(x,z))].distance(shapely.Point(x,z)) if len(A.rg) else 99
                    if best and s>=best[0] or math.dist((x,z),(c.x,c.y))>55:continue
                    r=shapely.affinity.translate(shapely.affinity.rotate(shapely.box(-w/2,-d/2,w/2,d/2),-math.degrees(a),origin=(0,0)),x,z)
                    if not A.why(r,(),1.2):best=(s,x,z,a,r)
        if not best:no('no room before the building');continue
        _,x,z,a,r=best;f=Fr(x,z,a);flag(f) if k=='school' else porch(f,k);A.seat(f,r);A.taken.append(r);items.append(item(k,'place',f,(),q['name']))
    return {'set':{},'items':items,'skip':skip,'src':n}
