# cams.py : camera spots and shop edges along a front, solved together from edges seen in several views.
# views: name -> aim point; seen: view -> {edge: pixel in the 1200 px wide picture}. Unknown: each camera's place on the road (along, across), each edge's place on the front.
import sys;sys.argv=['x']
exec(open('along.py').read().split("if __name__")[0])
import random
from math import *
A=(1125.3,-265.8);d=(-.252,.968)
def aim(z):
    x,dx,dz=at(z);return x-dz*9,z+dx*9
V={'e268':aim(-268),'e258':aim(-258),'e248':aim(-248),'e238':aim(-238),'e228':aim(-228),'c24':(1122.5,-244.5),'c30':(1121,-238.8),'c36':(1118.5,-230)}
S={'e268':dict(kir=283,dam=524,koh=708,opt=884,vin=1052),'e258':dict(koh=125,opt=268,vin=441,mad=615,viv=810,sal=1055),'e248':dict(bank=768),'e238':dict(bank=436,end=1072),'e228':dict(end=425),'c24':dict(mad=63,viv=247,sal=466,may=672,bank=1022),'c30':dict(bank=466,end=1113),'c36':dict(bank=163,end=645)}
G={'e268':'a','e258':'b','e248':'c','e238':'c','e228':'e','c24':'f','c30':'c','c36':'e'}
Q0={'a':[-266,0],'b':[-256,0],'c':[-240,0],'e':[-230,0],'f':[-244,0],'off':[0]}
def pos(k,p):
    z,o=p[k];x,dx,dz=at(z);return x-dz*o,z+dx*o
def hit(c,v,px,off):
    t=V[v];h=atan2(t[0]-c[0],t[1]-c[1])-atan((px-600)/720);r=(sin(h),cos(h));B=(A[0]+off*.968,A[1]+off*.252)
    X=lambda a,b:a[0]*b[1]-a[1]*b[0]
    return X((c[0]-B[0],c[1]-B[1]),r)/X(d,r)
def cost(p):
    E={}
    for v in S:
        c=pos(G[v],p)
        for e,x in S[v].items():E.setdefault(e,[]).append(hit(c,v,x,p['off'][0]))
    s=0
    for e,l in E.items():
        m=sum(l)/len(l);s+=sum((q-m)**2 for q in l)
    for k in'abcef':s+=.02*p[k][1]**2
    return s+.05*p['off'][0]**2,E
random.seed(3);b=Q0;cb,E=cost(b);st=3
for i in range(60000):
    n={k:[q+random.gauss(0,st)*(random.random()<.4) for q in v] for k,v in b.items()}
    if any(abs(n[k][1])>3.5 for k in'abcef') or abs(n['off'][0])>2:continue
    try:c,e=cost(n)
    except Exception:continue
    if c<cb:b,cb,E=n,c,e
    if i%6000==5999:st*=.55
print(round(cb,3),{k:[round(q,2) for q in v] for k,v in b.items()})
for k in'abcef':print(k,[round(q,2) for q in pos(k,b)])
for e,l in E.items():print(e,[round(q,2) for q in l])
