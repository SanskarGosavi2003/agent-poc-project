# along.py folder prefix side z z ... : street views square-on to one side of Khandwala Road (side 1 = east, -1 = west), 9 m off its centre line
import sys,json,subprocess
from math import hypot
R=[r for r in json.load(open('../../roads.json')) if r[4]=='Khandwala Road'];P=[(r[5][i]/10,r[5][i+1]/10) for r in R for i in range(0,len(r[5]),2)]
def at(z):
    for a,b in zip(P,P[1:]):
        if a[1]>=z>b[1]:
            u=(z-a[1])/(b[1]-a[1]);l=hypot(b[0]-a[0],b[1]-a[1]);return a[0]+(b[0]-a[0])*u,(b[0]-a[0])/l,(b[1]-a[1])/l
if __name__=='__main__':
    f,p,s=sys.argv[1],sys.argv[2],int(sys.argv[3]);A=[]
    for z in map(float,sys.argv[4:]):
        x,dx,dz=at(z);A.append('%s%d:%.1f,%.1f'%(p,-z,x-dz*9*s,z+dx*9*s))
    print(A);subprocess.run([sys.executable,'face.py',f]+A)
