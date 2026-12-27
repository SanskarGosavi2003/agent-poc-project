# host.py: gathers the page for hosting on any static host (Cloudflare Pages, etc.) into malad/site: the files the page loads, its own copy of three.js, caching rules.
import os,re,shutil,sys
H=os.path.dirname(os.path.abspath(__file__))+'/..';O=H+'/site';T=H+'/work/node_modules/three'
shutil.rmtree(O,ignore_errors=True);os.makedirs(O+'/three')
for f in os.listdir(H):
    if re.search(r'\.(json|webp|jpg|png|txt)$',f):shutil.copy(f'{H}/{f}',O)
C=H+'/../mumbai/work/page';os.makedirs(O+'/s')
# every area with a strip of its neighbours round it (needs numpy, shapely, Pillow)
import subprocess,sys;sys.path.insert(0,H+'/src');import hide,panel;subprocess.run([sys.executable,H+'/../mumbai/src/margin.py',O+'/s'],check=True)
A=''
for src,name in((H+'/index.html','malad.html'),(C+'/city.html','city.html')):
    t=open(src).read();a=re.search(r'<script type="importmap">.*?</script>',t)[0]
    t=t.replace(a,'<script type="importmap">{"imports":{"three":"./three/build/three.module.js","three/addons/":"./three/examples/jsm/"}}</script>')
    t=t.replace('It needs WebGL and access to cdn.jsdelivr.net.','It needs WebGL.').replace('<title>Malad in 3D</title>','<title>Mumbai in 3D</title>');assert 'cdn.jsdelivr' not in t
    t=panel.apply(hide.apply(t))
    open(O+'/'+name,'w').write(t);A+=t
import base64;pic=lambda n:'data:image/webp;base64,'+base64.b64encode(open(H+f'/src/fly_{n}.webp','rb').read()).decode()   # the first view as a small still inside the page: there with the first paint
open(O+'/index.html','w').write(open(H+'/src/shell.html').read().replace('@@FLY_l@@',pic('l')).replace('@@FLY_p@@',pic('p')).replace('@@ALT@@',repr(os.environ.get('ALT','https://b.mumbai3d.pages.dev'))))
shutil.copy(H+'/src/fly.js',O);subprocess.run([sys.executable,H+'/../mumbai/src/fly.py',O],check=True)   # the flight shown while the city is built
seen=set()
def take(p):
    p=os.path.normpath(p)
    if p in seen:return
    seen.add(p);d=f'{O}/three/{p}';os.makedirs(os.path.dirname(d),exist_ok=True);shutil.copy(f'{T}/{p}',d)
    for m in re.findall(r"from\s*['\"](\.[^'\"]+)['\"]",open(f'{T}/{p}').read()):take(os.path.join(os.path.dirname(p),m))
take('build/three.module.js')
for m in set(re.findall(r"from ?'three/addons/([^']+)'",A)):take('examples/jsm/'+m)
shutil.copy(T+'/LICENSE',O+'/three/LICENSE')
open(O+'/_headers','w').write('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Origin-Agent-Cluster: ?1
  Cache-Control: public, max-age=0, must-revalidate
/version.json
  Access-Control-Allow-Origin: *
/three/*
  ! Cache-Control
  Cache-Control: public, max-age=31536000, immutable
''')
shutil.copytree(C+'/m',O+'/m')
L=C+'/lm'
if os.path.isdir(L):shutil.copytree(L,O+'/lm')
# version.json: what the running page compares itself with (up95.py): the whole site, and the landmark list of each area by itself
import hashlib,json
md=lambda p:hashlib.md5(open(p,'rb').read()).hexdigest()[:10]
open(O+'/404.html','w').write('<!doctype html><meta charset=utf-8><title>Mumbai in 3D</title><p>Nothing here. <a href="/">Open Mumbai in 3D</a></p>')
for f in('_worker.js','_routes.json'):shutil.copy(os.path.dirname(os.path.abspath(__file__))+'/../../ci/site/'+f,O+'/'+f)          # the country check
al=sorted(os.path.join(d,f) for d,_,F in os.walk(O) for f in F if not (d.endswith('/lm') or '/three' in d or f in('_headers','_worker.js','_routes.json')))
json.dump({'v':hashlib.md5(''.join(md(f) for f in al).encode()).hexdigest()[:10],'lm':{f[:-5]:md(L+'/'+f) for f in sorted(os.listdir(L))} if os.path.isdir(L) else {}},open(O+'/version.json','w'))
n=[(os.path.getsize(os.path.join(d,f)),os.path.join(d,f)) for d,_,F in os.walk(O) for f in F]
print(len(n),'files',round(sum(a for a,_ in n)/1e6,1),'MB, largest',round(max(n)[0]/1e6,1),'MB (Cloudflare Pages allows 25 MB a file)')
