# rampfix.py: a ramp leaving or joining a raised road stays level with it until the two carriageways are apart, so there is no cliff between the lanes
import json,math
f='/home/user/agent-poc-project/malad/roads.json';t=open(f).read();R=json.loads(t);WD=[13,10.5,9.5,8,6,3.6,3.6,1.8]
P={i:[(r[5][k]/10,r[5][k+1]/10) for k in range(0,len(r[5]),2)] for i,r in enumerate(R) if isinstance(r[6],list) and r[2]<6 and max(r[6])>0}
W=lambda r:(r[7]/10 if len(r)>7 and r[7] else WD[r[2]])
E={}
for i,p in P.items():
    for e in(0,-1):E.setdefault((round(p[e][0]),round(p[e][1])),[]).append((i,e))
def near(x,q,H):
    b=(1e9,0,0)
    for i in range(len(q)-1):
        (ax,az),(bx,bz)=q[i],q[i+1];l=(bx-ax)**2+(bz-az)**2 or 1;s=max(0,min(1,((x[0]-ax)*(bx-ax)+(x[1]-az)*(bz-az))/l));d=math.hypot(ax+(bx-ax)*s-x[0],az+(bz-az)*s-x[1]);b=min(b,(d,H[i]*(1-s)+H[i+1]*s,(i+s)))
    return b
n=0
for key,L in E.items():
    if len(L)<2:continue
    L=sorted(L,key=lambda a:(R[a[0]][2],-W(R[a[0]])))
    for a in range(1,len(L)):
        i,e=L[a];p=P[i][::1 if e==0 else -1];H=R[i][6][::1 if e==0 else -1]
        for m,em in L[:a]:
            if em!=e or m==i:continue
            q=P[m][::1 if em==0 else -1];HM=R[m][6][::1 if em==0 else -1]
            u=(p[1][0]-p[0][0],p[1][1]-p[0][1]);v=(q[1][0]-q[0][0],q[1][1]-q[0][1])
            if (u[0]*v[0]+u[1]*v[1])/(math.hypot(*u)*math.hypot(*v) or 1)<.6:continue
            G=(W(R[i])+W(R[m]))/2+1;last=0
            for k in range(1,len(p)):
                if near(p[k],q,HM)[0]<G:last=k
                else:break
            if last==len(p)-1 or last==0:continue
            dev=max(abs(near(p[k],q,HM)[1]-H[k]) for k in range(last+1))
            if not .15<dev<3:continue
            N=list(H)
            for k in range(last+1):N[k]=round(near(p[k],q,HM)[1],1)
            for k in range(last+1,len(p)):
                g=.07*math.dist(p[k],p[k-1]);N[k]=round(max(N[k-1]-g,min(N[k-1]+g,H[k])),1)
            if abs(N[-1]-H[-1])>.15:print('no room',i,p[0]);continue
            R[i][6]=N[::1 if e==0 else -1];H=N;n+=1;print(i,m,[round(x) for x in p[0]],'off by',round(dev,1),'for',last+1,'points')
s=json.dumps(R,separators=(',',':'),ensure_ascii=('\\u' in t));open(f,'w').write(s);print(n,'ramps')
