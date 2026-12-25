# divgap.py : divided main roads keep room for the divider: each carriageway gives way until a 1.1 m strip is free (street photos show it all along SV Road)
import json,math,numpy as np
from shapely.geometry import LineString,Point
from shapely import STRtree
O='/home/user/agent-poc-project/malad/roads.json';R=json.load(open(O));G=1.1
C=[i for i,r in enumerate(R) if r[2] in(1,2,3) and r[3] and r[4] not in('Link Road','Western Express Highway') and not (r[6] if len(r)>6 else 0) and len(r[5])>3]
L=[LineString([(R[i][5][k]/10,R[i][5][k+1]/10) for k in range(0,len(R[i][5]),2)]) for i in C];T=STRtree(L);W0={i:(R[i][7] if len(R[i])>7 and R[i][7] else 80)/10 for i in C};n=0;w=dict(W0)
for a,i in enumerate(C):
    l=L[a];D=[]
    for f in np.linspace(.12,.88,max(3,int(l.length/8))):
        p=l.interpolate(f,True);q=l.interpolate(min(1,f+.02),True);d=(q.x-p.x,q.y-p.y);h=math.hypot(*d) or 1;d=(d[0]/h,d[1]/h)
        for b in T.query(p.buffer(16)):
            if b==a:continue
            m=L[b];s=m.project(p);x=m.interpolate(s);s2=min(m.length,s+.5);s1=s2-.5;u=m.interpolate(s1);v=m.interpolate(s2);e=((v.x-u.x)/.5,(v.y-u.y)/.5)
            if e[0]*d[0]+e[1]*d[1]>-.85 or s<=0 or s>=m.length:continue
            D.append(p.distance(x)-(W0[i]+W0[C[b]])/2)
    if D:
        g=float(np.percentile(D,25))
        if g<G:w[i]=max(7.6,W0[i]-(G-g))
for i in C:
    if w[i]<W0[i]-.05:
        r=R[i]
        while len(r)<8:r.append(0)
        r[7]=round(w[i]*10);n+=1
json.dump(R,open(O,'w'),separators=(',',':'),ensure_ascii=False);print('narrowed',n,'of',len(C),'widths',np.percentile([w[i] for i in C],[5,50,95]))
