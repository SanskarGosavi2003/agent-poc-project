# road widths from the real gap between buildings; buildings cut back to the road edge, blocks split where a lane runs through
import json,math,numpy as np,collections as C
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from shapely import STRtree,prepare
O='/home/user/agent-poc-project/malad/';B=json.load(open('../ph/buildings_full.json'));R=json.load(open(O+'roads.json'))
WD=[13,10.5,9.5,8,6,3.6,3.6,1.8];LO=[13,9.5,8.5,6.6,4.4,2.4,1.6,1.2];KEEP=set(range(9376,9386))
pg=lambda b:Polygon([(b[5][i]/10,b[5][i+1]/10) for i in range(0,len(b[5]),2)]) if len(b[5])>5 else None
G=[pg(b) for b in B];V=[i for i,g in enumerate(G) if g];T=STRtree([G[i] for i in V]);W=[];S=[]
for r in R:
    r[:]=r[:7];k=min(r[2],7);c=r[5];up=isinstance(r[6],list) and max(r[6])>0;w=WD[k]
    if len(c)<4:r.append(round(w*10));S.append(None);continue
    L=LineString([(c[i]/10,c[i+1]/10) for i in range(0,len(c),2)])
    if not up:
        n=max(2,int(L.length/3));d=[]
        for j in range(n):
            p=L.interpolate((j+.5)/n,normalized=True);q=T.query(p.buffer(w/2+1))
            d.append(min([G[V[int(i)]].distance(p) for i in q],default=9))
        d=[x for x in d if x>.6] or [9];w=min(w,max(LO[k],2*(np.percentile(d,20)-.25)))
    r.append(round(w*10));W.append((k,w));S.append(None if up else L.buffer(w/2+.35,cap_style=2,join_style=2))
print('mean width by class',{k:(round(np.mean([w for q,w in W if q==k]),1),WD[k]) for k in range(8)})
SI=[i for i,s in enumerate(S) if s];ST=STRtree([S[i] for i in SI]);n=C.Counter();X=[];out=[]
SG=None
for i,b in enumerate(B):
    g=G[i]
    if i in(9121,9122):out.append(None);continue # open forecourt in photos of Inorbit's car-park side
    if g is None or i in KEEP:out.append(b);continue
    q=[S[SI[int(j)]] for j in ST.query(g,predicate='intersects')]
    if not q:out.append(b);continue
    g=g if g.is_valid else g.buffer(0);h=g.difference(unary_union(q));P=[p for p in (h.geoms if hasattr(h,'geoms') else [h]) if p.geom_type=='Polygon']
    P=[p.simplify(.25) for p in P];P=sorted([p for p in P if p.area>9 and not p.buffer(-.9).is_empty],key=lambda p:-p.area)
    if P and b[0] in(1,2,3) and sum(p.area for p in P)<g.area*.985:P=[P[0]]+[p for p in P[1:] if p.area>60]
    n['cut' if len(P)==1 else 'split' if P else 'removed']+=1
    c=b[5];s0=sum(c[a]*c[(a+3)%len(c)]-c[(a+2)%len(c)]*c[a+1] for a in range(0,len(c),2))>0
    new=[]
    for p in P:
        co=list(p.exterior.coords)[:-1];s=sum(co[a][0]*co[(a+1)%len(co)][1]-co[(a+1)%len(co)][0]*co[a][1] for a in range(len(co)))>0
        new.append(b[:5]+[[round(v*10) for t in (co if s==s0 else co[::-1]) for v in t]])
    if new:out.append(new[0]);X+=new[1:]
    else:out.append(None)
last=max(KEEP);
# landmark code addresses buildings by index: an early gap is filled with a later building, later gaps just close up
tail=[b for b in out[last+1:] if b]+X;head=out[:last+1]
for i,b in enumerate(head):
    if b is None:head[i]=tail.pop()
json.dump(head+tail,open('../ph/buildings_clip.json','w'),ensure_ascii=False,separators=(',',':'));print(dict(n),'extra pieces',len(X),'total',len(head+tail))
open(O+'roads.json','w').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in R)+'\n]')
t=json.load(open(O+'trees.json'));K=[a for a in t if not len(ST.query(Point(a[0]/10,a[1]/10),predicate='intersects'))];print('trees on roads removed',len(t)-len(K))
open(O+'trees.json','w').write('[\n'+',\n'.join(json.dumps(a,separators=(',',':')) for a in K)+'\n]')
