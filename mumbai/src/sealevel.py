"""sealevel.py [folder of area files]: four stretches of sea had been taken for ponds, because no point of their shore lay low, and stood 4 to 22 m too high. They go to sea level; the shore slopes down to them and the buildings follow."""
import json,sys,os,numpy as np,shapely
from shapely.geometry import Polygon
D=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__))+'/../work/page/s'
for k,slope in(('-1_2',.08),('0_-8',.08),('0_-1',.08),('-1_-6',.45)):
    f=f'{D}/{k}.json';q=json.load(open(f));b=q['base.json'];g,n,m=b['grid'];HX,HZ=b['half'];T=np.array(b['terrain'],float).reshape(m,n)/10
    P=[Polygon(np.array(w,float).reshape(-1,2)/10).buffer(0) for w in b['water']];I=[i for i,p in enumerate(P) if p.area>3e5 and b['waterY'][i]>.5]
    if not I:print(k,'already right');continue
    X,Z=np.meshgrid(np.arange(n)*g-HX,np.arange(m)*g-HZ);s=shapely.unary_union([P[i] for i in I]);pts=shapely.points(X.ravel(),Z.ravel());d=shapely.distance(s,pts).reshape(X.shape);ponds=shapely.unary_union([p for i,p in enumerate(P) if i not in I])
    T0=T.copy();keep=shapely.contains(ponds.buffer(45),pts).reshape(X.shape) if not ponds.is_empty else np.zeros_like(d,bool)
    T=np.where(d<=0,0,np.where(keep,T,np.minimum(T,1.2+slope*d)))
    for i in I:b['waterY'][i]=0
    b['terrain']=[int(round(v*10)) for v in T.ravel()]
    def ter(T,x,z):
        u=min(max((x+HX)/g,0),n-1.001);v=min(max((z+HZ)/g,0),m-1.001);i=int(u);j=int(v);e=u-i;w=v-j
        return (T[j,i]*(1-e)+T[j,i+1]*e)*(1-w)+(T[j+1,i]*(1-e)+T[j+1,i+1]*e)*w
    c=0
    for w in q['buildings.json']:
        r=w[5];a=[(r[i]/10,r[i+1]/10) for i in range(0,len(r),2)];fall=max(ter(T0,*p)-ter(T,*p) for p in a)
        if fall>.3:w[2]=max(0,round(w[2]-fall*10));c+=1
    json.dump(q,open(f,'w'),separators=(',',':'),ensure_ascii=False);print(k,'waters',len(I),'ground points lowered',int((T<T0-.1).sum()),'buildings lowered',c,'of',len(q['buildings.json']))
