# what the map knows about every railway station: platforms (shapes), foot bridges, station buildings -> work/stations.json
import json,collections as C,shapely,pyarrow.parquet as pq,warnings;warnings.filterwarnings('ignore')
from shapely import wkb,STRtree;from shapely.ops import transform
from grid import *
R='../work/raw/';rd=lambda f,c:pq.read_table(R+f+'.parquet',columns=c).to_pylist();loc=lambda g:transform(P,wkb.loads(g))
G=shapely.unary_union([loc(d['geometry']) for d in rd('division_area',['subtype','names','geometry']) if d['subtype']=='county' and (d['names'] or {}).get('primary') in('Mumbai Suburban District','Mumbai City District')]).buffer(300)
I=rd('infrastructure',['class','names','geometry']);S=[]
for q in I:
    if q['class'] in('railway_station','railway_halt') and q['names']:
        c=loc(q['geometry']).centroid;m=dict(q['names'].get('common') or [])
        if G.contains(c) and not any(c.distance(s['p'])<250 for s in S):S.append(dict(p=c,n=m.get('en') or q['names']['primary'],mr=m.get('mr'),hi=m.get('hi')))
PL=[loc(q['geometry']) for q in I if q['class']=='platform'];T=STRtree(PL)
seg=[q for q in rd('segment',['subtype','class','level_rules','geometry']) if q['subtype']=='road' and q['class'] in('footway','steps','pedestrian','path')]
F=[(q['class'],loc(q['geometry']),max([l['value'] or 0 for l in q['level_rules'] or []] or [0])) for q in seg];TF=STRtree([f[1] for f in F])
B=[q for q in rd('building',['class','names','geometry']) if q['class'] in('train_station','transportation','station')];BG=[loc(q['geometry']) for q in B];TB=STRtree(BG) if BG else None
o=[]
for s in sorted(S,key=lambda s:-s['p'].y):
    z=s['p'].buffer(230);p=[PL[i] for i in T.query(z,'intersects')];f=[F[i] for i in TF.query(z,'intersects')];b=[i for i in TB.query(z,'intersects')] if TB else []
    r=dict(n=s['n'],mr=s['mr'],hi=s['hi'],sq=[round((s['p'].x-CX)/(2*HX)),round((s['p'].y-CY)/(2*HZ))],area=sum(g.geom_type!='LineString' for g in p),line=sum(g.geom_type=='LineString' for g in p),fob=sum(a!='steps' and l>0 for a,_,l in f),steps=sum(a=='steps' for a,_,_ in f),bld=len(b));o.append(r)
    print(f"{r['n'][:34]:35}{r['mr'] or '-':16} sq {r['sq']} platforms {r['area']} areas {r['line']} lines, bridges {r['fob']}, stairs {r['steps']}, buildings {r['bld']}")
json.dump(o,open('../work/stations.json','w'),ensure_ascii=False);print(len(o),'stations; with platform areas',sum(r['area']>0 for r in o),'; bridges',sum(r['fob']>0 for r in o),'; buildings',sum(r['bld']>0 for r in o),'; Marathi name',sum(bool(r['mr']) for r in o))
