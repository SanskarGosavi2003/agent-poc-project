# names.py : extra.json from the map data alone: real names of schools, hospitals, temples, societies, hotels and shops that have no board yet,
# put on the building they are listed at (side facing the road; the exact spot on that side is estimated), and compound walls for housing blocks set back from the road (estimated)
import json,re,collections as C
from math import hypot,atan2
D='../'
B=json.load(open(D+'buildings.json'));P=json.load(open(D+'places.json'));R=json.load(open(D+'roads.json'));S=json.load(open(D+'site.json'))
WD=[13,10.5,9.5,8,6,3.6,3.6,1.8]
MADE=[(1040,1465,-420,-130),(-930,-560,-420,300),(-930,-560,1330,1640),(1840,2032,1352,1500)] # already built from pictures
made=lambda x,z:any(a<x<b and c<z<d for a,b,c,d in MADE)
bg=C.defaultdict(list);bb=[]
for i,b in enumerate(B):
    c=b[5];xs=[v/10 for v in c[::2]];zs=[v/10 for v in c[1::2]];q=(min(xs),max(xs),min(zs),max(zs));bb.append(q)
    for u in range(int(q[0]//40),int(q[1]//40)+1):
        for v in range(int(q[2]//40),int(q[3]//40)+1):bg[u,v].append(i)
def pin(i,x,z):
    c=B[i][5];n=len(c)//2;q=False;j=n-1
    for k in range(n):
        a,b,e,f=c[2*k]/10,c[2*k+1]/10,c[2*j]/10,c[2*j+1]/10
        if (b>z)!=(f>z) and x<(e-a)*(z-b)/(f-b)+a:q=not q
        j=k
    return q
def at(x,z,skip=-1):
    for i in bg.get((int(x//40),int(z//40)),()):
        q=bb[i]
        if i!=skip and q[0]<=x<=q[1] and q[2]<=z<=q[3] and pin(i,x,z):return i
    return None
rg=C.defaultdict(list)
for k,r in enumerate(R):
    if r[2]>6:continue
    c=r[5];w=(r[7]/10 if len(r)>7 and r[7] else WD[r[2]])/2
    for i in range(0,len(c)-2,2):
        s=(c[i]/10,c[i+1]/10,c[i+2]/10,c[i+3]/10,w,r[2],bool(r[6]))
        for u in range(int((min(s[0],s[2])-30)//40),int((max(s[0],s[2])+30)//40)+1):
            for v in range(int((min(s[1],s[3])-30)//40),int((max(s[1],s[3])+30)//40)+1):rg[u,v].append(s)
def road(x,z,mx=6):
    m=1e9;o=None
    for a,b,e,f,w,k,up in rg.get((int(x//40),int(z//40)),()):
        if up or k>mx:continue
        dx,dz=e-a,f-b;t=max(0,min(1,((x-a)*dx+(z-b)*dz)/(dx*dx+dz*dz or 1)));d=hypot(a+dx*t-x,b+dz*t-z)-w
        if d<m:m=d;o=(d,a+dx*t,b+dz*t,k)
    return o
BW={1:3.1,2:3.3,3:1.6}
def bays(i): # edges of building i that look at a road: (score,edge,x0,z0,ux,uz,L,nx,nz,d,class)
    b=B[i];c=b[5];n=len(c)//2;o=[]
    for e in range(n):
        x,z=c[2*e]/10,c[2*e+1]/10;j=(e+1)%n;X,Z=c[2*j]/10,c[2*j+1]/10;L=hypot(X-x,Z-z)
        if L<2.2:continue
        ux,uz=(X-x)/L,(Z-z)/L;nx,nz=-uz,ux;mx,mz=(x+X)/2+nx*.8,(z+Z)/2+nz*.8
        r=road(mx,mz)
        if not r or at(mx,mz,i) is not None:continue
        q=hypot(r[1]-mx,r[2]-mz) or 1;f=((r[1]-mx)*nx+(r[2]-mz)*nz)/q
        if f<.45:continue
        o.append((r[0]+r[3]*1.5-min(L,12)*.3,e,x,z,ux,uz,L,nx,nz,r[0],r[3]))
    return sorted(o)
# ---- names
BAD=re.compile(r'^\w wing|cuemath|agent\b|agency|advisor|distributor|astrolog|vastu|escort|loan|packers|movers|plumb|repair|at home|online|https?:|www\.|\.com|consult|\bpvt|private|\bltd|limited|industr|^best |top |\bdr\b|dr\.|\bprof\b|\bmr\b|\bmrs\b|\bsir\b|\badv\b|\bcatere|doctor|advocate|ca\b|authori[sz]ed|\d{5,}|tuition|classes at|near |opp|, |\||_|hafizur|service provider|interior|design|\?|training cent|group of',re.I)
CAT=[('school',r'school|college|education$|place of learning|campus'),('hospital',r'hospital|outpatient|health care'),('worship',r'worship|religious'),('hotel',r'^hotel$|lodging|resort'),('soc',r'real estate'),
 ('hall',r'theater|mall|event|community|government|library|post office'),('shop',r'store|shop|restaurant|eatery|cafe|bar$|bakery|pharmacy|gym|salon|beauty|bank|atm|jewel|laundry|optic')]
SOC=re.compile(r'\b(chs|c\.h\.s|society|apartments?|towers?|heights|enclave|residency|building|bldg|bhavan|bhuvan|niwas|nivas|villa|house|park|nagar|complex|palace|kunj|sadan|darshan|chs\.?|co-?op|quarters|chawl|classic|woods?|plaza|avenue|court|garden)\b',re.I)
KW={'school':r'school|college|vidya|mandir|academy|high|university|institute|gurukul|convent|kids|montessori','hospital':r'hospital|nursing|clinic|maternity|polyclinic|medical cent','worship':r'mandir|temple|masjid|church|math|gurudwara|darg|chapel|vihar|derasar|jain|मंदिर|मठ|cathedral|assembly|dham','hotel':r'hotel|inn|residency|lodge|guest|resort|regency'}
cnt=C.Counter((p[2],p[3]) for p in P);seen=set();used=set();out=[];stat=C.Counter()
for p in P:
    if p[4]:
        g=at(p[2],p[3]);used.add((round(p[4][0]/30),round(p[4][1]/30)))
        seen.add(re.sub(r'\W','',p[0].lower())[:14])
KN=[(r'pharmacy|drug',1),(r'electronics|telecom|mobile|computer',2),(r'jewel|bridal|beauty.store|personal care|eyewear|optic',7),(r'fashion|apparel|shoe|sporting|clothing',3),(r'hardware|home and garden|furniture|appliance|building supply|auto parts',4),(r'bakery|sweet|dessert|ice cream|food and beverage|grocery|supermarket|dairy|restaurant|eatery|cafe|coffee|juice|fast food|bar$',5),(r'bank|atm|salon|beauty|laundry|print|gym',8)]
def put(name,x,z,kind,cat=''):
    n=re.sub(r'\s+',' ',re.sub(r'\s*[-(|].*$','',name)).strip()
    if BAD.search(name) or len(n)<4 or len(n)>38 or made(x,z):stat['name left out']+=1;return
    key=re.sub(r'\W','',n.lower())[:14]
    if (key,round(x/150),round(z/150)) in seen or kind=='shop' and key in seen:stat['double']+=1;return
    if cnt[(round(x),round(z))]>3:stat['stacked']+=1;return
    i=at(x,z)
    if i is None:
        best=(26,None)
        for u in(-1,0,1):
            for v in(-1,0,1):
                for j in bg.get((int(x//40)+u,int(z//40)+v),()):
                    q=bb[j];d=hypot(max(q[0]-x,0,x-q[1]),max(q[2]-z,0,z-q[3]))
                    if d<best[0]:best=(d,j)
        i=best[1]
    if i is None:stat['no building']+=1;return
    F=bays(i)
    if not F:stat['no side on a road']+=1;return
    b=B[i];h=b[1]/10
    if b[0]==0 and h<2.6:stat['too low']+=1;return
    if kind=='shop':
        if F[0][9]>15 or b[0] in(4,6):stat['shop off the road']+=1;return
        for f in F[:3]:
            _,e,X,Z,ux,uz,L,nx,nz,d,k=f;w=BW.get(b[0],2.9);nb=max(1,int(L/w+1e-4));w=L/nb
            if d>15 or w<2.3:continue
            for a in sorted(range(nb),key=lambda a:hypot(X+ux*w*(a+.5)-x,Z+uz*w*(a+.5)-z)):
                px,pz=X+ux*w*(a+.5),Z+uz*w*(a+.5);kk=(round(px/3),round(pz/3))
                if kk in used or hypot(px-x,pz-z)>30:continue
                used.add(kk);seen.add(key);out.append([n,round(px*10),round(pz*10),round(atan2(nx,nz)*100),round(w*9.7),i,0,'shop',e,a,next((v for q,v in KN if re.search(q,cat)),6)]);stat['shop']+=1;return
        stat['no free bay']+=1;return
    _,e,X,Z,ux,uz,L,nx,nz,d,k=F[0];w=min(L*.8,max(2.6,.34*len(n)+.8),9.5);y=0
    if h<3.4:lift=max(1.9,h-1.0)
    elif h<7:lift=max(2.75,h-1.35)
    else:lift=2.72 if kind in('soc','hotel') else 5.72 if h>9 else 2.72
    a=.5
    for q in(.5,.25,.75,.12,.88):
        kk=(round((X+ux*L*q)/5),round((Z+uz*L*q)/5),int(lift))
        if kk not in used:a=q;used.add(kk);break
    else:stat['side full']+=1;return
    a=min(max(a,w/2/L),1-w/2/L);seen.add((key,round(x/150),round(z/150)));seen.add(key)
    out.append([n,round((X+ux*L*a)*10),round((Z+uz*L*a)*10),round(atan2(nx,nz)*100),round(w*10),i,round(lift*100),kind]);stat[kind]+=1
for i,b in enumerate(B):
    if b[4] and len(b[4])>4 and not re.search(r'^(tower|wing|building|block|bldg|[a-z0-9]{1,3})\W*\w{0,3}$',b[4],re.I) and b[0]!=4:put(b[4],sum(b[5][::2])/len(b[5])*.2,sum(b[5][1::2])/len(b[5])*.2,'worship' if b[0]==6 else 'soc')
for p in P:
    if p[4]:continue
    k=next((k for k,q in CAT if re.search(q,p[1])),None)
    if k in KW and not re.search(KW[k],p[0],re.I):k='soc' if SOC.search(p[0]) else None
    if k=='soc' and not SOC.search(p[0]):k=None
    if not k and SOC.search(p[0]) and not re.search(r'store|shop',p[1]):k='soc'
    if k:put(p[0],p[2],p[3],k,p[1])
# ---- walls of housing blocks
wl=C.defaultdict(list)
def addw(a,b,c,d):
    n=int(hypot(c-a,d-b))+1
    for t in range(n+1):x=a+(c-a)*t/n;z=b+(d-b)*t/n;wl[int(x//4),int(z//4)].append((x,z))
for _,c in S['walls']:
    for i in range(0,len(c)-2,2):addw(c[i]/10,c[i+1]/10,c[i+2]/10,c[i+3]/10)
nearw=lambda x,z,r=5:any(hypot(a-x,b-z)<r for u in(-2,-1,0,1,2) for v in(-2,-1,0,1,2) for a,b in wl.get((int(x//4)+u,int(z//4)+v),()))
W=[];G=[];ln=0
for i,b in enumerate(B):
    if b[0] not in(1,2) or b[1]<95 or len(b)>6 and b[6]:continue
    for f in bays(i)[:2]:
        _,e,X,Z,ux,uz,L,nx,nz,d,k=f
        if d<4 or d>17 or L<8:continue
        o=d+.8-(2.3 if k<5 else .7);run=[];gate=None;m=int(L+6);mid=m//2+(i%5-2)
        def end():
            global ln
            if len(run)>4:
                a,c=run[0],run[-1];W.append([0,[round(a[0]*10),round(a[1]*10),round(c[0]*10),round(c[1]*10)]]);ln+=len(run);addw(*a,*c)
            run.clear()
        T=[]
        for t in range(-3,m-2):
            x,z=X+ux*t+nx*o,Z+uz*t+nz*o;r=road(x,z);ok=r and r[0]>(1.7 if r[3]<5 else .45) and at(x,z) is None and not made(x,z) and not nearw(x,z);T.append((x,z,ok))
        for t,(x,z,ok) in enumerate(T):
            g=abs(t-mid)<3
            if not ok or g:end()
            else:run.append((x,z))
            if g and t==mid and ok and all(q[2] for q in T[max(0,t-4):t+5]):G.append([round(x*10),round(z*10),round(atan2(nx,nz)*100),i])
        end()
json.dump({'names':out,'walls':W,'gates':G},open(D+'extra.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(out),dict(stat));print('walls',len(W),round(ln),'m gates',len(G))
import random;random.seed(2)
for k in('soc','school','hospital','worship','hotel','hall','shop'):L=[o[0] for o in out if o[7]==k];print(k,len(L),random.sample(L,min(14,len(L))))
