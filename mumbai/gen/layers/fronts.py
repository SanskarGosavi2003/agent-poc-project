"""fronts: a recipe for the front of every single building, worked out from its own data: floor height, bay width, how many balconies, how wide its windows. Nothing is picked from a set of ready-made houses.
Known first (mapped number of floors), then measured (height, length of its sides), then its kind; blocks of the same size on one mapped plot were built from one drawing and share it, as in life.
look: {building number: [floor height, bay width, balcony share, half window width, where the floors come from]}. The loop: check.looks judges, FIX changes what it named, at most three times; what still fails keeps the old front."""
import math,numpy as np,shapely
from core import h01
import check
def floors(h,k,cls,mapped,roll):
    """how many floors a height is: the mapped number if it can be true, else the likeliest for this kind"""
    if mapped and 2.4<=h/mapped<=4.6:return int(mapped),'map'
    f={0:2.75,1:3.0,2:3.0,3:3.7,5:2.95}[k]+(roll-.5)*.36
    if cls in('office','commercial','retail','hotel','hospital'):f+=.45
    return max(1,round(h/f)),'height'
def bay(L,k,area,roll):
    """a bay that divides the building's own long side into whole rooms"""
    w={0:2.5,1:3.0,2:3.3,3:1.7,5:2.8}[k]+{0:.5,1:1.1,2:.9,3:.8,5:.8}[k]*(roll-.35);w+=min(.5,max(0,(area-250)/2500))*(k in(1,2));return L/max(1,round(L/w))
FIX={'floor':lambda r,h:r.update(n=max(1,r['n']+(1 if h/r['n']>4.6 else -1))),'bay':lambda r,h:r.update(w=min(6.4,max(1.6,r['w']))),'balcony':lambda r,h:r.update(b=min(.75,max(0,r['b']))),'window':lambda r,h:r.update(q=min(.36,max(.14,r['q'])))}
def make(A):
    look,skip,n,B=[None]*len(A.B),{},0,A.B
    def no(r):skip[r]=skip.get(r,0)+1
    info={}
    for q in A.raw.cut('building',A.k):
        if q.get('num_floors') or q.get('class'):
            i=A.at(q['g'])
            if i is not None:info[i]=(q.get('num_floors'),q.get('class'))
    cen=shapely.centroid(A.bg);plot={}
    for j,q in enumerate(sorted((q for q in A.raw.cut('land_use',A.k) if q['class']=='residential' and q['g'].area<9e4),key=lambda q:-q['g'].area)):
        for i in A.bt.query(q['g'],'intersects'):
            if q['g'].contains(cen[i]):plot[int(i)]=j
    twin={};R={}
    for i,b in enumerate(B):
        k,h=b[0],b[1]/10
        if k in(4,6) or A.ba[i]<4 or len(b[5])<6:continue
        n+=1;c=np.array(b[5],float).reshape(-1,2)/10;d=np.hypot(*(np.roll(c,-1,0)-c).T);L=float(d.max());a=float(A.ba[i]);x,z=float(cen[i].x),float(cen[i].y);key=(round(x),round(z),round(a));m,cls=info.get(i,(None,None))
        if i in plot and k in(1,2):key=(plot[i],round(a/40),round(L/3),k)         # same plot, same size: same drawing
        r=lambda s:h01(*key,s);hh=h+.2+(0 if k==0 else .9)                          # the page paints up to the top of the parapet
        nf,src=floors(h,k,cls,m,r(1))
        if src=='map' and i in plot:twin.setdefault(key,nf)
        elif key in twin and 2.4<=h/twin[key]<=4.6:nf,src=twin[key],'twin'
        bal={0:0,1:.12+.5*r(3),2:.33,3:0,5:0}[k]
        if k==1 and h<7:bal*=.5
        R[i]={'n':nf,'w':bay(L,k,a,r(2)),'b':bal,'q':.17+.17*r(4)-(.03 if k==0 else 0),'src':src,'h':h,'hh':hh,'shop':bool(len(b)>6 and b[6])}
    left=set(R);tries=[]
    for t in range(4):
        bad=check.looks({i:row(R[i]) for i in left},B);tries.append(len(bad))
        if not bad or t==3:break
        for i,what in bad.items():FIX[what](R[i],R[i]['h'])
        left=set(bad)
    for i in(bad or {}):R.pop(i);no('no recipe passed after three tries')
    return {'set':{},'items':[],'skip':skip,'src':n,'look':{str(i):row(r) for i,r in sorted(R.items())},'tries':tries,'from':{s:sum(r['src']==s for r in R.values()) for s in('map','twin','height')}}
def row(r):return [round(r['hh']/r['n'],2),0 if r['shop'] else round(r['w'],2),round(r['b'],2),round(r['q'],3),r['src'],r['n']]        # shop boards were fitted to the old bays: those buildings keep them
