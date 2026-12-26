# citymap.py : one light map of the whole city for the full-screen map -> malad/city.json and the page: sea, main roads, railways, stations. Metres from the centre of Malad, z south. Run after the areas are finished.
import json,os,shapely,numpy as np,pyarrow.parquet as pq
from shapely import wkb;from shapely.ops import transform,linemerge
from grid import *
H=os.path.dirname(os.path.abspath(__file__))+'/';N=json.load(open(H+'names.json'));X0,Y0=centre(0,0);R=[[],[],[],[]];T=[];S=[]
B=shapely.box(-14*HX,-16*HZ,9*HX,32*HZ);fl=lambda g:[round(v) for p in g.coords for v in p[:2]]
for k in N:
    c,r=map(int,k.split('_'));D=H+'../../malad/' if k=='0_0' else H+f'../work/sq/{k}/';ox,oz=c*2*HX,-r*2*HZ
    f=lambda q:np.array(q,float).reshape(-1,2)/10+(ox,oz)
    for e in json.load(open(D+'roads.json')):
        if e[2]<4:R[e[2]].append(shapely.LineString(f(e[5])))
    b=json.load(open(D+'base.json'));T+=[shapely.LineString(f(q[2])) for q in b['rails'] if len(q[2])>3 and q[0] in('standard_gauge','rail','broad_gauge','unknown','r')] or [shapely.LineString(f(q[2])) for q in b['rails'] if len(q[2])>3]
    S+=[[q[0],round(q[2]),round(q[3]),c,r] for q in b.get('rst',[])]
S.append(['Malad',700,-16,0,0])
def lines(L,t):
    m=linemerge(shapely.unary_union([shapely.set_precision(l,1) for l in L]));return [fl(g) for g in getattr(m.simplify(t),'geoms',[m]) if g.length>40]
sea=shapely.unary_union([transform(P,wkb.loads(q['geometry'])).buffer(0) for q in pq.read_table(H+'../work/raw/water.parquet',columns=['subtype','geometry']).to_pylist() if q['subtype']=='ocean'])
sea=shapely.transform(sea,lambda q:np.c_[q[:,0]-X0,Y0-q[:,1]]).intersection(B).simplify(12)
sea=[[fl(shapely.LineString(w.coords)) for w in [g.exterior,*[i for i in g.interiors if shapely.Polygon(i).area>2e4]]] for g in getattr(sea,'geoms',[sea]) if g.geom_type=='Polygon' and g.area>2e4]
# one joined network for routes across areas: lines between real junctions, ends within 12 m of each other (area edges) made one node
from collections import Counter
AL=[(l,k) for k,q in enumerate(R) for l in q];tr=shapely.STRtree([l for l,_ in AL]);U=linemerge(shapely.unary_union([shapely.set_precision(l,1) for l,_ in AL]));G=[g for g in U.geoms if g.length>1]
en=np.array([c for g in G for c in(g.coords[0],g.coords[-1])]);pt=shapely.points(en);pr=shapely.STRtree(pt).query(pt,predicate='dwithin',distance=12);F=list(range(len(en)))
def fd(a):
    while F[a]!=a:F[a]=F[F[a]];a=F[a]
    return a
for a,b in zip(*pr):F[fd(a)]=fd(b)
ids={};nd=[ids.setdefault(fd(a),len(ids)) for a in range(len(en))];Cn=list(range(len(ids)))
def fc(a):
    while Cn[a]!=a:Cn[a]=Cn[Cn[a]];a=Cn[a]
    return a
for i in range(len(G)):Cn[fc(nd[2*i])]=fc(nd[2*i+1])
big=Counter(fc(nd[2*i]) for i in range(len(G))).most_common(1)[0];RR=[[],[],[],[]];ED=[[],[],[],[]]
for i,g in enumerate(G):
    k=AL[tr.nearest(g.interpolate(.5,normalized=True))][1];s=g.simplify(6);main=fc(nd[2*i])==big[0]
    if g.length<40 and nd[2*i]==nd[2*i+1]:continue
    RR[k].append(fl(s));ED[k]+=[nd[2*i],nd[2*i+1]] if main else [-1,-1]
print('network',len(G),'stretches',big[1],'joined',len(ids),'junctions')
o=dict(sea=sea,roads=RR,ends=ED,rail=lines(T,6),st=S)
for p in(H+'../../malad/',H+'../work/page/'):json.dump(o,open(p+'city.json','w'),ensure_ascii=False,separators=(',',':'))
print(os.path.getsize(H+'../../malad/city.json')//1000,'KB',[len(q) for q in o['roads']],len(o['rail']),'rails',len(S),'stations',len(sea),'sea')
