# topcrop.py picture cx cz x0 x1 z0 z1 out : crop of an overhead picture (3.55 px a metre, centred on cx,cz) with a 10 m grid and the page's outlines
import sys,json
from PIL import Image,ImageDraw
pic,out=sys.argv[1],sys.argv[8];cx,cz,x0,x1,z0,z1=map(float,sys.argv[2:8]);K=3.55;S=10
im=Image.open(pic).convert('RGB');f=lambda x,z:(1000+(x-cx)*K,1000+(z-cz)*K)
a=f(x0,z0);b=f(x1,z1);c=im.crop((*map(round,a),*map(round,b))).resize((int((x1-x0)*S),int((z1-z0)*S)),Image.LANCZOS);d=ImageDraw.Draw(c);g=lambda x,z:((x-x0)*S,(z-z0)*S)
for b in json.load(open('../../buildings.json')):
    q=[g(b[5][i]/10,b[5][i+1]/10) for i in range(0,len(b[5]),2)]
    if any(0<p[0]<c.width and 0<p[1]<c.height for p in q):d.line(q+[q[0]],fill=(255,60,60),width=2)
for x in range(int(x0),int(x1)+1,10):d.line([g(x,z0),g(x,z1)],fill=(0,220,255));d.text(g(x+.3,z0+.5),str(x),fill=(255,255,0))
for z in range(int(z0),int(z1)+1,10):d.line([g(x0,z),g(x1,z)],fill=(0,220,255));d.text(g(x0+.3,z+.2),str(z),fill=(255,255,0))
c.save(out)
