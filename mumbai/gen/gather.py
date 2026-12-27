"""gather.py [photos|commons|wikidata|match]: what the open world knows about how places look. Keeps where a photo was taken, which way it looks, by whom and under which licence, never the photo itself.
photos: Mapillary (CC BY-SA). commons: Wikimedia Commons, files with a position. wikidata: things with a position (CC0). match: per generated place, the photos that really show it -> work/facts/<area>.json"""
import json,os,sys,math,time,urllib.request,urllib.parse,concurrent.futures as cf,threading
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H];import core
from pyproj import Transformer
F=H+'/../work/facts/';os.makedirs(F,exist_ok=True);LL=Transformer.from_crs(32643,4326,always_xy=True);UA={'User-Agent':'open-city-model/1.0'}
def ll(k,x,z):ox,oz=core.mid(k);return LL.transform(x+ox+core.CX,core.CY-(z+oz))
def get(u,data=None,head={}):
    for i in range(5):
        try:return json.load(urllib.request.urlopen(urllib.request.Request(u,data,{**UA,**head}),timeout=100))
        except Exception as e:
            err=e;c=getattr(e,'code',0)
            if c in(400,401,403,404):raise
            time.sleep(min(60,float(getattr(e,'headers',{}).get('Retry-After',0) or 0) if c==429 else 0) or 2**i)
    raise err
def boxes():
    """the city's areas as boxes of longitude and latitude"""
    for k in core.areas():a=[ll(k,x,z) for x in(-core.HX,core.HX) for z in(-core.HZ,core.HZ)];yield min(p[0] for p in a),min(p[1] for p in a),max(p[0] for p in a),max(p[1] for p in a)
def tiles(d):
    s=set()
    for a,b,c,e in boxes():
        for i in range(int(a/d),int(c/d)+1):
            for j in range(int(b/d),int(e/d)+1):s.add((i,j))
    return [(i*d,j*d,(i+1)*d,(j+1)*d) for i,j in sorted(s)]
def crawl(name,T,one,n):
    """every tile, each result once; tiles that failed are counted and told, never hidden"""
    out={};bad=[];t=time.time();lock=threading.Lock()
    def run(b,deep=0):
        try:r,full=one(b)
        except Exception as e:
            with lock:bad.append((b,repr(e)[:90]))
            return
        if full and deep<5:
            x,y=(b[0]+b[2])/2,(b[1]+b[3])/2
            for q in((b[0],b[1],x,y),(x,b[1],b[2],y),(b[0],y,x,b[3]),(x,y,b[2],b[3])):run(q,deep+1)
            return
        with lock:
            for q in r:out[q[0]]=q
    with cf.ThreadPoolExecutor(n) as p:
        for i,_ in enumerate(p.map(run,T)):
            if i%300==0:print(name,i,'of',len(T),len(out),'found',round(time.time()-t),'s',flush=True)
    if len(bad)>.02*len(T):print(name,'too many tiles failed',len(bad),bad[:2]);sys.exit(1)
    json.dump({'failed':len(bad),'rows':sorted(out.values(),key=lambda q:str(q[0]))},open(F+name+'.raw.json','w'),ensure_ascii=False,separators=(',',':'));print(name,'done:',len(out),'found,',len(bad),'tiles failed',bad[:1],round(time.time()-t),'s')
def photos():
    tok=os.environ.get('MAPILLARY_TOKEN');hd={'Authorization':'OAuth '+tok} if tok else {}
    def one(b):
        d=get('https://graph.mapillary.com/images?limit=2000&fields=id,geometry,computed_geometry,compass_angle,computed_compass_angle,captured_at,is_pano,width&bbox='+','.join(f'{v:.6f}' for v in b),head=hd)['data'];r=[]
        for q in d:
            g=(q.get('computed_geometry') or q.get('geometry') or {}).get('coordinates');a=q.get('computed_compass_angle',q.get('compass_angle'))
            if g:r.append([q['id'],round(g[0],6),round(g[1],6),None if a is None else round(a),q.get('captured_at',0)//86400000,int(bool(q.get('is_pano'))),q.get('width',0)])
        return r,len(d)>=2000
    crawl('photos',tiles(.005),one,8)
def commons():
    def one(b):
        x,y=(b[0]+b[2])/2,(b[1]+b[3])/2;r=math.ceil(math.hypot((b[2]-b[0])*105250,(b[3]-b[1])*110660)/2)
        d=get('https://commons.wikimedia.org/w/api.php?action=query&list=geosearch&gsnamespace=6&gslimit=500&format=json&gscoord=%.6f|%.6f&gsradius=%d'%(y,x,max(10,r)))['query']['geosearch'];return [[q['pageid'],q['lon'],q['lat'],q['title']] for q in d],len(d)>=500
    crawl('commons',tiles(.01),lambda b:(time.sleep(1.2),one(b))[1],1)          # one at a time: Wikimedia turns fast callers away
def wikidata():
    a=list(boxes());b=(min(q[0] for q in a),min(q[1] for q in a),max(q[2] for q in a),max(q[3] for q in a))
    q='SELECT ?p ?pLabel ?l ?img ?cat ?y ?h ?fl WHERE { SERVICE wikibase:box { ?p wdt:P625 ?l . bd:serviceParam wikibase:cornerSouthWest "Point(%f %f)"^^geo:wktLiteral . bd:serviceParam wikibase:cornerNorthEast "Point(%f %f)"^^geo:wktLiteral . } OPTIONAL{?p wdt:P18 ?img} OPTIONAL{?p wdt:P373 ?cat} OPTIONAL{?p wdt:P571 ?y} OPTIONAL{?p wdt:P2048 ?h} OPTIONAL{?p wdt:P1101 ?fl} SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mr,hi". } }'%b
    d=get('https://query.wikidata.org/sparql',urllib.parse.urlencode({'query':q}).encode(),{'Accept':'application/sparql-results+json'})['results']['bindings'];o={}
    for r in d:v=lambda n:r.get(n,{}).get('value');x,y=map(float,v('l')[6:-1].split());o.setdefault(v('p').split('/')[-1],[v('p').split('/')[-1],x,y,v('pLabel'),v('img'),v('cat'),v('y'),v('h'),v('fl')])
    json.dump({'failed':0,'rows':sorted(o.values())},open(F+'wikidata.raw.json','w'),ensure_ascii=False,separators=(',',':'));print('wikidata done:',len(o),'things,',sum(bool(q[4]) for q in o.values()),'with a picture')
OSM={'edges':'nwr["barrier"]','plots':'wr["landuse"~"residential|commercial|industrial|retail|religious|education|railway|military"]','looks':'wr["building"][~"^(building:levels|building:colour|building:material|roof:shape|roof:colour|start_date|architect|height|building:part|image|wikidata)$"~"."]','names':'wr["building"]["name"]',
 'uses':'nwr[~"^(amenity|shop|office|craft|tourism|historic|leisure|healthcare)$"~"."]','street':'nwr[~"^(man_made|power|emergency|traffic_calming|advertising)$"~"."]','stops':'nwr["highway"~"street_lamp|bus_stop|crossing|traffic_signals|give_way|stop|elevator|steps"]','trees':'nwr["natural"~"tree|tree_row"]','doors':'node["entrance"]','roads':'way["highway"]'}
def osm():
    """OpenStreetMap with all its tags (ODbL), by theme, in strips from south to north; one request at a time, as the public servers ask"""
    b=list(boxes());W,S_,E,N=min(q[0] for q in b),min(q[1] for q in b),max(q[2] for q in b),max(q[3] for q in b);SV=['https://overpass.private.coffee/api/interpreter','https://overpass-api.de/api/interpreter']
    for th in(os.environ.get('THEMES') or ','.join(OSM)).split(','):
        p=F+f'osm_{th}.raw.json'
        if os.path.exists(p) and time.time()-os.path.getmtime(p)<5*86400:continue
        n=8 if th=='roads' else 3 if th in('uses','looks','street') else 1;out={};t0=time.time()
        for i in range(n):
            q=f'[out:json][timeout:90][bbox:{S_+(N-S_)*i/n:.5f},{W:.5f},{S_+(N-S_)*(i+1)/n:.5f},{E:.5f}];{OSM[th]};out tags geom;'
            for k in range(6):
                try:d=get(SV[k==3],urllib.parse.urlencode({'data':q}).encode());assert not d.get('remark'),d['remark'][:90];break
                except Exception as e:
                    err=e;time.sleep(6*(k+1))
            else:print('osm',th,'strip',i,'failed',repr(err)[:120]);sys.exit(1)
            for e in d['elements']:
                g=[[round(e['lon'],7),round(e['lat'],7)]] if e['type']=='node' else [[round(v['lon'],7),round(v['lat'],7)] for v in e.get('geometry') or [] if v] or [[[round(v['lon'],7),round(v['lat'],7)] for v in m.get('geometry') or [] if v] for m in e.get('members',[]) if m.get('role')!='inner' and m.get('geometry')]
                if g:out[e['type'][0]+str(e['id'])]=[e.get('tags',{}),g]
            time.sleep(2)
        json.dump(out,open(p,'w'),ensure_ascii=False,separators=(',',':'),sort_keys=True);print('osm',th,len(out),round(time.time()-t0),'s',flush=True)
def panoramax():
    def one(b):
        d=get('https://api.panoramax.xyz/api/search?limit=1000&bbox='+','.join(f'{v:.6f}' for v in b))['features'];return [[q['id'],*[round(c,6) for c in q['geometry']['coordinates'][:2]],q['properties'].get('view:azimuth'),q['properties'].get('datetime','')[:10],q['properties'].get('license')] for q in d],len(d)>=1000
    b=list(boxes());crawl('panoramax',[(min(q[0] for q in b),min(q[1] for q in b),max(q[2] for q in b),max(q[3] for q in b))],one,1)
def objects():
    """street things Mapillary has placed on the map from its photos: lights, poles, signs, banners, benches, bins"""
    tok=os.environ.get('MAPILLARY_TOKEN');hd={'Authorization':'OAuth '+tok} if tok else {}
    def one(b):
        d=get('https://graph.mapillary.com/map_features?limit=2000&fields=id,object_value,geometry,aligned_direction,last_seen_at&bbox='+','.join(f'{v:.6f}' for v in b),head=hd)['data'];return [[q['id'],*[round(c,7) for c in q['geometry']['coordinates'][:2]],q['object_value'],round(q.get('aligned_direction') or -1),q.get('last_seen_at')] for q in d if q.get('geometry')],len(d)>=2000
    crawl('objects',tiles(.005),one,8)
def key(kind,name,x,z):return f'{kind}:{name}:{round(x/5)}:{round(z/5)}'
def match():
    """a street photo shows a place when it was taken 6 to 55 m from it, looks its way, and no other building stands between"""
    import re,numpy as np,shapely
    from collections import Counter
    PJ=Transformer.from_crs(4326,32643,always_xy=True);T={}
    for n in('photos','commons','wikidata'):
        p=F+n+'.raw.json';r=json.load(open(p))['rows'] if os.path.exists(p) else []
        if r:e,o=PJ.transform([q[1] for q in r],[q[2] for q in r]);xy=np.column_stack([np.array(e)-core.CX,core.CY-np.array(o)]);T[n]=(r,xy,shapely.STRtree(shapely.points(xy)))
    # words too common to tell one place from another
    STOP=set('mumbai bombay india maharashtra temple mandir church mosque masjid school high english hospital police station petroleum bharat hindustan indian corporation limited shree shri sri road west east college primary secondary marathi municipal nagar pump jain saint image jpg'.split());W=lambda s:{w for w in re.findall(r'[a-z]{4,}',s.lower()) if w not in STOP}
    tot=Counter();G=os.environ.get('GEN',H+'/../work/gen/')
    for k in core.areas():
        d=json.load(open(f'{G}{k}.json'));q=json.load(open(f'{core.S}{k}.json'));bg=np.array([core.poly(b[5]) for b in q['buildings.json']],object);bt=shapely.STRtree(bg);M=np.array(core.mid(k));out={}
        for L,o in d.items():
            for it in o['items']:
                if it['kind'] in('boat','jetty','court'):continue
                p=np.array([it['x'],it['z']]);R=max(math.hypot(a[1],a[3])+max(a[4],a[6])/2 for a in it['parts'] if a[2]<3);c=shapely.Point(p+M);S=[];tot[it['kind'],'n']+=1
                if 'photos' in T:
                    r,xy,t=T['photos']
                    for j in t.query(c.buffer(R+55),'contains'):
                        v=xy[j]-M;w=p-v;D=float(np.hypot(*w))
                        if D<max(6,R+2):continue
                        if not r[j][5]:
                            if r[j][3] is None:continue
                            off=abs((math.degrees(math.atan2(w[0],-w[1]))-r[j][3]+180)%360-180)
                            if off>32:continue
                        else:off=0
                        l=shapely.LineString([v,p-w/D*min(R*.8,D-1)])
                        if any(int(b) not in it['gone'] and shapely.intersection(bg[b],l).length>1 and shapely.distance(bg[b],shapely.Point(p))>.1 for b in bt.query(l,'intersects')):continue
                        S.append((round(abs(D-R-16)+off*.5-min(r[j][6],4000)/400-(r[j][4]-17000)/400,1),r[j][0],round(D),r[j][4],r[j][5]))
                e={'photos':[s[1:] for s in sorted(S)[:8]],'n':len(S)};n=W(it['name'])
                if 'commons' in T:
                    r,xy,t=T['commons'];g=[]
                    for j in t.query(c.buffer(300),'contains'):
                        D=float(np.hypot(*(xy[j]-M-p)));same=n&W(r[j][3])
                        if n and same and len(same)*2>=len(n):g.append((round(D),r[j][3]))
                    e['commons']=[x[1] for x in sorted(g)[:8]]
                if 'wikidata' in T:
                    r,xy,t=T['wikidata']
                    for j in t.query(c.buffer(200),'contains'):
                        m=W(r[j][3] or '')
                        if n and len(n&m)*2>=max(len(n),len(m)):e['wikidata']=r[j][0];e['about']=[v for v in r[j][4:] if v];break
                if e['photos'] or e.get('commons') or 'wikidata' in e:
                    out[key(it['kind'],it['name'],*p)]=e;tot[it['kind'],'any']+=1
                    for s in('photos','commons','wikidata'):tot[it['kind'],s]+=bool(e.get(s))
        json.dump(out,open(F+k+'.json','w'),ensure_ascii=False,separators=(',',':'),sort_keys=True)
    ks=sorted({a for a,_ in tot},key=lambda a:-tot[a,'n']);H_=('n','any','photos','commons','wikidata');A=[sum(tot[a,h] for a in ks) for h in H_]
    t='# What is known of how the places look\n\nWritten by `mumbai/gen/gather.py`. Photos: Mapillary contributors (CC BY-SA 4.0) and Wikimedia Commons; only references are kept.\n\n| Kind | Built | Something known | Seen from the street | On Commons | In Wikidata |\n|---|---|---|---|---|---|\n'+''.join(f'| {a} | '+' | '.join(str(tot[a,h]) for h in H_)+' |\n' for a in ks)+'| **all** | '+' | '.join(map(str,A))+' |\n';open(F+'FACTS.md','w').write(t);print(t)
if __name__=='__main__':
    for a in sys.argv[1:]:globals()[a]()
