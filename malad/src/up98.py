# up98.py: one opening screen ("Building Mumbai"), then straight into driving from the north end of Khandwala Lane (straight on and left is Daftary Road)
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r('<b>Malad</b><p id="msg">Loading 49,000 buildings</p>','<b>Mumbai</b><p id="msg">Building Mumbai</p>');r("textContent='Building Malad'","textContent='Building Mumbai'")
r("if(go)h=go;else if(was&&/^s=-?\\d+_-?\\d+&/.test(was))h=was;if(!/(^|&)s=-?\\d+_-?\\d+(&|$)/.test(h))return h;","const ST='s=0_0&d=1&x=1126.6&z=-398&h=-0.087&v=0',nw=MEM.get('l','m3st')!='1';MEM.set('l','m3st','1');if(go)h=go;else if(!nw&&was&&/^s=-?\\d+_-?\\d+&/.test(was)&&/&d=1&x=/.test(was))h=was;else if(!h)h=ST;if(!/(^|&)s=-?\\d+_-?\\d+(&|$)/.test(h))return h;")
open(f,'w').write(t)
