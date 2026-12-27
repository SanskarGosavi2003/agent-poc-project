"""lamps: street lights and electricity poles where street photos show them (Mapillary's map objects), instead of evenly spaced ones. A photo places an object only to within some metres, so each is set to the edge of the street it stands on; what fits no street is left out.
lamps: [[x, z, turn of the arm over the street, class of the street, its width]]; the page takes away its own invented ones near them. posts: [[x, z, height]]. Highest certainty first, so that of two neighbours the better one stays."""
import math,numpy as np,shapely
from core import h01,HX,HZ
def make(A):
    R=A.raw.objects(A.k);lamps,posts,skip=[],[],{}
    def no(r):skip[r]=skip.get(r,0)+1
    ok=[i for i,(a,w,k) in enumerate(A.rd) if not A.up[i]];T=shapely.STRtree([A.rd[i][0] for i in ok]);G=[]
    gone=[]
    def near(x,z,m):return any(abs(x-u)<m and math.hypot(x-u,z-v)<m for u,v in gone)
    for kind,x,z,_ in sorted(R,key=lambda r:(r[0]!='object--street-light',r[3])):
        if kind not in('object--street-light','object--support--utility-pole'):continue
        lamp=kind=='object--street-light';p=shapely.Point(x,z);n=T.query_nearest(p,max_distance=22)
        if not len(n):no('no street near');continue
        a,w,k=A.rd[ok[int(n[0])]];s=a.project(p);q=np.array(a.interpolate(s).coords[0])
        if a.distance(p)>w+7:no('too far from the street');continue
        if min(s,a.length-s)<1 and a.length>6:s=min(max(s,1.),a.length-1.);q=np.array(a.interpolate(s).coords[0])
        d=np.array(a.interpolate(min(s+.5,a.length)).coords[0])-np.array(a.interpolate(max(s-.5,0)).coords[0]);l=np.hypot(*d)
        if l<1e-6:no('street too short');continue
        d/=l;o=np.array([-d[1],d[0]]);side=1 if (np.array([x,z])-q)@o>=0 else -1;put=None
        for e in(side,-side):
            for m in(.5,.9):
                c=q+o*e*(w+m);g=shapely.Point(*c).buffer(.3)
                if abs(c[0])>HX-3 or abs(c[1])>HZ-3 or near(c[0],c[1],9 if lamp else 7):continue
                if any(A.rd[int(j)][0].distance(shapely.Point(*c))<A.rd[int(j)][1]+.3 for j in A.rt.query(g,'intersects')):continue
                if any(len(t.query(g,'intersects')) for t in(A.bt,A.rails,A.wt,A.pl,A.ht,A.wl)) or any(g.intersects(t) for t in A.taken):continue
                put=(c,o*e);break
            if put or lamp is False:break
        if not put:no('no free spot at the edge');continue
        (c,v)=put;gone.append((float(c[0]),float(c[1])))
        if lamp:lamps.append([round(float(c[0]),1),round(float(c[1]),1),round(math.atan2(v[0],v[1]),2),int(k),round(2*w,1)])
        else:posts.append([round(float(c[0]),1),round(float(c[1]),1),round(7.5+2*h01(round(c[0]),round(c[1])),1)])
    return {'set':{},'items':[],'skip':skip,'src':sum(r[0] in('object--street-light','object--support--utility-pole') for r in R),'lamps':lamps,'posts':posts}
