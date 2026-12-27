"""pumps: petrol stations: a canopy on posts with its islands and a price board, on the forecourt beside the street."""
import math,re,shapely,shapely.affinity
from core import Fr,item,h01
BR=[(r'indian ?oil|iocl','#f26a21','#1d3f8f'),(r'hindustan|\bhp\b|hpcl','#1d4fa0','#d8262c'),(r'bharat|bpcl|\bbp\b','#f4c522','#1b6fb4'),(r'shell','#f7cf1d','#d8262c'),(r'jio|reliance|nayara|essar','#1f8a4c','#1d3f8f')]
def pump(f,w,d,a,b):
    h=5.2;f.put('box',0,-1.6,0,w,1.82,d,'#8f8e89');f.put('box',0,h,0,w,.95,d,'#f1f0ea');f.put('box',0,h+.15,0,w+.12,.45,d+.12,a);f.put('box',0,h+.6,0,w+.1,.14,d+.1,b);n=2 if w>9 else 1
    for i in range(n):
        u=((i+.5)/n-.5)*w*.8;f.put('box',u,0,0,1.1,.28,d*.62,'#c9c7bf');f.put('box',u,0,0,.42,h,.42,'#e4e2da')
        for e in(-1,1):f.put('box',u,.28,e*d*.2,.62,1.75,.95,'#eceae4');f.put('box',u,1.35,e*d*.2,.66,.5,.99,a)
def make(A):
    items,skip,n=[],{},0
    def no(r):skip[r]=skip.get(r,0)+1
    L=[q for q in A.raw.cut('place',A.k) if q['basic_category'] in('gas_station','fueling_station') and (q['confidence'] or 0)>=.75 and q['operating_status']!='permanently_closed' and not re.search(r'cng|\bev\b|charg|gas agency|lpg|bharat gas|hp gas|indane',q['name'],re.I)]
    for q in sorted(L,key=lambda q:(round(q['g'].x,1),round(q['g'].y,1))):
        n+=1;c=q['g']
        if any(math.dist((c.x,c.y),(o['x'],o['z']))<70 for o in items):no('the same place twice');continue
        a,b=next(((a,b) for r,a,b in BR if re.search(r,q['name'],re.I)),('#d8262c','#1d3f8f'));best=None
        # on the outline of the canopy or kiosk the map shows, else on free ground beside the nearest street
        for j in A.bt.query(c.buffer(26)):
            j=int(j);D=A.bg[j].distance(c)
            if D<26 and 55<=A.ba[j]<=420 and A.B[j][1]<=80 and not A.B[j][4]:
                F=A.front(A.bg[j]);r=shapely.minimum_rotated_rectangle(A.bg[j])
                if F and 6<=min(F[2],F[3]) and max(F[2],F[3])<=26 and A.ba[j]/r.area>.7 and A.rg[A.rt.nearest(r)].distance(r)<16 and not A.why(r,(j,),1.05) and (best is None or D<best[0]):best=(D,F,(j,),r)
        if not best:
            for i in A.rt.query(c.buffer(45)):
                l,hw,k=A.rd[i]
                if k>5 or l.length<16:continue
                s=l.project(c)
                for ds in(0,-6,6,-12,12,-20,20,-28,28):
                    if not 8<s+ds<l.length-8:continue
                    p=l.interpolate(s+ds);e=l.interpolate(s+ds+1);ux,uz=e.x-p.x,e.y-p.y
                    for g in(-1,1):
                        for o in(2.5,5,8):
                            w,d=13,8;x=p.x-uz*g*(hw+o+d/2);z=p.y+ux*g*(hw+o+d/2);D=math.dist((x,z),(c.x,c.y));A_=math.atan2(p.x-x,p.y-z)
                            if D>42 or best and D>=best[0]-1e-6:continue
                            r=shapely.affinity.translate(shapely.affinity.rotate(shapely.box(-w/2,-d/2,w/2,d/2),-math.degrees(A_),origin=(0,0)),x,z)
                            if not A.why(r,(),1.05):best=(D,(x,z,w,d,A_),(),r)
        if not best:no('no free ground beside a street');continue
        _,(x,z,w,d,t),gone,r=best;f=Fr(x,z,t);pump(f,w,d,a,b);A.seat(f,r,.55);A.taken.append(r);items.append(item('pump','place',f,gone,q['name']))
    return {'set':{},'items':items,'skip':skip,'src':n}
