"""use: what a building really is. Large low buildings were all drawn as factory sheds and small ones all as huts; the map often says otherwise. Changes a building only where the map gives a reason.
kinds: 0 hut, 1 block of flats or institution, 2 tower, 3 office or mall, 4 shed, 5 low row with shops, 6 place of worship"""
import shapely
SHED={'industrial','warehouse','shed','hangar','storage_tank','greenhouse','garage','garages','service','roof','farm','farm_auxiliary','barn','train_station','transportation'}
HOME={'apartments','residential','house','detached','terrace','bungalow','dormitory','semidetached_house'}
INST={'school','college','university','hospital','civic','public','government','library','kindergarten','hotel','military','post_office','fire_station','medical','education'}
SHOP={'commercial','office','retail','supermarket'}
FAITH={'mosque','temple','church','religious','chapel','cathedral','shrine','synagogue','monastery'}
LAND={'residential':'home','school':'inst','college':'inst','university':'inst','education':'inst','hospital':'inst','military':'inst','industrial':'shed','works':'shed','railway':'shed','garages':'shed','commercial':'shop','retail':'shop'}
def group(c,s):
    if c in FAITH or s=='religious':return 'faith'
    if c in SHED or s in('industrial','transportation','agricultural'):return 'shed'
    if c in HOME or s=='residential':return 'home'
    if c in INST or s in('education','medical','civic'):return 'inst'
    if c in SHOP or s=='commercial':return 'shop'
def want(g,kind,h,ar):
    """the kind a building of this use, height and size is drawn as; None: leave it"""
    if g=='shed':return 4 if h<14 and ar>120 and kind!=6 else None
    if g=='faith':return 6 if ar<2500 else None
    if g=='home':return 1 if kind==4 else 5 if kind==0 and h>=5 else None
    if g=='inst':return 1 if kind in(4,0,5) and (ar>170 or h>7) else None
    if g=='shop':return (3 if h>12 else 5) if kind==4 or kind==0 and ar>90 else None
def make(A):
    B,out,skip,src={},{},{},0;LU=[(q['g'],LAND[q['class']]) for q in A.raw.over('land_use',A.k) if q['class'] in LAND and q['g'].area<3e6];LT=shapely.STRtree([q[0] for q in LU])
    for q in A.raw.cut('building',A.k):
        g=group(q['class'],q['subtype']);hh=q['height'] or (q['num_floors']*3.1 if (q['num_floors'] or 0)>1 else 0)
        if not g and not hh:continue
        src+=1;i=A.at(q['g'])
        if i is None:skip['not in the area\'s data, or cut in parts']=skip.get('not in the area\'s data, or cut in parts',0)+1;continue
        B[i]=(g,hh)
    for i,w in enumerate(A.B):
        g,hh=B.get(i,(None,0));k,h=w[0],w[1]/10
        if A.ba[i]>5 and len(A.ht.query(shapely.centroid(A.bg[i]),'intersects')):continue   # under a hand-made landmark
        if g is None and k==4 and A.ba[i]>5:
            c=shapely.point_on_surface(A.bg[i]);L=[LU[j] for j in LT.query(c,'within')]
            if L:g=min(L,key=lambda q:q[0].area)[1]
        n=want(g,k,h,A.ba[i]) if g else None;H=None
        if hh and 3<=hh<=300 and abs(hh-h)>max(2.5,.25*h) and not(hh>1.8*max(h,9) and hh<60) and not(hh<.45*h):H=round(hh*10)   # the map against the satellite height: a wild difference is a slip of one of them
        if n==k:n=None
        if n is not None or H:out[i]=[k if n is None else n,H or w[1]]
    return {'set':out,'items':[],'skip':skip,'src':src}
