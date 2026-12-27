"""exam.py: how close open data alone comes to the streets in Malad that were done by hand (malad/site/match.json). Reads the hand work only to mark the answer; nothing of it goes into any builder.
Prints what is right, what is off, and what the pipeline has no answer for at all: the list of builders still to be written."""
import json,os,sys,math,numpy as np,shapely
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);import core
R=H+'/../../';M=json.load(open(R+'malad/site/match.json'));B=json.load(open(R+'malad/site/buildings.json'));P=json.load(open(R+'malad/site/places.json'));ex=json.load(open(R+'malad/site/extra.json'));si=json.load(open(R+'malad/site/site.json'));RD=json.load(open(R+'malad/site/roads.json'));T=json.load(open(R+'malad/site/trees.json'))
g=[core.poly(b[5]) if len(b[5])>5 else shapely.Point(9e6,9e6) for b in B];from collections import Counter
rgb=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],float) if isinstance(c,str) and len(c)==7 else np.array([c>>16&255,c>>8&255,c&255],float)
hb={int(i):v for i,v in M['b'].items() if int(i)<len(B)};out={}
h=[(v['h'],B[i][1]/10) for i,v in hb.items() if v.get('h')];e=np.array([abs(a-b) for a,b in h]);out['height']=f"{len(h)} buildings: half are within {np.median(e):.1f} m, {100*np.mean(e<1.6):.0f} % within half a floor, {100*np.mean(e>4.5):.0f} % off by more than 1.5 floors"
c=[(rgb(v['c']),i) for i,v in hb.items() if v.get('c')];roof=np.array([np.linalg.norm(a-rgb(B[i][3])) for a,i in c]);mean=np.mean([a for a,_ in c],0);dull=np.array([np.linalg.norm(a-mean) for a,_ in c]);out['wall colour']=f"{len(c)} buildings: guessing one average colour is off by {np.median(dull):.0f} (of 441), the roof's colour by {np.median(roof):.0f}: open data does not know it"
A=shapely.union_all([g[i].buffer(14) for i in hb if g[i].area>4 and g[i].bounds[0]<9e5]);km=sum(shapely.LineString(np.array(r[5],float).reshape(-1,2)/10).intersection(A).length for r in RD if r[2]<7 and len(r[5])>3)/1000
pt=lambda L:shapely.points(np.array(L,float).reshape(-1,2));inA=lambda L:int(shapely.contains(A,pt(L)).sum()) if len(L) else 0;shapely.prepare(A)
x=Counter(q[0] for q in M['x'] if A.contains(shapely.Point(q[1],q[2])));names=[t[0] for s in M['s'] if len(s)>7 and isinstance(s[7],list) for t in s[7] if isinstance(t,list) and t and isinstance(t[0],str) and len(t[0])>3 and t[0]!='#'];known={str(v).lower() for p in P for v in p if isinstance(v,str)};hit=sum(any(n.lower() in k or k in n.lower() for k in known if len(k)>4) for n in set(names))
pl=[[p[2],p[3]] for p in P]          # places: name, kind, x, z in metres
gates=[[a[0]/10,a[1]/10] for a in si['gates']+ex['gates']]
rows=[('shop fronts',len(M['s']),inA(pl)),('trees',x['tree'],inA([[t[0]/10,t[1]/10] for t in T])),('gates',x['gate'],inA(gates)),('steps, plinths, kiosks and other solids',x['solid']+x['box'],0),('awnings',sum(q[0]=='awn' for q in M['x']),0)          # these name their building, not a point
 ,('low walls and walls',x['wall']+x['low'],'n/a'),('domes and spires',x['dome']+x['spire'],0)]
print(f'street length done by hand: {km:.1f} km, {len(hb)} buildings');[print(f'{k}: {v}') for k,v in out.items()];print(f'shop names on the boards: {len(set(names))}, of them known to open data {hit}')
print('things on these streets: by hand / in the open data');[print(f'  {n}: {a} / {b}') for n,a,b in rows]
