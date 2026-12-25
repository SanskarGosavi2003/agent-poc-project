# contact sheet of street photos that look at a point: near.py name x z radius
import json,sys,math,os
name,X,Z,RR=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]);sys.argv=['x']
from pyproj import Transformer
from PIL import Image,ImageDraw,ImageOps
import dl
P=Transformer.from_crs(4326,32643,always_xy=True).transform;cx,cy=P((72.8055+72.8785)/2,(19.1675+19.2055)/2)
M=json.load(open('meta_all.json'));M=M.values() if isinstance(M,dict) else M;C=[]
for m in M:
    g=m.get('computed_geometry') or m.get('geometry')
    if not g:continue
    x,y=P(*g['coordinates']);x-=cx;z=cy-y;d=math.dist((x,z),(X,Z))
    if d>RR or d<20:continue
    r=m.get('computed_rotation');h=m.get('computed_compass_angle') or m.get('compass_angle')
    if r:
        t=math.sqrt(sum(a*a for a in r)) or 1;k=[a/t for a in r];s,c=math.sin(t),math.cos(t)
        # camera forward (z axis) in world: third row of R
        f=[k[2]*k[0]*(1-c)-k[1]*s,k[2]*k[1]*(1-c)+k[0]*s,c+k[2]*k[2]*(1-c)];h=math.degrees(math.atan2(f[0],f[1]))%360
    if h is None:continue
    b=math.degrees(math.atan2(X-x,-(Z-z)))%360;o=abs((h-b+180)%360-180)
    if o<38:C.append((o/38+d/RR,x,z,m['id'],d,m['captured_at']))
C.sort();print(len(C),'facing');S=[]
for c in C:
    if all(math.dist(c[1:3],s[1:3])>14 for s in S):S.append(c)
    if len(S)==12:break
dl.grab([s[3] for s in S]);im=Image.new('RGB',(4*520,3*405));d=ImageDraw.Draw(im)
for k,s in enumerate(S):
    f=f'im/{s[3]}.jpg'
    if os.path.exists(f):im.paste(ImageOps.fit(Image.open(f).convert('RGB'),(515,386)),(k%4*520,k//4*405));d.text((k%4*520+4,k//4*405+388),'%d  at %d,%d  %dm  %s'%(k,s[1],s[2],s[4],s[3]),fill='yellow')
im.save(f'near_{name}.jpg',quality=88)
