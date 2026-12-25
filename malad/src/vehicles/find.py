import json,gzip,glob,re,sys
P=json.load(gzip.open('paths.json.gz'))
rx={'auto':r'rickshaw|tuk.?tuk|bajaj|auto.?ricksha','maruti':r'maruti|suzuki (swift|dzire|alto|wagon|ertiga|baleno|celerio|omni)|wagon ?r\b|hyundai (i10|i20|creta|santro|eon)|tata (nano|indica|sumo|nexon|ace|tiago|safari|407)|mahindra|innova|honda city|premier padmini|ambassador','bike':r'royal enfield|pulsar|hero honda|splendor|activa\b|vespa|scooter|bajaj|\bktm\b|motorbike|motorcycle','bus':r'\bbus\b|ashok leyland|\bbest bus','truck':r'tata|mini ?truck|pickup truck|delivery van|eicher|tempo','car':r'hatchback|\bsedan\b|\bsuv\b|toyota|hyundai|volkswagen polo|kia '}
out=[]
for f in sorted(glob.glob('meta/*.gz')):
    for u,m in json.load(gzip.open(f)).items():
        t=(m['name'] or '')+' '+' '.join(x['name'] for x in m.get('tags',[]))
        for k,r in rx.items():
            if re.search(r,t,re.I):out.append((k,u,m['name'],m.get('license'),m.get('likeCount',0),m.get('faceCount'),m['user'].get('username') if m.get('user') else '',P.get(u)))
json.dump(out,open('cand.json','w'))
import collections;print(collections.Counter(o[0] for o in out))
for k in('auto','maruti'):
    print('==',k)
    for o in sorted([o for o in out if o[0]==k],key=lambda o:-o[4])[:45]:print(o[1][:8],(o[2]or'')[:45],o[3],'likes',o[4],'faces',o[5],o[6])
