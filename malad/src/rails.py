import json
from shapely.ops import linemerge
from shapely import LineString
b=json.load(open('base.json'));out=[]
g={}
for c,n,p,l in b['rails']:
  k='m' if c=='subway' else 'r';g.setdefault((k,l>0),[]).append(LineString([(p[i]/10,p[i+1]/10) for i in range(0,len(p),2)]))
for (k,e),L in g.items():
  m=linemerge(L)
  for q in getattr(m,'geoms',[m]):out.append([k,int(e),[round(v*10) for c in q.coords for v in c]]);print(k,e,round(q.length),[round(v) for v in q.coords[0]+q.coords[-1]])
b['rails2']=out;json.dump(b,open('base.json','w'),ensure_ascii=False,separators=(',',':'))
