# straighten photos on to the shop-front plane: strip.py tag out z0 z1 side(+1 east,-1 west) [sequence...]
import json,sys,os,numpy as np,cv2
from cam import *
from pc import load
tag,out,z0,z1,side=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:6]);SQ=sys.argv[6:]
ROAD={'sv':'Swami Vivekanand Road'}[tag]
P={o[0]:o for o in json.load(open('pts.json'))}
M=json.load(open(f'meta_{tag}.json'));M={i:m for i,m in M.items() if i in P and z0-40<P[i][2]<z1+40 and (not SQ or m['sequence'] in SQ)}
# centre line x(z)
L=[]
for r in json.load(open(O_+'roads.json')):
    if r[4]==ROAD:
        c=r[5];L+=[(c[i]/10,c[i+1]/10) for i in range(0,len(c),2)]
L=np.array(L);zz=np.arange(z0-60,z1+60,5.);X=np.array([np.mean(L[np.argsort(abs(L[:,1]-z))[:6],0]) for z in zz]);X=np.convolve(np.pad(X,4,'edge'),np.ones(9)/9,'valid');cx_=lambda z:np.interp(z,zz,X)
mm,C=load(tag)
PT=[];PC={}
for ci,(p,c,S) in C.items():
    if len(p) and p[:,2].min()<z1+40 and p[:,2].max()>z0-40:
        cam=np.array([o for _,o,_,_ in S.values()]);g=np.median(cam[:,1])-1.55
        if SQ and next(iter(S.values()))[3].get('skey') not in SQ:continue
        q=p.copy();q[:,1]-=g;PT.append(q);PC[ci]=q[(q[:,1]>1.8)&(q[:,1]<9)]
PT=np.concatenate(PT);PT=PT[(PT[:,1]>1.8)&(PT[:,1]<9)]
lat=(PT[:,0]-cx_(PT[:,2]))*side
def plane(z):
    m=abs(PT[:,2]-z)<9;v=lat[m];v=v[(v>9)&(v<24)]
    if len(v)<25:return None
    h,e=np.histogram(v,np.arange(9,24.5,.5));h=np.convolve(h,[.5,1,.5],'same')*np.linspace(1.25,.8,len(h));return e[h.argmax()]+.25,h.max()
zs=np.arange(z0,z1,4.);pl=[plane(z+2) for z in zs];ok=[i for i,v in enumerate(pl) if v];pv=np.interp(range(len(zs)),ok,[pl[i][0] for i in ok]);pv=np.array([np.median(pv[max(0,i-2):i+3]) for i in range(len(zs))])

K=36;H=8.;ST=8;W=int(ST*K);hh=int(H*K);S=[];used=[]
DAY={}
def day(i):
    if i not in DAY:
        f=f'im/{i}.jpg';a=cv2.imread(f,cv2.IMREAD_REDUCED_COLOR_8) if os.path.exists(f) else None;DAY[i]=a is not None and a[:len(a)*6//10].mean()>75
    return DAY[i]
json.dump({},open('/dev/null','w'));rec={};rows=[]
zs2=np.arange(z0,z1,ST);cells=[]
def cpl(ci,z):
    if ci not in PC:return None
    q=PC[ci];q=q[abs(q[:,2]-z)<11];v=(q[:,0]-cx_(q[:,2]))*side;v=v[(v>8)&(v<25)]
    if len(v)<18:return None
    h,e=np.histogram(v,np.arange(8,25.5,.5));h=np.convolve(h,[.6,1,.6],'same')*np.linspace(1.2,.85,len(h));return float(e[h.argmax()]+.25) if h.max()>7 else None
for z in zs2:
    o0=float(np.median(pv[(zs>=z)&(zs<z+ST)]));t=(np.arange(W)+.5)/W
    if side<0:t=1-t
    y=H-(np.arange(hh)+.5)/K;GG={};cand=[]
    def grid(ci):
        if ci not in GG:
            o=cpl(ci,z+ST/2);f=o is not None;o=o if f else o0;a=np.array([cx_(z)+side*o,z]);b=np.array([cx_(z+ST)+side*o,z+ST]);G=np.zeros((hh,W,3));G[...,0]=a[0]+(b[0]-a[0])*t;G[...,2]=a[1]+(b[1]-a[1])*t;G[...,1]=y[:,None];GG[ci]=(G,o,a,f)
        return GG[ci]
    for i,m in M.items():
        G,o,a,fit=grid(m.get('cl'));c=Cam(m,1.55);dl=(a[0]-c.x)*side;df=abs(z+ST/2-c.z)
        if dl<3 or df>45 or df<ST/2+1:continue
        q,d=c.proj(G[::hh-1,::W//6]);v=np.mean((q[...,0]>.01)&(q[...,0]<.99)&(q[...,1]>-.03)&(q[...,1]<1.05)&(d>.5));an=math.atan2(dl,df);sc=v-.6*abs(an-.85)-.01*np.hypot(dl,df)+.12*fit+(.35 if 8<=dl<=24 else 0)
        if v>.6:cand.append((sc,i,c,G,o))
    cand.sort(key=lambda q:-q[0]);pick=[]
    for q in cand:
        if len(pick)==2:break
        if len(pick)==1 and (a_:=min(abs(q[2].z-pick[0][2].z),99))<5 and q[1]!=pick[0][1]:continue
        if all(np.hypot(q[2].x-w[2].x,q[2].z-w[2].z)>3.5 for w in pick) and day(q[1]):pick.append(q)
    col=[]
    for k in range(2):
        if k<len(pick):
            im=cv2.imread(f'im/{pick[k][1]}.jpg');q,d=pick[k][2].proj(G);q=np.nan_to_num(q,nan=-9);T=cv2.remap(im,(q[...,0]*im.shape[1]).astype(np.float32),(q[...,1]*im.shape[0]).astype(np.float32),cv2.INTER_AREA)
            cv2.putText(T,f'{int(z)}{"ab"[k]}',(3,16),0,.55,(0,0,255),2);rec[f'{int(z)}{"ab"[k]}']=[pick[k][1],round(pick[k][4],2)]
        else:T=np.zeros((hh,W,3),np.uint8)
        T[:,0]=(0,0,255);col.append(T)
    cells.append(np.concatenate(col,0))
R=7;cells+=[np.zeros_like(cells[0])]*(-len(cells)%R)
cv2.imwrite(out,np.concatenate([np.concatenate(cells[i:i+R],1) for i in range(0,len(cells),R)],0))
json.dump(rec,open(out[:-3]+'json','w'));print(len(rec),'views')
