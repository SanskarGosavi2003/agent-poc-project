# rectify.py in out camx camz yaw x0 z0 x1 z1 top bottom [px per m] : an angled street view flattened onto the upright plane through (x0,z0)-(x1,z1).
# yaw = heading of the picture's centre, degrees, 0 = +z (south), 90 = +x (east). Camera 2.6 m up, f 720 px, horizon at y 350. Left edge = first point.
import sys
from math import *
from PIL import Image,ImageDraw
i,o=sys.argv[1:3];cx,cz,yaw,x0,z0,x1,z1,top,bot=map(float,sys.argv[3:12]);K=float(sys.argv[12]) if len(sys.argv)>12 else 80
im=Image.open(i).convert('RGB');h=radians(yaw);F=(sin(h),cos(h));R=(-cos(h),sin(h));L=hypot(x1-x0,z1-z0);ux,uz=(x1-x0)/L,(z1-z0)/L;W,H=int(L*K),int((top-bot)*K)
# homography: picture = (600+720*r/f, 350-720*(y-2.6)/f), r and f linear along the plane
r0=(x0-cx)*R[0]+(z0-cz)*R[1];r1=(ux*R[0]+uz*R[1])/K;f0=(x0-cx)*F[0]+(z0-cz)*F[1];f1=(ux*F[0]+uz*F[1])/K
a,b,c=(600*f1+720*r1)/f0,0,(600*f0+720*r0)/f0;d,e,g=350*f1/f0,720/K/f0,(350*f0-720*(top-2.6))/f0
q=im.transform((W,H),Image.PERSPECTIVE,(a,b,c,d,e,g,f1/f0,0),Image.BICUBIC);D=ImageDraw.Draw(q)
for m in range(0,int(L)+1):D.line([(m*K,0),(m*K,H)],fill=(0,220,255) if m%5==0 else (0,110,140));D.text((m*K+2,2),'%d z%.0f'%(m,z0+uz*m),fill=(255,255,0))
for m in range(ceil(bot),int(top)+1):y=(top-m)*K;D.line([(0,y),(W,y)],fill=(255,120,0) if m==0 else (120,70,0));D.text((2,y+1),str(m),fill=(255,255,0))
q.save(o)
