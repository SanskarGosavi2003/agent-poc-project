# how many buildings stand on roads, by road class, by source, and whether a narrower road would clear them
import json,numpy as np,collections as C
from shapely.geometry import Polygon,LineString,Point
from shapely import STRtree
O='/home/user/agent-poc-project/malad/';B=json.load(open(O+'buildings.json'));R=json.load(open(O+'roads.json'))
N0=len(json.load(open('../ph/buildings.json')));WD=[13,10.5,9.5,8,6,3.6,3.6,1.8]
G=[Polygon([(b[5][i]/10,b[5][i+1]/10) for i in range(0,len(b[5]),2)]).buffer(0) if len(b[5])>5 else Point(9e5,9e5) for b in B];T=STRtree(G)
st=C.defaultdict(lambda:[0,0,0,0.]);hit={};cen=C.Counter();free=C.defaultdict(list);tot=C.Counter()
for ri,r in enumerate(R):
    c=r[5]
    if len(c)<4:continue
    L=LineString([(c[i]/10,c[i+1]/10) for i in range(0,len(c),2)]);k=min(r[2],7);w=(r[7]/10 if len(r)>7 else WD[k]);tot[k]+=1
    e=isinstance(r[6],list) and max(r[6])>0
    if e:continue
    P=L.buffer(w/2,cap_style=2);m=9
    for i in T.query(P,predicate='intersects'):
        i=int(i);a=G[i].intersection(P).area
        if a<.5:continue
        on=G[i].intersects(L);s=st[k];s[0]+=1;s[1]+=on;s[2]+=i>=N0;s[3]+=a;hit[i]=max(hit.get(i,0),a/G[i].area);m=min(m,G[i].distance(L))
    if m<9:free[k].append(m)
print('buildings',len(B),'touching a road surface',len(hit),'recovered ones among them',sum(i>=N0 for i in hit))
print('class: overlaps, centre line inside building, recovered, area m2, roads affected/total, clear half-width pct10/50/90')
for k in sorted(st):print(k,WD[k],[round(v) for v in st[k]],f'{len(free[k])}/{tot[k]}',np.percentile(free[k],[10,50,90]).round(1))
print('mostly on road (>50%)',sum(v>.5 for v in hit.values()),' 20-50%',sum(.2<v<=.5 for v in hit.values()),' <20%',sum(v<=.2 for v in hit.values()))
