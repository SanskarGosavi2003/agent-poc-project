# Roads beside the Western Express Highway metro columns, set to the side of the column line they pass in the street views, always from the same base roads.json.
# metro_line.json: ground position of the line, read from overhead pictures (camera lean taken out). Only side and gap are measured; widths are estimated.
import json,os,subprocess
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));O=os.path.join(H,'..','roads.json');SRC=os.path.join(H,'..','src','metro_line.json')
R=json.loads(subprocess.check_output(['git','-C',H,'show','04369e0:malad/roads.json']))
G=np.array(json.load(open(SRC))['c']);T=np.gradient(G,axis=0);T/=np.hypot(*T.T)[:,None];E=np.c_[-T[:,1],T[:,0]];WD=[13,11,9,8,6,4,3,3,3,3]
def off(p):
    i=np.hypot(*(G-p).T).argmin();v=p-G[i];return i,float(v@E[i])
GAP=1.95
keep=lambda sg,w:(lambda z,o:sg*max(sg*o,GAP+w/2))
def pts(*q):
    q=sorted(q);zs=[a for a,_ in q];os_=[b for _,b in q]
    return lambda z,o:float(np.interp(z,zs,os_))
W={}
for i in(8841,):W[i]=(7,keep(1,7))
for i in(8859,8861,8895):W[i]=(6,keep(1,6))
for i in(8899,8908,8909):W[i]=(6,keep(1,6))
W[8904]=(3.6,keep(1,3.6))
W[8858]=(6.5,keep(-1,6.5))
for i in(10600,10598,10583,10581,10577):W[i]=(8,keep(1,8))
W[8888]=(12,pts((290,8),(245,7.6),(230,4),(200,-1.6),(172,-8),(150,-8)))
def f9014(z,o,f=pts((172,-8),(-242,-8),(-269,-2),(-295,1.6),(-318,8))):return min(o,-8) if z>-240 else f(z,o)
W[9014]=(12,f9014)
for i in(9011,10445):W[i]=(12,keep(1,12))
W[9009]=(6,lambda z,o:pts((-310,8),(-322,5.2),(-344,1),(-370,5.2),(-380,5.2))(z,o) if z>-380 else max(o,5))
for i in(9008,9051,9050,9043):W[i]=(6,keep(1,6))
W[10420]=(5.5,pts((-690,5),(-712,5),(-748,-5),(-770,-5)))
for i in(10417,10464,10470,10370,10368,10380,10263):W[i]=(6.5,keep(-1,6.5))
W[10259]=(6.5,lambda z,o:pts((-1438,-5.2),(-1446,-4),(-1456,5))(z,o))
for i in(10471,10365,10336,10382,10383,10270):W[i]=(11.5,keep(1,11.5))
W[10271]=(11.5,lambda z,o:o)
W[10239]=(12,lambda z,o:pts((-1464,3.8),(-1492,2.8),(-1517,.6),(-1541,-1),(-1566,-8),(-1670,-8),(-1717,o))(z,o))
W[10227]=(12,lambda z,o:max(o,8) if z>-1680 else o)
def dens(r):
    c=np.array(r[5],float).reshape(-1,2)/10;h=r[6];C=[c[0]];Y=[h[0]] if h else None
    for i in range(1,len(c)):
        n=max(1,round(np.hypot(*(c[i]-c[i-1]))/8))
        for k in range(1,n+1):
            C.append(c[i-1]+(c[i]-c[i-1])*k/n)
            if h:Y.append(h[i-1]+(h[i]-h[i-1])*k/n)
    return np.array(C),Y
D={};N={}
for ix in sorted(W,key=lambda i:(R[i][2],i)):
    r=R[ix];C,Y=dens(r);w,f=W[ix];V=np.zeros_like(C)
    for j,p in enumerate(C):
        i,o=off(p)
        if 0<i<len(G)-1:V[j]=(f(p[1],o)-o)*E[i]
    for _ in range(3):V[1:-1]=(V[:-2]+2*V[1:-1]+V[2:])/4
    D[ix]=[C,Y,V];N.setdefault(r[0],V[0].copy());N.setdefault(r[1],V[-1].copy())
mv=0;top=0
for ix,r in enumerate(R):
    a,b=N.get(r[0]),N.get(r[1])
    if ix not in D:
        if (a is None or np.hypot(*a)<.05) and (b is None or np.hypot(*b)<.05):continue
        C,Y=dens(r);V=np.zeros_like(C)
    else:
        C,Y,V=D[ix]
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))];L=s[-1];K=min(45,L);A=V.copy()
    if a is not None:A+=(a-V[0])*np.clip(1-s/K,0,1)[:,None]
    if b is not None:A+=(b-V[-1])*np.clip(1-(L-s)/K,0,1)[:,None]
    if a is not None:A[0]=a
    if b is not None:A[-1]=b
    top=max(top,np.hypot(*A.T).max());mv+=1
    r[5]=[round(float(v)*10) for v in (C+A).ravel()]
    if Y:r[6]=[round(float(y),2) for y in Y]
    if ix in W:
        while len(r)<8:r.append(None)
        r[7]=round(W[ix][0]*10)
print('roads touched',mv,'largest move m',round(top,1))
open(O,'w').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in R)+'\n]')
