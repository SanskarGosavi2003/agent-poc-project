import json,sys,collections,math,numpy as np
sys.path.insert(0,'../lst')
from ll import P,cx,cy
from shapely.geometry import LineString,Point
from shapely import STRtree
from PIL import Image,ImageDraw
A=json.load(open('all.json'));R=json.load(open('/home/user/agent-poc-project/malad/roads.json'))
L=[(LineString([(r[5][i]/10,r[5][i+1]/10) for i in range(0,len(r[5]),2)]),r) for r in R if len(r[5])>3 and r[2]<7];T=STRtree([l for l,_ in L])
Y=collections.Counter();N=collections.defaultdict(collections.Counter);O=[];cov=collections.Counter();seg=set()
for d in A:
    g=d.get('computed_geometry') or d.get('geometry');x,y=P(*g['coordinates']);x-=cx;z=cy-y
    if abs(x)>3866 or abs(z)>2056:continue
    yr=1970+d['captured_at']/31557600000;Y[int(yr)]+=1;i=int(T.nearest(Point(x,z)));l,r=L[i]
    if l.distance(Point(x,z))<14:N[r[4] or 'class %d unnamed'%r[2]][int(yr)]+=1;seg.add(i)
    O.append([d['id'],round(x,1),round(z,1),round(d.get('computed_compass_angle') or d.get('compass_angle') or 0,1),round(yr,2),int(d.get('is_pano') or 0),d.get('sequence'),(d.get('creator') or {}).get('username'),r[4]])
json.dump(O,open('pts.json','w'));print(len(O),sorted(Y.items()),'pano',sum(o[5] for o in O))
tot=collections.Counter();got=collections.Counter()
for i,(l,r) in enumerate(L):tot[r[2]]+=l.length;got[r[2]]+=l.length*(i in seg)
print('share of road length with photos by class',{k:round(got[k]/tot[k],2) for k in sorted(tot)})
for k,v in sorted(N.items(),key=lambda q:-sum(q[1].values()))[:45]:print(k,sum(v.values()),dict(sorted(v.items())[-4:]))
im=Image.open('../g.png').convert('RGB').point(lambda v:v//2);d=ImageDraw.Draw(im)
for o in sorted(O,key=lambda o:o[4]):
    X=(o[1]+3866)/7732*im.width;Z=(o[2]+2056)/4112*im.height;c=(255,60,60) if o[4]<2019 else (255,200,40) if o[4]<2023.5 else (60,255,120);d.ellipse([X-1.5,Z-1.5,X+1.5,Z+1.5],fill=c)
im.save('cov.png')
