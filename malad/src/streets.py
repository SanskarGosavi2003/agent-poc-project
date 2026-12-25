# streets.py: the register of every road for street-match work -> streets.json. Status per side: "" not started, "traced" = modelled from square-on views and compared. Re-running keeps the statuses.
import json,os
from math import hypot
H=os.path.dirname(os.path.abspath(__file__));R=json.load(open(H+'/../roads.json'));p=H+'/streets.json'
old={s['name']:s for s in json.load(open(p))['streets']} if os.path.exists(p) else {}
S={};un=0;tot=0
for r in R:
    c=r[5];L=sum(hypot(c[i+2]-c[i],c[i+3]-c[i+1]) for i in range(0,len(c)-2,2))/10;tot+=L
    if not r[4]:un+=L;continue
    s=S.setdefault(r[4],dict(name=r[4],m=0,cls=r[2],xs=[],zs=[]));s['m']+=L;s['cls']=min(s['cls'],r[2]);s['xs']+=c[::2];s['zs']+=c[1::2]
o=[]
for n,s in S.items():
    o.append(dict(name=n,m=round(s['m']),cls=s['cls'],at=[round(sum(s['xs'])/len(s['xs'])/10),round(sum(s['zs'])/len(s['zs'])/10)],done=old.get(n,{}).get('done',[])))
o.sort(key=lambda s:(s['cls'],-s['m']))
json.dump(dict(total_km=round(tot/1000,1),unnamed_km=round(un/1000,1),streets=o),open(p,'w'),ensure_ascii=False,indent=0)
d=sum(abs(b-a) for s in o for _,a,b,_ in s['done'])
print(len(o),'named roads',round((tot-un)/1000,1),'km; unnamed',round(un/1000,1),'km; traced',d,'m of frontage out of about',round(2*tot/1000),'km (both sides)')
