# line 2A sits a few metres off the Link Road divider in the map: move both tracks onto the middle of the road gap
import json,numpy as np
O='/home/user/agent-poc-project/malad/base.json';b=json.load(open(O));R=json.load(open('/home/user/agent-poc-project/malad/roads.json'))
if b.get('mshift'):raise SystemExit('already moved')
S=[]
for r in R:
    if r[3]!=1 or r[2]>3 or r[6]:continue
    c=r[5]
    for i in range(0,len(c)-3,2):
        a=np.array(c[i:i+2])/10;e=np.array(c[i+2:i+4])/10;l=np.hypot(*(e-a))
        if l<1:continue
        d=(e-a)/l
        for t in np.arange(0,l,3):S.append((*(a+d*t),*d,[13,10.5,9.5,8][r[2]]/2))
S=np.array(S);tr=[k for k,q in enumerate(b['rails2']) if q[0]=='m' and len(q[2])>=440 and q[2][0]<0];print(tr)
T=[np.array(b['rails2'][k][2],float).reshape(-1,2)/10 for k in tr]
def off(p,q,o):
    # p centre, q unit along; signed offset of the gap's middle
    n=np.array([-q[1],q[0]]);v=S[:,:2]-p;al=np.abs(v@q);la=v@n;co=S[:,2:4]@q;m=(al<3)&(np.abs(la)<24)&(np.abs(co)>.85)
    L=[(la[i]+S[i,4]) for i in np.nonzero(m)[0] if la[i]<0 or 1];up=[i for i in np.nonzero(m)[0] if co[i]>0];dn=[i for i in np.nonzero(m)[0] if co[i]<0]
    if not up or not dn:return None
    A=np.mean(la[up]);B=np.mean(la[dn]);lo,hi=(up,dn) if A<B else (dn,up)
    e0=max(la[i]+S[i,4] for i in lo);e1=min(la[i]-S[i,4] for i in hi)
    return (e0+e1)/2 if e1>e0+1 else None
A,B=T;out=[];raw=[]
for i,p in enumerate(A):
    j=np.argmin(np.hypot(*(B-p).T));c=(p+B[j])/2;q=A[min(i+1,len(A)-1)]-A[max(i-1,0)];q/=np.hypot(*q);raw.append((c,q,off(c,q,0)))
val=np.array([np.nan if o is None or abs(o)>9 else o for _,_,o in raw]);ok=~np.isnan(val);print('matched',ok.sum(),'of',len(val),'median',np.nanmedian(val),np.nanpercentile(val,[5,95]))
z=np.array([c[1] for c,_,_ in raw]);x=np.arange(len(val));f=np.interp(x,x[ok],val[ok])
from scipy.ndimage import gaussian_filter1d,median_filter
f=gaussian_filter1d(median_filter(f,9),3)
C=np.array([c for c,_,_ in raw]);Nn=np.array([[-q[1],q[0]] for _,q,_ in raw])
for k,t in zip(tr,T):
    n=[]
    for p in t:
        i=np.argmin(np.hypot(*(C-p).T));n+=[int(round(v*10)) for v in p+Nn[i]*f[i]]
    b['rails2'][k][2]=n
b['mshift']=1;print([(int(a),round(v,1)) for a,v in zip(z[::12],f[::12])])
json.dump(b,open(O,'w'),separators=(',',':'),ensure_ascii=False)
