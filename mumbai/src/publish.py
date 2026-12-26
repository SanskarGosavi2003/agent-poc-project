# gathers finished squares into work/page: links their folders, writes squares.json; says what is there and how big
import json,os
from grid import *
H=os.path.dirname(os.path.abspath(__file__));N=json.load(open(H+'/names.json'));Q=H+'/../work/sq/';G=H+'/../work/page/';os.makedirs(G+'s',exist_ok=True);L=[];tot=0
M=H+'/../../malad/'
for k,n in N.items():
    c,r=map(int,k.split('_'));lg=H+f'/../work/log/{c},{r}.log'
    if k!='0_0':
        if not os.path.exists(lg) or 'done in' not in open(lg).read():continue
        if not os.path.islink(G+'s/'+k):os.path.lexists(G+'s/'+k) and os.remove(G+'s/'+k);os.symlink('../../sq/'+k,G+'s/'+k)
        s=sum(os.path.getsize(Q+k+'/'+f) for f in os.listdir(Q+k) if os.path.isfile(Q+k+'/'+f));tot+=s
    L.append([c,r,n])
json.dump(L,open(G+'squares.json','w'),ensure_ascii=False);json.dump(L,open(M+'squares.json','w'),ensure_ascii=False)
print(len(L),'of',len(N),'squares',round(tot/1e6),'MB');print([q[2] for q in L])
