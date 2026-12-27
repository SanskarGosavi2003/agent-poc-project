"""check.py: judges what the generators made. Shares no geometry with them on purpose: it works out from the finished parts where things really stand, and measures that against the area and the open map by its own means.
faults(k,out,raw) -> [(layer, number of the item or None, what)]. An item with a fault is left out; a layer with too many is refused whole (run.py).
selftest: plants one fault of every sort into good output and demands that each is found. No self-test, no trust."""
import json,math,copy,os,numpy as np,shapely
from shapely.geometry import Polygon,LineString,Point,box
HX,HZ=3866,2056;FULL={'box','hip','gab','pyr','span'};LIM={'items':900,'parts':60000,'set':14000}
NAMES=['box','cyl','oct','cone','spire','dome','onion','hip','gab','arch','rarch','parch','rpar','disc','pyr','span','hemi','rod','beam'];RAD={'cyl','oct','cone','spire','dome','onion','hemi'}
WET={'jetty','boat'};BODY={'storage_tank','silo','water_tower','communication_tower','artwork','fountain'};SIZE={'jetty':(4,430,1,5),'boat':(8,22,3,9),'gurdwara':(3,45,7,34),'jain':(3,45,6,30),'buddhist':(3,45,6,28),'agiary':(3,45,6,16),'synagogue':(3,45,7,24),'temple':(3,45,4,30),'mosque':(3,45,8,32),'church':(3,45,8,45),'storage_tank':(2,70,4,20),'silo':(2,40,4,20),'water_tower':(5,22,14,42),'communication_tower':(1.5,8,26,50),'helipad':(8,32,0,1),'artwork':(1,6,3,9),'fountain':(2,18,1.5,6),'pump':(6,28,4.5,8),'site':(12,48,8,85),'court':(8,50,1,5),'school':(1.5,5,8,12),'hospital':(6,12,3,7),'police':(6,12,3,6),'fire':(6,12,3,6)}   # least and most: across, height above ground
def outline(it):
    """where an item really stands, from its parts below 4.5 m; plus foot, top and what hangs in the air: [(outline, lower edge)]"""
    c,s=math.cos(it['a']),math.sin(it['a']);P=[];lo,hi=9e9,-9e9;air=[];y0=max([p[2]+p[5] for p in it['parts'] if p[2]<-1],default=0)+4.5
    for p in it['parts']:
        k=NAMES[p[0]];u,y,v,w,h,d,r=p[1:8];a,b=(w,d) if k in RAD else (w/2,d/2) if k in FULL else (w if k=='disc' else w/2,.3);cr,sr=math.cos(r),math.sin(r);lo,hi=min(lo,y),max(hi,y+h);C=[]
        for i,j in(((-1,-1),(1,-1),(1,1),(-1,1)) if k not in RAD else [(math.sin(e*math.pi/8),math.cos(e*math.pi/8)) for e in range(16)]):
            U,V=i*a,j*b;q,t=u+U*cr+V*sr,v-U*sr+V*cr;C.append((it['x']+q*c+t*s,it['z']-q*s+t*c))
        if y<y0:P+=C
        else:air.append((shapely.MultiPoint(C).convex_hull,y))
    return shapely.MultiPoint(P).convex_hull,lo,hi,air
def _smooth(T):
    e=lambda a:np.vstack([a[:1],a,a[-1:]])
    for _ in range(4):T=((lambda p:.25*p[:-2]+.5*p[1:-1]+.25*p[2:])(e(T))).T      # two passes each way; the page smooths its ground so
    return T
def _b(t):return np.array([(1-t)**3,3*t**3-6*t*t+4,1+3*t+3*t*t-3*t**3,t**3])/6
class World:
    def __init__(w,k,PACK,HAND):
        q=json.load(open(f'{PACK}{k}.json'));w.k=k;w.B=q['buildings.json'];b=q['base.json'];pt=lambda c:[(c[i]/10,c[i+1]/10) for i in range(0,len(c)-1,2)]
        WD=[13,10.5,9.5,8,6,3.6,3.6];w.lines=[(LineString(pt(r[5])),(r[7]/20 if len(r)>7 and r[7] else WD[min(r[2],6)]/2)) for r in q['roads.json'] if len(r[5])>3];w.lt=shapely.STRtree([a for a,_ in w.lines])
        w.rail=shapely.STRtree([LineString(pt(r[2])) for r in b['rails'] if len(r[2])>3 and r[3]>=0]);w.water=shapely.STRtree([Polygon(pt(c)).buffer(0) for c in b['water'] if len(c)>5]);w.trees=q['trees.json'];w.wy=b.get('waterY') or [];w.plat=shapely.STRtree([Polygon(pt(c)).buffer(0) for _,c in b.get('plat',[])])
        w.signs=[LineString([(p[4][0]/10-math.cos(p[4][2]/100)*p[4][3]/20,p[4][1]/10+math.sin(p[4][2]/100)*p[4][3]/20),(p[4][0]/10+math.cos(p[4][2]/100)*p[4][3]/20,p[4][1]/10-math.sin(p[4][2]/100)*p[4][3]/20)]) for p in q['places.json']+[[0,0,0,0,n[1:5]] for n in q['extra.json']['names']] if len(p)>4 and isinstance(p[4],list)];w.sn=shapely.STRtree(w.signs)
        w.bp=[Polygon(pt(x[5])).buffer(0) if len(x[5])>5 else Point(9e6,9e6) for x in w.B];w.bt=shapely.STRtree(w.bp);g,n,m=b['grid'];w.g=g;w.T=_smooth(np.array(b['terrain'],float).reshape(m,n)*.1)
        f=f'{HAND}{k}.json';h=json.load(open(f)) if os.path.exists(f) else {'g':[],'hide':[]};w.hand=[box(*x[:4]) for x in h['hide']]+[Point(x[0],x[1]).buffer(12) for x in h['g']];w.hn=shapely.STRtree(w.hand);w.yard=shapely.STRtree([LineString(pt(c)) for f in('site.json','extra.json') for _,c in q[f].get('walls',[]) if len(c)>3]);w.fence=[LineString(pt(c)) for _,_,c,*_ in q['land.json'].get('plots',[]) if len(c)>3]
    def y(w,x,z):
        u=min(max((x+HX)/w.g,0),w.T.shape[1]-1.001);v=min(max((z+HZ)/w.g,0),w.T.shape[0]-1.001);i,j=int(u),int(v);I=np.clip(range(i-1,i+3),0,w.T.shape[1]-1);J=np.clip(range(j-1,j+3),0,w.T.shape[0]-1);return float(_b(v-j)@w.T[np.ix_(J,I)]@_b(u-i))
def looks(R,B):
    """recipes for fronts, judged on the building itself: {building number: what is wrong}"""
    bad={}
    for i,r in R.items():
        i=int(i);f,w,b,q,_,n=r
        if not 0<=i<len(B) or not all(isinstance(v,(int,float)) and math.isfinite(v) for v in(f,w,b,q,n)):bad[i]='floor';continue
        h=B[i][1]/10;top=h+.2+(0 if B[i][0]==0 else .9);c=B[i][5];L=max(math.dist(c[j:j+2],(c+c[:2])[j+2:j+4]) for j in range(0,len(c)-1,2))/10
        if n<1 or abs(n*f-top)>.06*n+.02 or n>1 and not 2.3<=h/n<=5.2:bad[i]='floor'          # floors must add up to the building and be floors a person can stand in
        elif w and (not 1.5<=w<=6.6 or L>=w and abs(L/w-round(L/w))>.03*max(1,L/w)):bad[i]='bay'          # whole bays on its long side
        elif not 0<=b<=.8:bad[i]='balcony'
        elif not .12<=q<=.38:bad[i]='window'
    return bad
def footed(w,L,P,things=(),walls=()):
    """steps and entrances, judged from their finished boxes: [(layer, 'f'+number, what)]"""
    F=[];R=[];K=[];tr=shapely.STRtree(list(things));wl=shapely.STRtree([shapely.LineString(list(zip(r[::2],r[1::2]))) for q in walls for r in q['runs'] if len(r)>3])
    for q,p in enumerate(P):
        f=lambda t:F.append((L,f'f{q}',f"{p.get('t')} step of building {p.get('i')}: {t}"));B=p.get('b') or []
        if not isinstance(p.get('i'),int) or not 0<=p['i']<len(w.B):f('no such building');continue
        if not B or len(B)>9 or any(len(b)!=8 or not all(isinstance(v,(int,float)) and math.isfinite(v) for v in b[:7]) or min(b[3:6])<=0 or not(isinstance(b[7],str) and len(b[7])==7) for b in B):f('broken numbers');continue
        O=[]
        for x,z,y,W,h,d,a,_ in B:
            c,s=math.cos(math.radians(a)),math.sin(math.radians(a));O.append(Polygon([(x+e*W/2*c+g*d/2*s,z-e*W/2*s+g*d/2*c) for e,g in((-1,-1),(1,-1),(1,1),(-1,1))]))
        G=shapely.union_all(O);x0,z0,x1,z1=G.bounds;own=w.bp[p['i']]
        if x0<-HX or x1>HX or z0<-HZ or z1>HZ:f('reaches over the edge');continue
        if max(x1-x0,z1-z0)>14 or max(b[2]+b[4] for b in B)>5.5:f('broken numbers: far too big');continue
        if own.distance(G)>.25 or own.intersection(G).area>.6*G.area:f('away from its building');continue
        for i in w.lt.query(G.buffer(8)):
            l,r=w.lines[i]
            if l.distance(G)<r+.05:f('in a street');break
        if any(w.rail.geometries[i].distance(G)<2.2 for i in w.rail.query(G.buffer(3))):f('on the railway')
        if any(w.bp[i].intersection(G).area>.12 for i in w.bt.query(G) if i!=p['i']):f('runs into another building')
        if any(w.yard.geometries[i].intersection(G).length>.4 for i in w.yard.query(G)) or any(wl.geometries[i].intersection(G).length>.2 for i in wl.query(G)):f('runs into a compound wall')
        if any(w.water.geometries[i].intersection(G).area>.3 for i in w.water.query(G)) or any(w.plat.geometries[i].intersects(G) for i in w.plat.query(G)) or any(w.hand[i].intersects(G) for i in w.hn.query(G)):f('no such place for it: water, platform or landmark')
        if p.get('t')=='door' and any(w.signs[i].intersection(G).length>.25 for i in w.sn.query(G)):f('covers a name board')
        if any(tr.geometries[i].intersection(G).area>.2 for i in tr.query(G)):f('runs into a generated thing')
        for (x,z,y,W,h,d,a,_),o in zip(B,O):
            if y>0:continue
            g0=w.y(x,z);e=[w.y(*c)-g0 for c in list(o.exterior.coords)[:4]]
            if min(e)<y-.02:f('floats over the ground');break
            if max(e)>y+h+.03:f('sunk into the ground');break
            if y+h-min(e)>1.6:f('floats: more than 1.6 m high');break
        R.append(G);K.append((q,p['i']))
    T=shapely.STRtree(R)
    if R:
        a,b=T.query(R,'intersects')
        for i,j in zip(a.tolist(),b.tolist()):
            if j<i and R[i].intersection(R[j]).area>.25:F.append((L,f'f{K[i][0]}',f'step of building {K[i][1]}: runs into another step'))
    if len(P)>16000:F.append((L,None,f'{len(P)} steps and entrances in one area'))
    return F
def foottest(w,P):
    """planted faults for the steps: the sorts that were not found"""
    p=next((p for p in P if p['t']=='door'),None) or (P[0] if P else None)
    if p is None:return []
    rd=max((l for l,_ in w.lines if box(-HX+99,-HZ+99,HX-99,HZ-99).contains(l)),key=lambda l:l.length).interpolate(.5,normalized=True);big=max((i for i,g in enumerate(w.bp) if i!=p['i'] and box(-HX+99,-HZ+99,HX-99,HZ-99).contains(g)),key=lambda i:w.bp[i].area);m=w.bp[big].representative_point();miss=[]
    near=min((i for i,g in enumerate(w.bp) if g.area>1),key=lambda i:w.bp[i].distance(rd))
    def go(n,say,fn):
        o=copy.deepcopy(p);b=o['b'];fn(o,b)
        if not any(say in f[2] for f in footed(w,'feet',[o])):miss.append('step '+n)
    def to(x,z):return lambda o,b:[(c.__setitem__(0,c[0]+x-b0[0]),c.__setitem__(1,c[1]+z-b0[1])) for b0 in[list(b[0])] for c in b]
    def bridge(o,b):          # one long plate from the nearest house to the middle of the road
        q=shapely.shortest_line(w.bp[near],rd);(x0,z0),(x1,z1)=q.coords[0],q.coords[1];l=max(.5,q.length);b[:]=[[(x0+x1)/2,(z0+z1)/2,-.6,min(l,13),.8,.6,math.degrees(math.atan2(-(z1-z0),x1-x0)),'#888888']];o['i']=near
        if l>13:b[0][0],b[0][1]=x1,z1;w.bp[near],b_=box(x1-.4,z1-.4,x1+.4,z1+.4).buffer(0),w.bp[near];o['_']=b_
    keep=w.bp[near];go('in a street','in a street',bridge);w.bp[near]=keep
    go('away from its house','away from',to(m.x-0,m.y-0));go('in another house','another building',lambda o,b:b.append([m.x,m.y,-.6,2,1,2,0,'#888888']) if w.bp[big].distance(w.bp[p['i']])<9 else (o.__setitem__('i',near),b.__setitem__(slice(None),[[p['b'][0][0],p['b'][0][1],-.6,3,1,3,0,'#888888']]),w.bp.__setitem__(near,box(p['b'][0][0]-9,p['b'][0][1]-9,p['b'][0][0]-1.4,p['b'][0][1]+9))));w.bp[near]=keep
    go('floating','floats',lambda o,b:b[0].__setitem__(2,-.0) or b[0].__setitem__(4,2.5));go('sunk','sunk',lambda o,b:b[0].__setitem__(2,-3) or b[0].__setitem__(4,.5));go('broken number','broken',lambda o,b:b[0].__setitem__(3,float('nan')));go('without a house','no such',lambda o,b:o.__setitem__('i',10**7))
    s=next((s for s in w.signs if max(abs(s.centroid.x)-HX,abs(s.centroid.y)-HZ)<-9),None)
    if s is not None and p['t']=='door':go('before a name board','name board',lambda o,b:(to(s.centroid.x,s.centroid.y)(o,b),o.__setitem__('i',min(range(len(w.bp)),key=lambda i:w.bp[i].distance(s.centroid)))))
    if not any('another step' in f[2] for f in footed(w,'feet',[p,copy.deepcopy(p)])):miss.append('step twice')
    return miss
def posted(w,L,o,seen):
    """lamps and poles, judged one by one: [(layer, 'p'+number, what)]; seen: where photos show one"""
    F=[];P=[(v[0],v[1],'lamp',v) for v in o.get('lamps') or []]+[(v[0],v[1],'pole',v) for v in o.get('posts') or []]
    if not P:return F
    T=shapely.STRtree([Point(*q) for q in seen]) if len(seen) else None;at=[]
    for q,(x,z,n,v) in enumerate(P):
        f=lambda t:F.append((L,f'p{q}',f'{n} at {x:.0f},{z:.0f}: {t}'))
        if not all(isinstance(a,(int,float)) and math.isfinite(a) for a in v) or len(v)!=(5 if n=='lamp' else 3) or n=='pole' and not 5<=v[2]<=12:f('broken numbers');at.append(Point(9e6+q*99,9e6));continue
        p=Point(x,z);at.append(p)
        if abs(x)>HX or abs(z)>HZ:f('over the edge');continue
        N=[w.lines[i] for i in w.lt.query(p.buffer(20))]
        if any(l.distance(p)<r+.1 for l,r in N):f('stands in a street')
        elif not any(l.distance(p)<r+1.6 for l,r in N):f('not at the edge of any street')
        if n=='lamp':
            A=[l.interpolate(l.project(p)) for l,r in N if abs(r-v[4]/2)<.06 and l.distance(p)<r+1.6]          # the street it says it lights
            if not any(-math.sin(v[2])*(a.x-x)-math.cos(v[2])*(a.y-z)>.7*a.distance(p) for a in A):f('its arm points away from the street')
        if any(w.bp[i].contains(p) for i in w.bt.query(p)):f('stands in a building')
        if len(w.water.query(p,'intersects')) or len(w.plat.query(p,'intersects')) or any(w.hand[i].intersects(p) for i in w.hn.query(p)) or any(w.rail.geometries[i].distance(p)<2.2 for i in w.rail.query(p.buffer(3))):f('in water, on rails, a platform or a landmark')
        if T is None or T.geometries[T.nearest(p)].distance(p)>34:f('no photo shows one here')
    a,b=shapely.STRtree(at).query(at,'dwithin',5)
    for i in sorted({max(i,j) for i,j in zip(a.tolist(),b.tolist()) if i!=j}):F.append((L,f'p{i}',f'{P[i][2]} at {P[i][0]:.0f},{P[i][1]:.0f}: two in one spot'))
    return F
def posttest(w,o,seen):
    """planted faults for the lamps: the sorts that were not found"""
    if not o.get('lamps'):return []
    v=next((v for v in o['lamps'] if not any(l.distance(Point(*v[:2]))<14 and r!=v[4]/2 for l,r in w.lines)),o['lamps'][0]);miss=[];big=max((g for g in w.bp if box(-HX+99,-HZ+99,HX-99,HZ-99).contains(g)),key=lambda g:g.area).representative_point();l=min((l for l,_ in w.lines),key=lambda l:l.distance(Point(*v[:2])));m=l.interpolate(l.project(Point(*v[:2])))
    for n,say,u in(('in a street','in a street',[m.x,m.y,*v[2:]]),('in a building','in a building',[big.x,big.y,*v[2:]]),('turned round','points away',[v[0],v[1],v[2]+math.pi,*v[3:]]),('broken','broken',[float('nan'),*v[1:]]),('over the edge','over the edge',[HX+9,*v[1:]])):
        if not any(say in f[2] for f in posted(w,'lamps',{'lamps':[u]},seen)):miss.append('lamp '+n)
    if not any('no photo' in f[2] for f in posted(w,'lamps',{'lamps':[v]},[(9e5,9e5)])):miss.append('lamp invented')
    if not any('one spot' in f[2] for f in posted(w,'lamps',{'lamps':[v,v]},seen)):miss.append('lamp twice')
    return miss
def walled(w,L,W,S,seen):
    """compound walls: [(layer, 'w'+number, what)]"""
    F=[];T=shapely.STRtree(S);ok=[];things=shapely.STRtree([g for g,_ in seen]);tot=0
    for q,p in enumerate(W):
        f=lambda t:F.append((L,f'w{q}',f"wall of {p['name'][:24]!r}: {t}"));v=[a for r in p['runs'] for a in r]+[a for g in p['gates'] for a in g]
        if not v or any(len(r)<4 or len(r)%2 for r in p['runs']) or not all(isinstance(a,(int,float)) and math.isfinite(a) for a in v) or not(len(p['col'])==7 and p['col'][0]=='#'):f('broken numbers');continue
        G=shapely.MultiLineString([list(zip(r[::2],r[1::2])) for r in p['runs']]);b=G.bounds;tot+=G.length;here=f'at {b[0]:.0f},{b[1]:.0f}'
        if b[0]<-HX or b[2]>HX or b[1]<-HZ or b[3]>HZ:f('reaches over the edge '+here);continue
        if any(w.lines[i][0].distance(G)<w.lines[i][1]+.3 for i in w.lt.query(G.buffer(14))):f('stands in a street '+here)
        if any(w.rail.geometries[i].distance(G)<2.2 for i in w.rail.query(G.buffer(3))):f('on the railway '+here)
        if any(w.bp[i].area>1 and w.bp[i].intersection(G).length>.3 for i in w.bt.query(G)):f('runs through a building '+here)
        if any(w.water.geometries[i].intersection(G).length>.6 for i in w.water.query(G)):f('in the water '+here)
        if any(w.plat.geometries[i].intersects(G) for i in w.plat.query(G)) or any(w.hand[i].intersects(G) for i in w.hn.query(G)):f('on a platform or landmark '+here)
        if len(things.query(G,'intersects')):f('runs through a generated thing '+here)
        i=next((i for i in T.query(G,'intersects') if T.geometries[i].buffer(.7).covers(G)),None) if S else None
        if i is None:f('no place with this edge on the map '+here);continue
        ok.append((q,i,G))
    if tot>90000:F.append((L,None,f'{tot/1000:.0f} km of wall in one area'))
    N=shapely.STRtree([g for _,_,g in ok])
    for q,i,G in ok:          # can one still get in? what is shut off now and was not before
        P=T.geometries[i];Z=P.buffer(9);B=[w.bp[j] for j in w.bt.query(Z)];O=[w.yard.geometries[j] for j in w.yard.query(Z)]+[g for g in w.fence if g.intersects(Z)]
        def shut(l):
            key=(P.wkb,*(g.wkb for g in l));C=w.__dict__.setdefault('known',{})          # the self-test asks the same thing many times
            if key not in C:C[key]=shut_(l)
            return C[key]
        def shut_(l):
            free=Z.difference(shapely.union_all(B+[g.buffer(.9) for g in l]));rim=Z.boundary.buffer(1.5);return sum(g.intersection(P).area for g in shapely.get_parts(free) if not g.intersects(rim))
        s=shut(O+[N.geometries[j] for j in N.query(Z)])
        if s>150 and s>shut(O)+.2*P.area:F.append((L,f'w{q}',f"wall of {W[q]['name'][:24]!r}: no way in ({s:.0f} m2 shut off) at {G.bounds[0]:.0f},{G.bounds[1]:.0f}"))
    return F
def faults(w,out,src):
    """src: {layer: [outline or point of every mapped thing the layer may use]} from the open map, gathered by run.py"""
    F=[];n=len(w.B);seen=[];parts=0;taken={}
    for L,o in out.items():
        if len(o['set'])>LIM['set'] or len(o['items'])>LIM['items']:F.append((L,None,'too many changes'))
        for i,v in o['set'].items():
            s=i;i=int(i)
            if not(0<=i<n):F.append((L,s,f'building {i} does not exist'));continue
            k,h=v
            if k not in range(7) or not 25<=h<=3200:F.append((L,s,f'building {i}: kind {k}, height {h/10} m'));continue
            a=w.bp[i].area
            if k in(2,3) and h<60:F.append((L,s,f'building {i}: tower or office of {h/10} m'))
            if h/10>max(5.6*math.sqrt(max(a,1)),13)*1.6:F.append((L,s,f'building {i}: {h/10} m high on {a:.0f} m2'))
        t=o.get('drop') or []
        if t:
            if any(not isinstance(i,int) or not 0<=i<len(w.trees) for i in t) or len(set(t))<len(t):F.append((L,None,'takes away trees that do not exist'))
            elif len(t)>.25*len(w.trees)+50:F.append((L,None,f'takes away {len(t)} of {len(w.trees)} trees'))
            else:
                P=shapely.points([[w.trees[i][0]/10,w.trees[i][1]/10] for i in t]);wet=len(set(w.water.query(P,'within')[0].tolist()))
                if wet<len(t):F.append((L,None,f'takes away {len(t)-wet} trees that stand on land'))
        S=src.get(L);T=shapely.STRtree(S) if S else None
        for q,it in enumerate(o['items']):
            f=lambda t:F.append((L,q,f"{it['kind']} {it['name'][:24]!r} at {it['x']:.0f},{it['z']:.0f}: {t}"))
            if it['kind'] not in SIZE:f('unknown sort of thing');continue
            if not it['parts'] or not all(isinstance(v,(int,float)) and math.isfinite(v) for p in it['parts'] for v in p[:8]) or not all(math.isfinite(it[a]) for a in 'xza'):f('broken numbers');continue
            if any(not(0<=p[0]<len(NAMES)) or not(isinstance(p[8],str) and len(p[8])==7) or min(p[4],p[5],p[6])<=0 for p in it['parts']):f('a part without shape, size or colour');continue
            if not any(p[2]<-1 for p in it['parts']):f('has no foot in the ground');continue
            parts+=len(it['parts']);G,lo,hi,air=outline(it);a0,a1,h0,h1=SIZE[it['kind']];x0,z0,x1,z1=G.bounds;y=w.y(it['x'],it['z']);d=[w.y(*p)-y for p in G.exterior.coords];floor=max(p[2]+p[5] for p in it['parts'] if p[2]<-1);hi-=max(0,max(d));across=2*max(G.centroid.distance(Point(p)) for p in G.exterior.coords)
            if x0<-HX or x1>HX or z0<-HZ or z1>HZ:f('reaches over the edge');continue
            if not a0<=across<=a1*1.45 or not h0<=hi<=h1:f(f'odd size: {across:.1f} m across, {hi:.1f} m high')
            for i in w.lt.query(G.buffer(9)):
                l,r=w.lines[i]
                if l.distance(G)<r-.4:f(f'stands {r-l.distance(G):.1f} m in a street');break
            if any(w.rail.geometries[i].distance(G)<2.2 for i in w.rail.query(G.buffer(3))):f('on the railway')
            if not it['gone'] and any(w.yard.geometries[i].intersection(G).length>.6 for i in w.yard.query(G)):f('a compound wall runs through it')
            wt=sum(w.water.geometries[i].intersection(G).area for i in w.water.query(G))
            if it['kind'] not in WET:
                if any(w.water.geometries[i].intersection(G).area>.5 for i in w.water.query(G)):f('in the water')
            elif wt<(.98 if it['kind']=='boat' else .6)*G.area:f(f'aground: {100*wt/max(G.area,.01):.0f} % of it over water')
            if it['kind'] in WET:
                j=next((i for i in w.water.query(Point(it['x'],it['z'])) if w.water.geometries[i].contains(Point(it['x'],it['z']))),None);lv=(w.wy[j] if j is not None and j<len(w.wy) else 0)-y
                if not lv-2.6<=lo<=lv-.8 or it['kind']=='jetty' and not lv+.8<=floor<=lv+2.2 and not any(lv+.8<=p[2]<=lv+1.6 for p in it['parts']):f(f'at the wrong height: water at {lv:.1f} m, foot at {lo:.1f}')
            if any(w.plat.geometries[i].intersects(G) for i in w.plat.query(G)):f('on a platform')
            if any(w.hand[i].intersects(G) for i in w.hn.query(G)):f('on a hand-made landmark')
            if min(d)<lo+.05:f(f'floats: ground falls {-min(d):.1f} m, foot reaches {-lo:.1f}')
            if max(d)>floor+.4:f(f'sunk {max(d)-floor:.1f} m into a slope')
            if it['kind'] not in WET|BODY and floor-max(d)>1.2:f(f'floor {floor-max(d):.1f} m higher than the ground needs')
            if it['kind'] not in WET|BODY and floor-min(d)>(5 if it['kind']=='site' else 3.4):f(f'stands on a plinth of {floor-min(d):.1f} m')
            if it['kind'] in('pump','helipad') and floor-min(d)>(.8 if it['kind']=='pump' else 3):f(f'floor {floor-min(d):.1f} m above the ground: nothing can drive on')
            for i in it['gone']:
                if not 0<=i<n:f(f'takes away building {i}, which does not exist')
                elif i in taken:f('takes away a building that another thing has taken')
                elif w.bp[i].distance(G)>1 or w.bp[i].area>max(1500,1.7*G.area):f(f'takes away a building that is not there ({w.bp[i].area:.0f} m2)')
                taken[i]=1
            for i in w.bt.query(G):
                if i not in it['gone'] and w.bp[i].intersection(G).area>max(.8,.02*G.area):f('runs into a building');break
            for a,y_ in air:
                b=a.bounds
                if b[0]<-HX or b[2]>HX or b[1]<-HZ or b[3]>HZ:f('reaches over the edge up in the air');break
                j=next((i for i in w.bt.query(a) if i not in it['gone'] and w.bp[i].area>1 and not w.bp[i].intersects(G) and w.B[i][1]/10+w.y(w.bp[i].centroid.x,w.bp[i].centroid.y)>y+y_+.5 and w.bp[i].intersection(a).area>.3),None)
                if j is not None:f(f'cuts through a building {y_:.0f} m up');break
            if any(g.intersection(G).area>(12 if it['kind']==b=='jetty' else .3) for g,b in seen):f('runs into another generated thing')      # pieces of one jetty may meet
            seen.append((G,it['kind']))
            if T is None or T.geometries[T.nearest(G)].distance(G)>(125 if it['kind']=='boat' else 66 if it['kind'] in('hospital','police','fire','school') else 46):f('nothing of the sort on the map here')
    for L,o in out.items():F+=[(L,f'l{i}',f'front of building {i}: {t}') for i,t in looks(o.get('look') or {},w.B).items()]
    for L,o in out.items():F+=walled(w,L,o.get('walls') or [],src.get(L) or [],seen)
    for L,o in out.items():
        if o.get('lamps') or o.get('posts'):F+=posted(w,L,o,src.get('objects') or [])
        if o.get('feet'):F+=footed(w,L,o['feet'],[g for g,_ in seen],[q for v in out.values() for q in v.get('walls') or []])
    if parts>LIM['parts']:F.append(('*',None,f'{parts} parts, at most {LIM["parts"]}'))
    return F
WHY={'in a street':['in a street'],'over the edge':['over the edge'],'broken number':['broken numbers'],'floating':['floats','no foot'],'too big':['odd size'],'twice':['another generated thing'],'wrong building gone':['not there'],'building that is not there':['does not exist'],'raised':['nothing can drive on'],'on stilts':['than the ground needs'],'no shape':['without shape'],'arm over the edge':['over the edge up'],'invented':['nothing of the sort'],'wild height':['height 330'],'unknown building':['does not exist'],'left on a building':['runs into a building'],'in the water':['in the water'],'tree on land felled':['stand on land'],'boat on land':['aground'],'boat under the sea':['wrong height'],'through a wall':['wall runs through']}
def selftest(w,out,src):
    """returns the sorts of planted faults that were not found"""
    P=out.get('feet',{}).get('feet') or [];more=foottest(w,P)+posttest(w,out.get('lamps',{}),src.get('objects') or []);out={L:o for L,o in out.items() if L not in('feet','lamps')}
    base=faults(w,out,src);L=next((l for l,o in out.items() if len(o['items'])>1),None)
    if L is None:return more or None
    p=max((q for q in w.lines if box(-HX+99,-HZ+99,HX-99,HZ-99).contains(q[0].interpolate(.5,normalized=True))),key=lambda q:q[0].length)[0].interpolate(.5,normalized=True);wa=next((g for g in w.water.geometries if g.area>4000 and box(-HX+99,-HZ+99,HX-99,HZ-99).contains(g.representative_point())),None)
    def M(n,fn):
        o=copy.deepcopy(out);it=o[L]['items'][0];fn(o,it);b=set(base);new=[f[2] for f in faults(w,o,src) if f not in b];return any(y in m for m in new for y in WHY[n])
    wet=out[L]['items'][0]['kind'] in WET;land=lambda o,it:mv(*next((g.centroid.x,g.centroid.y) for g in w.bp if g.area>900))(o,it)
    def mv(x,z):return lambda o,it:it.update(x=x,z=z)
    T={'in a street':mv(p.x,p.y),'over the edge':mv(HX,0),'broken number':lambda o,it:it['parts'][0].__setitem__(2,float('nan')),'floating':lambda o,it:[p.__setitem__(2,p[2]+3) for p in it['parts']],'too big':lambda o,it:[p.__setitem__(5,p[5]*60) for p in it['parts']],
       'twice':lambda o,it:o[L]['items'].append(copy.deepcopy(it)),'wrong building gone':lambda o,it:it['gone'].append(len(w.B)-1 if w.bp[-1].distance(Point(it['x'],it['z']))>99 else 0),'building that is not there':lambda o,it:it['gone'].append(10**7),'raised':lambda o,it:(it.update(kind='pump'),[p.__setitem__(5,p[5]+2) if p[2]<-1 else p.__setitem__(2,p[2]+2) for p in it['parts']]),'boat on land':lambda o,it:(it.update(kind='boat'),land(o,it) if wet else 0),'boat under the sea':lambda o,it:(it.update(kind='boat'),[p.__setitem__(2,p[2]-90) for p in it['parts']]),'on stilts':lambda o,it:(it.update(kind='temple'),[p.__setitem__(5,p[5]+1.5) if p[2]<-1 else p.__setitem__(2,p[2]+1.5) for p in it['parts']]),'no shape':lambda o,it:it['parts'][0].__setitem__(4,0),
       'arm over the edge':lambda o,it:it['parts'].append([0,0,30,0,.5,.5,16000,0,'#ffffff']),'invented':lambda o,it:src.__setitem__(L,[Point(9e5,9e5)]),'wild height':lambda o,it:o[L]['set'].__setitem__('0',[1,3300]),'unknown building':lambda o,it:o[L]['set'].__setitem__(str(10**7),[1,100]),'left on a building':land}
    dry=next((i for i,v in enumerate(w.trees) if not len(w.water.query(Point(v[0]/10,v[1]/10).buffer(3)))),None)
    if dry is not None:T['tree on land felled']=lambda o,it:o['shore'].setdefault('drop',[]).append(dry)
    if wa is not None and not wet:T['in the water']=mv(*wa.representative_point().coords[0])
    ya=next((g for g in w.yard.geometries if g.length>12 and max(abs(g.centroid.x)-HX,abs(g.centroid.y)-HZ)<-40),None)
    if ya is not None:T['through a wall']=lambda o,it:(it.update(gone=[]),mv(*ya.interpolate(.5,normalized=True).coords[0])(o,it))
    miss=[];keep=src[L]
    if out.get('fronts',{}).get('look'):          # and for the fronts: one spoilt number each
        j=max(out['fronts']['look'],key=lambda j:(out['fronts']['look'][j][1]>0)*w.B[int(j)][1])
        for n,p,v in(('floors that do not add up',0,9),('half a bay',1,.7),('too many balconies',2,2),('window wider than its bay',3,.7),('no number',0,float('nan'))):
            r=list(out['fronts']['look'][j]);r[p]=v
            if not looks({j:r},w.B):miss.append(n)
    X=next((i for i,q in enumerate(out.get('walls',{}).get('walls',[])) if len(q['runs'][0])>=4),None)          # and for the walls
    if X is not None:
        rd=max((l for l,_ in w.lines if box(-HX+99,-HZ+99,HX-99,HZ-99).contains(l)),key=lambda l:l.length);hb=max((g for g in w.bp if box(-HX+99,-HZ+99,HX-99,HZ-99).contains(g)),key=lambda g:g.area);r0=list(map(float,sum(map(list,rd.coords),[])));k0=hb.representative_point()
        pl=next((g for g in src['walls'] if g.geom_type=='Polygon' and 900<g.area<20000 and not any(l.distance(g)<r+2 for l,r in w.lines) and not len(w.yard.query(g.buffer(3),'intersects')) and any(g.contains(w.bp[i]) for i in w.bt.query(g))),None)
        sw=shapely.STRtree(src['walls'])
        for n,run,say in(('wall in a street',r0,'in a street'),('wall through a building',[k0.x-9,k0.y,k0.x+9,k0.y],'through a building'),('wall over the edge',[HX-5,0,HX+9,0],'over the edge'),('wall with broken numbers',[0,0,float('nan'),1],'broken numbers'),('invented wall',next(([x,z,x+6,z] for x in range(-3800,3700,500) for z in(-2040,-1000,0,1000,2040) if not len(sw.query(box(x-9,z-9,x+15,z+9),'intersects'))),None),'no place with this edge'),('shut in',[a for xy in pl.exterior.coords for a in xy] if pl is not None else None,'no way in')):
            if run is None:continue
            o=copy.deepcopy(out);o['walls']['walls'][X].update(runs=[run],gates=[]);b=set(base)
            if not any(say in f[2] for f in faults(w,o,src) if f not in b):miss.append(n)
    for n,fn in T.items():
        if not M(n,fn):miss.append(n)
        src[L]=keep
    return miss+more
