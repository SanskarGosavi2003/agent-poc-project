# Link Road frontages: footage shows a 4 m parking strip and a footpath before the first wall. Slide small blocks back, trim big ones, drop slivers.
import json,math
from shapely.geometry import LineString,Polygon
from shapely.affinity import translate
from shapely.ops import unary_union,nearest_points
from shapely import STRtree
O='/home/user/agent-poc-project/malad/';P='../ph/buildings_clip.json';B=json.load(open(P));R=json.load(open(O+'roads.json'))
ln=lambda r:LineString([(r[5][i]/10,r[5][i+1]/10) for i in range(0,len(r[5]),2)])
C=[(ln(r),r[7]/20) for r in R if r[2]==1 and r[4] in('Link Road','Goregaon Link Road') and not r[6] and -10700<r[5][1]<13700 and -9000<r[5][0]<-4800]
road=unary_union([g.buffer(w,cap_style=2) for g,w in C]);zone=road.buffer(5.4,cap_style=2)
RR=[ln(r).buffer(r[7]/20+.2) for r in R if r[2]<6 and not r[6]];RT=STRtree(RR)
G=[Polygon([(b[5][i]/10,b[5][i+1]/10) for i in range(0,len(b[5]),2)]).buffer(0) for b in B];T=STRtree(G);KEEP=set(range(9376,9386));n=dict(slid=0,trimmed=0,dropped=0,left=0);dead=[]
def put(b,g):b[5]=[round(v*10) for p in list(g.exterior.coords)[:-1] for v in p]
for i in T.query(zone,predicate='intersects'):
    i=int(i);b=B[i];g=G[i]
    if i in KEEP or g.area<1:continue
    d=g.distance(road);need=5.6-d
    if need<.3:continue
    a,c=nearest_points(road,g.centroid);v=(c.x-a.x,c.y-a.y);l=math.hypot(*v) or 1
    if b[0] in(0,4,5) and g.area<900:
        t=translate(g,v[0]/l*need,v[1]/l*need);hit=sum(t.intersection(G[j]).area for j in T.query(t) if j!=i)
        if hit<g.area*.12 and not len(RT.query(t,predicate='intersects')):
            b[5]=[round(q+(v[k%2]/l*need*10)) for k,q in enumerate(b[5])];G[i]=t;n['slid']+=1;continue
    h=g.difference(zone);h=max(h.geoms,key=lambda p:p.area) if hasattr(h,'geoms') and len(h.geoms) else h
    if h.is_empty or h.area<max(16,g.area*.3) or h.buffer(-1.2).is_empty:
        if g.area<130 or b[0] in(0,5) and not b[4]:dead.append(i);n['dropped']+=1
        else:n['left']+=1
        continue
    if h.interiors or h.geom_type!='Polygon':n['left']+=1;continue
    s=lambda p:sum(p[k]*p[(k+3)%len(p)]-p[(k+2)%len(p)]*p[k+1] for k in range(0,len(p),2))>0
    old=s(b[5]);h=h.simplify(.25);put(b,h)
    if s(b[5])!=old:b[5]=[v for k in range(len(b[5])-2,-1,-2) for v in b[5][k:k+2]]
    G[i]=h;n['trimmed']+=1
DROP=[(-637,121),(-637,135),(-637,148),(-618,118)] # stairs of the old site: gone in the footage
dead+=[int(i) for i in range(9386,len(B)) if i not in dead and any(abs(G[i].centroid.x-x)<3 and abs(G[i].centroid.y-z)<4 and G[i].area<60 for x,z in DROP)]
SE=[g for r in R if r[2]==1 and r[3] and r[4] in('Link Road','Goregaon Link Road') and r[5][-1]>r[5][1] and -9000<r[5][0]<-4800 for g in [ln(r)]]
SEu=unary_union(SE);shopzone=[(562,646),(650,728),(746,834)] # rebuilt shop by shop from the footage
dead+=[i for i in range(9386,len(B)) if i not in dead and B[i][1]<=85 and any(a-3<G[i].centroid.y<b for a,b in shopzone) and G[i].centroid.x>SEu.interpolate(SEu.project(G[i].centroid)).x and G[i].distance(SEu)<23]
hd=[i for i in dead if i<=9385];tl={i for i in dead if i>9385};tail=[b for i,b in enumerate(B) if i>9385 and i not in tl];B=B[:9386]
for i in hd:B[i]=tail.pop()
json.dump(B+tail,open(P,'w'),ensure_ascii=False,separators=(',',':'));print(n)
