# maps.py: small map-only files for the "where to go" screen, one per area (page/m/c_r.json), and one search list for the whole city (page/m/names.json)
import json,os,re,math
H=os.path.dirname(os.path.abspath(__file__));P=H+'/../work/page';ML=H+'/../../malad';os.makedirs(P+'/m',exist_ok=True)
def thin(c,n,tol=6):  # decimetres to half metres, small wiggles dropped
    o=[]
    for i in range(0,len(c),2):
        q=(round(c[i]/5),round(c[i+1]/5))
        if not o or q!=o[-1]:o.append(q)
    if len(o)>n:
        k=[o[0]]
        for a,b in zip(o[1:],o[2:]):
            p=k[-1];d=math.hypot(b[0]-p[0],b[1]-p[1])
            if d==0 or abs((b[0]-p[0])*(a[1]-p[1])-(b[1]-p[1])*(a[0]-p[0]))/d>.8:k.append(a)
        o=k+[o[-1]]
    r=[o[0][0],o[0][1]]
    for a,b in zip(o,o[1:]):r+=[b[0]-a[0],b[1]-a[1]]
    return r
BIG=re.compile(r'station|mall|hospital|college|universit|stadium|metro|museum|park|beach|temple|place of worship|historic|monument|attraction|theat|airport|zoo|aquarium|landmark|market|hotel|government|school|garden|fort',re.I)
names=[];tot=0;OV={}
def far(c):  # the zoomed-out view: 12 m steps, kept points only where the road bends
    P=[(c[i]/10,c[i+1]/10) for i in range(0,len(c),2)];k=[P[0]]
    for a,b in zip(P[1:],P[2:]):
        p=k[-1];d=math.hypot(b[0]-p[0],b[1]-p[1])or 1
        if math.hypot(a[0]-p[0],a[1]-p[1])>12 and abs((b[0]-p[0])*(a[1]-p[1])-(b[1]-p[1])*(a[0]-p[0]))/d>5:k.append(a)
    k.append(P[-1]);o=[round(k[0][0]/4),round(k[0][1]/4)]
    for a,b in zip(k,k[1:]):o+=[round(b[0]/4)-round(a[0]/4),round(b[1]/4)-round(a[1]/4)]
    return o
for f in sorted(os.listdir(P+'/s'))+['0_0.json']:
    if not re.fullmatch(r'-?\d+_-?\d+\.json',f):continue
    k=f[:-5]
    if k=='0_0':D={n:json.load(open(f'{ML}/{n}')) for n in('base.json','buildings.json','roads.json','places.json','site.json')}
    elif k=='0_0' or not os.path.exists(P+'/s/'+f):continue
    else:D=json.load(open(P+'/s/'+f))
    c,r=map(int,k.split('_'));o={'r':[],'b':[],'w':[thin(w,3) for w in D['base.json']['water']],'g':[thin(a[2],3) for a in D['site.json']['areas'] if a[0]==0 and len(a[2])>5],'l':[]}
    for q in D['base.json'].get('rails',[]):
        c0=q if q and isinstance(q[0],(int,float)) else next((x for x in q if isinstance(x,list)),None) if isinstance(q,list) else None
        if c0 and len(c0)>3 and all(isinstance(v,(int,float)) for v in c0):o['l'].append(thin(c0,2))
    D['roads.json']=[q for q in D['roads.json'] if q[2]<9]
    seen=set();best={};ov=OV[k]={'a':[],'b':[],'w':[far(w) for w in D['base.json']['water']],'g':[far(a[2]) for a in D['site.json']['areas'] if a[0]==0 and len(a[2])>5]}
    for q in D['roads.json']:
        if 3<=q[2]<=5:(ov['a'] if q[2]<5 else ov['b']).append(far(q[5]))
    for q in D['roads.json']:
        n=q[4] if not q[4].startswith('~') else q[4][1:];o['r'].append([q[2],n]+thin(q[5],2))
        if n and q[2]<6:
            L=sum(math.hypot(q[5][i]-q[5][i-2],q[5][i+1]-q[5][i-1]) for i in range(2,len(q[5]),2))
            if L>best.get(n,(400,))[0]:m=len(q[5])//4*2;best[n]=(L,q[5][m]/10,q[5][m+1]/10,q[2])
    for b in D['buildings.json']:
        if len(b[5])>5:
            q=thin(b[5],4);o['b'].append(q)
            if b[4] and len(b[4])>2 and b[4].lower() not in seen:seen.add(b[4].lower());names.append([b[4],'Building',round(b[5][0]/10),round(b[5][1]/10),c,r])
    pl=[]
    for p in D['places.json']:
        ty=p[1] or '';big=1 if BIG.search(ty) and not re.search('gas|petrol|police',ty) and not re.fullmatch(r'(the |city |general |dental |eye )?(hospital|clinic|college|school|temple|station|park|garden|hotel|market|ground|dispensary)s?',p[0].strip(),re.I) and not re.search(r'petrol|\boil\b|indianoil|clinic|class|nursing|pharmac|suiting',p[0],re.I) else 0;pl.append([p[0],'Place' if p[1]=='None' else p[1],p[2],p[3],big])
        if p[0].lower() not in seen and big and len(p[0])>3:seen.add(p[0].lower());names.append([p[0],'Place' if p[1]=='None' else p[1],p[2],p[3],c,r])
    for n,(L,x,z,cl) in best.items():names.append([n,'Road',round(x),round(z),c,r])
    o['p']=pl;s=json.dumps(o,separators=(',',':'),ensure_ascii=False);open(f'{P}/m/{k}.json','w').write(s);tot+=len(s)
# the 115 important places come first; listings elsewhere that only borrow such a name are dropped
top=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'places100.json')));tn={q[1].lower() for q in top};tn|={n+', mumbai' for n in tn}
names=[[q[1],'Famous place',round(q[3]),round(q[4]),*map(int,q[2].split('_'))] for q in top]+[n for n in names if n[0].lower() not in tn]
s=json.dumps(names,separators=(',',':'),ensure_ascii=False);open(P+'/m/names.json','w').write(s)
s=json.dumps(OV,separators=(',',':'));open(P+'/m/over.json','w').write(s);print('overview',round(len(s)/1e6,1),'MB')
print('map files',len(os.listdir(P+'/m')),round(tot/1e6,1),'MB; search list',len(names),round(len(s)/1e6,1),'MB')
