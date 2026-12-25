# walls that stick out into the middle of a road or lane are cut back to a car's width (plain walls only; shopfronts keep their edges)
import json
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
from shapely import STRtree
O='/home/user/agent-poc-project/malad/';B=json.load(open(O+'buildings.json'));R=json.load(open(O+'roads.json'))
L=[LineString([(c[i]/10,c[i+1]/10) for i in range(0,len(c),2)]).buffer(max(1.5,(r[7] if len(r)>7 and r[7] else {4:60,5:36}.get(r[2],24))/20-.1),cap_style=2) for r in R for c in [r[5]] if len(c)>3 and r[2]<7 and not(len(r)>6 and r[6])]
# room to turn: rounded corners at sharp bends and where lanes meet
import math,collections
from shapely.geometry import Point
E=collections.defaultdict(list)
for r_ in R:
    c=r_[5]
    if len(c)<4 or r_[2]>=6 or len(r_)>6 and r_[6]:continue
    P=[(c[i]/10,c[i+1]/10) for i in range(0,len(c),2)]
    for j,a in enumerate(P):
        for m in(j-1,j+1):
            if 0<=m<len(P) and P[m]!=a:E[a].append(math.atan2(P[m][1]-a[1],P[m][0]-a[0]))
for a,H in E.items():
    if any(.5<abs(math.remainder(u-v-math.pi,2*math.pi))<2.9 for u in H for v in H if u<v):L.append(Point(a).buffer(2.75,8))
T=STRtree(L);n=k=0
s=lambda p:sum(p[k]*p[(k+3)%len(p)]-p[(k+2)%len(p)]*p[k+1] for k in range(0,len(p),2))>0
for i,b in enumerate(B):
    c=b[5]
    if len(c)<6 or 9376<=i<=9385 or len(b)>6 and b[6]:continue
    g=Polygon([(c[j]/10,c[j+1]/10) for j in range(0,len(c),2)])
    if not g.is_valid:
        g=g.buffer(0)
        if g.is_empty:continue
        if hasattr(g,'geoms'):g=max(g.geoms,key=lambda p:p.area)
    q=[L[int(j)] for j in T.query(g,predicate='intersects')]
    if not q or g.intersection(u:=unary_union(q)).area<.05:continue
    h=g.difference(u);h=max(h.geoms,key=lambda p:p.area) if hasattr(h,'geoms') and len(h.geoms) else h
    if h.is_empty or h.geom_type!='Polygon' or h.interiors or h.area<max(8,g.area*.35):k+=1;continue
    h=h.simplify(.1);p=[round(v*10) for a in list(h.exterior.coords)[:-1] for v in a]
    if len(p)<6:continue
    if s(p)!=s(c):p=[v for j in range(len(p)-2,-1,-2) for v in p[j:j+2]]
    b[5]=p;n+=1
json.dump(B,open(O+'buildings.json','w'),separators=(',',':'),ensure_ascii=False);print('trimmed',n,'left',k)
