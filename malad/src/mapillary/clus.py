# fetch metadata + 3D reconstructions for every photo within 16 m of a named road
import json,subprocess,os,sys,zlib,collections,concurrent.futures as cf
road,y0=sys.argv[1],float(sys.argv[2]);tag=sys.argv[3]
O=[o for o in json.load(open('pts.json')) if o[8]==road and o[4]>=y0];ids=[o[0] for o in O]
F='id,captured_at,computed_geometry,computed_rotation,computed_altitude,camera_parameters,camera_type,exif_orientation,height,width,sequence,creator,merge_cc,sfm_cluster,atomic_scale'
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
json.dump(M,open(f'meta_{tag}.json','w'));os.makedirs('cl',exist_ok=True)
def d(q):
    i,u=q;f=f'cl/{i}.z'
    if not os.path.exists(f):subprocess.run(['curl','-s','-m','50','-o',f,u])
    try:
        r=json.loads(zlib.decompress(open(f,'rb').read()));r=r[0] if isinstance(r,list) else r;return i,len(r['shots']),len(r['points'])
    except Exception as e:os.path.exists(f) and os.remove(f);return i,0,str(e)[:40]
with cf.ThreadPoolExecutor(4) as x:R=list(x.map(d,C.items()))
print(tag,'photos',len(ids),'meta',len(M),'with pose',sum(1 for m in M.values() if m.get('computed_rotation')),'clusters',len(C),'bad',sum(1 for r in R if not r[1]),'points',sum(r[2] for r in R if r[1]))
print(collections.Counter(m.get('computed_altitude') is not None for m in M.values()))
