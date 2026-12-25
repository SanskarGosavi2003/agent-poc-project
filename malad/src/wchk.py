import json,math,collections,numpy as np
from shapely.geometry import LineString,Polygon,Point
from shapely import STRtree
O='/home/user/agent-poc-project/malad/';R=json.load(open(O+'roads.json'));B=json.load(open(O+'buildings.json'))
G=[Polygon([(b[5][i]/10,b[5][i+1]/10) for i in range(0,len(b[5]),2)]).buffer(0) for b in B if len(b[5])>5];T=STRtree(G)
S=collections.defaultdict(list)
for r in R:
    if r[2]>3 or r[2]<1 or r[6]:continue
    c=r[5]
    for i in range(0,len(c)-3,2):
        a,b=(c[i]/10,c[i+1]/10),(c[i+2]/10,c[i+3]/10);L=math.dist(a,b)
        if L<4:continue
        n=(-(b[1]-a[1])/L,(b[0]-a[0])/L)
        for t in np.arange(4,L,12):
            x,z=a[0]+(b[0]-a[0])*t/L,a[1]+(b[1]-a[1])*t/L;d=[]
            for s in(-1,1):
                l=LineString([(x,z),(x+n[0]*s*45,z+n[1]*s*45)]);q=[G[int(j)].intersection(l) for j in T.query(l)];q=[Point(x,z).distance(g) for g in q if not g.is_empty];d.append(min(q,default=45))
            S[r[4] or '-',r[2],r[3]].append((*d,(r[7] if len(r)>7 and r[7] else 0)/10))
for k,v in sorted(S.items(),key=lambda q:-len(q[1]))[:26]:
    v=np.array(v);print(k,len(v),'left/right to wall p25,50,75',np.percentile(v[:,0],[25,50,75]).round(1),np.percentile(v[:,1],[25,50,75]).round(1),'width',np.median(v[:,2]))
