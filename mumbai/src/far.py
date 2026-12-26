# far.py c_r … : what lies beyond the edge of an area, seen from inside it -> far.json: ground heights and satellite colour of the ring around it, the sea there, and the taller buildings of the neighbours. Run after every area is built.
import json,os,sys,io,base64,math,numpy as np,rasterio,shapely,pyarrow.parquet as pq,warnings;warnings.filterwarnings('ignore')
from rasterio.windows import from_bounds;from shapely import wkb;from shapely.ops import transform;from PIL import Image
from pyproj import Transformer
from grid import *
H=os.path.dirname(os.path.abspath(__file__))+'/../work/';K=3.2;D=np.load(H+'raw/dem.npz');E0=D['E'];INVT=Transformer.from_crs(32643,4326,always_xy=True)
def dem(X,Y):
    lo,la=INVT.transform(X,Y);n=2.0**int(D['z']);x=((lo+180)/360*n-int(D['x']))*256-.5;y=((1-np.arcsinh(np.tan(np.radians(la)))/np.pi)/2*n-int(D['y']))*256-.5
    x=np.clip(x,0,E0.shape[1]-2);y=np.clip(y,0,E0.shape[0]-2);i=y.astype(int);j=x.astype(int);u=x-j;v=y-i
    return (E0[i,j]*(1-u)+E0[i,j+1]*u)*(1-v)+(E0[i+1,j]*(1-u)+E0[i+1,j+1]*u)*v
OC=shapely.unary_union([transform(P,wkb.loads(q['geometry'])).buffer(0) for q in pq.read_table(H+'raw/water.parquet',columns=['subtype','geometry']).to_pylist() if q['subtype']=='ocean'])
TONE=json.load(open(H+'raw/tone.json'));BC={}
def blds(c,r):
    if (c,r) not in BC:
        f=H+f'../../malad/buildings.json' if (c,r)==(0,0) else H+f'sq/{c}_{r}/buildings.json';o=[]
        for b in json.load(open(f)) if os.path.exists(f) else []:
            if b[1]<150 and b[1]*len(b[5])>0 and b[1]<100:continue
            p=np.array(b[5],float).reshape(-1,2)/10
            if len(p)<3:continue
            d=np.roll(p,-1,0)-p;l=np.hypot(*d.T);k=l.argmax();u=d[k]/(l[k] or 1);a=p@u;q=p@np.array([-u[1],u[0]]);w,h=np.ptp(a),np.ptp(q);A=(a.max()+a.min())/2;B=(q.max()+q.min())/2
            o.append((A*u[0]-B*u[1],A*u[1]+B*u[0],w,h,math.atan2(-u[1],u[0]),b[1]/10,b[2]/10))
        BC[c,r]=np.array(o,float).reshape(-1,7)
    return BC[c,r]
def main(k):
    c,r=map(int,k.split('_'));X,Y=centre(c,r) if 'centre' in globals() else (CX+c*2*HX,CY+r*2*HZ)
    ax=lambda h,n,m:np.r_[np.linspace(-K*h,-h,n,endpoint=False),np.linspace(-h,h,m,endpoint=False),np.linspace(h,K*h,n+1)]
    gx,gz=ax(HX,44,36),ax(HZ,28,24);XX,ZZ=np.meshgrid(gx,gz);h=dem(X+XX,Y-ZZ);sea=shapely.contains_xy(OC.buffer(-20),X+XX,Y-ZZ);h=np.where(sea,-99,h)
    with rasterio.open(H+'raw/sat.tif') as d:
        A=d.read(window=from_bounds(X-K*HX,Y-K*HZ,X+K*HX,Y+K*HZ,d.transform),out_shape=(3,560,1056),boundless=True,fill_value=0).astype('f4')
    no=A.sum(0)<6;L=A[:,~no].mean(1) if (~no).any() else np.array([80,85,60.])
    for i,(g,o) in enumerate(TONE):A[i]=np.where(no,L[i],A[i])*g+o
    b=io.BytesIO();Image.fromarray(np.moveaxis(A.clip(0,255).astype('u1'),0,2)).save(b,'JPEG',quality=78)
    S=[];g=shapely.transform(OC.intersection(shapely.box(X-K*HX,Y-K*HZ,X+K*HX,Y+K*HZ)).difference(shapely.box(X-HX,Y-HZ,X+HX,Y+HZ)),lambda q:np.c_[q[:,0]-X,Y-q[:,1]]).simplify(12)
    for i in(-1,0,1):
        for j in(-1,0,1):
            if not(i or j):continue
            lo=lambda k,h:-K*h if k<0 else h if k>0 else -h
            hi=lambda k,h:-h if k<0 else K*h if k>0 else h
            z=g.intersection(shapely.box(lo(i,HX),lo(j,HZ),hi(i,HX),hi(j,HZ)));S+=[[round(v) for p in q.exterior.coords[:-1] for v in p[:2]] for q in getattr(z,'geoms',[z]) if q.geom_type=='Polygon' and q.area>2e4]
    T=[]
    for i in(-1,0,1):
        for j in(-1,0,1):
            if i or j:
                o=blds(c+i,r+j)
                if len(o):o=o.copy();o[:,0]+=i*2*HX;o[:,1]-=j*2*HZ;T.append(o)
    T=np.vstack(T) if T else np.zeros((0,7));T=T[(abs(T[:,0])<K*HX)&(abs(T[:,1])<K*HZ)]
    if len(T):
        dd=np.hypot(np.maximum(0,abs(T[:,0])-HX),np.maximum(0,abs(T[:,1])-HZ));s=T[:,5]*np.sqrt(T[:,2]*T[:,3]+30)/(dd+500);T=T[np.argsort(-s)[:7000]]
    out={'x':[round(v) for v in gx],'z':[round(v) for v in gz],'h':[round(float(v)*10) for v in h.ravel()],'sea':S,'b':[v for t in T for v in(round(t[0]),round(t[1]),round(t[2]),round(t[3]),round(t[4]*100),round(t[5]),round(t[6]))],'img':'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()}
    f=H+'../../malad/far.json' if k=='0_0' else H+f'sq/{k}/far.json';json.dump(out,open(f,'w'),separators=(',',':'));print(k,len(T),'buildings',len(S),'sea',os.path.getsize(f)//1000,'KB')
for k in sys.argv[1:]:main(k)
