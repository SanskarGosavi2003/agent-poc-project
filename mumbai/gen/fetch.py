"""fetch.py gFolder: gets the newest release of the open map for the city. Prints 'nothing new' and ends with 3 if release, generators and area data are all as they were at the last good run. Refuses a release that has lost more than 5 % of anything."""
import os,sys,json,hashlib,subprocess,re
H=os.path.dirname(os.path.abspath(__file__));G=sys.argv[1]+'/';W=H+'/../work/'
import pyarrow.fs as fs,pyarrow.parquet as pq
R=sorted(re.search(r'[^/]+$',f.path)[0] for f in fs.S3FileSystem(anonymous=True,region='us-west-2').get_file_info(fs.FileSelector('overturemaps-us-west-2/release/')) if f.type==fs.FileType.Directory);R=[r for r in R if re.fullmatch(r'\d{4}-\d\d-\d\d\.\d+',r)][-1]
h=hashlib.md5()
for d in(H,H+'/layers',W+'base',H+'/../src/lm'):
    for f in sorted(os.listdir(d)):
        if re.search(r'\.(py|js|json)$',f):h.update(open(d+'/'+f,'rb').read())
now={'map':R,'made of':h.hexdigest()};old=json.load(open(G+'state.json')) if os.path.exists(G+'state.json') else {}
print('map',R,'was',old.get('map'))
if '--force' not in sys.argv and all(old.get(k)==v for k,v in now.items()):print('nothing new');sys.exit(3)
os.makedirs(W+'raw',exist_ok=True);T='buildings/building base/infrastructure base/land_use places/place'.split()
P=[subprocess.Popen([sys.executable,H+'/../src/get_map.py',t],env={**os.environ,'MAP':R}) for t in T]
if any([p.wait() for p in P]):sys.exit('the map could not be fetched')
now['rows']={t:pq.read_metadata(f"{W}raw/{t.split('/')[1]}.parquet").num_rows for t in T};print(now['rows'])
bad=[t for t,n in old.get('rows',{}).items() if now['rows'][t]<.95*n]
if bad:sys.exit(f'the new map has lost a part of {bad}: {old["rows"]} -> {now["rows"]}; the city stays as it is')
json.dump(now,open(W+'gen/state.json','w'),indent=1)
