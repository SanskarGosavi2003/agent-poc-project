# fills open land: trees and scrub at the cover the satellite shows, and plot furniture by what the land is used for -> land.json, land.webp
import json,sys,numpy as np,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'../lst')
import pyarrow.parquet as pq,shapely
from shapely import wkb,ops
from scipy import ndimage as nd
from PIL import Image
from ll import P,cx,cy
import contourpy
O='/home/user/agent-poc-project/malad/';rng=np.random.default_rng(7);HX,HZ=3866,2056
z=np.load('empty.npz');cls,free,rd=z['cls'],z['free'],z['rd'];H,W=cls.shape;far=nd.distance_transform_edt(~(z['bl']|rd|z['wt']))*2;wd=nd.distance_transform_edt(~z['wt'])*2;rdD,rdI=nd.distance_transform_edt(~rd,return_indices=True)
cell=lambda x,y:(min(H-1,max(0,int((y+HZ)/2))),min(W-1,max(0,int((x+HX)/2))))
L=[]
for f in('land_use','land'):
    for r in pq.read_table(f+'.parquet',columns=['subtype','class','names','geometry']).to_pylist():
        g=wkb.loads(r['geometry'])
        if g.geom_type in('Polygon','MultiPolygon') and r['class'] not in('island','land'):
            L.append((r['subtype'],r['class'],(r['names'] or {}).get('primary') or '',shapely.make_valid(ops.transform(lambda x,y,*_:(np.array(P(x,y)[0])-cx,cy-np.array(P(x,y)[1])),g))))
wet=shapely.unary_union([g for s,c,n,g in L if s=='wetland']);shapely.prepare(wet)
# plants
T=json.load(open(O+'trees.json'));m=np.ones((H,W),bool)
for x,y,_ in T:m[cell(x/10,y/10)]=0
td=nd.distance_transform_edt(m)*2;N=[]
def scatter(st,f):
    xs=np.arange(-HX+st/2,HX,st);zs=np.arange(-HZ+st/2,HZ,st)
    for a in zs:
        for b in xs:
            x=b+rng.uniform(-.45,.45)*st;y=a+rng.uniform(-.45,.45)*st;i,j=cell(x,y)
            if free[i,j]:
                k=f(x,y,i,j)
                if k is not None:N.append([round(x*10),round(y*10),k])
scatter(8.5,lambda x,y,i,j:(1 if wet.contains(shapely.Point(x,y)) else 0) if cls[i,j]==1 and td[i,j]>6.5 and far[i,j]>4 else None)
nt=len(N)
scatter(10.5,lambda x,y,i,j:4 if far[i,j]>6 and (cls[i,j]==0 and rng.random()<.8 or cls[i,j]==1 and td[i,j]>4 and rng.random()<.3 or cls[i,j]==2 and rng.random()<.12) else None)
# plots
q=nd.binary_opening(free&(cls==2),iterations=3);q=nd.binary_closing(q,iterations=3)&free;lb,n=nd.label(q);PL=[];IT=[]
def put(k,x,y,a=None,s=1):IT.append([k,round(x*10),round(y*10),round((rng.uniform(0,6.28) if a is None else a)*100),round(s*100)])
for i,ob in enumerate(nd.find_objects(lb)):
    M=lb[ob]==i+1;a=M.sum()*4
    if a<700:continue
    ys,xs=np.nonzero(M);oy,ox=ob[0].start,ob[1].start;D=nd.distance_transform_edt(np.pad(M,1))[1:-1,1:-1]*2;k=np.argmax(D);iy,ix=np.unravel_index(k,D.shape);X=(ix+ox+.5)*2-HX;Z=(iy+oy+.5)*2-HZ;r=D.max()
    t=sorted([(g.area,s,c,nm) for s,c,nm,g in L if g.contains(shapely.Point(X,Z))])[:3];S=' '.join(v[1]+' '+v[2] for v in t);nm=next((v[3] for v in t if v[3] and v[1] in('park','recreation')),'')
    kind='play' if any(w in S for w in('park','recreation','pitch','playground','school','education')) and 'national_park' not in S else 'site' if 'construction' in S or a>9000 and 'wetland' not in S and X<3000 else 'open'
    if 'national_park' in S or 'nature' in S:kind='open'
    if i>=0 and a>150000:kind='site'
    pts=np.c_[(xs+ox+.5)*2-HX,(ys+oy+.5)*2-HZ];ang=0
    c=np.cov((pts-pts.mean(0)).T);w,v=np.linalg.eigh(c);ang=float(np.arctan2(v[0,1],v[1,1]))
    # fence line round the plot, open where it meets the nearest road
    F=np.pad(M,2).astype(float);F=nd.gaussian_filter(F,1.2);ln=max(contourpy.contour_generator(z=F).lines(.35),key=len)
    ring=shapely.LineString([((p[0]-2+ox+.5)*2-HX,(p[1]-2+oy+.5)*2-HZ) for p in ln]).simplify(2.2);co=np.array(ring.coords)
    dr=[rdD[cell(*p)] for p in co];g=co[int(np.argmin(dr))]
    if kind!='open' and len(co)>3:PL.append([1 if kind=='site' else 0,nm,[round(v*10) for p in co for v in p],round(g[0]*10),round(g[1]*10),int(a)])
    def rp(e):
        ok=np.argwhere(D>e)
        if not len(ok):return None
        y,x=ok[rng.integers(len(ok))];return (x+ox+rng.random())*2-HX,(y+oy+rng.random())*2-HZ
    if kind=='play':
        if r>14:put(7,X,Z,ang,1);put(8,X,Z,ang,1)
        if r>24:
            for s in(-1,1):put(9,X+np.sin(ang)*s*min(40,r*.9),Z+np.cos(ang)*s*min(40,r*.9),ang+(np.pi if s>0 else 0))
        for _ in range(min(26,int(a/260))):
            p=rp(4)
            if p:put(12,*p)
    elif kind=='site':
        for k,c0 in((0,a/5200),(1,a/1500),(2,a/3000),(3,a/2600),(4,a/3600),(5,a/5200),(6,a/16000),(10,a/9000)):
            for _ in range(min(60,int(c0+rng.random()))):
                p=rp(7 if k in(5,6,0) else 4)
                if p:put(k,*p,s=rng.uniform(.7,1.4) if k in(1,3) else 1)
    else:
        for k,c0 in((1,a/2600),(2,a/9000),(3,a/7000),(5,a/9000)):
            for _ in range(min(30,int(c0+rng.random()*.8))):
                p=rp(5)
                if p:put(k,*p,s=rng.uniform(.5,1))
json.dump({'plants':N,'plots':PL,'items':IT},open(O+'land.json','w'),separators=(',',':'))
g=np.where(far>1.5,np.choose(np.minimum(cls,3),[3,1,2,0]),0).astype(np.uint8);Image.fromarray(g[::2,::2]*80).save(O+'land.png',optimize=True)
import collections,os
print('trees',nt,'scrub',len(N)-nt,'plots',len(PL),collections.Counter(p[0] for p in PL),'items',sorted(collections.Counter(i[0] for i in IT).items()),os.path.getsize(O+'land.json'),os.path.getsize(O+'land.png'))
