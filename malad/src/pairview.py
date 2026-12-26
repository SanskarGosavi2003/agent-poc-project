# pairview.py ax az bx bz u d name : camera line for shots.sh, square on to a front a->b at u metres along it, d metres away (compare with the street view beside it)
import sys
from math import hypot
ax,az,bx,bz,u,d=map(float,sys.argv[1:7]);l=hypot(bx-ax,bz-az);x,z=(bx-ax)/l,(bz-az)/l;p,q=ax+x*u,az+z*u
print(f"{sys.argv[7]}:{p-z*d:.2f},2.6,{q+x*d:.2f},{p:.2f},2.6,{q:.2f},51.8")
