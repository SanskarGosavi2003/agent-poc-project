import json,numpy as np
from dl import grab
P={o[0]:o for o in json.load(open('pts.json'))};M=json.load(open('meta_all.json'));L={};K=[]
for i in sorted((i for i in M if i in P and M[i].get('computed_rotation')),key=lambda i:(P[i][6],M[i]['captured_at'])):
    s,x,z=P[i][6],P[i][1],P[i][2]
    if s in L and np.hypot(x-L[s][0],z-L[s][1])<2.2:continue
    L[s]=(x,z);K.append(i)
json.dump(K,open('keep_all.json','w'));print(len(M),'->',len(K),flush=True)
for a in range(0,len(K),400):print(a,grab(K[a:a+400]),flush=True)
