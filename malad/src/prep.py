import numpy as np,pyarrow.parquet as pq,json,math,heapq,collections as C,time
from shapely import wkb,STRtree,box,Point,LineString,unary_union,make_valid
from shapely.ops import transform,substring,nearest_points
from shapely.geometry.polygon import orient
from pyproj import Transformer
from rasterio.features import rasterize
from rasterio.transform import from_origin
from scipy.ndimage import gaussian_filter,binary_dilation,map_coordinates
from PIL import Image
T0=time.time();rng=np.random.default_rng(4);OUT='/home/user/agent-poc-project/malad/'
P=Transformer.from_crs(4326,32643,always_xy=True).transform
LON0,LAT0,LON1,LAT1=72.8055,19.1675,72.8785,19.2055
cx,cy=P((LON0+LON1)/2,(LAT0+LAT1)/2);a,b=P(LON0,LAT0);c,d=P(LON1,LAT1);HX,HZ=round((c-a)/2),round((d-b)/2);BB=box(-HX,-HZ,HX,HZ);print('half',HX,HZ)
F=lambda x,y,z=None:(lambda q:(np.asarray(q[0])-cx,np.asarray(q[1])-cy))(P(x,y))   # local metres, y north
def load(n):
  R=pq.read_table(n+'.parquet').to_pylist()
  for r in R:r['g']=transform(F,wkb.loads(r['geometry']))
  return [r for r in R if r['g'].intersects(BB)]
nm=lambda r:(r.get('names') or {}).get('primary') or ''
seg,wat,lu,inf,pl,bl,ln=[load(n) for n in('segment','water','land_use','infrastructure','place','building','land')];print('loaded',time.time()-T0)
# terrain
D=np.load('dem.npz');E=gaussian_filter(D['E'],5);n=2**int(D['z']);G=40;NX,NZ=2*HX//G+2,2*HZ//G+2
inv=Transformer.from_crs(32643,4326,always_xy=True).transform
gx,gy=np.meshgrid(-HX+np.arange(NX)*G,HZ-np.arange(NZ)*G);lo,la=inv(gx+cx,gy+cy)
px=((lo+180)/360*n-int(D['x']))*256;py=((1-np.arcsinh(np.tan(np.radians(la)))/np.pi)/2*n-int(D['y']))*256
H=map_coordinates(E,[py,px],order=1);H=np.maximum(1.2,H-3.5)
W=[r['g'] for r in wat if r['g'].geom_type in('Polygon','MultiPolygon') and r['class']not in('swimming_pool',)]
water=unary_union([make_valid(g).intersection(BB) for g in W]).buffer(0)
wm=rasterize([(water.buffer(25),1)],(NZ,NX),transform=from_origin(-HX-G/2,HZ+G/2,G,G),all_touched=True).astype(bool)
H=gaussian_filter(H,1);H[wm]=0;H=np.maximum(gaussian_filter(H,.5),0);H[wm]=0
def ter(x,y):return map_coordinates(H,[[(HZ-y)/G],[(x+HX)/G]],order=1,mode='nearest')[0]
# satellite
S=np.array(Image.open('sat.png')).astype(float);sx0,sy0=P(72.80,19.155);sx1,sy1=P(72.885,19.215);sx0-=cx;sy1-=cy
def sat(x,y):return S[np.clip(((sy1-np.asarray(y))/5).astype(int),0,S.shape[0]-1),np.clip(((np.asarray(x)-sx0)/5).astype(int),0,S.shape[1]-1)]
im=Image.open('sat.png').crop((int((-HX-sx0)/5),int((sy1-HZ)/5),int((HX-sx0)/5),int((sy1+HZ)/5)));im.resize((im.width*2,im.height*2),Image.LANCZOS).save(OUT+'ground.jpg',quality=88);print('img',im.size)
# roads → graph
CL=['trunk','primary','secondary','tertiary','residential','living_street','service','footway'];M={'motorway':'trunk','unclassified':'residential','unknown':'living_street','track':'service','pedestrian':'footway','path':'footway','steps':'footway','bridleway':'footway'}
WD=[13,10.5,9.5,8,6,3.6,3.6,1.8]
nodes={};NP=[];edges=[];rails=[]
def node(k,p):
  if k not in nodes:nodes[k]=len(NP);NP.append(p)
  return nodes[k]
def dens(l,s=22):
  c=[l.coords[0]]
  for q in l.coords[1:]:
    p=c[-1];k=max(1,math.ceil(math.dist(p,q)/s));c+=[(p[0]+(q[0]-p[0])*i/k,p[1]+(q[1]-p[1])*i/k) for i in range(1,k+1)]
  return c
for r in seg:
  g=r['g']
  if g.geom_type!='LineString':continue
  lv=[(l['value'],l['between'] or [0,1]) for l in (r['level_rules'] or [])]
  if r['subtype']=='rail':
    q=g.intersection(BB.buffer(300))
    for z in getattr(q,'geoms',[q]):
      if z.length>20:rails.append([r['class'],nm(r),z,max([v for v,_ in lv]or[0])])
    continue
  if r['subtype']!='road':continue
  k=CL.index(M.get(r['class'],r['class'] if r['class'] in CL else 'residential'))
  one=any(a['access_type']=='denied' and (a.get('when')or{}).get('heading')=='backward' and not (a['when'].get('mode')) for a in (r['access_restrictions'] or []))
  cs=sorted({(round(c['at'],6),c['connector_id']) for c in r['connectors']})
  for (s,i),(e,j) in zip(cs,cs[1:]):
    if e-s<1e-6:continue
    l=substring(g,s,e,normalized=True)
    if l.length<1 or not l.intersects(BB):continue
    l=l.simplify(.4);el=any(v>0 and be[0]<e-1e-4 and be[1]>s+1e-4 for v,be in lv)
    edges.append(dict(a=node(i,l.coords[0]),b=node(j,l.coords[-1]),k=k,one=one,n=nm(r),c=dens(l),el=el,L=l.length))
print('edges',len(edges),'elev',sum(e['el'] for e in edges),'oneway',sum(e['one'] for e in edges))
lift=np.zeros(len(NP));adj=C.defaultdict(list)
for e in edges:
  if e['k']<7:adj[e['a']].append((e['b'],e['L']));adj[e['b']].append((e['a'],e['L']))
el=C.Counter();
for e in edges:
  if e['el'] and e['k']<4:el[e['a']]+=1;el[e['b']]+=1
hq=[(-6.5,n) for n,c in el.items() if c>1]
while hq:
  h,n=heapq.heappop(hq);h=-h
  if h<=lift[n]:continue
  lift[n]=h
  for m,L in adj[n]:
    if h-L*.05>lift[m]+.05:heapq.heappush(hq,(-(h-L*.05),m))
# metro and mainline
met=[r for r in rails if r[0]=='subway'];main=[r for r in rails if r[0]!='subway'];print('metro',[(r[1],round(r[2].length),r[3]) for r in met][:12],len(main))
corr=unary_union([r[2].buffer(7) for r in met]);rl=unary_union([r[2].buffer(2.2) for r in main]);big=unary_union([LineString(e['c']).buffer(WD[e['k']]/2-.5) for e in edges if e['k']<4])
# buildings
hg=np.load('hgt.npy');ho=np.load('hgt_o.npy')-[cx,cy];Hh=np.where(hg[2]>.25,hg[1],0)
def hpix(g):
  x0,y0,x1,y1=g.bounds;i0,i1=int((x0-ho[0])/2),int((x1-ho[0])/2)+1;j0,j1=int((ho[1]-y1)/2),int((ho[1]-y0)/2)+1;A=Hh[j0:j1,i0:i1]
  if A.size==0:return 0
  m=rasterize([(g,1)],A.shape,transform=from_origin(ho[0]+i0*2,ho[1]-j0*2,2,2),all_touched=min(A.shape)<5).astype(bool);v=A[m]
  v=v[v>1];return float(np.percentile(v,75)) if v.size else 0
import shapely;shapely.prepare([corr,rl,big])
B=[];ST=C.Counter();geo=[]
for r in bl:
  g=r['g']
  if g.geom_type=='MultiPolygon':g=max(g.geoms,key=lambda q:q.area)
  if g.geom_type!='Polygon' or g.area<7 or not BB.contains(g):continue
  ar=g.area
  if corr.intersects(g) and corr.intersection(g).area>.12*ar:continue
  if rl.intersects(g) and rl.intersection(g).area>.15*ar:continue
  if big.intersects(g) and big.intersection(g).area>.4*ar:continue
  g=orient(g.simplify(.45),1);src=r['sources'][0]['dataset'];h=hpix(g);fl=r['num_floors']
  o=r['height'] or (fl*3.1 if fl and fl>1 else 0)
  if o and not(o>1.8*max(h,9) and h<60):h=o
  mr=g.minimum_rotated_rectangle.exterior.coords;wd=min(math.dist(mr[0],mr[1]),math.dist(mr[1],mr[2]));h=min(h,max(5,wd*(5.5 if h<90 else 8)))
  h=max(h,3.0 if ar<60 else 3.6);name=nm(r);cls=(r['class'] or r['subtype'] or '')
  if ar<14:h=min(h,7)
  # 0 informal, 1 older society block, 2 residential tower, 3 office/mall, 4 shed, 5 chawl/shop row
  lown=name.lower()
  if cls in('mosque','temple','church','religious') or any(w in lown for w in('church','masjid','mandir','temple')):s=6
  elif any(w in lown for w in('mall','mindspace','infinity','infiniti','techno','business park','corporate')) or cls in('commercial','office','retail') and h>9:s=3
  elif h<7.5 and ar<170:s=0
  elif h<13 and ar>900:s=4
  elif h<11:s=5
  elif h>38:s=2 if ar<1900 else 3
  elif h>22 and ar>1500:s=3
  else:s=1
  ST[s]+=1;c=g.representative_point();q=sat(c.x,c.y);geo.append(g)
  co=[round(v*10) for p in list(g.exterior.coords)[:-1] for v in(p[0],-p[1])]
  z=min(ter(*p) for p in list(g.exterior.coords)[:12]);B.append([s,round(h*10),round(float(z)*10),int(q[0])<<16|int(q[1])<<8|int(q[2]),name,co])
print('buildings',len(B),ST,'max h',max(b[1] for b in B)/10,time.time()-T0)
# trees where the satellite shows green and nothing is built
bt=STRtree(geo);R=[];res=4;sh=(2*HZ//res,2*HX//res);tr=from_origin(-HX,HZ,res,res)
occ=rasterize([(g.buffer(1.5),1) for g in geo]+[(LineString(e['c']).buffer(WD[e['k']]/2+1),1) for e in edges]+[(rl.buffer(3),1),(water.buffer(4),1)],sh,transform=tr,all_touched=False).astype(bool)
yy,xx=np.mgrid[0:sh[0],0:sh[1]];X=-HX+(xx+.5)*res;Y=HZ-(yy+.5)*res;s=sat(X,Y);gr=s[...,1]-np.maximum(s[...,0],s[...,2]);lum=s.mean(-1)
p=np.where(occ,0,np.clip((gr+5)/14,.02,1)**1.3*np.clip((135-lum)/50,.03,1));mg=[r['g'].buffer(0) for r in ln if r['class']=='wetland'];mm=rasterize([(unary_union(mg) if mg else Point(0,0),1)],sh,transform=tr).astype(bool)
idx=rng.choice(p.size,58000,replace=False,p=(p*(np.where(mm,.8,1))).ravel()/ (p*(np.where(mm,.8,1))).sum())
Tn=[[round(float(X.flat[i]+rng.uniform(-2,2))*10),round(-float(Y.flat[i]+rng.uniform(-2,2))*10),int(mm.flat[i])] for i in idx]
# street trees on wider roads
rt=STRtree([LineString(e['c']) for e in edges])
# places: anchored to the wall that faces the nearest road
SK={'real_estate_service','professional_service','event_or_party_service','home_service','technical_service','media_service','None','historic_site'}
PL=[];sg=0;seen=set()
for r in pl:
  if not r['confidence'] or r['confidence']<.55 or not nm(r) or r['operating_status']in('permanently_closed',):continue
  g=r['g'];k=(nm(r).lower(),round(g.x/60),round(g.y/60))
  if k in seen or not BB.contains(g):continue
  seen.add(k);cat=str(r['basic_category']);sign=0
  if cat not in SK and r['confidence']>.7:
    i=bt.nearest(g);b=geo[i]
    if b.distance(g)<14:
      j=rt.nearest(b);q=nearest_points(rt.geometries[j],b)[0];ring=list(b.exterior.coords);best=None
      for u,v in zip(ring,ring[1:]):
        L=math.dist(u,v)
        if L<3:continue
        t=min(max(((g.x-u[0])*(v[0]-u[0])+(g.y-u[1])*(v[1]-u[1]))/L/L,1.6/L if L>3.2 else .5),1-1.6/L if L>3.2 else .5);m=(u[0]+(v[0]-u[0])*t,u[1]+(v[1]-u[1])*t);nx,ny=(v[1]-u[1])/L,-(v[0]-u[0])/L
        rd=((q.x-m[0])*nx+(q.y-m[1])*ny)/(math.dist((q.x,q.y),m)+1e-6);sc=math.dist(m,(q.x,q.y))-6*rd
        if rd>.15 and (best is None or sc<best[0]):best=(sc,m,math.atan2(nx,-ny),min(L-.4,6))
      if best and best[0]<16:sign=[round(best[1][0]*10),round(-best[1][1]*10),round(best[2]*100),round(best[3]*10),B[i][2]];sg+=1
  PL.append([nm(r)[:60],cat.replace('_',' '),round(g.x),round(-g.y),sign])
print('places',len(PL),'signs',sg)
def rows(n,A):
  t='[\n'+',\n'.join(json.dumps(a,ensure_ascii=False,separators=(',',':')) for a in A)+'\n]';open(OUT+n,'w').write(t);print(n,len(t)//1024,'KB')
rows('buildings.json',B);rows('places.json',PL);rows('trees.json',Tn)
rows('roads.json',[[e['a'],e['b'],e['k'],int(e['one']),e['n'],[round(float(v)*10) for p in e['c'] for v in(p[0],-p[1])],[round(float(lift[e['a']]),1),round(float(lift[e['b']]),1)] if lift[e['a']]+lift[e['b']]>.1 else 0] for e in edges])
sig=[[round(r['g'].x),round(-r['g'].y)] for r in inf if r['class']=='traffic_signals']
st=[[r['class'],nm(r),round(r['g'].centroid.x),round(-r['g'].centroid.y)] for r in inf if r['class']in('subway_station','railway_station','bus_station','platform')];print(st)
wp=[[round(v*10) for p in list(q.exterior.simplify(1).coords)[:-1] for v in(p[0],-p[1])] for q in getattr(water,'geoms',[water]) if q.area>150]
json.dump(dict(half=[HX,HZ],grid=[G,NX,NZ],terrain=[round(float(v)*10) for v in H.ravel()],signals=sig,stations=st,water=wp,rails=[[r[0],r[1],[round(v*10) for p in dens(r[2].simplify(.3),25) for v in(p[0],-p[1])],r[3]] for r in rails]),open(OUT+'base.json','w'),ensure_ascii=False,separators=(',',':'))
import os;print(os.path.getsize(OUT+'base.json')//1024,os.path.getsize(OUT+'ground.jpg')//1024,H.max(),time.time()-T0)
print([(e[0],e[1]) for e in C.Counter(e['n'] for e in edges if e['k']<4).most_common(45)])
