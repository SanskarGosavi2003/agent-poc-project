"""harbour: jetties where the map has them, on their own line and width, and boats lying at them: fishing boats at the koliwadas, launches at the ferry landings.
The jetties are the map's; how many boats lie there today is the generator's guess, as with parked cars."""
import math,shapely,shapely.affinity
from core import Fr,item,h01
STONE=('#b3ada0','#8b867b');WOOD=('#8a6f50','#5d4a36')
def jetty(f,w,L,wood):
    a,b=WOOD if wood else STONE;f.put('box',0,1.15,0,w,.4,L,a);n=max(1,round(L/6))
    for i in range(n+1):
        v=(i/n-.5)*(L-.7)
        for e in(-1,1) if w>1.6 else(0,):f.put('cyl',e*(w/2-.3),-2.2,v,.2 if wood else .3,3.4,.2 if wood else .3,b)
        if w>1.6 and i%2==0:
            for e in(-1,1):f.put('cyl',e*(w/2-.2),1.55,v,.11,.55,.11,'#3b3f42')       # bollards
def hull(f,w,L,c,band,h):
    """square at the stern, narrowing and rising to the bow"""
    f.put('box',0,-1.5,-L*.12,w,1.5+h,L*.76,c);f.put('box',0,h-.22,-L*.12,w+.12,.2,L*.76+.06,band)
    for i,(k,d) in enumerate(((.86,.07),(.64,.07),(.4,.06),(.16,.05))):
        v=L*(.26+sum((.07,.07,.06,.05)[:i])+d/2);y=h+.16*(i+1);f.put('box',0,-1.3+i*.25,v,w*k,y+1.3-i*.25,L*d+.02,c);f.put('box',0,y-.22,v,w*k+.12,.2,L*d+.03,band)
def fishing(f,t,q):
    L=9.5+t*4;w=L*.27;c,b=[('#2f6aa8','#f1c232'),('#c8402c','#f4f1e6'),('#2f8a5c','#f4f1e6'),('#e9e4d6','#c8402c'),('#3a4f86','#e8871e')][int(q*5)];h=1+t*.25;hull(f,w,L,c,b,h)
    f.put('box',0,h,-L*.3,w*.62,1.75,L*.2,'#efe9da');f.put('box',0,h+1.75,-L*.3,w*.74,.14,L*.25,b);f.put('box',0,h+.85,-L*.3+L*.1,w*.5,.5,.06,'#2b3036')
    f.put('cyl',0,h,L*.08,.07,4.6+t,.07,'#6a5642');f.put('box',.36,h+3.9+t,L*.08,.7,.42,.04,'#e8871e');f.put('box',0,h,L*.2,w*.5,.35,L*.1,'#3f7f86')     # mast, flag, nets
    return w,L
def launch(f,t,q):
    L=15+t*4;w=4.6;b=['#2f6aa8','#c8402c','#2f8a5c'][int(q*3)];h=1.25;hull(f,w,L,'#f3f1ea',b,h);v=-L*.13;D=L*.62
    for e in(-1,1):
        for i in range(5):f.put('cyl',e*(w/2-.25),h,v+(i/4-.5)*(D-.4),.06,2.2,.06,'#e9e7df')
        f.put('box',e*(w/2-.2),h+3.2,v,.06,.07,D,b);f.put('box',e*w*.24,h,v,.5,.45,D*.8,'#7b5a3c')
    f.put('box',0,h+2.2,v,w,.16,D,'#f3f1ea');f.put('box',0,h+2.36,v+D*.3,w*.6,1.7,2,'#f3f1ea');f.put('box',0,h+3.1,v+D*.3+1,w*.5,.6,.06,'#2b3036');f.put('cyl',0,h+4,v+D*.3,.05,1.8,.05,'#d7d9da')
    for e in(-1,1):f.put('cyl',e*(w/2-.4),h+2.3,v-D*.4,.05,1.9,.05,'#e9e7df')
    f.put('box',0,h+4.15,v-D*.1,w,.09,D*.7,b)
    for e in(-1,1):
        for g in(-.42,.22):f.put('cyl',e*(w/2-.4),h+2.3,v+D*g,.05,1.9,.05,'#e9e7df')
    return w,L
def make(A):
    items,skip,n=[],{},0;W=[shapely.make_valid(g) for g in A.wt.geometries];lv=A.base.get('waterY') or [];sea=shapely.union_all(W) if W else shapely.Point(9e6,9e6);quays=[]
    def no(r):skip[r]=skip.get(r,0)+1
    def level(x,z):
        p=shapely.Point(x,z);i=next((i for i,g in enumerate(W) if g.contains(p)),None);return None if i is None else (lv[i] if i<len(lv) else 0)-A.ter(x,z)
    def flat(x,z,r):t=[A.ter(x+a*r,z+b*r) for a,b in((0,0),(1,0),(-1,0),(0,1),(0,-1))];return max(t)-min(t)<.5
    def rect(w,L,x,z,a):return shapely.affinity.translate(shapely.affinity.rotate(shapely.box(-w/2,-L/2,w/2,L/2),-math.degrees(a),origin=(0,0)),x,z)
    def boat(x,z,a,kind,t,q,by):
        if by.distance(shapely.Point(x,z))>95:return False
        y=level(x,z)
        if y is None or abs(y)>.45 or not flat(x,z,14):return False
        f=Fr(x,z,a);w,L=kind(f,t,q);e=rect(w+.5,L+.8,x,z,a)
        if not sea.contains(e.buffer(1.5)) or A.why(e,(),2,True):return False
        for p in f.p:p[2]=round(p[2]+y,2)
        A.taken.append(e);items.append(item('boat','infrastructure',f,(),kind.__name__));return True
    Q=sorted((q for q in A.raw.cut('infrastructure',A.k) if q['class'] in('pier','ferry_terminal')),key=lambda q:(q['class']!='pier',round(q['g'].centroid.x,1),round(q['g'].centroid.y,1)));T=[q['g'].centroid for q in Q if q['class']!='pier']
    for q in Q:
        n+=1;g=q['g'];c=g.centroid
        if q['class']!='pier':quays.append((c,True,g));continue
        w=2.6
        if g.area:
            r=shapely.minimum_rotated_rectangle(g)
            if r.geom_type!='Polygon' or g.area/r.area<.72:quays.append((c,False,g));no('a pier of many arms: drawn by its roads');continue
            p=list(r.exterior.coords);a,b=math.dist(p[0],p[1]),math.dist(p[1],p[2]);m=lambda i,j:((p[i][0]+p[j][0])/2,(p[i][1]+p[j][1])/2);l=shapely.LineString([m(1,2),m(3,0)] if a>b else [m(0,1),m(2,3)]);w=min(a,b)
        elif g.geom_type=='LineString':l=g.simplify(1.2)
        else:no('no line');continue
        quays.append((c,False,g))
        if l.length<14:no('a lone platform');continue
        if w<1 or w>16 or l.length>420:no('too wide or too long for a jetty');continue
        made=0;own=[]
        for P,R in zip(list(l.coords)[:-1],list(l.coords)[1:]):
            s=shapely.LineString([P,R])
            for i in A.rt.query(s.buffer(w/2+.5,cap_style='flat')):s=s.difference(A.rg[i].buffer(w/2+.5))
            for s in getattr(s,'geoms',[s]):
                if s.is_empty or s.length<5:continue
                (x0,z0),(x1,z1)=s.coords[0],s.coords[-1];L=s.length;a=math.atan2(x1-x0,z1-z0);x,z=(x0+x1)/2,(z0+z1)/2;y=level(x,z);e=rect(w,L,x,z,a)
                if y is None or abs(y)>1.2 or e.intersection(sea).area<.7*e.area:no('not over water in the area\'s data');continue
                z_=A.why(e,(),3,True)
                if z_=='another generated thing':
                    if all(e.intersection(o).area<.2 for o in A.taken if not any(o is v for v in own)) and all(e.intersection(o).area<w*w for o in own):z_=None
                if z_:no('in the way: '+z_);continue
                f=Fr(x,z,a);jetty(f,w,L,w<3 and h01('j',round(c.x),round(c.y))<.5)
                for p in f.p:p[2]=round(p[2]+y,2)
                A.taken.append(e);own.append(e);items.append(item('jetty','infrastructure',f,(),q['name']));made+=1;ferry=any(t.distance(c)<130 for t in T);u=-L/2+9;k=0
                while u<L/2-5 and k<8:                    # boats lying along it, now on this side, now on that
                    t,h=h01(round(x),round(z),k,'t'),h01(round(x),round(z),k,'q');e_=1 if h01(round(x),round(z),k)<.5 else -1;o=e_*(w/2+(3 if ferry and k%2==0 else 2.3));k+=1
                    boat(x+o*math.cos(a)+u*math.sin(a),z-o*math.sin(a)+u*math.cos(a),a+(0 if t>.3 else math.pi),launch if ferry and k%2 else fishing,t,h,g);u+=16+t*9
        if not made and l.length>=5:no('no piece of it free of roads')
    for i,(c,ferry,g) in enumerate(quays):                  # and at anchor off it, all swinging to the same wind
        k=0
        for j in range(26):
            t,h,r=h01(round(c.x),round(c.y),j,'a'),h01(round(c.x),round(c.y),j,'b'),h01(round(c.x),round(c.y),j,'r');d=22+80*r
            if k<(5 if ferry else 4) and len(items)<400:k+=boat(c.x+d*math.cos(t*6.283),c.y+d*math.sin(t*6.283),.7+h*.35,launch if ferry and k<2 else fishing,h,r,g)
    return {'set':{},'items':items,'skip':skip,'src':n}
