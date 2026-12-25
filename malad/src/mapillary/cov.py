import json,urllib.parse,subprocess,concurrent.futures as cf
def q(b):
    u='https://graph.mapillary.com/images?fields=id,captured_at,computed_geometry,geometry,compass_angle,computed_compass_angle,is_pano,sequence,creator,height,width&limit=2000&bbox='+','.join(f'{v:.5f}' for v in b)
    r=subprocess.run(['curl','-s','-m','40',u],capture_output=True,text=True).stdout
    try:return json.loads(r)
    except Exception:return {'error':r[:100]}
C=[(72.8055+i*.0073,19.1665+j*.004,72.8055+(i+1)*.0073,19.1665+(j+1)*.004) for i in range(10) for j in range(10)]
A={};E=0
with cf.ThreadPoolExecutor(4) as x:
    for b,r in zip(C,x.map(q,C)):
        if 'data' not in r:E+=1;e=r;continue
        for d in r['data']:A[d['id']]=d
print(len(A),'errors',E, e if E else '')
json.dump(list(A.values()),open('all.json','w'))
