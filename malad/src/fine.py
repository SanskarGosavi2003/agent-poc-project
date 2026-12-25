# full-resolution heights: split podium from tower, tighten each height
import os,numpy as np,rasterio,time
from rasterio.vrt import WarpedVRT
from rasterio.transform import from_origin
from concurrent.futures import ThreadPoolExecutor as T
from pyproj import Transformer
os.environ.update(CURL_CA_BUNDLE='/root/.ccr/ca-bundle.crt',GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_CACHEMAX='256')
P=Transformer.from_crs(4326,32643,always_xy=True).transform
x0,y0=P(72.8055,19.1675);x1,y1=P(72.8785,19.2055);t=time.time()
b='https://storage.googleapis.com/open-buildings-temporal-data/v1/geotiffs/3be7c_2023_06_30/'
W,H=int((x1-x0)+60),int((y1-y0)+60);rows=8;tf=from_origin(x0-30,y1+30,1,1)
def rd(a):
    f,k=a
    with rasterio.open('/vsicurl/'+b+f) as d,WarpedVRT(d,crs='EPSG:32643',transform=tf,width=W,height=H,resampling=rasterio.enums.Resampling.bilinear) as v:
        h0,h1=H*k//rows,H*(k+1)//rows;return k,h0,np.nan_to_num(v.read([2,3],window=((h0,h1),(0,W)))).astype('f2')
out=np.zeros((2,H,W),'f2')
for k,h0,a in T(16).map(rd,[(f,k) for f in('tile_IUNlxtjOUjw.tif','tile_Le9ixN735Fg.tif','tile_Li7PScn8Ido.tif','tile_QvxUu455F2E.tif') for k in range(rows)]):
    s=out[:,h0:h0+a.shape[1]];np.maximum(s,a,out=s)
np.save('h1.npy',out);np.save('h1_o.npy',[x0-30,y1+30]);print(out.shape,out[0].max(),time.time()-t)
