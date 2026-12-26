# ground colour: median of clear Sentinel-2 passes, 10 m -> work/raw/sat.tif
import requests,re,rasterio,os,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
from rasterio.vrt import WarpedVRT;from rasterio.transform import from_origin
from grid import *
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR');B='https://sentinel-cogs.s3.us-west-2.amazonaws.com/'
def ls(p):return re.findall('<Prefix>([^<]+/)</Prefix>',requests.get(B,params={'list-type':2,'prefix':p,'delimiter':'/'},timeout=60).text)
x0,x1=CX-HX*3.1,CX+HX*7.1;y1,y0=CY+HZ*7.2,CY-HZ*19.2;w,h=int((x1-x0)/10),int((y1-y0)/10);tf=from_origin(x0,y1,10,10)
L=[[p for m in('2025/12','2026/1','2026/2') for p in ls(f'sentinel-s2-l2a-cogs/43/Q/{q}/{m}/') if p.count('/')==7] for q in('BB','BA')];print([len(l) for l in L],'passes',flush=True)
def rd(p):
    try:
        with rasterio.open('/vsicurl/'+B+p+'TCI.tif') as d,WarpedVRT(d,crs='EPSG:32643',transform=tf,width=w,height=h,resampling=rasterio.enums.Resampling.bilinear) as v:return v.read()
    except Exception as e:print(p,repr(e)[:80]);return None
m=np.zeros((3,h,w),'f4')
for l in L[::-1]:                       # the northern tile covers nearly everything; the southern one fills Colaba
    A=[a for a in T(5).map(rd,l[:14]) if a is not None];A=[a for a in A if (a==0).all(0).mean()<.97];print([round(float((a==0).all(0).mean()),2) for a in A],flush=True)
    s=np.stack(A).astype('f4');s[np.broadcast_to((s==0).all(1,keepdims=True),s.shape)]=np.nan
    import warnings;warnings.simplefilter('ignore');q=np.nanmedian(s,0);m=np.where(np.isnan(q),m,q)
m=m.astype('uint8');A=L
with rasterio.open(os.path.dirname(os.path.abspath(__file__))+'/../work/raw/sat.tif','w',driver='GTiff',width=w,height=h,count=3,dtype='uint8',crs='EPSG:32643',transform=tf,compress='deflate') as o:o.write(m)
print('sat',m.shape,len(A))
