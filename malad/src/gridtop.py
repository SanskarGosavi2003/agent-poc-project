# gridtop.py picture cx cz span x0 x1 z0 z1 out : crop of an overhead picture with a metre grid
import sys
from PIL import Image,ImageDraw,ImageEnhance
p,cx,cz,span,x0,x1,z0,z1,out=sys.argv[1:];cx,cz,span,x0,x1,z0,z1=map(float,(cx,cz,span,x0,x1,z0,z1))
S=Image.open(p).convert('RGB');K=S.width/span
P=lambda x,z:((x-cx)*K+S.width/2,(z-cz)*K+S.height/2)
a,b=P(x0,z0),P(x1,z1);m=1500/(x1-x0)
I=S.crop((int(a[0]),int(a[1]),int(b[0]),int(b[1]))).resize((1500,int(m*(z1-z0))),Image.LANCZOS)
I=ImageEnhance.Brightness(I).enhance(1.35);d=ImageDraw.Draw(I)
for x in range(int(x0//10*10),int(x1)+1,10):
    X=(x-x0)*m;d.line((X,0,X,I.height),fill=(255,255,0));d.text((X+3,2),str(x),fill=(255,255,0))
for z in range(int(z0//10*10),int(z1)+1,10):
    Y=(z-z0)*m;d.line((0,Y,1500,Y),fill=(0,255,255));d.text((3,Y+2),str(z),fill=(0,255,255))
I.save(out);print(I.size)
