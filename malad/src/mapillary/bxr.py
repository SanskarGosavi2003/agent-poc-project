# bx.py tag z0 z1 : cut boards out of photos, straightened -> bd/<n>.png + bd_<tag>_<z0>.json
import json,sys,os,numpy as np,cv2,glob
from cam import *
from pc import load
from tags import TAGS
from shapely.geometry import Polygon,LineString,Point
from shapely import STRtree
tag,part,parts=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);os.makedirs('bd',exist_ok=True)
P={o[0]:o for o in json.load(open('pts.json'))};M=json.load(open(f'meta_{tag}.json'));L=[];HW=[];HD=[]
for r in json.load(open(O_+'roads.json')):
    if r[2]<7 and (tag not in TAGS or r[4] in TAGS[tag]) and not (len(r)>6 and r[6]):
        c=r[5]
        for i in range(0,len(c)-2,2):
            a,b=np.array(c[i:i+2])/10,np.array(c[i+2:i+4])/10;n=max(1,int(np.hypot(*(b-a))/5));L+=[a+(b-a)*k/n for k in range(n)]
            HD+=[(b-a)/(np.hypot(*(b-a))+1e-9)]*n;HW+=[(r[7] if len(r)>7 and r[7] else 80)/20]*n
L=np.array(L);HW=np.array(HW);HD=np.array(HD)
BG=[Polygon([(c[i]/10,c[i+1]/10) for i in range(0,len(c),2)]).buffer(0) for c in (b[5] for b in json.load(open(O_+'buildings.json'))) if len(c)>5];BT=STRtree(BG)
CL=load(tag)[1]
def same(s0,u,R):
    # samples of this road only: same heading, close to the line through s0
    d=L-s0;al=d@u;la=abs(d[:,0]*u[1]-d[:,1]*u[0]);return (abs(al)<R)&(la<13+.25*abs(al))&(abs(HD@u)>.85)
left=[i for i in M if i in P and os.path.exists(f'ocr2/{i}.json')];CH=[]
while left:
    p0=np.array([P[left[0]][1],P[left[0]][2]]);k0=np.hypot(*(L-p0).T).argmin();s0=L[k0];u=HD[k0];g=same(s0,u,70);q=L[g]-L[g].mean(0);w_,v_=np.linalg.eigh(q.T@q)
    if g.sum()>5:u=v_[:,1]
    u=u if u[1]>0 else -u;ins=[]
    for i in left:
        p=np.array([P[i][1],P[i][2]])-s0
        if abs(p@u)<50 and abs(p[0]*u[1]-p[1]*u[0])<16+.12*abs(p@u):ins.append(i)
    if left[0] not in ins:ins.append(left[0])
    CH.append((s0,u,ins));S_=set(ins);left=[i for i in left if i not in S_]
print(tag,'stretches',len(CH)) if part==0 else 0
out=[];n=0;K=64
class LC:
    # camera seen in the stretch's own frame: z runs along the road, x to its right
    def __init__(s,m,h,u):
        s.c=Cam(m,h);s.u=u;s.x,s.z=TL(s.c.x,s.c.z,u);s.h=h
        for k in('f','k1','k2','w','H','m','R'):setattr(s,k,getattr(s.c,k))
    def proj(s,p):
        g=np.array(p,float);X,Z=TW(p[...,0],p[...,2],s.u);g[...,0]=X;g[...,2]=Z;return s.c.proj(g)
TL=lambda x,z,u:(x*u[1]-z*u[0],x*u[0]+z*u[1])
TW=lambda x,z,u:(x*u[1]+z*u[0],-x*u[0]+z*u[1])
def plane(ci,z,side,cl):
    lo=max(half+.6,cl+1.2);q=PC.get(ci)
    if q is not None:
        v=q[abs(q[:,1]-z)<11,0]*side;v=v[(v>lo)&(v<lo+17)]
        if len(v)>17:
            h,e=np.histogram(v,np.arange(lo,lo+17.5,.5));h=np.convolve(h,[.6,1,.6],'same')*np.linspace(1.2,.85,len(h))
            if h.max()>7:return float(e[h.argmax()]+.25),1
    k=(side,round(z/4))
    if k not in WD:
        # no 3D points: first modelled wall
        g=LineString([TW(cx_(z)+side*2,z,U),TW(cx_(z)+side*34,z,U)]);d=[BG[int(j)].intersection(g).distance(Point(g.coords[0]))+2 for j in BT.query(g) if BG[int(j)].intersects(g)];d=[x for x in d if x>half];WD[k]=min(d) if d else half+5
    return max(float(WD[k]),cl+2),0
def ray(c,u,v):
    # undistort normalised pixel -> model direction
    x=(u*c.w-c.w/2)/(c.f*c.m);y=(v*c.H-c.H/2)/(c.f*c.m);a,b=x,y
    for _ in range(8):
        r=a*a+b*b;d=1+r*(c.k1+r*c.k2);a,b=x/d,y/d
    e=c.R.T@np.array([a,b,1.]);X,Z=TL(e[0],-e[1],c.u);return np.array([X,e[2],Z])
for s0,U,INS in CH[part::parts]:
    d=same(s0,U,130);Lx,Lz=TL(L[d,0],L[d,1],U);hw=HW[d];zz=np.arange(Lz.min()-30,Lz.max()+30,5.);X=np.array([np.mean(Lx[np.argsort(abs(Lz-z))[:6]]) for z in zz]);X=np.convolve(np.pad(X,3,'edge'),np.ones(7)/7,'valid');cx_=lambda z:np.interp(z,zz,X)
    half=float(np.median(abs(Lx-cx_(Lz))+hw));WD={};PC={}
    for ci in {M[i].get('cl') for i in INS}:
        if ci not in CL:continue
        p,_,S=CL[ci]
        if not len(p) or not S:continue
        gr=np.median([o[1] for _,o,_,_ in S.values()])-1.55;q=p.copy();q[:,1]-=gr;q=q[(q[:,1]>1.8)&(q[:,1]<9)];a,b=TL(q[:,0],q[:,2],U);PC[ci]=np.stack([a-cx_(b),b],1)
    for i in INS:
        m=M[i]
        T=[t for t in json.load(open(f'ocr2/{i}.json'))]
        if not T:continue
        c=LC(m,1.55,U);im=None;cl0=c.x-cx_(c.z);boxes={}
        for q,t,s in T:
            ce=np.mean(q,0);d=ray(c,*ce)
            if abs(d[0])<.25*abs(d[2]):continue           # too close to straight ahead
            side=1 if d[0]>0 else -1;zc=c.z+np.sign(d[2])*8;o,fit=plane(m.get('cl'),zc,side,cl0*side)
            for _ in range(2):
                k=(cx_(zc)+side*o-c.x)/d[0]
                if k<=0:break
                zc=c.z+k*d[2];o,fit=plane(m.get('cl'),zc,side,cl0*side)
            if k<=0 or k*np.hypot(d[0],d[2])>38:continue
            W=[]
            for p in q:
                e=ray(c,*p);k=(cx_(zc)+side*o-c.x)/e[0]
                if k<=0:break
                W.append([side*(-1)*0+(c.z+k*e[2]),c.h+k*e[1]])
            if len(W)<4:continue
            W=np.array(W);h=(abs(W[3,1]-W[0,1])+abs(W[2,1]-W[1,1]))/2;w=np.ptp(W[:,0])
            if h<.13 or w<.35 or W[:,1].mean()<1.9 or W[:,1].mean()>7.8 or w>9:continue
            boxes.setdefault((side,round(o,2),fit),[]).append([W,t,s,h])
        for (side,o,fit),B in boxes.items():
            # join lines on the same board
            G=[]
            for b in sorted(B,key=lambda b:-b[3]):
                r=[b[0][:,0].min(),b[0][:,1].min(),b[0][:,0].max(),b[0][:,1].max()]
                for g in G:
                    R=g[0]
                    if r[0]<R[2]+.5 and r[2]>R[0]-.5 and r[1]<R[3]+.35 and r[3]>R[1]-.35:g[0]=[min(R[0],r[0]),min(R[1],r[1]),max(R[2],r[2]),max(R[3],r[3])];g[1].append(b);break
                else:G.append([r,[b]])
            for R,bs in G:
                if R[2]-R[0]<.7 or R[2]-R[0]>11 or R[3]-R[1]>3.2:continue
                if im is None:
                    im=cv2.imread(f'im/{i}.jpg')
                    if im is None or im[:len(im)*6//10].mean()<72:break
                a=[R[0]-1.5,R[1]-.8,R[2]+1.5,R[3]+.8];w_,h_=int((a[2]-a[0])*K),int((a[3]-a[1])*K);zs=a[0]+(np.arange(w_)+.5)/K
                # as seen from the road: east side reads with z increasing to the right
                if side<0:zs=zs[::-1]
                G3=np.zeros((h_,w_,3));G3[...,0]=cx_((R[0]+R[2])/2)+side*o;G3[...,2]=zs;G3[...,1]=(a[3]-(np.arange(h_)+.5)/K)[:,None]
                q,dd=c.proj(G3);ok=(q[...,0]>0)&(q[...,0]<1)&(q[...,1]>0)&(q[...,1]<1)&(dd>.3);q=np.nan_to_num(q,nan=-9)
                fr=lambda z:(z-a[0])*K if side>0 else (a[2]-z)*K
                tx=sorted([fr(R[0]),fr(R[2])]);ty=[(a[3]-R[3])*K,(a[3]-R[1])*K]
                if ok[int(ty[0]):int(ty[1]),int(tx[0]):int(tx[1])].mean()<.97:continue
                I=cv2.remap(im,(q[...,0]*im.shape[1]).astype(np.float32),(q[...,1]*im.shape[0]).astype(np.float32),cv2.INTER_LINEAR,borderValue=(0,0,0))
                # slope of the biggest line -> shear so that lettering is level
                b0=max(bs,key=lambda b:np.ptp(b[0][:,0])*b[3])[0];l=(b0[0]+b0[3])/2;r_=(b0[1]+b0[2])/2;sl=(r_[1]-l[1])/((r_[0]-l[0])*side+1e-9)
                if abs(sl)>.45:continue
                mid=(tx[0]+tx[1])/2;I=cv2.warpAffine(I,np.float32([[1,0,0],[sl,1,-sl*mid]]),(w_,h_));V=cv2.warpAffine(ok.astype(np.uint8),np.float32([[1,0,0],[sl,1,-sl*mid]]),(w_,h_))
                # true resolution: source pixels per metre at the text
                px=abs(q[h_//2,min(w_-1,w_//2+20),0]-q[h_//2,max(0,w_//2-20),0])*im.shape[1]/(40/K);py=abs(q[min(h_-1,h_//2+20),w_//2,1]-q[max(0,h_//2-20),w_//2,1])*im.shape[0]/(40/K)
                t0,t1=int(max(0,ty[0])),int(min(h_,ty[1]));x0,x1=int(max(0,tx[0])),int(min(w_,tx[1]))
                # grow to the edge of the board: stop where the row or column stops looking like the board
                A=cv2.cvtColor(cv2.GaussianBlur(I,(5,5),0),cv2.COLOR_BGR2LAB).astype(np.float32);core=A[t0:t1,x0:x1].reshape(-1,3)
                if len(core)<200:continue
                _,lb,cen=cv2.kmeans(core[::max(1,len(core)//4000)],3,None,(3,12,1.),2,cv2.KMEANS_PP_CENTERS);cnt=np.bincount(lb.ravel(),minlength=3)
                rim=np.concatenate([A[t0:t0+4,x0:x1].reshape(-1,3),A[t1-4:t1,x0:x1].reshape(-1,3)]);nd=np.linalg.norm(rim[:,None]-cen[None],axis=2).argmin(1);bg=cen[np.bincount(nd,minlength=3).argmax()]
                D=(np.linalg.norm((A-bg)*np.array([.6,1.25,1.25]),axis=2)<26)&(V>0)
                def grow(get,s,e,st,lim,need=.42,gap=5):
                    k=s;last=s;miss=0
                    while 0<=k<lim:
                        if get(k)>=need:last=k;miss=0
                        else:
                            miss+=1
                            if miss>gap:break
                        k+=st
                    return last
                GY=np.linalg.norm(np.pad(A[2:]-A[:-2],((1,1),(0,0),(0,0)))*V[...,None],axis=2);GX=np.linalg.norm(np.pad(A[:,2:]-A[:,:-2],((0,0),(1,1),(0,0)))*V[...,None],axis=2)
                th=max(3,int((t1-t0)*.06));x0_,x1_,t0_,t1_=x0,x1,t0,t1
                def line(score,s,st,lim,mx):
                    # first continuous border line outside the lettering; None if there is none in reach
                    k=s;bst=None
                    while 0<=k<lim and abs(k-s)<=mx:
                        v=score(k)
                        if v>.58:
                            j=k
                            while 0<=j+st<lim and score(j+st)>v:j+=st;v=score(j)
                            return j
                        k+=st
                for it in range(2):
                    gy=lambda k:(GY[max(0,k-1):k+2,x0_:x1_].max(0)>20).mean();gx=lambda k:(GX[t0_:t1_,max(0,k-1):k+2].max(1)>20).mean()
                    u=line(gy,t0-th,-1,h_,int(.85*K));t0_=(u+1) if u is not None else max(0,grow(lambda k:D[k,x0_:x1_].mean(),t0,0,-1,h_))
                    u=line(gy,t1+th,1,h_,int(.85*K));t1_=u if u is not None else grow(lambda k:D[k,x0_:x1_].mean(),t1-1,h_,1,h_)+1
                    u=line(gx,x0-2*th,-1,w_,int(1.55*K));x0_=(u+1) if u is not None else max(0,grow(lambda k:D[t0_:t1_,k].mean(),x0,0,-1,w_,.5,9))
                    u=line(gx,x1+2*th,1,w_,int(1.55*K));x1_=u if u is not None else grow(lambda k:D[t0_:t1_,k].mean(),x1-1,w_,1,w_,.5,9)+1
                    t0_,x0_=max(0,min(t0_,t0-2)),max(0,min(x0_,x0-4));t1_,x1_=min(h_,max(t1_,t1+2)),min(w_,max(x1_,x1+4))
                C=I[t0_:t1_,x0_:x1_]
                if C.shape[0]<22 or C.shape[1]<50 or V[t0_:t1_,x0_:x1_].mean()<.97:continue
                ed=[t0_>2,t1_<h_-3,x0_>2,x1_<w_-3];zc=(a[0]+(x0_+x1_)/2/K) if side>0 else (a[2]-(x0_+x1_)/2/K)
                sh=cv2.Laplacian(cv2.cvtColor(C,cv2.COLOR_BGR2GRAY),cv2.CV_32F).std()
                f=f'bd/{tag}{part}_{i}_{n}.png';n+=1;cv2.imwrite(f[:-3]+'jpg',I,[1,93]);f=f[:-3]+'jpg';dl=abs(cx_(zc)+side*o-c.x)
                out.append(dict(f=f,bx=[x0_,t0_,x1_,t1_],a0=round(a[0],3),a2=round(a[2],3),a3=round(a[3],3),i=i,side=side,z=round(zc,2),x=round(float(cx_(zc)+side*o),2),u=[round(float(v),5) for v in U],n0=[round(float(v),4) for v in TW(-side,0,U)],y=round(a[3]-(t0_+t1_)/2/K,2),w=round((x1_-x0_)/K,2),h=round((t1_-t0_)/K,2),o=o,fit=fit,px=round(px),py=round(py),sh=round(float(sh),1),ed=sum(ed),sl=round(sl,2),dl=round(dl,1),t=' '.join(b[1] for b in sorted(bs,key=lambda b:-b[0][:,1].mean())),s=round(max(b[2] for b in bs),2)))
json.dump(out,open(f'bd_{tag}_p{part}.json','w'));print(tag,part,len(out),'cuts')
