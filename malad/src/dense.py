# dense.py: slum huts are drawn smaller than the built area the satellite shows. Each hut grows outwards, up to 4 m, while the ground is
# built up (Open Buildings 2.5D presence), stopping about 1 m from its neighbours and clear of roads, rails and water. Runs after survapply.py; order of buildings kept
import json,numpy as np
from scipy import ndimage as nd
from shapely.geometry import Polygon,LineString
from shapely import STRtree,prepare
from pyproj import Transformer
O='/home/user/agent-poc-project/malad/';HX,HZ=3866,2056
P=Transformer.from_crs(4326,32643,always_xy=True).transform;cx,cy=P((72.8055+72.8785)/2,(19.1675+19.2055)/2)
a=np.load('hgt.npy',mmap_mode='r');x0,y1=np.load('hgt_o.npy');fx=(cx-HX-x0)/2;fz=(y1-(cy+HZ))/2
pr=nd.gaussian_filter(nd.shift(np.asarray(a[2],np.float32),(-fz,-fx),order=1)[:HZ,:HX],.6)
B=json.load(open(O+'buildings.json'));R=json.load(open(O+'roads.json'));base=json.load(open(O+'base.json'))
pt=lambda c:[(c[i]/10,c[i+1]/10) for i in range(0,len(c)-1,2)]
G=[None]*len(B);ok=[]
for i,b in enumerate(B):
    if len(b[5])>5 and b[5][0]!=-36300:
        g=Polygon(pt(b[5])).buffer(0)
        if g.geom_type=='Polygon' and g.area>4:G[i]=g;ok.append(i)
WD=[13,10.5,9.5,8,6,3.6,3.6,1.8];ob=[]
for r in R:
    if len(r[5])>3:ob.append(LineString(pt(r[5])).buffer((r[7]/20 if len(r)>7 and r[7] else WD[min(r[2],7)]/2+.3)+1.2))
for r in base['rails2']:
    c=next((x for x in r if isinstance(x,list)),None)
    if c and len(c)>3:ob.append(LineString(pt(c)).buffer(5))
for w in base['water']:
    if len(w)>5:ob.append(Polygon(pt(w)).buffer(1))
TO=STRtree(ob);gs=[G[i] for i in ok];T=STRtree(gs);pos={i:k for k,i in enumerate(ok)};cur=list(gs)
def dens(g):
    x0,z0,x1,z1=g.bounds;s=pr[max(0,int((z0+HZ)/2)):int((z1+HZ)/2)+1,max(0,int((x0+HX)/2)):int((x1+HX)/2)+1];return float(s.mean()) if s.size else 0
A0=A1=n=0;zone=[0,0,0]
S=[i for i in ok if i>9385 and B[i][0]==0 and G[i].area<260 and B[i][1]<=75]
near={i:([k for k in T.query(G[i].buffer(9)) if k!=pos[i]],[ob[k] for k in TO.query(G[i].buffer(5))]) for i in S}
for d in(.6,.7,.8,.9,1.0):          # growth in small rounds, so neighbours share the gap
    for i in S:
        g=cur[pos[i]];q=g.buffer(d,join_style='mitre',mitre_limit=1.6)
        if q.area>300 or dens(q)<.34:continue
        if any(q.intersects(o) for o in near[i][1]):continue
        z=q.buffer(.95)
        if any(z.intersects(cur[k]) for k in near[i][0]):continue
        cur[pos[i]]=q
for i in S:
    g=cur[pos[i]];A0+=G[i].area;A1+=g.area
    if g is G[i]:continue
    g=g.simplify(.15);B[i][5]=[round(v*10) for p in list(g.exterior.coords)[:-1] for v in p];n+=1
json.dump(B,open(O+'buildings.json','w'),separators=(',',':'),ensure_ascii=False)
print('huts',len(S),'grown',n,'area ha',round(A0/1e4,1),'->',round(A1/1e4,1))
