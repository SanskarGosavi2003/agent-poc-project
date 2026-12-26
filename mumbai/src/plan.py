# which squares hold Greater Mumbai, and what is in each -> work/squares_plan.json
import json,numpy as np,pyarrow.parquet as pq,collections as C
from shapely import wkb;from shapely.geometry import box;from shapely.ops import transform,unary_union
from grid import *
R='../work/raw/'
D=pq.read_table(R+'division_area.parquet').to_pylist()
for d in D:
    if d['subtype'] in('county','region','localadmin','locality'):print(d['subtype'],d['class'],(d['names'] or {}).get('primary'),round(wkb.loads(d['geometry']).area*11700,0),'km2')
T=pq.read_table(R+'building.parquet',columns=['bbox']).column('bbox').combine_chunks();x,y=P((T.field('xmin').to_numpy()+T.field('xmax').to_numpy())/2,(T.field('ymin').to_numpy()+T.field('ymax').to_numpy())/2)
c=np.round((x-CX)/(2*HX)).astype(int);r=np.round((y-CY)/(2*HZ)).astype(int);n=C.Counter(zip(c.tolist(),r.tolist()))
for j in range(3,-10,-1):print(f'{j:3}',' '.join(f'{n.get((i,j),0):6}' for i in range(-2,5)))
import shapely
G=unary_union([transform(P,wkb.loads(d['geometry'])) for d in D if d['subtype']=='county' and (d['names'] or {}).get('primary') in('Mumbai Suburban District','Mumbai City District')]);shapely.prepare(G)
inn=shapely.contains_xy(G,x,y);n=C.Counter(zip(c[inn].tolist(),r[inn].tolist()));S=C.defaultdict(list)
for q in pq.read_table(R+'infrastructure.parquet',columns=['class','names','geometry']).to_pylist():
    if q['class'] in('railway_station','subway_station','railway_halt') and q['names']:
        g=transform(P,wkb.loads(q['geometry']).centroid);k=(round((g.x-CX)/(2*HX)),round((g.y-CY)/(2*HZ)));m=q['names'].get('primary');m=dict(q['names'].get('common') or []).get('en') or m
        if m not in S[k]:S[k].append(m)
L=[]
for (i,j),m in sorted(n.items(),key=lambda a:(-a[0][1],a[0][0])):
    X,Y=centre(i,j);a=G.intersection(box(X-HX,Y-HZ,X+HX,Y+HZ)).area/1e6;print((i,j),m,round(a,1),'km2',S.get((i,j),[])[:14])
    if m>150:L.append([i,j,m,round(a,1)])
json.dump(L,open('../work/squares_plan.json','w'));print(len(L),'squares',sum(q[2] for q in L),'buildings',sum(q[3] for q in L),'km2')
