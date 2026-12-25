import json,base64,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components as cc
J=json.load(open('/home/user/agent-poc-project/malad/veh.json'))
D=lambda s,t:np.frombuffer(base64.b64decode(s),t)
for k,j in J.items():
    print('==',k,{q:j.get(q) for q in('len','w','h','wh')})
    for lv in('hi','mid'):
        if lv not in j:continue
        q=j[lv];p=D(q['p'],'<i2').reshape(-1,3)/1000;t=D(q['i'],'<u2').reshape(-1,3).astype(int)
        u,w=np.unique(p,axis=0,return_inverse=True);w=w.ravel();a=w[t];e=np.r_[a[:,:2],a[:,1:]]
        n,l=cc(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(u),)*2),False);out=[]
        for c in range(n):
            v=u[l==c];lo,hi=v.min(0),v.max(0);s=hi-lo
            if lo[1]<.12 and s[1]>.2 and abs(s[1]-s[2])<.22*s[1] and s[0]<1.0*s[1]+.05:out.append((len(v),*np.round((lo+hi)/2,2),round(s[1]/2,2),round(s[0],2)))
        print(lv,'verts',len(p),'tris',len(t),'comps',n,'wheel-like',sorted(out,key=lambda o:-o[4])[:10])
