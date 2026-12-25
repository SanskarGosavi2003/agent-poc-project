import json,sys,numpy as np,collections
sys.path.insert(0,'../lst')
import pyarrow.parquet as pq,shapely
from shapely import wkb,ops
from scipy import ndimage as nd
from ll import P,cx,cy
z=np.load('empty.npz');cls,free=z['cls'],z['free'];S=2
L=[]
for f in('land_use','land'):
    for r in pq.read_table(f+'.parquet',columns=['subtype','class','names','geometry']).to_pylist():
        g=wkb.loads(r['geometry'])
        if g.geom_type not in('Polygon','MultiPolygon'):continue
        g=ops.transform(lambda x,y,*_:(np.array(P(x,y)[0])-cx,cy-np.array(P(x,y)[1])),g);L.append((r['subtype'],r['class'],(r['names'] or {}).get('primary') or '',g))
print(collections.Counter((a,b) for a,b,*_ in L).most_common(45))
q=nd.binary_opening(free&(cls==2),iterations=3);lb,n=nd.label(q);ob=nd.find_objects(lb);o=[]
for i in range(n):
    m=lb[ob[i]]==i+1;a=m.sum()*4
    if a<900:continue
    ys,xs=np.nonzero(m);k=np.argmin((ys-ys.mean())**2+(xs-xs.mean())**2);X=(xs[k]+ob[i][1].start+.5)*2-3866;Z=(ys[k]+ob[i][0].start+.5)*2-2056
    p=shapely.Point(X,Z);t=sorted([(g.area,s,c,nm) for s,c,nm,g in L if g.contains(p)]);o.append((a,int(X),int(Z),[(s,c,nm,int(A)) for A,s,c,nm in t[:3]]))
o.sort(reverse=True,key=lambda v:v[0]);print(len(o),sum(v[0] for v in o)/1e4,'ha')
for v in o[:48]:print(v)
