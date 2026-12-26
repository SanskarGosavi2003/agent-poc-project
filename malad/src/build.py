import os
O='/home/user/agent-poc-project/malad/';c=open('/home/user/agent-poc-project/city/index.html').read();t=open('/tmp/claude-0/s/559722869345/scratchpad/malad/app.html').read()
def cut(a,b):
    i=c.index(a);return c[i:c.index(b,i)]
core=cut('/* ---------- helpers','/* ---------- plan')+cut('class Pool{','const facade=std')+cut('function crownMat()','/* bridges')+'const tmpC=new THREE.Color();\n'
core+="const lampTex=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),r=g.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'#fff');r.addColorStop(.4,'#666');r.addColorStop(1,'#000');g.fillStyle=r;g.fillRect(0,0,128,128);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t})();\n"+cut('const lightM=','const poolM').replace('radT','lampTex')+cut('const waveT=','const water=')
r=cut('/* rain */','/* ---------- cameras')
t=t.replace('@@SIZE@@',str(sum(os.path.getsize(O+f) for f in('base.json','buildings.json','roads.json','trees.json','places.json','site.json','crowd.json','animals.json','people.json','veh.json','land.json','extra.json','match.json')))).replace('@@CORE@@',core).replace('@@RAIN@@',r)
open(O+'index.html','w').write(t);print(len(t))
