import requests,re,rasterio,os,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
from rasterio.vrt import WarpedVRT;from rasterio.transform import from_origin
from pyproj import Transformer
os.environ.update(CURL_CA_BUNDLE='/root/.ccr/ca-bundle.crt',GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR')
B='https://sentinel-cogs.s3.us-west-2.amazonaws.com/'
def ls(p): return re.findall('<Prefix>([^<]+/)</Prefix>',requests.get(B,params={'list-type':2,'prefix':p,'delimiter':'/'}).text)[0:]
X=Transformer.from_crs(4326,32643,always_xy=True).transform;x0,y0=X(72.80,19.155);x1,y1=X(72.885,19.215)
L=[p for m in('2025/12','2026/1','2026/2') for p in ls(f'sentinel-s2-l2a-cogs/43/Q/BB/{m}/') if p.count('/')==7]
def rd(p):
  try:
    with rasterio.open('/vsicurl/'+B+p+'TCI.tif') as d,WarpedVRT(d,crs='EPSG:32643',transform=from_origin(x0,y1,5,5),width=int((x1-x0)/5),height=int((y1-y0)/5),resampling=rasterio.enums.Resampling.cubic) as v: return v.read()
  except Exception as e: return None
A=[a for a in T(12).map(rd,L[:36]) if a is not None and (a==0).mean()<.02];print(len(L),len(A))
m=np.median(np.stack(A),0).astype('uint8')
from PIL import Image;Image.fromarray(m.transpose(1,2,0)).save('sat.png');print(m.shape)
