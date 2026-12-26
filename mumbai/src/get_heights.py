# building heights and presence (Google Open Buildings 2.5D), 1 m, one file per square -> work/raw/h_<c>_<r>.npz (height in dm, presence in %)
import os,sys,time,requests,numpy as np,rasterio,pyarrow.parquet as pq,collections,json
from rasterio.vrt import WarpedVRT;from rasterio.transform import from_origin
from concurrent.futures import ThreadPoolExecutor as T
from grid import *
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_CACHEMAX='256',GDAL_HTTP_MULTIRANGE='YES',GDAL_HTTP_MAX_RETRY='4',GDAL_HTTP_RETRY_DELAY='2')
O=os.path.dirname(os.path.abspath(__file__))+'/../work/raw/';U='/vsicurl/https://storage.googleapis.com/open-buildings-temporal-data/'
J=O+'htiles.json'
if not os.path.exists(J):
    I=requests.get('https://storage.googleapis.com/storage/v1/b/open-buildings-temporal-data/o',params=dict(prefix='v1/geotiffs/3be7c_2023_06_30/',maxResults=1000),timeout=60).json()['items']
    def look(i):
        with rasterio.open(U+i['name']) as d:return i['name'],d.crs.to_epsg(),list(d.bounds),d.res[0],d.count,d.descriptions
    json.dump(list(T(8).map(look,[i for i in I if i['name'].endswith('.tif')])),open(J,'w'))
L=json.load(open(J));print(len(L),L[0][1:],flush=True)
for a in sys.argv[1:]:
    c,r=map(int,a.split(','));p=O+f'h_{c}_{r}.npz';t=time.time()
    if os.path.exists(p):continue
    x,y=centre(c,r);w,h=2*HX+60,2*HZ+60;x0,y1=x-HX-30,y+HZ+30;tf=from_origin(x0,y1,1,1);out=np.zeros((2,h,w),'f4')
    K=[q[0] for q in L if q[2][0]<x0+w and q[2][2]>x0 and q[2][1]<y1 and q[2][3]>y1-h]
    def rd(q):
        k,j=q;h0,h1=h*j//8,h*(j+1)//8
        with rasterio.open(U+k) as d,WarpedVRT(d,crs='EPSG:32643',transform=tf,width=w,height=h,resampling=rasterio.enums.Resampling.bilinear) as v:return h0,np.nan_to_num(v.read([2,3],window=((h0,h1),(0,w))))
    for h0,b in T(8).map(rd,[(k,j) for k in K for j in range(8)]):
        s=out[:,h0:h0+b.shape[1]];np.maximum(s,b,out=s)
    np.savez_compressed(p,h=(np.clip(out[0],0,900)*10).astype('u2'),p=(np.clip(out[1],0,1)*100).astype('u1'));print(a,len(K),'tiles max',out[0].max(),os.path.getsize(p)//1000000,'MB',round(time.time()-t),'s',flush=True)
