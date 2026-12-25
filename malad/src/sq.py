# sq.py in out tx tz dx dz dist u0 u1 top bottom [px/m] : flatten a square-on view aimed at (tx,tz) on a front running along (dx,dz); u = metres along the front from the aim point
import sys,subprocess
from math import *
i,o=sys.argv[1:3];tx,tz,dx,dz,D,u0,u1,top,bot=map(float,sys.argv[3:12]);K=sys.argv[12] if len(sys.argv)>12 else '90'
l=hypot(dx,dz);dx/=l;dz/=l;nx,nz=-dz,dx
p=lambda u:['%.3f'%(tx+dx*u),'%.3f'%(tz+dz*u)]
subprocess.run(['../venv/bin/python','rectify.py',i,o,'%.3f'%(tx+nx*D),'%.3f'%(tz+nz*D),'%.3f'%degrees(atan2(-nx,-nz)),*p(u0),*p(u1),str(top),str(bot),K])
