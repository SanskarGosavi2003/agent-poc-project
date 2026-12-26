# road.py folder prefix "Road name" side x x ... : street views to one side of an east-west road (side -1 = north, 1 = south), aimed 9 m off its centre line
import sys,json,subprocess
from math import hypot
f,p,name,s=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
S=[]
for r in json.load(open('../../roads.json')):
    if r[4]==name:
        q=[(r[5][i]/10,r[5][i+1]/10) for i in range(0,len(r[5]),2)];S+=list(zip(q,q[1:]))
A=[]
for x in map(float,sys.argv[5:]):
    for a,b in S:
        if min(a[0],b[0])<=x<=max(a[0],b[0]) and a[0]!=b[0]:
            u=(x-a[0])/(b[0]-a[0]);z=a[1]+(b[1]-a[1])*u;l=hypot(b[0]-a[0],b[1]-a[1]);dx,dz=(b[0]-a[0])/l,(b[1]-a[1])/l
            if dx<0:dx,dz=-dx,-dz
            A.append('%s%d:%.1f,%.1f'%(p,x,x-dz*9*s,z+dx*9*s));break
print(A);subprocess.run([sys.executable,'face.py',f]+A)
