# clipfly.py: keeps buildings clear of the GMLR flyover ramps and the lanes beside them. Runs after survapply.py; order of buildings kept
import json
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union
O='/home/user/agent-poc-project/malad/';R=json.load(open(O+'roads.json'));B=json.load(open(O+'buildings.json'))
ln=lambda i:LineString([(R[i][5][k]/10,R[i][5][k+1]/10) for k in range(0,len(R[i][5]),2)])
Z=unary_union([ln(i).buffer(5.6) for i in(12963,12964)]+[ln(i).buffer(5) for i in(11522,11523,11913,11914,11547,11548,12872)]);rm=cl=0
for b in B:
    c=b[5]
    if len(c)<6 or c[0]==-36300 or not(26500<c[0]<35000 and 11000<c[1]<18500):continue
    q=Polygon([(c[k]/10,c[k+1]/10) for k in range(0,len(c)-1,2)]).buffer(0);a=q.intersection(Z).area
    if a<.5:continue
    n=q.difference(Z.buffer(.4));n=max(n.geoms,key=lambda g:g.area) if hasattr(n,'geoms') and len(n.geoms) else n
    if n.area<.55*q.area or n.area<12:b[5]=[-36300,-20900,-36298,-20900,-36298,-20898];b[1]=5;b[0]=0;rm+=1
    else:
        n=n.simplify(.4);b[5]=[round(v*10) for p in list(n.exterior.coords)[:-1] for v in p];cl+=1
        if len(b)>6:b[6]=0
json.dump(B,open(O+'buildings.json','w'),separators=(',',':'),ensure_ascii=False);print('clipped',cl,'removed',rm)
