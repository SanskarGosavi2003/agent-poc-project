# host.py: gathers the page for hosting on any static host (Cloudflare Pages, etc.) into malad/site: the files the page loads, its own copy of three.js, caching rules.
import os,re,shutil
H=os.path.dirname(os.path.abspath(__file__))+'/..';O=H+'/site';T=H+'/work/node_modules/three'
shutil.rmtree(O,ignore_errors=True);os.makedirs(O+'/three')
for f in os.listdir(H):
    if re.search(r'\.(json|webp|jpg|png|txt)$',f):shutil.copy(f'{H}/{f}',O)
t=open(H+'/index.html').read();a=re.search(r'<script type="importmap">.*?</script>',t)[0]
t=t.replace(a,'<script type="importmap">{"imports":{"three":"./three/build/three.module.js","three/addons/":"./three/examples/jsm/"}}</script>')
t=t.replace('It needs WebGL and access to cdn.jsdelivr.net.','It needs WebGL.');assert 'cdn.jsdelivr' not in t
open(O+'/index.html','w').write(t)
seen=set()
def take(p):
    p=os.path.normpath(p)
    if p in seen:return
    seen.add(p);d=f'{O}/three/{p}';os.makedirs(os.path.dirname(d),exist_ok=True);shutil.copy(f'{T}/{p}',d)
    for m in re.findall(r"from\s*['\"](\.[^'\"]+)['\"]",open(f'{T}/{p}').read()):take(os.path.join(os.path.dirname(p),m))
take('build/three.module.js')
for m in set(re.findall(r"from ?'three/addons/([^']+)'",t)):take('examples/jsm/'+m)
shutil.copy(T+'/LICENSE',O+'/three/LICENSE')
open(O+'/_headers','w').write('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Cache-Control: public, max-age=0, must-revalidate
/three/*
  ! Cache-Control
  Cache-Control: public, max-age=31536000, immutable
''')
n=[(os.path.getsize(os.path.join(d,f)),os.path.join(d,f)) for d,_,F in os.walk(O) for f in F]
print(len(n),'files',round(sum(a for a,_ in n)/1e6,1),'MB, largest',round(max(n)[0]/1e6,1),'MB (Cloudflare Pages allows 25 MB a file)')
