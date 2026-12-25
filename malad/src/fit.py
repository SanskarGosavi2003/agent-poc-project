# fit.py : for each possible camera place on the road, where do ground points in a picture land? (ground depth = 2.6*720/(y-350))
import sys;sys.argv=['x']
exec(open('along.py').read().split("if __name__")[0])
from math import *
aimv={'d232':(1093.3,-231),'d238':(1095.5,-240),'d224':(1091,-222)}
PT={'d232':dict(post=(297,700),gateR=(745,655),hoardL=(110,650),bldFar=(968,462),bldNear=(1160,470),creeper=(800,520)),
 'd238':dict(stallL=(235,660),wallL=(30,545)),'d224':dict(kerb=(380,700),sack=(640,670),postR=(1055,700),far=(200,500))}
def land(c,v,px,y):
    t=aimv[v];D=2.6*720/(y-350);h=atan2(t[1]-c[1],t[0]-c[0]);l=(px-600)/720*D
    return round(c[0]+D*cos(h)-l*sin(h),1),round(c[1]+D*sin(h)+l*cos(h),1)
for v in PT:
    for z in range(-246,-213,3):
        if abs(z-aimv[v][1])>12:continue
        x,dx,dz=at(z)
        print(v,z,round(x,1),{k:land((x,z),v,*q) for k,q in PT[v].items()})
