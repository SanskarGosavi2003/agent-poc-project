import json,math,sys
from shapely.geometry import LineString
from shapely import STRtree
R=json.load(open('/home/user/agent-poc-project/malad/roads.json'));B=json.load(open('/home/user/agent-poc-project/malad/base.json'));GR,NX,NZ=B['grid'];HX,HZ=B['half'];T=B['terrain'];print(list(B),GR,NX,NZ,HX,HZ,len(T),T[:3])
def ter(x,z):
    a=min(max((x+HX)/GR,0),NX-1.001);b=min(max((z+HZ)/GR,0),NZ-1.001);i,j=int(a),int(b);u,v=a-i,b-j;g=lambda i,j:T[j*NX+i];return (g(i,j)*(1-u)+g(i+1,j)*u)*(1-v)+(g(i,j+1)*(1-u)+g(i+1,j+1)*u)*v
P=[[(c[i]/10,c[i+1]/10) for i in range(0,len(c),2)] for c in(r[5] for r in R)];L=[LineString(p) for p in P]
def h(k,s):
    r=R[k];p=L[k].interpolate(s);lf=r[6] or [0,0];f=s/(L[k].length or 1);return ter(p.x,p.y)+lf[0]+(lf[1]-lf[0])*f
if __name__=='__main__':
    tr=STRtree(L);n=0;bad=[];up=[k for k in range(len(R)) if R[k][6] and max(R[k][6])>1]
    print('lifted segs',sum(1 for r in R if r[6]),'names',sorted({R[k][4] for k in up}))
    for k in up:
        for j in tr.query(L[k],predicate='crosses'):
            j=int(j)
            if {R[k][0],R[k][1]}&{R[j][0],R[j][1]}:continue
            q=L[k].intersection(L[j]);q=q if q.geom_type=='Point' else q.geoms[0];d=h(k,L[k].project(q))-h(j,L[j].project(q));n+=1
            if abs(d)<5.5:bad.append((R[k][4],R[k][2],R[j][4],R[j][2],round(q.x),round(q.y),round(d,1),R[k][6],R[j][6]))
    print(n,'crossings; low',len(bad));[print(b) for b in sorted(bad,key=str)[:70]]
    print('seg WEH'); [print(R[k][2:5],R[k][6],[round(v) for v in(*P[k][0],*P[k][-1])],round(L[k].length)) for k in range(len(R)) if 'atta Mandir' in R[k][4]][:0]
