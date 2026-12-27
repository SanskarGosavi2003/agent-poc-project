"""run.py [--force] [--area k …] [--layer n …]: runs every generator whose work is out of date and keeps only what the checks accept.
A layer of an area is made again when its own code, the shared code, the area's data or the open map there has changed; otherwise it is left alone, so a run with nothing to do ends at once.
Every layer is made twice and must come out the same. Items with a fault are left out and written down. If more than 4 % of a layer's items fail, or more than a fifth fewer than last time come out, the last good version stays.
Result: work/gen/<area>.json (layers) and work/gen/ledger.json; STATUS.md is the report. Ends with 1 only if a check itself does not work or everything fails."""
import json,os,sys,time,hashlib,importlib,traceback,multiprocessing as mp
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+'/layers'];import core,check
G=os.environ.get('GEN',H+'/../work/gen/');LAYERS=['use','faith','works','pumps','sites','civic','courts','harbour','shore','walls','fronts','feet','lamps']   # in this order: a later layer keeps clear of the earlier ones
md=lambda *a:hashlib.md5('|'.join(a).encode()).hexdigest()[:12];rd=lambda p:open(p).read()
SRC={'shore':lambda r,k:[],'walls':lambda r,k:[q for q in r.cut('land_use',k) if q['class'] in('residential','school','college','hospital')],'harbour':lambda r,k:[q for q in r.cut('infrastructure',k) if q['class'] in('pier','ferry_terminal')],'courts':lambda r,k:[q for q in r.cut('land_use',k) if q['class']=='pitch'],'sites':lambda r,k:[q for q in r.cut('land_use',k) if q['class']=='construction'],'civic':lambda r,k:[q for q in r.cut('place',k) if q['basic_category'] in('hospital','specialty_hospital','high_school','elementary_school','middle_school','college_university','police_station','fire_station')],
     'faith':lambda r,k:[q for q in r.cut('building',k) if q['subtype']=='religious' or q['class'] in('mosque','temple','church','chapel','cathedral','religious','shrine')]+[q for q in r.cut('place',k) if 'place_of_worship' in (q['basic_category'] or '')],
     'works':lambda r,k:[q for q in r.cut('infrastructure',k) if q['class'] in('storage_tank','silo','water_tower','communication_tower','helipad','artwork','fountain')],'pumps':lambda r,k:[q for q in r.cut('place',k) if q['basic_category'] in('gas_station','fueling_station')]}
RAWC=None
def one(k):
    try:
        t=time.time();f=f'{G}{k}.json';old=json.load(open(f)) if os.path.exists(f) else {};code=md(rd(H+'/core.py'),rd(H+'/check.py'));hp=f'{core.HAND}{k}.json';data=md(rd(f'{core.S}{k}.json'),rd(hp) if os.path.exists(hp) else '')
        raw=md(*[repr([(q['name'],q.get('class'),q.get('subtype'),q.get('basic_category'),q.get('height'),q.get('num_floors'),round(q['g'].centroid.x),round(q['g'].centroid.y)) for q in RAWC.cut(c,k)]) for c in core.COL],repr(RAWC.objects(k)))
        key={L:md(code,data,raw,*[rd(f'{H}/layers/{m}.py') for m in LAYERS[:LAYERS.index(L)+1]]) for L in LAYERS}
        for L in LAYERS:key['code',L]=md(code,rd(f'{H}/layers/{L}.py'))   # fewer things are fine when the rules changed, suspicious when only the map did
        if not FORCE and all(old.get(L,{}).get('key')==key[L] for L in LAYERS):return k,None
        def make():
            A=core.Area(k,RAWC);return {L:importlib.import_module(L).make(A) for L in LAYERS}
        new=make();s=lambda o:json.dumps(o,sort_keys=True);same={L:s(o)==s(p) for (L,o),p in zip(new.items(),make().values())}
        new=json.loads(s(new));new={L:new[L] for L in LAYERS};W=check.World(k,core.S,core.HAND);src={L:[q['g'] for q in SRC[L](RAWC,k)] for L in SRC};src['objects']=[q[1:3] for q in RAWC.objects(k)];F=check.faults(W,new,src);notes=[];loop=[];things=[check.outline(q)[0] for v in new.values() for q in v['items'] if q['parts']]
        for turn in(1,2,3):          # the correction loop: the validator's words go back to the builder, and what it corrects is judged again
            bad={}
            for l,i,s_ in F:
                if l=='feet' and i:bad[int(i[1:])]=bad.get(int(i[1:]),'')+s_.split(': ',1)[1]+'; '
            if not bad:break
            loop.append(len(bad));P=new['feet']['feet'];fx=importlib.import_module('feet').fix
            for i,s_ in bad.items():P[i]=fx(P[i],s_,turn) if turn<3 else None
            gone=sum(q is None for q in P);new['feet']['feet']=[q for q in P if q is not None]
            if gone:new['feet']['skip']['could not be put right']=new['feet']['skip'].get('could not be put right',0)+gone
            F=[f_ for f_ in F if f_[0]!='feet']+check.footed(W,'feet',new['feet']['feet'],things,[q for v in new.values() for q in v.get('walls') or []])
        if 'feet' in new:new['feet']['loop']=loop
        for L in LAYERS:
            o=new[L];bad={i for l,i,_ in F if l==L and i is not None};whole=[t for l,i,t in F if l in(L,'*') and i is None];n=len(o['items'])+len(o['set'])+len(o.get('walls',[]))+len(o.get('look',{}))+len(o.get('feet',[]))+len(o.get('lamps',[]))+len(o.get('posts',[]));why=None;was=old.get(L)
            if not same[L]:why='came out differently the second time'
            elif whole:why='; '.join(whole[:3])
            elif len(bad)>max(2,.04*n):why=f'{len(bad)} of {n} items at fault, e.g. '+next(t for l,i,t in F if l==L and i is not None)
            elif was and len(was['items'])>9 and len(o['items'])-sum(isinstance(i,int) for i in bad)<.8*len(was['items']) and not FORCE and was.get('code')==key['code',L]:why=f"only {n-len(bad)} things, {len(was['items'])} before"
            if why:notes.append((L,why));new[L]=dict(was or {'set':{},'items':[],'skip':{},'src':0},refused=why,key=key[L],code=(was or {}).get('code'));continue
            o['items']=[q for i,q in enumerate(o['items']) if i not in bad];o['set']={i:v for i,v in o['set'].items() if i not in bad}
            if 'walls' in o:o['walls']=[q for i,q in enumerate(o['walls']) if f'w{i}' not in bad]
            if 'lamps' in o:m_=len(o['lamps']);o['lamps'],o['posts']=[q for i,q in enumerate(o['lamps']) if f'p{i}' not in bad],[q for i,q in enumerate(o['posts']) if f'p{i+m_}' not in bad]
            if 'feet' in o:o['feet']=[q for i,q in enumerate(o['feet']) if f'f{i}' not in bad]
            if 'look' in o:o['look']={i:v for i,v in o['look'].items() if f'l{i}' not in bad}
            o['out']=[t for l,i,t in F if l==L and i is not None][:20];o['key']=key[L];o['code']=key['code',L]
        left=check.faults(W,new,src);miss=check.selftest(W,new,src)
        # a refused layer may lean on an old version of another: whatever still clashes goes
        for l,i in sorted({(l,i) for l,i,_ in left if i is not None},key=lambda a:(isinstance(a[1],str),a[1] if isinstance(a[1],int) else int(a[1].lstrip('wlfp'))),reverse=True):(new[l]['lamps']+new[l]['posts'] and (new[l]['posts'].pop(int(i[1:])-len(new[l]['lamps'])) if int(i[1:])>=len(new[l]['lamps']) else new[l]['lamps'].pop(int(i[1:])))) if str(i)[0]=='p' else new[l]['feet'].pop(int(i[1:])) if str(i)[0]=='f' else new[l]['look'].pop(i[1:]) if str(i)[0]=='l' else new[l]['walls'].pop(int(i[1:])) if str(i)[0]=='w' else new[l]['set' if isinstance(i,str) else 'items'].pop(i)
        left=[x for x in left if x[1] is None]
        os.makedirs(G,exist_ok=True);json.dump(new,open(f+'.part','w'),ensure_ascii=False,separators=(',',':'));os.rename(f+'.part',f)
        return k,{'s':round(time.time()-t),'refused':notes,'missed':miss,'left':[x[2] for x in left]}
    except Exception:return k,{'crash':traceback.format_exc()[-900:]}
def report():
    from collections import Counter
    T={L:Counter() for L in LAYERS};sk={L:Counter() for L in LAYERS};ks=Counter();R=[];ref=[];O=[]
    for k in core.areas():
        f=f'{G}{k}.json'
        if not os.path.exists(f):continue
        d=json.load(open(f));row=[k]
        for L in LAYERS:
            o=d.get(L,{'set':{},'items':[],'src':0,'skip':{}});n=len(o['items'])+len(o['set'])+len(o.get('drop',[]))+len(o.get('walls',[]))+len(o.get('look',{}))+len(o.get('feet',[]))+len(o.get('lamps',[]))+len(o.get('posts',[]));T[L]['made']+=n;T[L]['src']+=o['src'];sk[L].update(o['skip']);ks.update(i['kind'] for i in o['items']);row.append(str(n));O+=[f'{k} {t}' for t in o.get('out',[])]
            if 'refused' in o:ref.append(f"- {k} {L}: {o['refused']}")
        R.append('| '+' | '.join(row)+' |')
    t='# What the generators have built\n\nWritten by `mumbai/gen/run.py`; do not edit.\n\n| Layer | On the map | Built or changed |\n|---|---|---|\n'+'\n'.join(f"| {L} | {T[L]['src']} | {T[L]['made']} |" for L in LAYERS)
    t+='\n\nThings: '+', '.join(f'{v} {k}' for k,v in ks.most_common())+'\n\n## Not built, and why\n\n'+'\n'.join(f'- {L}: '+'; '.join(f'{v} {r}' for r,v in sk[L].most_common()) for L in LAYERS if sk[L])
    t+='\n\n## Taken out by the checks\n\n'+('\n'.join('- '+x for x in O) or 'Nothing.')+'\n\n## Layers refused (the last good version stays)\n\n'+('\n'.join(ref) or 'None.')+'\n\n## By area\n\n| Area | '+' | '.join(LAYERS)+' |\n|'+'---|'*(len(LAYERS)+1)+'\n'+'\n'.join(R)+'\n';open(G+'STATUS.md','w').write(t);return T,ks,O,ref
if __name__=='__main__':
    a=sys.argv[1:];FORCE='--force' in a;ks=[x for x in a if not x.startswith('--')] or core.areas();t=time.time();os.makedirs(G,exist_ok=True);RAWC=core.Raw();print('map read',round(time.time()-t),'s',flush=True);ks.sort(key=lambda k:-os.path.getsize(f'{core.S}{k}.json'));bad=0;did=0;tested=0
    with mp.get_context('fork').Pool(min(4,os.cpu_count() or 2),maxtasksperchild=4) as p:
        for k,r in p.imap_unordered(one,ks):
            if r is None:continue
            did+=1
            if r.get('crash') or r.get('missed') or r.get('left'):bad+=1
            tested+=r.get('missed')==[];print(k,json.dumps(r,ensure_ascii=False) if 'crash' not in r else r['crash'],flush=True)
    T,K,O,ref=report();print('areas done',did,'of',len(ks),'in',round(time.time()-t),'s;',{L:dict(v) for L,v in T.items()},dict(K),'taken out',len(O),'refused',len(ref),'self-tests passed',tested)
    sys.exit(1 if bad or did>5 and not tested else 0)
