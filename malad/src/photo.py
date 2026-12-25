# photo.py : hang approved photo boards on model walls. in: ../mly/cand_<tag>.json + ok_<tag>.json ; out: boards.json boardsN.webp, buildings.json b[6] +40 = board comes from a photo
import json,sys,math,numpy as np,cv2,collections,subprocess,os
from shapely.geometry import Polygon,LineString,Point
from shapely import STRtree
O='/home/user/agent-poc-project/malad/';M='../mly/';B=json.load(open(O+'buildings.json'));R=json.load(open(O+'roads.json'));PL=json.load(open(O+'places.json'));TAGS=sys.argv[1:] or ['sv']
geo=[Polygon([(b[5][i]/10,b[5][i+1]/10) for i in range(0,len(b[5]),2)]) if len(b[5])>5 else Point(-9e5,0) for b in B];bt=STRtree(geo)
RL=[(LineString([(r[5][i]/10,r[5][i+1]/10) for i in range(0,len(r[5]),2)]),(r[7] if len(r)>7 and r[7] else 60)/20) for r in R if len(r[5])>3 and r[2]<7];rt=STRtree([l for l,_ in RL])
SG=[(p[4][0]/10,p[4][1]/10,p) for p in PL if p[4]];st=STRtree([Point(a,b) for a,b,_ in SG])
S=2048;pages=[];cur=[0,0,0];out=[];stat=collections.Counter();wall=collections.defaultdict(list);cover={};off=[]
def put(I):
    global pages
    h,w=I.shape[:2]
    if not pages or cur[0]+w+2>S:
        if pages:cur[1]+=cur[2]+2
        cur[0]=0;cur[2]=0
        if not pages:pages.append(np.zeros((S,S,3),np.uint8))
    if cur[1]+h+2>S:pages.append(np.zeros((S,S,3),np.uint8));cur[:]=[0,0,0]
    x,y=cur[0],cur[1];pages[-1][y:y+h,x:x+w]=I;cur[0]+=w+2;cur[2]=max(cur[2],h);return len(pages)-1,x,y,w,h
C=[];USED=set()
for t in TAGS:
    K=json.load(open(f'{M}cand_{t}.json'));ok=json.load(open(f'{M}ok_{t}.json'))
    for k,c in ok:
        b=K[k];h_,w_=cv2.imread(M+b['f']).shape[:2];x0,t0,x1,t1=c[0]*w_,c[1]*h_,c[2]*w_,c[3]*h_
        # crop decides where the board sits: 64 px per metre, west side of the road reads with z decreasing
        b=dict(b,w=(x1-x0)/64,h=(t1-t0)/64,y=b['a3']-(t0+t1)/128,z=b['a0']+(x0+x1)/128 if b['side']>0 else b['a2']-(x0+x1)/128)
        if 'u' in b:u=b['u'];b['x'],b['z']=b['x']*u[1]+b['z']*u[0],-b['x']*u[0]+b['z']*u[1]
        C.append((b,[int(x0),int(t0),int(x1),int(t1)]))
C.sort(key=lambda c:-c[0]['w']*c[0]['h'])
for b,ed in C:
    # wall that faces the road, nearest to where the photo saw the board
    X,Z=b['x'],b['zz'] if 'zz' in b else b['z'];nx,nz=b['n0'] # n0 points from the wall to the road
    best=None;p=Point(X,Z)
    for i in bt.query(p.buffer(16)):
        i=int(i);co=B[i][5];m=len(co)//2
        for e in range(m):
            a=(co[2*e]/10,co[2*e+1]/10);c=(co[2*((e+1)%m)]/10,co[2*((e+1)%m)+1]/10);L=math.dist(a,c)
            if L<1.6:continue
            dx,dz=(c[0]-a[0])/L,(c[1]-a[1])/L;wx,wz=-dz,dx
            if wx*nx+wz*nz<.72:continue
            s=(X-a[0])*dx+(Z-a[1])*dz;dp=abs((X-a[0])*wx+(Z-a[1])*wz);w=min(b['w'],L-.15,8.);h=b['h']*min(1,w/b['w']*1.05);over=max(0,w/2-s,s+w/2-L)
            if over>5 or dp>13:continue
            tp=b['y']+h/2-(B[i][1]/10-.1);sc=over*1.3+dp*.35+(1.4 if tp>0 else 0)+(4 if L<b['w']*.6 else 0)
            if best is not None and sc>=best[0]:continue
            sm=min(max(s,w/2),L-w/2);ax_,az_=a[0]+dx*sm,a[1]+dz*sm;ry=LineString([(ax_+wx*.3,az_+wz*.3),(ax_+wx*5,az_+wz*5)])
            if any(int(j)!=i and geo[int(j)].intersects(ry) and B[int(j)][1]/10>b['y']-h/2 for j in bt.query(ry)):continue
            if best is None or sc<best[0]:best=(sc,i,e,L,a,(dx,dz),(wx,wz),s,w,h)
    if not best:stat['no wall']+=1;continue
    sc,i,e,L,a,d,wn,s,w,h=best;s=min(max(s,w/2+.05),L-w/2-.05);y=min(max(b['y'],h/2+2.05),B[i][1]/10-h/2-.05)
    if y-h/2<1.7:stat['wall too low']+=1;continue
    # the front must not be hidden by another building
    fx,fz=a[0]+d[0]*s+wn[0]*.8,a[1]+d[1]*s+wn[1]*.8
    if any(geo[int(j)].contains(Point(fx,fz)) for j in bt.query(Point(fx,fz))):stat['hidden']+=1;continue
    W=wall[i,e];done=False
    for ds in [0,.6,-.6,1.2,-1.2,2,-2,3,-3,4,-4]:
        for dy in [0,.35,-.35,.8]:
            s1,y1=s+ds,y+dy
            if s1-w/2<0 or s1+w/2>L or y1+h/2>B[i][1]/10 or y1-h/2<1.95:continue
            if all(abs(s1-q[0])>=(w+q[2])/2+.03 or abs(y1-q[1])>=(h+q[3])/2+.03 for q in W):done=True;break
        if done:break
    if not done:stat['no room']+=1;continue
    W.append((s1,y1,w,h));I=cv2.imread(M+b['f'])
    x0,y0,x1,y1_=ed;I=I[y0:y1_,x0:x1];USED.add(b['i'])
    k=min(1,460/I.shape[1],150/I.shape[0],max(b['px']*b['w']*1.5,60)/I.shape[1]);I=cv2.resize(I,(max(8,int(I.shape[1]*k)),max(8,int(I.shape[0]*k))),interpolation=cv2.INTER_AREA)
    # even out exposure
    V=I.astype(np.float32);l=np.percentile(V.max(2),92);V*=min(1.7,max(.85,226/max(l,40)));I=np.clip(V,0,255).astype(np.uint8)
    pg=put(I);g=.5 if y1-h/2<4.2 else .95;x,z=a[0]+d[0]*s1,a[1]+d[1]*s1;ang=math.atan2(wn[0],wn[1]);out.append([*pg,round(x*10),round(z*10),round(ang*100),round(y1*100),round(w*100),round(h*100),round(g*100)]);stat['hung']+=1;off.append(sc)
    if y1-h/2<4.3:
        cw=3.1 if B[i][0]==1 else 2.9;nb=max(1,int(L/cw+1e-4));bw=L/nb
        for q in range(nb):
            o=min(s1+w/2,(q+1)*bw)-max(s1-w/2,q*bw)
            if o>.3*min(bw,w):cover[i,e,q]=1
    for j in st.query(Point(x,z).buffer(w/2+2.2)):
        sx,sz,pl=SG[int(j)]
        if pl[4] and (pl[4][5]==0)==(y1-h/2<4.3) and abs((sx-x)*d[0]+(sz-z)*d[1])<w/2+pl[4][3]/20*.7 and abs((sx-x)*wn[0]+(sz-z)*wn[1])<2:pl[4]=0;stat['drawn sign replaced']+=1
n=0
for (i,e,q) in cover:
    b=B[i]
    if b[0]==0:b[0]=5
    if b[0] not in(1,5):continue
    while len(b)<7:b.append([])
    if b[6]=='front' or not isinstance(b[6],list):b[6]=[]
    t=b[6]
    for k in range(0,len(t),3):
        if t[k]==e and t[k+1]==q:v=t[k+2];t[k+2]=40+(v%20 if v%20<9 else 5);break
    else:t+=[e,q,40+(i+q)%7]
    n+=1
for f in os.listdir(O):
    if f.startswith('boards') and f.endswith('.webp'):os.remove(O+f)
from PIL import Image
for k,p in enumerate(pages):Image.fromarray(p[...,::-1]).save(O+f'boards{k}.webp',quality=82,method=5)
json.dump({'s':S,'p':len(pages),'b':out},open(O+'boards.json','w'),separators=(',',':'));json.dump(B,open(O+'buildings.json','w'),separators=(',',':'),ensure_ascii=False);json.dump(PL,open(O+'places.json','w'),separators=(',',':'),ensure_ascii=False)
print(dict(stat),'bays covered',n,'pages',len(pages),'mean misfit',round(float(np.mean(off)),2) if off else '')
json.dump(sorted(USED),open(M+'used.json','w'))
