"""core.py: what every generator stands on: the open map cut to one area, the area as it is, and a frame to put parts in.
City metres: X east, Z south, measured from the middle of area 0_0. Local metres: minus the middle of the area. Pack coordinates are local metres times 10."""
import json,os,sys,math,hashlib,numpy as np,shapely,shapely.affinity
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../src')
from grid import P,CX,CY,HX,HZ
RAW=os.environ.get('RAW',H+'/../work/raw/');S=os.environ.get('PACKS',H+'/../work/base/');HAND=H+'/../work/hand/'   # base: packs as they come from branch site-data, never changed; hand: hand-made landmarks
WD=[13,10.5,9.5,8,6,3.6,3.6,3.6,3.6,3.6]
PRIM=['box','cyl','oct','cone','spire','dome','onion','hip','gab','arch','rarch','parch','rpar','disc','pyr','span','hemi','rod','beam']   # same order as lm/build.cjs
COL={'building':['class','subtype','height','num_floors','names','geometry'],'infrastructure':['class','height','names','source_tags','geometry'],'land_use':['class','names','source_tags','geometry'],'place':['basic_category','confidence','names','operating_status','geometry']}
def areas():return sorted(f[:-5] for f in os.listdir(S) if f.endswith('.json'))
def mid(k):c,r=map(int,k.split('_'));return c*2*HX,-r*2*HZ
def h01(*a):return int(hashlib.md5(','.join(f'{v:.1f}' if isinstance(v,float) else str(v) for v in a).encode()).hexdigest()[:8],16)/2**32   # the same place always rolls the same dice
class Raw:
    """the open map of the whole city, once, in city metres; forked workers share it"""
    def __init__(s):
        import pyarrow.parquet as pq
        s.t={}
        for f,c in COL.items():
            t=pq.read_table(RAW+f+'.parquet',columns=c);g=shapely.from_wkb(t.column('geometry').to_numpy(zero_copy_only=False))
            g=shapely.transform(g,lambda a:np.column_stack([(q:=P(a[:,0],a[:,1]))[0]-CX,CY-q[1]]));d={n:t.column(n).to_pylist() for n in c if n!='geometry'};d['g']=g;q=shapely.centroid(g);d['x'],d['z']=shapely.get_x(q),shapely.get_y(q);s.t[f]=d
        f=os.environ.get('FACTS',H+'/../work/facts/')+'objects.raw.json';s.ob=[]          # things seen in street photos; without the file the layers that need them keep their last good version
        if os.path.exists(f):
            r=[q for q in json.load(open(f))['rows'] if 'light' in q[3] or 'pole' in q[3]]
            if r:x,z=P(np.array([q[1] for q in r]),np.array([q[2] for q in r]));s.ob=sorted((q[3],round(float(a-CX),1),round(float(CY-b),1),q[0]) for q,a,b in zip(r,x,z))
    def objects(s,k):
        """[(kind, x, z, number)] seen in street photos in area k"""
        ox,oz=mid(k);return [(n,round(x-ox,1),round(z-oz,1),i) for n,x,z,i in s.ob if abs(x-ox)<=HX and abs(z-oz)<=HZ]
    def cut(s,f,k):
        """things whose middle lies in area k, moved into its metres"""
        d=s.t[f];ox,oz=mid(k);i=np.nonzero((abs(d['x']-ox)<=HX)&(abs(d['z']-oz)<=HZ))[0]
        g=shapely.transform(d['g'][i],lambda a:a-[ox,oz]);o=[]
        for a,b in zip(i,g):
            q={n:v[a] for n,v in d.items() if n not in('g','x','z')};q['name']=(q.get('names') or {}).get('primary') or '';q['g']=shapely.make_valid(b);o.append(q)
        return o
    def over(s,f,k):
        """areas (land use) that reach into k"""
        d=s.t[f];ox,oz=mid(k);b=shapely.box(ox-HX,oz-HZ,ox+HX,oz+HZ);i=np.nonzero(shapely.intersects(d['g'],b))[0]
        return [dict({n:v[a] for n,v in d.items() if n not in('g','x','z')},g=shapely.make_valid(q)) for a,q in zip(i,shapely.transform(d['g'][i],lambda a:a-[ox,oz]))]
poly=lambda c:shapely.make_valid(shapely.Polygon(np.array(c,float).reshape(-1,2)/10)) if len(c)>5 else shapely.Point(9e6,9e6)
def ground(T):
    """the ground as the page draws it, in metres: heights every 40 m (the data has decimetres), smoothed twice, then a B-spline through every third of that"""
    for _ in range(2):
        q=np.pad(T,1,'edge');q=(q[:-2]+2*q[1:-1]+q[2:])/4;T=(q[:,:-2]+2*q[:,1:-1]+q[:,2:])/4
    def up(a):          # along axis 0, three steps to a cell
        n=len(a);i=np.arange((n-1)*3+1);c=i//3;t=(i%3/3)[:,None];w=((1-t)**3/6,(3*t**3-6*t*t+4)/6,(-3*t**3+3*t*t+3*t+1)/6,t**3/6);return sum(w[k]*a[np.clip(c+k-1,0,n-1)] for k in range(4))
    return up(up(T).T).T
class Area:
    def __init__(s,k,raw):
        s.k,s.raw=k,raw;q=json.load(open(f'{S}{k}.json'));s.B=q['buildings.json'];b=q['base.json'];s.base=b
        s.bg=np.array([poly(w[5]) for w in s.B],object);s.ba=shapely.area(s.bg);s.bt=shapely.STRtree(s.bg)
        s.rd=[(shapely.LineString(np.array(r[5],float).reshape(-1,2)/10),(r[7] if len(r)>7 and r[7] else WD[r[2]]*10)/20,r[2]) for r in q['roads.json'] if len(r[5])>3];s.up=[bool(r[6]) for r in q['roads.json'] if len(r[5])>3];s.rg=[a.buffer(w) for a,w,_ in s.rd];s.rt=shapely.STRtree(s.rg)
        s.rails=shapely.STRtree([shapely.LineString(np.array(r[2],float).reshape(-1,2)/10).buffer(2.6) for r in b['rails'] if len(r[2])>3 and not r[3]<0])
        s.wt=shapely.STRtree([poly(w) for w in b['water'] if len(w)>5]);s.pl=shapely.STRtree([poly(c) for _,c in b.get('plat',[])])
        s.sg=[(p[4][0]/10,p[4][1]/10,p[4][3]/10) for p in q['places.json'] if len(p)>4 and isinstance(p[4],list)]+[(p[1]/10,p[2]/10,p[4]/10) for p in q['extra.json']['names']];s.st=shapely.STRtree(shapely.points([v[:2] for v in s.sg])) if s.sg else None          # name boards on fronts
        _,n,m=b['grid'];s.T=ground(np.array(b['terrain'],float).reshape(m,n)/10);f=f'{HAND}{k}.json';s.hand=json.load(open(f)) if os.path.exists(f) else {'hide':[],'g':[]}
        s.hb=[shapely.box(*x[:4]) for x in s.hand['hide']]+[shapely.Point(g[0],g[1]).buffer(18) for g in s.hand['g']];s.ht=shapely.STRtree(s.hb);s.taken=[];s.wl=shapely.STRtree([shapely.LineString(np.array(c,float).reshape(-1,2)/10) for f in('site.json','extra.json') for _,c in q[f].get('walls',[]) if len(c)>3]);s.gates=[(g[0]/10,g[1]/10) for f in('site.json','extra.json') for g in q[f].get('gates',[])];s.plots=[[(c[i]/10,c[i+1]/10) for i in range(0,len(c)-1,2)] for _,_,c,*_ in q['land.json'].get('plots',[])]
    def ter(s,x,z):
        g=s.base['grid'][0]/3;u=min(max((x+HX)/g,0),s.T.shape[1]-1.001);v=min(max((z+HZ)/g,0),s.T.shape[0]-1.001);i,j=int(u),int(v);f,h=u-i,v-j;t=s.T
        return (t[j,i]*(1-f)+t[j,i+1]*f)*(1-h)+(t[j+1,i]*(1-f)+t[j+1,i+1]*f)*h
    def at(s,g,m=.35):
        """the pack building that is this mapped building, or None"""
        b,o=None,m
        for i in s.bt.query(g):
            a=shapely.intersection(s.bg[i],g).area;u=a/(s.ba[i]+g.area-a+1e-9)
            if u>o:b,o=int(i),u
        return b
    def why(s,g,gone=(),slope=2.5,wet=False):
        """what stands in the way of a thing with outline g; None if it is free"""
        if g.bounds[0]<-HX+4 or g.bounds[2]>HX-4 or g.bounds[1]<-HZ+4 or g.bounds[3]>HZ-4:return 'over the edge of the area'
        for t,n in((s.rt,'street'),(s.rails,'railway'),(s.pl,'platform'),(None if wet else s.wt,'water'),(s.ht,'hand-made landmark'),(s.wl if not gone else None,'compound wall')):
            if t is None:continue
            if len(t.query(g,'intersects')):return n
        for i in s.bt.query(g,'intersects'):
            if i not in gone and shapely.intersection(s.bg[i],g).area>.5:return 'another building'
        if any(g.intersects(t) for t in s.taken):return 'another generated thing'
        x=list(g.exterior.coords);c=g.centroid;t0=s.ter(c.x,c.y);d=[s.ter(*p)-t0 for p in x]
        if max(d)-min(d)>slope:return 'steep ground'
    def seat(s,f,g,dig=.15):
        """on a slope: the floor goes up to the highest ground under outline g, the foot down below the lowest"""
        t0=s.ter(f.x,f.z);d=[s.ter(*p)-t0 for p in g.exterior.coords];up=max(0,round(max(d)-dig,2));dn=min(d)-.6
        for p in f.p:
            t=p[2]+p[5]
            if p[2]<=-1.5:p[2]=round(min(p[2],dn),2);p[5]=round(t+up-p[2],2)
            else:p[2]=round(p[2]+up,2)
    def front(s,g):
        """a rectangle's middle, width, depth and turn, with its front (v out of it) to the nearest street"""
        r=shapely.minimum_rotated_rectangle(g);p=np.array(r.exterior.coords)[:4];c=p.mean(0);o=None
        for i in range(4):
            a,b=p[i],p[(i+1)%4];m=(a+b)/2;n=m-c;l=np.hypot(*n)
            if l<.3:return None
            w=np.hypot(*(b-a));i_=s.rt.query_nearest(shapely.Point(*(m+n/l*.5)));d=s.rg[i_[0]].distance(shapely.Point(*m)) if len(i_) else 99
            q=(d+.15*w*(w>2*l*1.6),float(c[0]),float(c[1]),float(w),float(2*l),math.atan2(n[0],n[1]))
            if o is None or q[0]<o[0]-1e-6:o=q
        return o[1:]
class Fr:
    """a frame: u along the front, v out of it, y up from the ground at its middle"""
    def __init__(s,x,z,a):s.x,s.z,s.a,s.p=x,z,a,[]
    def put(s,k,u,y,v,w,h,d,c,r=0):s.p.append([PRIM.index(k),*(round(float(q),2) for q in(u,y,v,w,h,d)),round(float(r),3),c])
def item(kind,src,f,gone=(),name=''):return {'kind':kind,'src':src,'x':round(f.x,2),'z':round(f.z,2),'a':round(f.a,4),'parts':f.p,'gone':list(map(int,gone)),'name':name}
