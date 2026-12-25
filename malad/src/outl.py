# outl.py picture cx cz x0 x1 z0 z1 out : the page's building outlines drawn over the overhead picture
import sys,json
from PIL import Image,ImageDraw,ImageEnhance,ImageFont
p,cx,cz,x0,x1,z0,z1,out=sys.argv[1:];cx,cz,x0,x1,z0,z1=map(float,(cx,cz,x0,x1,z0,z1));K=3.5437
S=Image.open(p).convert('RGB');X=lambda x:(x-cx)*K+1000;Z=lambda z:(z-cz)*K+1000
m=1500/(x1-x0);I=ImageEnhance.Brightness(S.crop((int(X(x0)),int(Z(z0)),int(X(x1)),int(Z(z1)))).resize((1500,int(m*(z1-z0))),Image.LANCZOS)).enhance(1.4);d=ImageDraw.Draw(I);f=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',17)
for i,k,h,c in json.load(open('kl/outl.json')):
    if len(c)<6:continue
    q=[((c[j]/10-x0)*m,(c[j+1]/10-z0)*m) for j in range(0,len(c),2)];d.line(q+[q[0]],fill=(255,40,40),width=3)
    d.text((sum(a for a,_ in q)/len(q)-30,sum(b for _,b in q)/len(q)),f'{i} {h/10:.0f}m',fill=(255,255,0),font=f,stroke_width=2,stroke_fill=(0,0,0))
I.save(out)
