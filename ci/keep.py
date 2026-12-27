"""keep.py site [--live folder|url]: nothing that has been built may get lost. Counts what stands in every area of the finished site (inventory.json) and holds it against the live site's count.
Less than allowed -> exit 1, nothing is published. On purpose less: ci/less.json {"area": {"what": lowest number that is fine}}. What is more goes into changes.json, the list of news the page shows; newest first, written by nobody.
--selftest: takes things out of a copy and demands that every loss is found."""
import json,os,sys,math,hashlib,time,urllib.request,copy
H=os.path.dirname(os.path.abspath(__file__));NAMES=json.load(open(H+'/../mumbai/src/names.json'))
KEEP={'landmarks':1,'hand-made parts':.98,'signs':.97,'buildings':.995,'roads':.99,'trees':.93,'walls (m)':.97,'gates':.97,'generated things':.93,'shops and places':.97}   # share that must stay
def count(site):
    o={}
    for f in sorted(os.listdir(site+'/s')):
        k=f[:-5];q=json.load(open(f'{site}/s/{f}'));g=lambda n:q.get(n+'.json') or q.get(n) or {};s,x=g('site'),g('extra');W=[c for w in(s,x) for _,c,*_ in w.get('walls',[])];p=f'{site}/lm/{f}';l=json.load(open(p)) if os.path.exists(p) else {};n=l.get('hn',len(l.get('g',[])))
        o[k]={'landmarks':len(set(l.get('names',[]))),'names':sorted(set(l.get('names',[]))),'hand-made parts':sum(len(t[3])//9 for t in l.get('g',[])[:n])+sum(len(t[3])//13 for t in l.get('quads',[])),'signs':len(l.get('signs',[])),'generated things':len(l.get('g',[]))-n,'buildings':len(g('buildings')),'roads':len(g('roads')),'trees':len(g('trees')),
              'walls (m)':round(sum(math.dist(c[i:i+2],c[i+2:i+4]) for c in W for i in range(0,len(c)-3,2))/10),'gates':len(s.get('gates',[]))+len(x.get('gates',[])),'shops and places':len(g('places'))}
    return o
def lost(was,now,less={}):
    bad=[]
    for k,a in was.items():
        b=now.get(k)
        if b is None:bad.append(f'{k}: the whole area is gone');continue
        for n in a.get('names',[]):
            if n not in b['names']:bad.append(f'{k}: landmark {n!r} is gone')
        for q,s in KEEP.items():
            if q not in a:continue
            m=min(math.floor(a[q]*s)-(0 if s==1 or a[q]>300 else 2),less.get(k,{}).get(q,9e9))
            if b[q]<m:bad.append(f'{k}: {q} {a[q]} -> {b[q]}, at least {m}')
    return bad
def news(was,now):
    """what came in, area by area, in plain words"""
    L=[]
    for k,b in now.items():
        a=was.get(k);t=[]
        if a is None:continue
        t+=[n for n in b['names'] if n not in a['names']]
        for q,s,least in(('walls (m)','{} m of compound wall',60),('gates','{} gates',1),('generated things','{} new places and street things',1),('signs','{} signs',3),('trees','{} trees',30),('buildings','{} buildings',1),('roads','{} pieces of road',3)):
            d=b[q]-a.get(q,b[q])
            if d>=least:t.append(s.format(f'{d:,}').replace('1 gates','1 gate') if d==1 else s.format(f'{d:,}'))
        if t:n=NAMES.get(k);L.append([n if isinstance(n,str) else (n[0] if n else k),', '.join(t)])
    return L
def get(u,n):
    if os.path.isdir(u):p=f'{u}/{n}';return json.load(open(p)) if os.path.exists(p) else None
    try:
        b=urllib.request.urlopen(urllib.request.Request(f'{u}/{n}?{int(time.time())}',headers={'User-Agent':'open-city-model/1.0'}),timeout=40).read()
        return json.loads(b) if b[:1] in b'[{' else None          # an unknown address answers with a page
    except urllib.error.HTTPError as e:
        if e.code==404:return None
        raise
if __name__=='__main__':
    site=sys.argv[1];now=count(site);json.dump(now,open(site+'/inventory.json','w'),ensure_ascii=False,separators=(',',':'),sort_keys=True)
    if '--selftest' in sys.argv:
        miss=[]
        for q in KEEP:
            k=max(now,key=lambda k:now[k][q]);b=copy.deepcopy(now);b[k][q]=int(b[k][q]*(KEEP[q]-.03))-3
            if not any(q in x for x in lost(now,b)):miss.append(q)
        b=copy.deepcopy(now);k=next(k for k in b if b[k]['names']);b[k]['names'][0]='another'
        if not any('is gone' in x for x in lost(now,b)):miss.append('a landmark')
        b=copy.deepcopy(now);b.pop(k)
        if not any('whole area' in x for x in lost(now,b)):miss.append('an area')
        if lost(now,now):miss.append('sees a loss where there is none')
        print('guard self-test:',miss or 'every planted loss found');
        if miss:sys.exit(1)
    if '--live' in sys.argv:
        u=sys.argv[sys.argv.index('--live')+1];was=get(u,'inventory.json');log=get(u,'changes.json') or json.load(open(H+'/first_news.json'))
        if was is None:print('the live site has no inventory yet: first time, nothing to compare');was={}
        p=H+'/less.json';bad=lost(was,now,json.load(open(p)) if os.path.exists(p) else {})
        if bad:print('NOT PUBLISHED: work that was there got lost\n'+'\n'.join(bad));sys.exit(1)
        n=news(was,now)
        if n:log.insert(0,{'day':time.strftime('%Y-%m-%d %H:%M',time.gmtime()),'news':n})
        json.dump(log[:80],open(site+'/changes.json','w'),ensure_ascii=False,separators=(',',':'));print('nothing lost; news from',len(n),'areas',n[:4])
    t={q:sum(a[q] for a in now.values()) for q in KEEP};print('standing in the city:',t)
