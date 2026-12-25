import sys,os,time,pyarrow.dataset as ds,pyarrow.fs as fs,pyarrow.parquet as pq,pyarrow.compute as pc
from urllib.parse import urlparse
t=time.time();u=urlparse(os.environ.get('HTTPS_PROXY',''))
po=dict(scheme=u.scheme,host=u.hostname,port=u.port) if u.hostname else None
if po and u.username: po.update(username=u.username,password=u.password)
s3=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=po,tls_ca_file_path='/root/.ccr/ca-bundle.crt') if 'tls_ca_file_path' in (fs.S3FileSystem.__init__.__doc__ or '') else fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=po)
X0,Y0,X1,Y1=72.80,19.155,72.885,19.215
th,ty=sys.argv[1].split('/')
d=ds.dataset(f'overturemaps-us-west-2/release/2026-12-16.0/theme={th}/type={ty}/',filesystem=s3,format='parquet')
f=(pc.field('bbox','xmin')<X1)&(pc.field('bbox','xmax')>X0)&(pc.field('bbox','ymin')<Y1)&(pc.field('bbox','ymax')>Y0)
r=d.to_table(filter=f);pq.write_table(r,ty+'.parquet');print(ty,r.num_rows,round(time.time()-t),'s')
