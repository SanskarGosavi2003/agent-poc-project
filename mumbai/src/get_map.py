# open map data (Overture, which carries OpenStreetMap and building footprints) for the city box -> work/raw/<type>.parquet
import sys,time,os,pyarrow.dataset as ds,pyarrow.fs as fs,pyarrow.parquet as pq,pyarrow.compute as pc
from grid import W,S,E,N
O=os.path.dirname(os.path.abspath(__file__))+'/../work/raw/';s3=fs.S3FileSystem(anonymous=True,region='us-west-2')
for a in sys.argv[1:]:
    th,ty=a.split('/');t=time.time();p=O+ty+'.parquet'
    if os.path.exists(p):continue
    d=ds.dataset(f'overturemaps-us-west-2/release/{os.environ.get('MAP','2026-12-16.0')}/theme={th}/type={ty}/',filesystem=s3,format='parquet')
    f=(pc.field('bbox','xmin')<E)&(pc.field('bbox','xmax')>W)&(pc.field('bbox','ymin')<N)&(pc.field('bbox','ymax')>S)
    r=d.to_table(filter=f);pq.write_table(r,p+'.part');os.rename(p+'.part',p);print(ty,r.num_rows,os.path.getsize(p)//1000000,'MB',round(time.time()-t),'s',flush=True)
