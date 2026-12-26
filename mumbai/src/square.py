"""Builds the first version of one square from open map data: python3 square.py c,r [first step]
Runs the Malad preparation scripts unchanged except for paths, place and the few Malad-only rules listed in FIX. Output: work/sq/<c>_<r>/"""
import warnings;warnings.filterwarnings('ignore')
import sys,os,re,json,time,shutil,subprocess,numpy as np
from grid import *
H=os.path.dirname(os.path.abspath(__file__));M=H+'/../../malad/src/';RAW=H+'/../work/raw/'
STEPS='cut prep missing bridges rampfix widths despike yard shops rails dense trim pits empty land names finish'.split()
def main(c,r,first):
    X,Y=centre(c,r);D=os.path.abspath(f'{H}/../work/sq/{key(c,r)}')+'/';Q=D+'run/';os.makedirs(Q,exist_ok=True)
    PH=Q.replace('run/','ph/');os.makedirs(PH,exist_ok=True)
    LL=f'cx,cy={X!r},{Y!r}\n';shutil.copy(H+'/../../malad/work/app.html',Q+'app.html')
    FIX={ # file -> [(old,new)], every one must be found
     'prep_v2.py':[("cx,cy=P((LON0+LON1)/2,(LAT0+LAT1)/2);a,b=P(LON0,LAT0);c,d=P(LON1,LAT1);HX,HZ=round((c-a)/2),round((d-b)/2)",f"cx,cy={X!r},{Y!r};HX,HZ={HX},{HZ}"),
        ("sx0,sy0=P(72.80,19.155);sx1,sy1=P(72.885,19.215);sx0-=cx;sy1-=cy",f"sx0,sy1={-HX-100},{HZ+100}"),
        ("idx=rng.choice(p.size,58000,replace=False,","NT=min(58000,int((~occ).sum()/25),int((p>.02).sum()*.6));idx=rng.choice(p.size,NT,replace=False,"),
        ("st=[[r['class'],nm(r),round(r['g'].centroid.x)","st=[[r['class'],nm(r),round(r['g'].centroid.x)")],
     'missing.py':[("cx,cy=P((72.8055+72.8785)/2,(19.1675+19.2055)/2)",LL.strip()),("if q.distance(Point(-752,1511))<14:return","if 0:return")],
     'widths.py':[("KEEP=set(range(9376,9386))","KEEP=set()"),("if i in(9121,9122)","if 0"),("last=max(KEEP);","last=-1;")],
     'dense.py':[("cx,cy=P((72.8055+72.8785)/2,(19.1675+19.2055)/2)",LL.strip()),("i>9385 and","")],
     'trim.py':[("9376<=i<=9385 or","")],
     'shops.py':[("cx,cy=P((72.8055+72.8785)/2,(19.1675+19.2055)/2)",LL.strip()),("or 9376<=i<=9385",""),("LKZ=Polygon([(-900,-1100),(-440,-1100),(-440,1420),(-900,1420)])","LKZ=Point(9e6,9e6).buffer(1)")],
     'land.py':[("from ll import P,cx,cy","from pyproj import Transformer;P=Transformer.from_crs(4326,32643,always_xy=True).transform;"+LL.strip())],
     'names.py':[("(1040,1465,-420,-130),(-930,-560,-420,300),(-930,-560,1330,1640),(1840,2032,1352,1500)","")],
     'bridges.py':[(r"app=open('app.html').read();m=re.search(r'TH=base\.terrain[^;]*;',app).group(0);i=app.index('ter=');",'')],'rampfix.py':[],'despike.py':[],'rails.py':[],'pits.py':[],'empty.py':[]}
    def src(f):
        t=open(M+f).read()
        for a,b in FIX[f]:
            if a not in t:raise SystemExit(f+': rule not found: '+a[:60])
            t=t.replace(a,b)
        if f=='shops.py':t=re.sub(r"(?m)^MALL=.*$","MALL=Point(9e6,9e6).buffer(1)",t)
        return t.replace('/home/user/agent-poc-project/malad/',D).replace('../ph/',PH).replace("D='../'",f"D='{D}'").replace("open('base.json'",f"open('{D}base.json'")
    def run(f,*a):
        open(Q+f,'w').write(src(f));t=time.time()
        p=subprocess.run([sys.executable,'-W','ignore',f,*a],cwd=Q,capture_output=True,text=True);o=(p.stdout.strip().split('\n') or [''])
        print(f'{f} {time.time()-t:.0f}s',' | '.join(x[:170] for x in (o[-2:] if f!='prep_v2.py' else o[-6:-1])),flush=True)
        open(Q+f+'.log','w').write(p.stdout+p.stderr)
        if p.returncode:print(p.stderr[-1500:]);raise SystemExit(f'{key(c,r)} failed at {f}')
    def cut():
        import pyarrow.dataset as ds,pyarrow.compute as pc,pyarrow.parquet as pq,rasterio
        from rasterio.windows import from_bounds
        a=INV([X-HX-400,X+HX+400,X-HX-400,X+HX+400],[Y-HZ-400,Y-HZ-400,Y+HZ+400,Y+HZ+400]);w,e,s,n=min(a[0]),max(a[0]),min(a[1]),max(a[1])
        f=(pc.field('bbox','xmin')<e)&(pc.field('bbox','xmax')>w)&(pc.field('bbox','ymin')<n)&(pc.field('bbox','ymax')>s)
        for t in('segment','water','land_use','infrastructure','place','building','land'):
            T=ds.dataset(RAW+t+'.parquet').to_table(filter=f);pq.write_table(T,Q+t+'.parquet');print(t,T.num_rows,end=' ')
        d=dict(np.load(RAW+'dem.npz'));np.savez(Q+'dem.npz',**d)
        from PIL import Image
        with rasterio.open(os.environ.get('SAT',RAW+'sat.tif')) as d:
            A=d.read(window=from_bounds(X-HX-100,Y-HZ-100,X+HX+100,Y+HZ+100,d.transform),out_shape=(3,(2*HZ+200)//5,(2*HX+200)//5),resampling=rasterio.enums.Resampling.cubic,boundless=True)
        A=A.astype('f4');tone=RAW+'tone.json'
        if os.path.exists(tone):
            for i,(k,b) in enumerate(json.load(open(tone))):A[i]=A[i]*k+b
        Image.fromarray(np.moveaxis(A.clip(0,255).astype('u1'),0,2)).save(Q+'sat.png')
        z=np.load(RAW+f'h_{key(c,r)}.npz');h=z['h'].astype('f4')/10;p=z['p'].astype('f4')/100;x0,y1=X-HX-30,Y+HZ+30
        np.save(Q+'h1.npy',np.stack([h,p]));np.save(Q+'h1_o.npy',np.array([x0,y1]))
        g=lambda a:a[:a.shape[0]//2*2,:a.shape[1]//2*2].reshape(a.shape[0]//2,2,a.shape[1]//2,2)
        h2=g(h).max((1,3));p2=g(p).mean((1,3));np.save(Q+'hgt.npy',np.stack([h2,h2,p2]));np.save(Q+'hgt_o.npy',np.array([x0,y1]));print()
    def yard():
        # nothing but platforms stands between the tracks of a railway yard or station
        from shapely.geometry import LineString,Polygon;from shapely.ops import unary_union;import shapely
        b=json.load(open(D+'base.json'));f=PH+'buildings_clip.json';B=json.load(open(f));pt=lambda c:[(c[i]/10,c[i+1]/10) for i in range(0,len(c)-1,2)]
        R=[LineString(pt(q[2])) for q in b['rails'] if q[0] not in('subway','monorail','tram') and len(q[2])>3 and not q[3]>0]
        if not R:return
        import pyarrow.parquet as pq;from shapely import wkb;from shapely.ops import transform
        loc=lambda g:transform(lambda x,y,z=None:(lambda q:(np.asarray(q[0])-X,Y-np.asarray(q[1])))(P(x,y)),wkb.loads(g))
        U=unary_union(R);PF=[z.buffer(1) for q in pq.read_table(Q+'infrastructure.parquet',columns=['class','geometry']).to_pylist() if q['class']=='platform' for z in [loc(q['geometry'])] if z.geom_type!='Point' and z.distance(U)<7]
        Z=unary_union([U.buffer(10).buffer(-7.2)]+PF);shapely.prepare(Z);K=[];n=0
        for x in B:
            g=Polygon(pt(x[5])).buffer(0) if len(x[5])>5 else None
            if g is not None and Z.intersects(g) and Z.intersection(g).area>.3*g.area:n+=1
            else:K.append(x)
        json.dump(K,open(f,'w'),ensure_ascii=False,separators=(',',':'));print('buildings out of the rail yards',n)
    def prep():
        run('prep_v2.py')
        for f in('buildings.json','trees.json'):shutil.copy(D+f,PH+f)
    def finish():
        # railway stations as mapped: platforms, foot bridges (all over the square), stairs, station buildings
        import pyarrow.parquet as pq,shapely,math;from shapely import wkb,STRtree;from shapely.ops import transform
        from shapely.geometry import LineString,Point,box
        loc=lambda g:transform(lambda x,y,z=None:(lambda q:(np.asarray(q[0])-X,Y-np.asarray(q[1])))(P(x,y)),wkb.loads(g));BB=box(-HX,-HZ,HX,HZ);co=lambda c:[round(float(v)*10) for p in c for v in p[:2]]
        b=json.load(open(D+'base.json'));S=[];ln=lambda c:LineString([(c[i]/10,c[i+1]/10) for i in range(0,len(c)-1,2)])
        heavy=[ln(q[2]) for q in b['rails'] if q[0] not in('subway','monorail','tram','light_rail') and len(q[2])>3];RT=STRtree(heavy) if heavy else None
        rail=lambda g,d:RT is not None and len(RT.query(g,'dwithin',d))>0
        I=pq.read_table(Q+'infrastructure.parquet',columns=['class','names','geometry']).to_pylist();PF=[]
        for q in I:
            if q['class'] in('railway_station','railway_halt') and q['names'] and q['names'].get('primary'):
                ce=loc(q['geometry']).centroid;cm=dict(q['names'].get('common') or []);n=re.sub(r'( railway station| station)?( \((western|central|harbour) line\))?$','',cm.get('en') or q['names']['primary'],flags=re.I)
                if BB.contains(ce) and rail(ce,60) and not any(math.dist((ce.x,ce.y),s[2:4])<250 for s in S):S.append([n,cm.get('mr') or cm.get('hi') or '',round(ce.x),round(ce.y),cm.get('hi') or ''])
            if q['class']=='platform':
                g=loc(q['geometry'])
                for z in getattr(g,'geoms',[g]):
                    if z.geom_type=='LineString':z=z.buffer(2.6,cap_style=2)
                    if z.geom_type=='Polygon' and z.area>250 and BB.contains(z.centroid) and rail(z,7):PF.append(z.buffer(0).simplify(.4))
        PO=[]
        for z in PF:
            if z.geom_type!='Polygon':continue
            k=min(range(len(S)),key=lambda i:math.dist((z.centroid.x,z.centroid.y),S[i][2:4])) if S else -1
            if k>=0 and z.distance(Point(S[k][2:4]))<330:PO.append([k,co(list(z.exterior.segmentize(9).coords)[:-1])])
        sg=[q for q in pq.read_table(Q+'segment.parquet',columns=['subtype','class','level_rules','geometry']).to_pylist() if q['subtype']=='road' and q['class'] in('footway','steps','path','pedestrian')]
        up=[];st=[]
        for q in sg:
            g=loc(q['geometry'])
            if g.geom_type!='LineString' or g.length<2 or not BB.contains(g.centroid):continue
            if q['class']=='steps':st.append(g)
            elif max([l['value'] or 0 for l in q['level_rules'] or []] or [0])>0:up.append(g)
        U=STRtree(up) if up else None;SP=[]
        for g in st:
            if U is None:continue
            e=[Point(g.coords[0]),Point(g.coords[-1])];d=[min([up[i].distance(p) for i in U.query(p.buffer(9))] or [99]) for p in e]
            if min(d)>8 or g.length>45:continue
            SP.append(co(g.coords if d[0]<=d[1] else list(g.coords)[::-1]))            # top first
        neg={tuple(q[2][:4]) for q in b['rails'] if q[3]<0};b['rails2']=[q for q in b['rails2'] if tuple(q[2][:4]) not in neg];b['rails']=[q for q in b['rails'] if not q[3]<0]   # tunnels
        b['lab']=[]
        for q in pq.read_table(os.path.dirname(os.path.abspath(__file__))+'/../work/raw/division_area.parquet',columns=['subtype','names','geometry']).to_pylist():
            n=(q['names'] or {}).get('primary') or '';n=dict((q['names'] or {}).get('common') or []).get('en') or n
            if q['subtype'] in('neighborhood','microhood','locality') and n and n.isascii() and not re.search(r'Ward|Zone|Sector|Navi Mumbai|^Mumbai$',n):
                e=loc(q['geometry']).representative_point()
                if BB.contains(e):b['lab'].append([n,round(e.x),round(e.y)])
        b['rst']=S;b['plat']=PO;b['fob']=[[co(g.simplify(.3).coords),int(rail(g,3))] for g in up];b['stp']=SP
        BL=pq.read_table(Q+'building.parquet',columns=['class','geometry']).to_pylist();b['sbl']=[[round(e.x),round(e.y)] for q in BL if q['class']=='train_station' for e in [loc(q['geometry']).centroid] if BB.contains(e)]
        json.dump(b,open(D+'base.json','w'),ensure_ascii=False,separators=(',',':'))
        R=json.load(open(D+'roads.json'));K=[];n=0
        for w in R:
            if w[2]==7 and U is not None and len(w[5])>3:
                m=ln(w[5]).interpolate(.5,normalized=True)
                if len(U.query(m,'dwithin',.8)):n+=1;continue
            K.append(w)
        open(D+'roads.json','w').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in K)+'\n]')
        print('stations',[s[0] for s in S],'platforms',len(PO),'foot bridges',len(up),'stairs',len(SP),'paths lifted off the ground',n)
        json.dump({"b":{},"s":[],"x":[]},open(D+'match.json','w'),separators=(',',':'));open(D+'boards.json','w').write('{"p":0,"b":[]}');open(D+'survey.json','w').write('{}')
        json.dump({'c':c,'r':r,'x':c*2*HX,'z':-r*2*HZ},open(D+'square.json','w'))
        print({f:os.path.getsize(D+f)//1024 for f in sorted(os.listdir(D)) if os.path.isfile(D+f)})
    for s in STEPS[STEPS.index(first):]:
        t=time.time()
        if s in('cut','prep','yard','finish'):{'cut':cut,'prep':prep,'yard':yard,'finish':finish}[s]()
        else:run(s+'.py',*(['--write'] if s in('missing','bridges','shops','pits') else []))
if __name__=='__main__':
    a=sys.argv[1].split(',');t=time.time();main(int(a[0]),int(a[1]),sys.argv[2] if len(sys.argv)>2 else 'cut');print('square',sys.argv[1],'done in',round(time.time()-t),'s')
