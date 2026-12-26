"""see.py : match streets to street views. Run from malad/work/ref with ../venv/bin/python see.py ...

  road "Road name"                 every building along the road in order: number, side, where it is, edge facing the road, its length, height now, names from the map
  look tag b123 x,z ...            up to 4 street views at once (b123 = the middle of building 123's front). Saves see/<tag>_<name>.png with a ruler laid over it:
                                   top row building:edge, ticks every metre along that edge (longer every 5, numbered), dashed lines every 3 m of height
  cmp tag road.json name ...       our own page from the same spots with road.json applied, beside the street view -> see/<tag>_cmp.png
  at b123 px [metres]              x,z of the thing at pixel column px (0..1200) of that look picture, that far from the camera (default: the wall behind it)
  far tag x,z X,Z ...              our page only, looking from x,z to X,Z at eye height (pairs) with every road file applied -> see/<tag>_far.png

Set ROAD="Road name" in the environment so that corner buildings are looked at from that road.
Street views are reference only: they stay in this folder, never go in the page or the repo. One request at a time for everybody; if the map service
says it is throttled everything stops until a person says otherwise. The ruler assumes the camera stands on the road's centre line, so it can be
0-3 m out sideways: line it up with a corner or gap you can see and shift what you read by the same amount."""
import sys,json,os,subprocess,fcntl,time,re
from math import hypot,atan2,degrees,cos,sin
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H if os.path.exists(H+'/geo.py') else H+'/../work/ref');sys.path.insert(0,os.getcwd());os.makedirs('see',exist_ok=True)
from PIL import Image,ImageDraw,ImageFont
from geo import ll
BL=json.load(open('../../buildings.json'));RD=json.load(open('../../roads.json'));ROAD=os.environ.get('ROAD');F=721;CAM=2.5
CELL={}
def edges(i):
    c=BL[i][5];m=len(c)//2
    for e in range(m):
        j=(e+1)%m;yield e,c[2*e]/10,c[2*e+1]/10,c[2*j]/10,c[2*j+1]/10
def near(x,z,r=60):
    if not CELL:
        for i,b in enumerate(BL):CELL.setdefault((b[5][0]//500,b[5][1]//500),[]).append(i)
    q=int(r//50)+2;X,Z=int(x*10)//500,int(z*10)//500;return [i for a in range(-q,q+1) for b in range(-q,q+1) for i in CELL.get((X+a,Z+b),[])]
def onroad(x,z,name=None):
    best=(1e9,)
    for k,r in enumerate(RD):
        if r[2]>6 or name and r[4]!=name:continue
        c=r[5]
        if abs(c[0]/10-x)>900 or abs(c[1]/10-z)>900:continue
        for i in range(0,len(c)-2,2):
            a,b,A,B=c[i]/10,c[i+1]/10,c[i+2]/10,c[i+3]/10;X,Z=A-a,B-b;t=max(0,min(1,((x-a)*X+(z-b)*Z)/(X*X+Z*Z or 1)));px,pz=a+X*t,b+Z*t;d=hypot(px-x,pz-z)
            if d<best[0]:best=(d,px,pz,X,Z,k,r[7]/10)
    return best
def front(i,name=None):
    # the edge that looks at the nearest road
    b=None
    for e,x,z,X,Z in edges(i):
        l=hypot(X-x,Z-z)
        if l<1.5:continue
        mx,mz=(x+X)/2,(z+Z)/2;d,px,pz,*_=onroad(mx,mz,name);nx,nz=-(Z-z)/l,(X-x)/l;f=((px-mx)*nx+(pz-mz)*nz)/(d or 1)
        s=d-f*4-min(l,12)*.25
        if f>.3 and (b is None or s<b[0]):b=(s,e,mx,mz,l,d)
    return b
def spot(a):
    if a[0]=='b':
        f=front(int(a[1:]),ROAD)
        if not f:sys.exit(f'{a}: no side faces a road')
        return a,f[2],f[3]
    x,z=map(float,a.split(','));return f'{x:.0f}_{z:.0f}',x,z
def camera(x,z):
    d,px,pz,*_=onroad(x,z,ROAD);return px,pz
def rule(im,x,z):
    cx,cz=camera(x,z);l=hypot(x-cx,z-cz) or 1;fx,fz=(x-cx)/l,(z-cz)/l;rx,rz=-fz,fx
    E=[(i,)+e for i in near(cx,cz) for e in edges(i)];d=ImageDraw.Draw(im);W=im.width;f=ImageFont.load_default(15);T={}
    def ray(px):
        t=(px-600)/F;dx,dz=fx+rx*t,fz+rz*t;b=(70,)
        for i,e,a,q,A,B in E:
            X,Z=A-a,B-q;D=dx*Z-dz*X
            if D>=-1e-9 and D<=1e-9:continue
            s=((a-cx)*Z-(q-cz)*X)/D;u=((a-cx)*dz-(q-cz)*dx)/D
            if .5<s<b[0] and 0<=u<=1:b=(s,i,e,u*hypot(X,Z),hypot(X,Z))
        return b
    prev=None;runs=[]
    for px in range(0,1200,4):
        r=ray(px)
        if len(r)<2:prev=None;continue
        k=r[1:3]
        if k!=prev:runs.append([k,px,px,r[4]]);prev=k;last=None
        runs[-1][2]=px;m=int(r[3])
        if last is not None and m!=last:
            v=max(m,last);h=22 if v%5==0 else 10;d.line([px,26,px,26+h],fill='yellow',width=2)
            if v%5==0:d.text((px+3,34),str(v),fill='yellow',font=f,stroke_width=2,stroke_fill='black')
            for q in range(0,16,3):
                y=350-(q-CAM)*F/r[0]
                if 50<y<690:d.line([px-5,y,px+5,y],fill='#ff40ff',width=2)
        last=m
    d.rectangle([0,0,W,25],fill='black')
    for n,(k,a,b,L) in enumerate(runs):
        if b-a<24:continue
        c=['#7fe0ff','#ffd07f'][n%2];d.rectangle([a,22,b,25],fill=c);d.text((a+3,3),f'{k[0]}:{k[1]} ({L:.0f}m)' if b-a>110 else str(k[0]),fill=c,font=f)
    for q in range(0,16,3):
        r=ray(600)
        if len(r)>1:
            y=350-(q-CAM)*F/r[0]
            if 50<y<690:d.text((604,y-8),f'{q}m',fill='#ff40ff',font=f,stroke_width=2,stroke_fill='black')
    return im
def fetch(S):
    if os.path.exists('STOP'):sys.exit('The map service asked us to stop. No more street views; work from the ones already in see/.')
    S=[s for s in S if not os.path.exists(f'see/raw_{s[0]}.jpg')]
    def aim(x,z):
        # at most 8 m off the centre line: further out no picture is found
        cx,cz=camera(x,z);l=hypot(x-cx,z-cz) or 1;k=min(1,8/l);return cx+(x-cx)*k,cz+(z-cz)*k
    if not S:return
    with open('.lock','w') as L:
        fcntl.flock(L,fcntl.LOCK_EX)
        r=subprocess.run(['./mk','see','look']+['%.6f,%.6f,raw_%s'%(*ll(*aim(x,z)),n) for n,x,z in S],capture_output=True,text=True).stdout
        with open('see/log.txt','a') as g:g.write(r)
        if 'THROTTLED' in r:open('STOP','w').write(time.ctime());sys.exit('THROTTLED: stopped for everybody')
        for l in r.split('\n'):
            if 'none' in l or 'error' in l:print(l)
        time.sleep(3)
def view(n,x,z):
    cx,cz=camera(x,z);return f'{n}:{cx:.1f},2.5,{cz:.1f},{x:.1f},2.5,{z:.1f},51.8'
def render(V,match,out):
    # two pages at a time over all helpers
    import random
    while 1:
        for k in(0,1):
            L=open(f'.r{k}','w')
            try:fcntl.flock(L,fcntl.LOCK_EX|fcntl.LOCK_NB);break
            except OSError:L.close();L=None
        if L:break
        time.sleep(1+random.random())
    r=subprocess.run(['node','facecmp.js']+V,cwd='..',capture_output=True,text=True,env={**os.environ,'NODE_PATH':'node_modules','MATCH':os.path.abspath(match),'PRE':out},timeout=170);print((r.stdout+r.stderr)[:600],end='');L.close()
if __name__=='__main__':
    c=sys.argv[1] if len(sys.argv)>1 else ''
    if c=='road':
        name=sys.argv[2];P=json.load(open('../../places.json'));X=json.load(open('../../extra.json'));S=[r for r in RD if r[4]==name];seen={}
        if not S:sys.exit('no road called '+name)
        pts=[(r[5][i]/10,r[5][i+1]/10) for r in S for i in range(0,len(r[5]),2)]
        # carriageways joined end to end, so buildings can be listed by distance along the road
        W=[(k,[(q[5][i]/10,q[5][i+1]/10) for i in range(0,len(q[5]),2)]) for k,q in enumerate(RD) if q[4]==name];AT={};base=0
        while W:
            ends=[p for _,c in W for p in(c[0],c[-1])];free=[p for p in ends if sum(hypot(p[0]-q[0],p[1]-q[1])<1 for q in ends)==1] or ends;p=min(free)
            while 1:
                n=next((w for w in W if min(hypot(w[1][0][0]-p[0],w[1][0][1]-p[1]),hypot(w[1][-1][0]-p[0],w[1][-1][1]-p[1]))<1),None)
                if not n:break
                W.remove(n);c=n[1]
                if hypot(c[-1][0]-p[0],c[-1][1]-p[1])<1:c=c[::-1]
                L=0;Q=[]
                for a,b in zip(c,c[1:]):Q.append((a,b,base+L));L+=hypot(b[0]-a[0],b[1]-a[1])
                AT[n[0]]=Q;base+=L;p=c[-1]
            base+=50
        def along(k,x,z):
            b=(1e9,0)
            for a,c,o in AT[k]:
                X,Z=c[0]-a[0],c[1]-a[1];l=hypot(X,Z) or 1;t=max(0,min(1,((x-a[0])*X+(z-a[1])*Z)/l/l));b=min(b,(hypot(a[0]+X*t-x,a[1]+Z*t-z),o+t*l))
            return b[1]
        cand=set()
        for x,z in pts:cand|=set(near(x,z,70))
        for r in S:
            for i in range(0,len(r[5])-2,2):
                a=r[5]
                for t in(.25,.5,.75):cand|=set(near((a[i]+(a[i+2]-a[i])*t)/10,(a[i+1]+(a[i+3]-a[i+1])*t)/10,40))
        for i in cand:
            f=front(i,name)
            if not f or f[5]>32:continue
            d,px,pz,X_,Z_,k_,*_=onroad(f[2],f[3],name);side=('N' if f[3]<pz else 'S') if abs(f[3]-pz)>abs(f[2]-px) else ('W' if f[2]<px else 'E')
            c0=BL[i][5];bx=(min(c0[0::2])/10-2,max(c0[0::2])/10+2,min(c0[1::2])/10-2,max(c0[1::2])/10+2)
            nm=[p[0] for p in P if bx[0]<p[2]/10<bx[1] and bx[2]<p[3]/10<bx[3]][:4] if isinstance(P[0][2],(int,float)) else []
            seen[i]=(along(k_,px,pz),side,i,f,nm,px,pz)
        print('along side (road point) building type height front-edge(length) from-centre  name / listed inside')
        for q in sorted(seen.values()):
            i,f=q[2],q[3];print(f'{q[0]:6.0f} {q[1]} ({q[5]:.0f},{q[6]:.0f}) b{i} t{BL[i][0]} h{BL[i][1]/10:.0f} e{f[1]}({f[4]:.0f}m) {f[5]:.0f}m  {BL[i][4]} {"; ".join(q[4])}')
    elif c=='look':
        S=[spot(a) for a in sys.argv[3:7]];fetch(S)
        for n,x,z in S:
            p=f'see/raw_{n}.jpg'
            if os.path.exists(p):o=f'see/{sys.argv[2]}_{n}.png';rule(Image.open(p).convert('RGB'),x,z).save(o);print(os.path.abspath(o),view(n,x,z))
    elif c=='at':
        n,x,z=spot(sys.argv[2]);px=float(sys.argv[3]);cx,cz=camera(x,z);l=hypot(x-cx,z-cz);fx,fz=(x-cx)/l,(z-cz)/l;t=(px-600)/F;D=float(sys.argv[4]) if len(sys.argv)>4 else l
        print(f'{cx+(fx-fz*t)*D:.1f},{cz+(fz+fx*t)*D:.1f}   (camera {cx:.1f},{cz:.1f}; metres are straight ahead, not along the ray)')
    elif c=='cmp':
        t,f=sys.argv[2:4];S=[spot(a) for a in sys.argv[4:]];m=f'see/{t}_match.json';r=subprocess.run([sys.executable,'../../src/match.py',os.path.abspath(m),f],capture_output=True,text=True);print(r.stdout+r.stderr[-600:],end='')
        if not os.path.exists(m):sys.exit(1)
        render([view(*s) for s in S],m,t+'_');o=Image.new('RGB',(1600,467*len(S)))
        for k,(n,x,z) in enumerate(S):
            p=f'see/raw_{n}.jpg'
            if os.path.exists(p):o.paste(Image.open(p).convert('RGB').resize((800,467)),(0,467*k))
            o.paste(Image.open(f'../m_{t}_{n}.png').convert('RGB').resize((800,467)),(800,467*k))
        o.save(f'see/{t}_cmp.png');print(os.path.abspath(f'see/{t}_cmp.png'))
    elif c=='far':
        t=sys.argv[2];A=[tuple(map(float,a.split(','))) for a in sys.argv[3:]];m=f'see/{t}_match.json';subprocess.run([sys.executable,'../../src/match.py',os.path.abspath(m)],capture_output=True)
        V=[f'f{k}:{a[0]},1.7,{a[1]},{b[0]},3.2,{b[1]},62'+(','+os.environ['HOUR'] if 'HOUR' in os.environ else '') for k,(a,b) in enumerate(zip(A[::2],A[1::2]))];render(V,m,t+'_');o=Image.new('RGB',(1600,467*((len(V)+1)//2)))
        for k in range(len(V)):o.paste(Image.open(f'../m_{t}_f{k}.png').convert('RGB').resize((800,467)),(k%2*800,k//2*467))
        o.save(f'see/{t}_far.png');print(os.path.abspath(f'see/{t}_far.png'))
    else:print(__doc__)
