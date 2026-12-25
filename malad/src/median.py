# Link Road carriageways: the drive video shows a barrier-lined strip about 2.8 m wide between them all the way. Ease the two apart where the map has them touching.
import json,math
from shapely.geometry import LineString,Point
O='/home/user/agent-poc-project/malad/';R=json.load(open(O+'roads.json'))
L=[r for r in R if r[2]==1 and r[3] and -9000<r[5][0]<-4800 and -10700<r[5][1]<13400 and r[4] in('Link Road','Goregaon Link Road') and not r[6]]
# add points every ~25 m so the shift eases in
def dens(c):
    o=[c[0],c[1]]
    for i in range(2,len(c),2):
        x,z,X,Z=c[i-2],c[i-1],c[i],c[i+1];n=max(1,round(math.hypot(X-x,Z-z)/250))
        for k in range(1,n+1):o+=[x+(X-x)*k/n,z+(Z-z)*k/n]
    return o
S=[r for r in L if r[5][-1]>r[5][1]];N=[r for r in L if r[5][-1]<=r[5][1]]
g=lambda A:[LineString(list(zip(r[5][::2],r[5][1::2]))) for r in A]
gs,gn=g(S),g(N);MIN=133;mv={};c0=[0,0]
for A,Q,s in((S,gn,1),(N,gs,-1)):
    for r in A:
        c=dens(r[5]);o=[]
        for i in range(0,len(c),2):
            p=Point(c[i],c[i+1]);d=min(q.distance(p) for q in Q);k=max(0,MIN-d)/2 if d<200 else 0
            a=max(0,i-2);b=min(len(c)-2,i+2);dx,dz=c[b]-c[a],c[b+1]-c[a+1];l=math.hypot(dx,dz) or 1
            x,z=c[i]+abs(dz)/l*k*s,c[i+1]-(dx/l*k if dz>0 else -dx/l*k)*s
            if k:c0[0]+=1;c0[1]=max(c0[1],k)
            if i in(0,len(c)-2):
                key=(r[0] if i==0 else r[1]);x,z=mv.setdefault(key,(x,z))
            o+=[round(x),round(z)]
        r[5]=o
ids={id(r) for r in L}
for r in R:
    if id(r) in ids or r[6]:continue
    if r[0] in mv:r[5][0:2]=[round(v) for v in mv[r[0]]]
    if r[1] in mv:r[5][-2:]=[round(v) for v in mv[r[1]]]
print('points eased',c0[0],'max m',c0[1]/10)
open(O+'roads.json','w').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in R)+'\n]')
