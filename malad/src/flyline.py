import json,math
O='/home/user/agent-poc-project/malad/'
R=json.load(open(O+'roads.json'))
def P(i):c=R[i][5];return[(c[k]/10,c[k+1]/10) for k in range(0,len(c),2)]
def ch(ids):
    o=[]
    for i in ids:o+=P(i) if not o else P(i)[1:]
    return o
def res(p,s):
    d=[0]
    for a,b in zip(p,p[1:]):d.append(d[-1]+math.dist(a,b))
    o=[];t=0;j=0
    while t<d[-1]:
        while d[j+1]<t:j+=1
        f=(t-d[j])/(d[j+1]-d[j] or 1);o.append((p[j][0]+(p[j+1][0]-p[j][0])*f,p[j][1]+(p[j+1][1]-p[j][1])*f));t+=s
    return o+[p[-1]]
east=ch([11522,11523,11913,11907,11885,11876,11877,11862,11746,11782,11783]);west=ch([11787,11763,11863,11886,11914,11547,11548])[::-1]
near=lambda q,L:min(L,key=lambda a:math.dist(a,q))
w=res(west,2);mid=[((a[0]+near(a,w)[0])/2,(a[1]+near(a,w)[1])/2) for a in res(east,8)]
mid=[q for q in mid if 2723<=q[0]<3300]
sb=ch([12788,12866,12867,12868,12875]);nb=ch([12871,12864,12863,11712,11790,11791]);n2=res(nb,2)
s=[((a[0]+near(a,n2)[0])/2,(a[1]+near(a,n2)[1])/2) for a in res(sb,8) if a[1]>1290]
s+=res(P(12873)[::-1]+P(12872)[::-1][1:],8)[1:]
# 48 m radius bend at Hotel Ratnagiri Junction
a=mid[-1];b=s[0];c=(3349,1226);B=[]
for k in range(1,10):
    t=k/10;B.append(((1-t)**2*a[0]+2*t*(1-t)*c[0]+t*t*b[0],(1-t)**2*a[1]+2*t*(1-t)*c[1]+t*t*b[1]))
L=res(mid+B+s,1)
for _ in range(3):  # ease the wobble of the hand-drawn kerbs
    L=[L[0]]+[(sum(p[0] for p in L[max(0,i-9):i+10])/len(L[max(0,i-9):i+10]),sum(p[1] for p in L[max(0,i-9):i+10])/len(L[max(0,i-9):i+10])) for i in range(1,len(L)-1)]+[L[-1]]
L=res(L,10)
if __name__=='__main__':
    print(len(L)*10,'m',L[0],L[-1]);json.dump(L,open('fly_l.json','w'))
    for i,r in enumerate(R):
        p=P(i)
        if any(3330<x<3480 and 1600<z<1920 for x,z in p):print(i,r[:5],[round(v) for v in p[0]+p[-1]],r[7] if len(r)>7 else '')
    for i in(12872,12873):print(i,P(i))
    from shapely.geometry import LineString,Polygon
    g=LineString(L).buffer(11);B=json.load(open(O+'buildings.json'))
    for i,b in enumerate(B):
        c=b[5];q=Polygon([(c[k]/10,c[k+1]/10) for k in range(0,len(c)-1,2)]).buffer(0)
        if q.intersects(g):print('bld',i,b[0],b[1]/10,round(q.area),'over',round(q.intersection(g).area),[round(v) for v in q.centroid.coords[0]])
