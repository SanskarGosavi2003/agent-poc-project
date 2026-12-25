import requests,rasterio,numpy as np,os
from concurrent.futures import ThreadPoolExecutor as T
from pyproj import Transformer
from rasterio.windows import from_bounds
os.environ.update(CURL_CA_BUNDLE='/root/.ccr/ca-bundle.crt',GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_MULTIRANGE='YES')
b='https://storage.googleapis.com/storage/v1/b/open-buildings-temporal-data/o'
n=[];tok=None
while 1:
  q=requests.get(b,params=dict(prefix='v1/geotiffs/3be7c_2023_06_30/',**({'pageToken':tok} if tok else {}))).json();n+=[i['name'] for i in q.get('items',[]) if i['name'].endswith('.tif')];tok=q.get('nextPageToken')
  if not tok:break
print(len(n),'tiles')
X=Transformer.from_crs(4326,32643,always_xy=True).transform
x0,y0=X(72.80,19.155);x1,y1=X(72.885,19.215)
def look(k):
  with rasterio.open('/vsicurl/https://storage.googleapis.com/open-buildings-temporal-data/'+k) as d:
    B=d.bounds;return k,d.crs.to_epsg(),B,d.res,d.count,d.descriptions,d.shape
r=list(T(24).map(look,n));print(r[0])
hit=[a for a in r if a[2].left<x1 and a[2].right>x0 and a[2].bottom<y1 and a[2].top>y0];print(len(hit),[ (h[0][-20:],h[2]) for h in hit])
W=int((x1-x0)/2);H=int((y1-y0)/2);out=np.zeros((3,H,W),'f4')
from rasterio.vrt import WarpedVRT;from rasterio.transform import from_origin
for h in hit:
  with rasterio.open('/vsicurl/https://storage.googleapis.com/open-buildings-temporal-data/'+h[0]) as d:
    with WarpedVRT(d,crs='EPSG:32643',transform=from_origin(x0,y1,2,2),width=W,height=H) as v:
      a=np.nan_to_num(v.read());a[a<-1]=0;out=np.maximum(out,a)
np.save('hgt.npy',out);np.save('hgt_o.npy',[x0,y1]);print(out.shape,[ (o.max(),o.mean()) for o in out])
