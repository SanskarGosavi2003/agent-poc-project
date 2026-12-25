# survey.py tag [max_photos] : picks the fewest street photos that show the most buildings, and marks each building's map id on the photo
# out: sv_<tag>/NNN.jpg (marked photos) and sv_<tag>/index.json {NNN:{photo,x,z,road,b:[[id,px0,px1,floors_now]]}}
import json,math,os,sys,glob
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from pyproj import Transformer
from shapely.geometry import Polygon,LineString,Point
from shapely import STRtree
tag=sys.argv[1];MX=int(sys.argv[2]) if len(sys.argv)>2 else 400
W=os.environ.get('MALAD','/home/user/agent-poc-project/malad')+'/'
P=Transformer.from_crs(4326,32643,always_xy=True);cx,cy=P.transform((72.8055+72.8785)/2,(19.1675+19.2055)/2)
def rot(v):
    v=np.array(v,float);t=np.linalg.norm(v);k=v/(t or 1);K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]);return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
B=json.load(open(W+'buildings.json'));R=json.load(open(W+'roads.json'))
ix=[];G=[]
for i,b in enumerate(B):
    c=b[5]
    if len(c)<6 or b[1]<25:continue
    g=Polygon([(c[j]/10,c[j+1]/10) for j in range(0,len(c),2)]).buffer(0)
    if g.is_empty or g.area<12:continue
    ix.append(i);G.append(g)
T=STRtree(G);L=[LineString([(r[5][j]/10,r[5][j+1]/10) for j in range(0,len(r[5]),2)]) if len(r[5])>3 else Point(-1e6,0) for r in R];TL=STRtree(L)
C=[]
for i,m in json.load(open(f'meta_{tag}.json')).items():
    if m.get('camera_type')!='perspective' or not m.get('computed_geometry') or not os.path.exists(f'im/{i}.jpg'):continue
    x,y=P.transform(*m['computed_geometry']['coordinates']);x-=cx;z=cy-y;A=rot(m['computed_rotation']);d=A.T@np.array([0,0,1.])
    if abs(d[2])>.3 or (A.T@np.array([0,-1.,0]))[2]<.9:continue
    f=m['camera_parameters'][0]*max(m['width'],m['height']);w=m['width'];h=math.atan2(d[0],-d[1]);V={};N=60
    q=T.query(Point(x,z).buffer(70));q=[int(j) for j in q]
    if any(G[j].contains(Point(x,z)) for j in q):continue
    for s in range(N):
        px=(s+.5)/N*w;a=h+math.atan((px-w/2)/f);r=LineString([(x,z),(x+70*math.sin(a),z-70*math.cos(a))]);b=None
        for j in q:
            if r.intersects(G[j]):
                e=r.intersection(G[j].exterior).distance(Point(x,z))
                if b is None or e<b[0]:b=(e,j)
        if b and b[0]>2.5:V.setdefault(ix[b[1]],[]).append((s,b[0]))
    V={k:v for k,v in V.items() if len(v)>=4}
    if V:C.append((i,x,z,V,m.get('captured_at',0)))
seen={};pick=[]
def gain(c):return sum(max(0,min(len(v),24)*min(1,22/min(e for _,e in v))-seen.get(k,0)) for k,v in c[3].items())
import heapq
H=[(-gain(c),n) for n,c in enumerate(C)];heapq.heapify(H)
while H and len(pick)<MX:
    g,n=heapq.heappop(H);g2=gain(C[n])
    if g2<7:continue
    if H and g2<-H[0][0]-1e-6:heapq.heappush(H,(-g2,n));continue
    pick.append(C[n])
    for k,v in C[n][3].items():seen[k]=max(seen.get(k,0),min(len(v),24)*min(1,22/min(e for _,e in v)))
pick.sort(key=lambda c:(round(c[2]/60),c[1]))
D=f'sv_{tag}';os.makedirs(D,exist_ok=True);I={}
F=ImageFont.truetype(glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)[0],22) if glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True) else ImageFont.load_default(22)
for n,(i,x,z,V,t) in enumerate(pick):
    a=Image.open(f'im/{i}.jpg').convert('RGB');a=a.resize((1000,round(a.height*1000/a.width)));o=Image.new('RGB',(1000,a.height+56),'#111');o.paste(a,(0,56));d=ImageDraw.Draw(o);b=[]
    for q,(k,v) in enumerate(sorted(V.items(),key=lambda e:e[1][0][0])):
        p0=round(v[0][0]*1000/60);p1=round((v[-1][0]+1)*1000/60);co=['#ffe14d','#5fe0ff','#ff8ad0'][q%3];y=4+26*(q%2);d.rectangle((p0,y+20 if 0 else 52,p1,56),fill=co);d.text((p0+3,y),str(k),fill=co,font=F);d.line((p0,56,p0,o.height),fill=co);d.line((p1,56,p1,o.height),fill=co);b.append([k,p0,p1,round(B[k][1]/31)])
    r=min((int(j) for j in TL.query(Point(x,z).buffer(40))),key=lambda j:L[j].distance(Point(x,z)),default=None)
    o.save(f'{D}/{n:03d}.jpg',quality=82);I[f'{n:03d}']={'photo':i,'x':round(x,1),'z':round(z,1),'road':r,'name':R[r][4] if r is not None else '','year':1970+t//31557600000,'b':b}
json.dump(I,open(f'{D}/index.json','w'));print(tag,'usable photos',len(C),'picked',len(pick),'buildings',len(seen))
