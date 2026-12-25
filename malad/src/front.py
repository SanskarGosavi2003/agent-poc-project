# low shop strips along the main streets where the satellite shows roofs but the building data has none. estimated shapes; names come only from listings (shops.py)
import json,math,numpy as np
from shapely.geometry import LineString,Polygon,Point
from shapely.ops import unary_union
from shapely import STRtree
O='/home/user/agent-poc-project/malad/';P='../ph/buildings_clip.json';B=json.load(open(P));R=json.load(open(O+'roads.json'));base=json.load(open(O+'base.json'));SITE=json.load(open(O+'site.json'));rng=np.random.default_rng(11)
B=[b for b in B if len(b)<7 or b[6]!='front']
z=np.load('empty.npz');cls=z['cls'];H,W=cls.shape;gs,gw,gh=base['grid'];tr=np.array(base['terrain']).reshape(gh,gw)
def ter(x,z_):
    u=min(gw-1.001,max(0,(x+base['half'][0])/gs));v=min(gh-1.001,max(0,(z_+base['half'][1])/gs));i,j=int(u),int(v);a,b=u-i,v-j
    return tr[j,i]*(1-a)*(1-b)+tr[j,i+1]*a*(1-b)+tr[j+1,i]*(1-a)*b+tr[j+1,i+1]*a*b
def C(x,z_):return cls[min(H-1,max(0,int((z_+2056)/2))),min(W-1,max(0,int((x+3866)/2)))]
pts=lambda c:[(c[i]/10,c[i+1]/10) for i in range(0,len(c)-1,2)]
G=[Polygon(pts(b[5])).buffer(0) if len(b[5])>5 else Point(0,9e5) for b in B];T=STRtree(G)
rd=[LineString(pts(r[5])).buffer(r[7]/20+(1.1 if r[2]<6 else .3),cap_style=2) if len(r[5])>3 and not(isinstance(r[6],list) and min(r[6])>40) else Point(0,9e5) for r in R];RT=STRtree(rd)
no=[Polygon(pts(w)).buffer(3) for w in base['water'] if len(w)>5]+[Polygon(pts(a[2])).buffer(1) for a in SITE['areas'] if len(a[2])>5]
for q in base['rails2']+base['rails']:
    c=next((x for x in q if isinstance(x,list)),None)
    if c and len(c)>3:no.append(LineString(pts(c)).buffer(9))
no+=[Point(a/1,b/1).buffer(4.5) for a,b in SITE['gates']];NT=STRtree(no);new=[];NG=[];ln=0;why=dict(road=0,bld=0,cls=0,far=0,no=0,own=0)
MK=('Swami Vivekanand Road','Marve Road','Malad Marve Road','Rani Sati Marg','Station Road','Mamledar wadi Road','Shankar Lane','Daftary Road','Poddar Road','Mathurdas Road','Mahatma Gandhi Road','Datta Mandir Road')
for ri,r in enumerate(R):
    k=r[2];c=pts(r[5])
    if not 1<=k<=4 or len(c)<2 or isinstance(r[6],list) and max(r[6])>0 or k==4 and r[4] not in MK and rng.random()>.35:continue
    L=LineString(c)
    if L.length<14:continue
    if k==1 and r[4]=='Link Road' and -1100<c[0][1]<1450:continue
    for sd in((1,) if r[3] else (1,-1)):       # one-way pairs: shops only on the kerb side (left)
        d=3+rng.random()*4
        while d<L.length-6:
            w=float(rng.choice([6.2,9.3,9.3,12.4,15.5]));w=min(w,L.length-d-3)
            if w<6:break
            if d%70<6:d+=6;continue
            a,b=L.interpolate(d),L.interpolate(d+w);l=math.dist((a.x,a.y),(b.x,b.y))
            if l<w*.985:d+=4;continue
            ux,uz=(b.x-a.x)/l,(b.y-a.y)/l;nx,nz=(uz*sd,-ux*sd);o=r[7]/20+(3.4 if k<3 else 2.6 if k<4 else 1.6);dep=float(rng.uniform(5,7.5))
            q=[(a.x+nx*o,a.y+nz*o),(b.x+nx*o,b.y+nz*o),(b.x+nx*(o+dep),b.y+nz*(o+dep)),(a.x+nx*(o+dep),a.y+nz*(o+dep))];g=Polygon(q);m=((q[0][0]+q[2][0])/2,(q[0][1]+q[2][1])/2)
            f=[C(q[0][0]+(q[1][0]-q[0][0])*s+nx*dep*t,q[0][1]+(q[1][1]-q[0][1])*s+nz*dep*t) for s in(.15,.5,.85) for t in(.2,.6,1)]
            e=None
            if abs(m[0])>3840 or abs(m[1])>2030:e='own'
            elif sum(v in(1,2) for v in f)>=5:e='cls'
            elif any(rd[int(i)].intersects(g) for i in RT.query(g)):e='road'
            elif any(no[int(i)].intersects(g) for i in NT.query(g)):e='no'
            elif any(G[int(i)].distance(g)<.7 for i in T.query(g.buffer(.7))) :e='bld'
            elif any(n.distance(g)<.25 for n in NG[-60:]) or any(n.intersects(g) for n in NG):e='own'
            elif not len(T.query(g.buffer(28))):e='far'
            if e:
                why[e]+=1;d+=3 if e!='bld' else 2
                continue
            if rng.random()<(.06 if r[4] in MK else .22 if k<4 else .4):d+=w;continue
            j=T.query_nearest(g);col=B[int(j[0])][3];h=int(rng.choice([34,36,38,64,68],p=[.3,.25,.2,.15,.1]))
            co=[round(v*10) for p in q for v in p];s=sum(q[i][0]*q[(i+1)%4][1]-q[(i+1)%4][0]*q[i][1] for i in range(4));c0=B[int(j[0])][5];s0=sum(c0[a]*c0[(a+3)%len(c0)]-c0[(a+2)%len(c0)]*c0[a+1] for a in range(0,len(c0),2))
            if s*s0<0:co=[round(v*10) for p in q[::-1] for v in p]
            new.append([5,h,round(min(ter(*p) for p in q)),col,'',co,'front']);NG.append(g);ln+=w;d+=w+(.3 if rng.random()<.8 else 2.5)
json.dump(B+new,open(P,'w'));print('strips',len(new),'metres',round(ln),why)
i=[int(v) for v in rng.integers(0,9000,6)];print([(B[j][2],round(ter(B[j][5][0]/10,B[j][5][1]/10))) for j in i])
