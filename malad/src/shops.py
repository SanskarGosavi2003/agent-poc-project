# real shopfronts only: every board is a listed business with a trustworthy position, one per façade bay.
# writes places.json p[4]=[x,z,angle,width,y,upper] and buildings.json b[6]=[edge,bay,kind,...]
import json,math,re,sys,collections as C
import numpy as np,pyarrow.parquet as pq
from shapely import wkb,STRtree,box,Point,Polygon,LineString
from shapely.ops import nearest_points
from pyproj import Transformer
O='/home/user/agent-poc-project/malad/';P=Transformer.from_crs(4326,32643,always_xy=True).transform
cx,cy=P((72.8055+72.8785)/2,(19.1675+19.2055)/2)
B=json.load(open(O+'buildings.json'));B=json.load(open('../ph/buildings_clip.json'));R=json.load(open(O+'roads.json'));B=[b[:6] for b in B]
if '--orig' in sys.argv:pass
geo=[Polygon([(b[5][i]/10,b[5][i+1]/10) for i in range(0,len(b[5]),2)]) if len(b[5])>5 else Point(0,9e5) for b in B];bt=STRtree(geo)
rl=[(LineString([(r[5][i]/10,r[5][i+1]/10) for i in range(0,len(r[5]),2)]),r[2]) for r in R if r[2]<7 and not r[6]];rt=STRtree([a for a,_ in rl])
MALL=Point(-700,1490).buffer(105).union(Point(-825,178).buffer(105)).union(Polygon([(-613,560),(-592,660),(-575,720),(-552,836),(-532,836),(-557,720),(-574,660),(-593,560)])) # SHOPROW: signs there come from footage
raw=pq.read_table('place.parquet').to_pylist();pile=C.Counter((round(q['bbox']['xmin'],5),round(q['bbox']['ymin'],5)) for q in raw)
# interior kind by category: 0 kirana 1 pharmacy 2 phones 3 clothes 4 hardware 5 food 6 general 7 boutique 8 glass front
K=[(r'pharmacy|drug',1),(r'electronics|telecom|mobile|computer',2),(r'jewel|bridal|beauty_store|personal_care|eyewear|optic',7),(r'fashion|apparel|shoe|sporting|clothing',3),(r'hardware|home_and_garden|vehicle_parts|furniture|appliance|building_supply|auto_parts',4),(r'bakery|sweet|dessert|ice_cream|food_and_beverage|grocery|supermarket|convenience|butcher|dairy|liquor',5),(r'restaurant|eatery|cafe|coffee|juice|fast_food|bar$|lounge|pizzeria|tea',5),(r'shopping$|specialty_store|gift|toy|book|stationery|arts_crafts|flowers|musical|pet_store|second_hand|discount|store$',6),(r'bank_or|atm|salon|barber|personal_or_beauty|laundry|dry_clean|print|travel_service|post_office|courier|veterin',8)]
UP=r'dental|clinic|gym|fitness|tutoring|specialty_school|doctor|health_care|diagnostic|eye_care|physio|dance|yoga|wellness|preschool|medicine$'
BADN=re.compile(r'cuemath|insurance agent|ergo|lic agent|home tut|distributor|wholesaler|manufactur|digital market|web design|astrolog|vastu|escort|loan|packers|plumb|repair at home|online|https?:|www\.|\.com|consult|enterprise|pvt|private limited|\bltd|industries|^dr\b.*(residence)',re.I)
def floor(a):
    a=(a or '').lower()
    if re.search(r'\b(shop|shp|gala|ground|gr\.? ?floor|g ?floor|grd)\b',a):return 0
    if re.search(r'\b(1st|first|i st|2nd|second|3rd|third|\dth|\d+th|fourth|fifth|upper|floor|flr)\b',a) or re.match(r'\W*(office|flat|unit|room|no\.?)?\s*(no\.?)?\s*[a-e]?[-/ ]?[1-9]\d{2}\b',a):return 1
    return None
STOP={'the','and','of','atm','branch','ltd','limited','pvt','malad','west','east','mumbai','link','road','store','shop','restaurant','cafe','bar','store.','centre','center','india','no','new'}
def toks(n):return [re.sub(r"'?s$",'',w) for w in re.findall(r"[a-z0-9']+",n.lower().replace('&',' ').replace('induslnd','indusind').replace('doctor','dr').replace('’',"'"))]
def core(n):return [t for t in toks(n) if t and t not in STOP]
GEN={'dr','bank','royal','shree','sai','hotel','sri','om','state','medical','jai','new','city','super'}
def same(a,b):
    a,b=core(a),core(b)
    if not a or not b:return a==b
    if a[0]!=b[0]:return False
    A,Q=set(a),set(b)
    return A==Q or (A<=Q or Q<=A) and (a[0] not in GEN or len(A&Q)>1)
near=C.defaultdict(list)
def dup(n,x,z,lv):
    X,Z=int(x//90),int(z//90)
    return any(l==lv and math.dist((x,z),(u,v))<90 and same(n,m) for a in(-1,0,1) for b in(-1,0,1) for m,u,v,l in near[(X+a,Z+b)])
# a brand tag only counts when the shop's own name carries it
def brand_ok(n,b):
    j=lambda s:re.sub(r'[^a-z0-9]','',s.lower());A,Q=set(core(n)),set(core(b));return bool(Q) and (j(b).replace('the','',1) in j(n) or j(n) in j(b)) if len(Q)==1 else bool(Q) and (j(b) in j(n) or j(n) in j(b) and len(j(n))>3 or len(A&Q)>=max(1,min(len(Q),2)))
JUNK=re.compile(r'hypercity|_|\b\d+(st|nd|rd|th) floor|^(mobile|medical|general|grocery|tea|pan|cloth) (shop|store)s?$|group of compan|foundation|training cent|entertainment$',re.I)
used={};ns=C.Counter();PL=[];cells=C.defaultdict(list);seen=set()
cw0={0:2.9,1:3.1,2:3.3,3:1.6};BX=box(-3866,-2056,3866,2056)
raw.sort(key=lambda q:-(q['confidence'] or 0))
for q in raw:
    n=(q['names'] or {}).get('primary') or '';c=q['confidence'] or 0
    if not n or c<.55 or q['operating_status']=='permanently_closed':continue
    x,y=P(*wkb.loads(q['geometry']).coords[0]);x-=cx;z=cy-y;g=Point(x,z)
    if not BX.contains(g):continue
    k=(n.lower(),round(x/60),round(z/60))
    if k in seen:continue
    seen.add(k);cat=str(q['basic_category']);heap=pile[(round(q['bbox']['xmin'],5),round(q['bbox']['ymin'],5))];mall=MALL.contains(g)
    if heap>8 and not mall:ns['heap dropped']+=1;continue
    sign=0;ad=(q['addresses'] or [{}])[0].get('freeform');fl=floor(ad);kind=next((v for p,v in K if re.search(p,cat)),None);up=re.search(UP,cat) is not None
    if q['brand'] and kind is None and not up:kind=8 if re.search('bank|financial',cat) else None
    if (kind is not None or up) and c>=.6 and heap<=3 and not mall and not BADN.search(n) and not JUNK.search(n) and core(n) and not dup(n,x,z,0) and len(n)<42 and not(fl==1 and kind is not None and kind!=8 and not q['brand']):
        lv=1 if fl==1 or(up and fl!=0) else 0;kk=8 if up else kind;best=[]
        for i in bt.query(g.buffer(17)):
            i=int(i);b=B[i]
            if b[0] in(4,6) or geo[i].distance(g)>17 or b[0]==3 and b[1]<60:continue
            if lv and b[1]<62:continue
            co=b[5];m=len(co)//2
            for e in range(m):
                u=(co[2*e]/10,co[2*e+1]/10);v=(co[2*((e+1)%m)]/10,co[2*((e+1)%m)+1]/10);L=math.dist(u,v)
                if L<2.4:continue
                nb=max(1,int(L/cw0.get(b[0],2.9)+1e-4));cw=L/nb;dx,dz=(v[0]-u[0])/L,(v[1]-u[1])/L;nx,nz=-dz,dx
                for a in range(nb):
                    if cw<2.3:continue
                    px,pz=u[0]+dx*cw*(a+.5),u[1]+dz*cw*(a+.5);d=math.dist((px,pz),(x,z))
                    if d>23 or (i,e,a,lv) in used:continue
                    f=Point(px+nx*1.2,pz+nz*1.2);ri=rt.nearest(f);rd=rl[ri][0].distance(f)
                    if rd>19:continue
                    w=nearest_points(rl[ri][0],f)[0];fc=((w.x-px)*nx+(w.y-pz)*nz)/(math.dist((w.x,w.y),(px,pz))+1e-6)
                    if fc<.35:continue
                    best.append((d+rd*.5+rl[ri][1]*1.2-(0 if geo[i].distance(g)>3 else 4),i,e,a,px,pz,nx,nz,cw))
        for s in sorted(best)[:6]:
            _,i,e,a,px,pz,nx,nz,cw=s;f=Point(px+nx*1.1,pz+nz*1.1)
            if any(int(j)!=i and geo[int(j)].contains(f) for j in bt.query(f)):continue
            used[(i,e,a,lv)]=1;near[(int(x//90),int(z//90))].append((n,x,z,0));sign=[round(px*10),round(pz*10),round(math.atan2(nx,nz)*100),round(cw*10),B[i][2],lv,kk];ns['up' if lv else 'ground']+=1
            if not lv:
                cells[i]+=[e,a,kk]
                if B[i][0]==0 and B[i][1]>=28:B[i][0]=5;ns['0to5']+=1
            break
        else:ns['no bay']+=1
    PL.append([n[:60],cat.replace('_',' '),round(x),round(z),sign]+([{b:v for b,v in{'b':(((q['brand'] or {}).get('names') or {}).get('primary'))}.items() if v}] if sign and q['brand'] and brand_ok(n,((q['brand'].get('names') or {}).get('primary')) or '') and ((q['brand'].get('names') or {}).get('primary')) else []))
# street-facing bays with no trustworthy listing: open or shut shops with a plain board, kind+20, never a made-up name
import random;rnd=random.Random(5);SH=STRtree([Point(p[4][0]/10,p[4][1]/10) for p in PL if p[4] and not p[4][5]]);un=0
LKZ=Polygon([(-900,-1100),(-440,-1100),(-440,1420),(-900,1420)])
for i,b in enumerate(B):
    if b[0] not in(0,1,5) or b[1]<28 or len(b[5])<6 or 9376<=i<=9385:continue
    q=geo[i];ce=q.centroid
    if LKZ.contains(ce) or MALL.contains(ce) or not BX.contains(ce):continue
    r0=rt.query_nearest(q)
    if not len(r0) or rl[int(r0[0])][0].distance(q)>17:continue
    co=b[5];m=len(co)//2;add=[]
    for e in range(m):
        u=(co[2*e]/10,co[2*e+1]/10);v=(co[2*((e+1)%m)]/10,co[2*((e+1)%m)+1]/10);L=math.dist(u,v)
        if L<2.4:continue
        nb=max(1,int(L/(3.1 if b[0]==1 else 2.9)+1e-4));cw=L/nb;dx,dz=(v[0]-u[0])/L,(v[1]-u[1])/L;nx,nz=-dz,dx
        if cw<2.3:continue
        x,z=(u[0]+v[0])/2+nx,(u[1]+v[1])/2+nz;f=Point(x,z);ri=int(rt.nearest(f));k=rl[ri][1];rd=rl[ri][0].distance(f)
        if k>4 or rd>(15 if k<3 else 11):continue
        w=nearest_points(rl[ri][0],f)[0]
        if ((w.x-x)*nx+(w.y-z)*nz)/(rd+1e-6)<.6 or any(int(j)!=i and geo[int(j)].contains(f) for j in bt.query(f)):continue
        n=len(SH.query(f.buffer(45)));pr=(.92 if n>1 else .7) if k<3 else (.85 if n>1 else .45 if n else .2) if k==3 else (.7 if n>2 else .3 if n else .06)
        if b[0]==1 and n<2:pr*=.35
        if rnd.random()<(.25 if pr<.5 else .04):continue
        for a in range(nb):
            if (i,e,a,0) not in used and rnd.random()<pr:add+=[e,a,20+rnd.choice([0,0,4,4,5,5,6,6,6,3,2,7]) if rnd.random()<.8 else 29];un+=1
    if add:
        cells[i]+=add
        if b[0]==0:b[0]=5
print('unlabelled bays',un)
for i,c in cells.items():B[i].append(c)
print(len(PL),dict(ns),'buildings with shops',len(cells),'Link Road signs',sum(1 for p in PL if p[4] and -800<p[2]<-440 and -80<p[3]<1650))
for p in [p for p in PL if p[4] and -800<p[2]<-440 and -80<p[3]<1650][:70]:print(p[0],'|',p[1],p[4][5:],end=' ; ')
print(C.Counter(p[5]['b'] for p in PL if len(p)>5).most_common(70))
def rows(n,A):open(O+n,'w').write('[\n'+',\n'.join(json.dumps(a,ensure_ascii=False,separators=(',',':')) for a in A)+'\n]')
if '--write' in sys.argv:rows('places.json',PL);rows('buildings.json',B)
