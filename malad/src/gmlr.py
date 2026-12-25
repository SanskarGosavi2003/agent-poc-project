# gmlr.py: Dindoshi Court - Film City flyover (opened 22 Oct 2026, 1.26 km, six lanes). Line: middle of the two carriageways, bend at Hotel Ratnagiri Junction.
# Heights: deck about 8 m over the road, ramps 140 m; the photos of Dec 2025 - Jan 2026 show it overhead at x 3051 and still high at z 1647. Run once, after flyline.py and ht.js
import json,math,sys
O='/home/user/agent-poc-project/malad/'
R=json.load(open(O+'roads.json'));L=json.load(open('fly_l.json'));G=json.load(open('fly_h.json'))
again=len(R)>12963
sm=lambda t:(lambda t:t*t*(3-2*t))(max(0,min(1,t)))
D=[0]
for a,b in zip(L,L[1:]):D.append(D[-1]+math.dist(a,b))
T=D[-1];g=[sum(G[max(0,i-4):i+5])/len(G[max(0,i-4):i+5]) for i in range(len(G))]
ease=lambda t:0 if t<=0 else 1 if t>=1 else(t*t/.36 if t<.18 else 1-(1-t)**2/.36 if t>.82 else .09+(t-.18)*.82/.64)
up=lambda s:8*min(ease((s-40)/135),ease((T-34-s)/135))
def nrm(i):
    a,b=L[max(0,i-1)],L[min(len(L)-1,i+1)];l=math.dist(a,b);return((b[1]-a[1])/l,-(b[0]-a[0])/l) # to the left of travel
def line(side,s0,s1):
    c=[];h=[]
    for i,p in enumerate(L):
        n=nrm(i);w=5.2*side*(sm((T-D[i])/40));c.append((p[0]+n[0]*w,p[1]+n[1]*w))
        h.append(round((g[i]if 0<i<len(L)-1 else G[i])+up(D[i]),2))
    if s0:c[0]=s0
    c[-1]=s1;return c,h
end=(3416.2,1785.0)
flat=lambda p:[round(v*10) for q in p for v in q]
c,h=line(1,(2723,1228),end);c[0]=(R[11522][5][0]/10,R[11522][5][1]/10)
R.append([8886,10150,2,1,'GMLR Dindoshi - Film City Flyover',flat(c),h,105])
c,h=line(-1,None,end);c[0]=(R[11548][5][-2]/10,R[11548][5][-1]/10)
R.append([10150,9114,2,1,'GMLR Dindoshi - Film City Flyover',flat(c[::-1]),h[::-1],105])
if again:
    f=O+'roads.json';A,B=R[-2:];R=R[:-2];R[12963]=A;R[12964]=B;R[12963][7]=R[12964][7]=105;json.dump(R,open(f,'w'),separators=(',',':'),ensure_ascii=False);print(A[6][:9],A[6][-9:]);sys.exit()
def loc(q):
    i=min(range(len(L)),key=lambda i:math.dist(L[i],q));return i
def dense(p,s=9):
    o=[p[0]]
    for a,b in zip(p,p[1:]):
        k=max(1,round(math.dist(a,b)/s));o+=[(a[0]+(b[0]-a[0])*j/k,a[1]+(b[1]-a[1])*j/k) for j in range(1,k+1)]
    return o
moved=[]
for i in(11522,11523,11913,11914,11547,11548):  # ground lanes swing out beside the ramp
    c=R[i][5];p=dense([(c[k]/10,c[k+1]/10) for k in range(0,len(c),2)]);o=[]
    for q in p:
        j=loc(q);n=nrm(j);s=D[j];v=(q[0]-L[j][0])*n[0]+(q[1]-L[j][1])*n[1];sd=1 if v>0 else -1
        w=max(0,15.6-abs(v))*sm(s/34)*(1-sm((s-125)/50))*sd;o.append((q[0]+n[0]*w,q[1]+n[1]*w))
    R[i][5]=flat(o);moved+=o
# Film City Road at ground level passes west of the southern ramp
p=dense([(3416.2,1785.0),(3412.4,1762.9),(3405.6,1710.4)]);o=[]
for k,q in enumerate(p):
    j=loc(q);n=nrm(j);w=-15.5*sm(k/2.2)*sm((len(p)-1-k)/4);o.append((q[0]+n[0]*w,q[1]+n[1]*w))
o[0],o[-1]=p[0],p[-1];R[12872][5]=flat(o);moved+=o
json.dump(R,open(O+'roads.json','w'),separators=(',',':'),ensure_ascii=False)
from shapely.geometry import LineString,Polygon,Point
from shapely.ops import unary_union
Z=unary_union([LineString(L).buffer(10.8)]+[Point(q).buffer(5.2) for q in moved]);B=json.load(open(O+'buildings.json'))
for i,b in enumerate(B):
    c=b[5];q=Polygon([(c[k]/10,c[k+1]/10) for k in range(0,len(c)-1,2)]).buffer(0)
    if q.intersects(Z) and q.intersection(Z).area>.5:print('bld',i,'type',b[0],b[1]/10,'m',round(q.area),'over',round(q.intersection(Z).area),[round(v) for v in q.centroid.coords[0]])
print(round(T),'m',R[-2][6][:22],R[-2][6][-18:])
