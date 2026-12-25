s=open('prep.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
# full-res raster
r("hg=np.load('hgt.npy');ho=np.load('hgt_o.npy')-[cx,cy];Hh=np.where(hg[2]>.25,hg[1],0)","hg=np.load('h1.npy');ho=np.load('h1_o.npy')-[cx,cy];Hh=np.where(hg[1]>.25,hg[0],0).astype('f4')")
a=s.index('def hpix(g):');b=s.index('import shapely;shapely')
s=s[:a]+'''from rasterio.features import shapes
def grab(g):
  x0,y0,x1,y1=g.bounds;i0,i1=max(0,int(x0-ho[0])),int(x1-ho[0])+1;j0,j1=max(0,int(ho[1]-y1)),int(ho[1]-y0)+1;A=Hh[j0:j1,i0:i1]
  if A.size==0:return None
  t=from_origin(ho[0]+i0,ho[1]-j0,1,1);return A,rasterize([(g,1)],A.shape,transform=t,all_touched=min(A.shape)<5).astype(bool),t
def hpix(g):
  q=grab(g.buffer(-1.2) if g.area>120 and not g.buffer(-1.2).is_empty else g)
  if q is None:return 0
  v=q[0][q[1]];v=v[v>1];return float(np.percentile(v,70)) if v.size else 0
def split(g,h):
  """a tall block whose satellite height shows a low podium with towers on it"""
  if g.area<420:return None
  q=grab(g)
  if q is None:return None
  A,m,t=q;v=A[m];hi=np.percentile(v,95)
  if hi<16:return None
  A=gaussian_filter(np.where(m,A,0),1.2);up=(A>.58*hi)&m;f=up.sum()/m.sum()
  if not .12<f<.72:return None
  low=np.median(A[m&(A<.45*hi)]) if (m&(A<.45*hi)).any() else 0
  if low<2.5 or low>.55*hi:return None
  T=[]
  for z,val in shapes(up.astype('uint8'),mask=up,transform=t):
    from shapely.geometry import shape
    z=shape(z).buffer(.8).simplify(2.2).intersection(g.buffer(-.3))
    for z in getattr(z,'geoms',[z]):
      if z.geom_type=='Polygon' and z.area>70:
        mr=z.minimum_rotated_rectangle
        if z.area/mr.area>.72:z=mr.intersection(g.buffer(-.3)) if mr.intersection(g).area>.9*mr.area else z
        if z.geom_type!='Polygon':continue
        w=grab(z);T.append((orient(z,1),float(np.percentile(w[0][w[1]],80))))
  return (float(low),T) if T else None
'''+s[b:]
r("  ST[s]+=1;c=g.rep","  sp=split(g,h) if s in(1,2,3) and not (r['height'] or (fl and fl>1)) else None\n  ST[s]+=1;c=g.rep")
r("B.append([s,round(h*10),round(float(z)*10),int(q[0])<<16|int(q[1])<<8|int(q[2]),name,co])","""rc=int(q[0])<<16|int(q[1])<<8|int(q[2])
  if sp:
    ST['split']+=1;B.append([3 if s==3 else 5 if sp[0]<11 else 1,round(max(sp[0],3.6)*10),round(float(z)*10),rc,name,co])
    for tg,th in sp[1]:
      geo.append(tg);B.append([2 if th>30 and s!=3 else s if s!=2 else 1,round(max(th,sp[0]+3)*10),round(float(z)*10),rc,name,[round(v*10) for p in list(tg.exterior.coords)[:-1] for v in(p[0],-p[1])]])
  else:B.append([s,round(h*10),round(float(z)*10),rc,name,co])""")
# site detail
r("import os;print(os.path","""
walls=[];roadb=unary_union([LineString(e['c']).buffer(WD[e['k']]/2+.8) for e in edges]);shapely.prepare(roadb);bld=unary_union([g.buffer(.4) for g in geo]);gates=[Point(q['g'].centroid) for q in inf if q['class'] in('gate','lift_gate')]
gb=unary_union([p.buffer(3.2) for p in gates]);kinds={'residential':0,'school':0,'college':0,'hospital':0,'industrial':0,'park':1,'garden':1,'playground':1,'recreation_ground':1,'commercial':0,'cemetery':0,'grave_yard':0}
def seq(l,t=.6):return [round(v*10) for p in l.simplify(t).coords for v in(p[0],-p[1])]
for u in lu:
  if u['class'] in kinds and u['g'].geom_type=='Polygon' and 150<u['g'].area<250000:
    l=u['g'].exterior.intersection(BB.buffer(-3)).difference(roadb).difference(gb).difference(bld)
    for z in getattr(l,'geoms',[l]):
      if z.geom_type=='LineString' and z.length>4:walls.append([kinds[u['class']],seq(z)])
area=[[{'pitch':0,'playground':0,'recreation_ground':0,'park':1,'garden':1,'grass':1,'swimming_pool':2}[u['class']],nm(u),seq(u['g'].exterior)] for u in lu+wat if u['class'] in('pitch','playground','recreation_ground','park','garden','grass','swimming_pool') and u['g'].geom_type=='Polygon' and BB.contains(u['g'])]
pt=lambda c:[[round(q['g'].centroid.x),round(-q['g'].centroid.y)] for q in inf if q['class']==c and BB.contains(q['g'].centroid)]
pl_=[seq(z,.1) for q in inf if q['class']=='power_line' and q['g'].geom_type!='Polygon' for z in getattr(q['g'].intersection(BB),'geoms',[q['g'].intersection(BB)]) if z.length>30]
json.dump(dict(walls=walls,areas=area,pylons=pt('power_tower'),masts=pt('communication_tower'),stops=pt('bus_stop'),gates=pt('gate')+pt('lift_gate'),lines=pl_),open(OUT+'site.json','w'),ensure_ascii=False,separators=(',',':'));print('walls',len(walls),'areas',len(area),'lines',len(pl_))
import os;print(os.path""")
open('prep_v2.py','w').write(s)
