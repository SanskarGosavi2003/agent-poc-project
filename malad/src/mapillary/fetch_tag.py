# fetch_tag.py tag : metadata, 3D reconstructions and photos for data/pts_<tag>.json (Mapillary key is added by the environment; never print or ask for it)
import json,subprocess,os,sys,zlib,concurrent.futures as cf
from dl import grab
tag=sys.argv[1];pts=json.load(open(f'pts_{tag}.json'));json.dump(pts,open('pts.json','w'));ids=[o[0] for o in pts]
F='id,captured_at,computed_geometry,computed_rotation,camera_parameters,camera_type,exif_orientation,height,width,sequence,creator,sfm_cluster'
def b(c):
    for _ in range(3):
        r=subprocess.run(['curl','-s','-m','40','https://graph.mapillary.com/?ids='+','.join(c)+'&fields='+F],capture_output=True,text=True).stdout
        try:
            j=json.loads(r)
            if 'error' not in j:return j
        except Exception:pass
    return {}
M={}
with cf.ThreadPoolExecutor(4) as x:
    for j in x.map(b,[ids[i:i+40] for i in range(0,len(ids),40)]):M.update(j)
C={}
for m in M.values():
    s=m.pop('sfm_cluster',None)
    if s and 'url' in s:m['cl']=s['id'];C[s['id']]=s['url']
M={i:m for i,m in M.items() if m.get('computed_rotation') and m.get('camera_parameters')};os.makedirs('im',exist_ok=True);os.makedirs('cl',exist_ok=True);os.makedirs('ocr2',exist_ok=True)
def d(q):
    i,u=q;f=f'cl/{i}.z'
    if not os.path.exists(f):subprocess.run(['curl','-s','-m','50','-o',f,u])
    try:zlib.decompress(open(f,'rb').read());return 1
    except Exception:os.path.exists(f) and os.remove(f);bad.add(i);return 0
bad=set()
with cf.ThreadPoolExecutor(4) as x:n=sum(x.map(d,C.items()))
for m in M.values():
    if m.get('cl') in bad:m.pop('cl')
json.dump(M,open(f'meta_{tag}.json','w'));print('photos',len(ids),'usable',len(M),'reconstructions',n,'bad',len(bad),flush=True)
K=list(M)
for a in range(0,len(K),400):print(a,grab(K[a:a+400]),flush=True)
