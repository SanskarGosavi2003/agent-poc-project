# publish.py [c_r ...]: packs finished squares into work/page/s/<c>_<r>.json (one file each, pictures inside), writes squares.json; says what is there and how big
import json,os,sys,base64
from grid import *
import private
def js(p,x):
    s=open(p).read().strip()
    if x in('places.json','buildings.json','extra.json'):
        d=json.loads(s);(private.places if x[0]=='p' else private.buildings)(d) if x[0]!='e' else d.update(names=[[private.name(q[0]),*q[1:]] for q in d['names']]);s=json.dumps(d,ensure_ascii=False,separators=(',',':'))
    return s
H=os.path.dirname(os.path.abspath(__file__));N=json.load(open(H+'/names.json'));Q=H+'/../work/sq/';G=H+'/../work/page/';os.makedirs(G+'s',exist_ok=True);L=[];S=[]
for k,n in N.items():
    c,r=map(int,k.split('_'))
    if k!='0_0':
        if not os.path.exists(Q+k+'/square.json'):continue
        f=G+'s/'+k+'.json';F=sorted(x for x in os.listdir(Q+k) if x.split('.')[-1] in('json','jpg','png'))
        if len(sys.argv)<2 and not(os.path.exists(f) and all(os.path.getmtime(Q+k+'/'+x)<os.path.getmtime(f) for x in F)) or k in sys.argv[1:]:
            with open(f,'w') as o:
                o.write('{');o.write(',\n'.join(json.dumps(x)+':'+(js(Q+k+'/'+x,x) if x[-1]=='n' and x[-4:]=='json' else '"data:image/'+('png' if x[-3:]=='png' else 'jpeg')+';base64,'+base64.b64encode(open(Q+k+'/'+x,'rb').read()).decode()+'"') for x in F));o.write('}')
            json.load(open(f))
        S.append((round(os.path.getsize(f)/1e6,1),k))
    L.append([c,r,n])
for p in(G,H+'/../../malad/'):json.dump(L,open(p+'squares.json','w'),ensure_ascii=False)
print(len(L),'of',len(N),'squares',round(sum(a for a,_ in S)),'MB');print(S)
