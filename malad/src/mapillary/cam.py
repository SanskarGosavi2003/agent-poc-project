import json,sys,math,numpy as np
sys.path.insert(0,'../lst')
from ll import P,cx,cy
O_='/home/user/agent-poc-project/malad/'
def rot(a):
    a=np.array(a,float);t=np.linalg.norm(a)
    if t<1e-9:return np.eye(3)
    k=a/t;K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]);return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
class Cam:
    # model frame: x east, y up (above ground at the camera), z south
    def __init__(s,j,h=1.6,dx=0,dz=0,yaw=0):
        g=j.get('computed_geometry') or j['geometry'];x,y=P(*g['coordinates']);s.x=x-cx+dx;s.z=cy-y+dz;s.h=h;R=rot(j['computed_rotation']);a=math.radians(yaw);Y=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]);s.R=R@Y
        s.f,s.k1,s.k2=j['camera_parameters'][:3];s.w,s.H=j['width'],j['height'];s.m=max(s.w,s.H)
        f=s.R.T@np.array([0,0,1.]);s.fw=(f[0],-f[1],f[2])
    def proj(s,p):   # p Nx3 model coords, y above ground -> px (normalised to width), depth
        p=np.asarray(p,float);E=np.stack([p[...,0]-s.x,-(p[...,2]-s.z),p[...,1]-s.h],-1);c=E@s.R.T;z=np.where(c[...,2]>.05,c[...,2],np.nan);u,v=c[...,0]/z,c[...,1]/z;r=u*u+v*v;bad=(1+3*s.k1*r+5*s.k2*r*r<.15)|(r>3);u=np.where(bad,np.nan,u);d=1+r*(s.k1+r*s.k2);return np.stack([(s.f*d*u*s.m+s.w/2)/s.w,(s.f*d*v*s.m+s.H/2)/s.H],-1),c[...,2]
