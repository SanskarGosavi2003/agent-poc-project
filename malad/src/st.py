# street-level camera on a named road: st.py name "Road" x z [reverse] -> shot json
import json,sys,math
R=json.load(open('/home/user/agent-poc-project/malad/roads.json'));R=R if isinstance(R,list) else R['roads'];o=[]
for a in sys.argv[1:]:
    n,rd,x,z,*h=a.split('|');x,z=float(x),float(z);best=None
    for r in R:
        if r[4]!=rd:continue
        c=r[5]
        for i in range(0,len(c)-3,2):
            X,Z=(c[i]+c[i+2])/20,(c[i+1]+c[i+3])/20;d=math.hypot(X-x,Z-z)
            if best is None or d<best[0]:best=(d,X,Z,c[i+2]-c[i],c[i+3]-c[i+1])
    d,X,Z,dx,dz=best;l=math.hypot(dx,dz);dx/=l;dz/=l;off=2.5
    o.append([[n,{"hour":float(h[0]) if h else 14.5,"n":2,"g":[X-dz*off,1.9,Z+dx*off,X-dz*off+dx*30,4.2,Z+dx*off+dz*30]}]])
print('\n'.join(json.dumps(q) for q in o))
