# buildings the footprint sources miss, recovered from Google Open Buildings 2.5D (2 m presence + height, June 2023)
ST={}
import json,sys,math,numpy as np,random
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from shapely.geometry import Polygon,Point,MultiPoint,box
from shapely import STRtree
from pyproj import Transformer
try:from skimage.segmentation import watershed;from skimage.feature import peak_local_max
except ImportError:sys.exit('needs scikit-image')
random.seed(4);O='/home/user/agent-poc-project/malad/';HX,HZ=3866,2056
P=Transformer.from_crs(4326,32643,always_xy=True).transform;cx,cy=P((72.8055+72.8785)/2,(19.1675+19.2055)/2)
a=np.load('hgt.npy');x0,y1=np.load('hgt_o.npy');fx=(cx-HX-x0)/2;fz=(y1-(cy+HZ))/2
hh=nd.shift(a[1],(-fz,-fx),order=0)[:HZ,:HX];pr=nd.shift(a[2],(-fz,-fx),order=1)[:HZ,:HX]
B=[b for b in json.load(open('../ph/buildings.json'))];R=json.load(open(O+'roads.json'));A=json.load(open(O+'site.json'));base=json.load(open(O+'base.json'));T=json.load(open(O+'trees.json'))
WD=[13,10.5,9.5,8,6,3.6,3.6,1.8];S=2 # 1 m cells for the masks
W,H=HX*2,HZ*2
def mask(fn):
    im=Image.new('L',(W,H));d=ImageDraw.Draw(im);fn(d);return np.array(im)>0
pt=lambda c:[(c[i]/10+HX,c[i+1]/10+HZ) for i in range(0,len(c)-1,2)]
bld=mask(lambda d:[d.polygon(pt(b[5]),fill=1) for b in B if len(b[5])>5])
road=mask(lambda d:[d.line(pt(r[5]),fill=1,width=int(WD[min(r[2],7)]+(2 if r[2]<5 else 0))) for r in R])
rail=mask(lambda d:[d.line(pt(r[1] if isinstance(r[1],list) else r[2]),fill=1,width=9) for r in base['rails'] if r[0] not in('subway','monorail')])
water=mask(lambda d:[d.polygon(pt(w),fill=1) for w in base['water']])
park=mask(lambda d:[d.polygon(pt(q[2]),fill=1) for q in A['areas'] if len(q[2])>5])
big=lambda m:np.kron(m,np.ones((2,2),m.dtype))
PR=nd.gaussian_filter(big(pr),1.1);HI=big(hh)
if '--align' in sys.argv:
    f=lambda dx,dz:float(np.corrcoef(PR[500:3500:3,900:7000:3].ravel(),nd.shift(bld.astype(np.uint8),(dz,dx),order=0)[500:3500:3,900:7000:3].ravel())[0,1])
    print({(dx,dz):round(f(dx,dz),4) for dx in(-4,-2,0,2,4) for dz in(-4,-2,0,2,4)});sys.exit()
tall=mask(lambda d:[d.polygon(pt(b[5]),fill=1) for b in B if len(b[5])>5 and b[1]>=90]);DT=nd.distance_transform_edt(~tall);DB=nd.distance_transform_edt(~bld)
free=~(nd.binary_dilation(bld,iterations=1)|road|rail|water|park)
m=nd.binary_opening(free&(PR>.36),iterations=1);print('new built area ha',m.sum()/1e4)
lab,n=nd.label(m);N=[];sl=nd.find_objects(lab);st=[0,0,0]
bg=[Polygon([(b[5][i]/10,b[5][i+1]/10) for i in range(0,len(b[5]),2)]) if len(b[5])>5 else Point(9e5,9e5) for b in B];bt=STRtree(bg)
gt=np.array(base['terrain'],float);G,gw,gh=base['grid']
def ter(x,z):
    u=min(max((x+HX)/G,0),gw-1.001);v=min(max((z+HZ)/G,0),gh-1.001);i,j=int(u),int(v);f,g=u-i,v-j;q=lambda i,j:gt[j*gw+i];return (q(i,j)*(1-f)+q(i+1,j)*f)*(1-g)+(q(i,j+1)*(1-f)+q(i+1,j+1)*f)*g
def add(cells,off):
    ys,xs=cells
    if len(ys)<14:return
    d1=DT[ys+off[0],xs+off[1]].mean();d2=DB[ys+off[0],xs+off[1]].mean();pm=PR[ys+off[0],xs+off[1]].mean()
    if d1<6 or d2<2.2 or d2<4.5 and pm<.45:ST['halo']=ST.get('halo',0)+1;return
    h=HI[ys+off[0],xs+off[1]];h=h[h>1];h=float(np.percentile(h,70)) if len(h) else 3.0
    X=xs+off[1]+.5-HX;Z=ys+off[0]+.5-HZ;g=MultiPoint(np.c_[X,Z]).convex_hull
    if g.geom_type!='Polygon':return
    q=g.minimum_rotated_rectangle.buffer(.35,join_style=2);c=list(q.exterior.coords)[:-1]
    if len(c)!=4:return
    # keep the area that was seen, not the full box round it
    k=min(1,math.sqrt(len(ys)*1.08/q.area));mx=sum(p[0] for p in c)/4;mz=sum(p[1] for p in c)/4;c=[(mx+(p[0]-mx)*k,mz+(p[1]-mz)*k) for p in c];q=Polygon(c)
    e=sorted([math.dist(c[0],c[1]),math.dist(c[1],c[2])])
    if q.area<12 or e[0]<2.8 or e[1]/e[0]>5:return
    if h>32 and (e[0]<9 or q.area<120 or d2<8):h=9 if q.area<60 else 14
    elif h>11 and (e[0]<6 or q.area<55):h=min(h,9 if q.area<55 else 14)
    if q.distance(Point(-752,1511))<14:return # Inorbit's open car-park entrance
    for i in bt.query(q):
        if bg[int(i)].is_valid and bg[int(i)].intersects(q):q=q.difference(bg[int(i)].buffer(.3,join_style=2))
    if q.geom_type=='MultiPolygon':q=max(q.geoms,key=lambda s:s.area)
    q=q.simplify(.4) if q.geom_type=='Polygon' else q
    if q.is_empty or q.geom_type!='Polygon' or q.area<12 or q.buffer(-1).is_empty:return
    co=list(q.exterior.coords)[:-1];s=sum(co[i][0]*co[(i+1)%len(co)][1]-co[(i+1)%len(co)][0]*co[i][1] for i in range(len(co)))
    if (s>0)!=SG:co=co[::-1]
    N.append((q,max(h,3.0),co))
b0=next(b for b in B if len(b[5])==8);c=b0[5];SG=sum(c[i]*c[(i+3)%8]-c[(i+2)%8]*c[i+1] for i in range(0,8,2))>0
for i,s in enumerate(sl):
    k=lab[s]==i+1;ar=k.sum()
    if ar<16:continue
    hm=np.median(HI[s][k]);dt=nd.distance_transform_edt(np.pad(k,1))[1:-1,1:-1];md=3 if hm<6.5 else 5 if hm<11 else 9
    pk=peak_local_max(nd.gaussian_filter(dt,.8)*(.4+PR[s]),min_distance=md,labels=k.astype(int),exclude_border=False);mk=np.zeros(k.shape,int);mk[tuple(pk.T)]=range(1,len(pk)+1)
    w=watershed(-dt*(.4+PR[s]),mk,mask=k)
    for j,t in enumerate(nd.find_objects(w)):
        if t:
            y,x=np.nonzero(w[t]==j+1);add((y,x),(s[0].start+t[0].start,s[1].start+t[1].start))
near=STRtree([Point(b[5][0]/10,b[5][1]/10) for b in B])
M=[];keep=[];kt=[]
for q,h,co in N:
    x,z=q.centroid.x,q.centroid.y;t=0 if h<6.5 or q.area<40 else 5 if h<11 else 1 if h<32 else 2
    if t==0:h=min(h,7)
    col=B[int(random.choice(near.query(Point(x,z).buffer(90)) if len(near.query(Point(x,z).buffer(90))) else [0]))][3]
    M.append([t,round(h*10),round(min(ter(*p) for p in co)),col,'',[round(v*10) for p in co for v in p]])
print(ST,'recovered',len(M),{t:sum(b[0]==t for b in M) for t in(0,5,1,2)},'area ha',sum(q.area for q,_,_ in N)/1e4)
nt=STRtree([q for q,_,_ in N])
if '--write' in sys.argv:
    rows=lambda n,A:open(O+n,'w').write('[\n'+',\n'.join(json.dumps(a,ensure_ascii=False,separators=(',',':')) for a in A)+'\n]')
    F=lambda n,A:open(n,'w').write('[\n'+',\n'.join(json.dumps(a,ensure_ascii=False,separators=(',',':')) for a in A)+'\n]')
    F('../ph/buildings_full.json',B+M)
    T=json.load(open('../ph/trees.json'));K=[t for t in T if not len(nt.query(Point(t[0]/10,t[1]/10).buffer(1.2),predicate='intersects'))];open(O+'trees.json','w').write('[\n'+',\n'.join(json.dumps(t,separators=(',',':')) for t in K)+'\n]');print('trees',len(T),'->',len(K))
