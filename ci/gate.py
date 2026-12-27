"""gate.py audit.json [--write]: says whether a build may be published. Compares what ramp.cjs measured with ci/limits.json; --write sets new limits from this build (only on purpose)."""
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__));A=json.load(open(sys.argv[1]));F=H+'/limits.json';KEYS=['wall','pole','metro','rail','solid','stuck']
# every area also shows a strip of its neighbours; a fault there is the neighbour's and is counted in its own area, so that each spot counts once
own=lambda e:abs(e[0])<=3866 and abs(e[1])<=2056
now={k:{q:sum(own(e) for e in a[q]) for q in KEYS if q in a} for k,a in A.items()}
print('in the strips:',{q:sum(not own(e) for a in A.values() for e in a.get(q,[])) for q in KEYS})
if '--write' in sys.argv:
    json.dump(now,open(F,'w'),indent=0,sort_keys=True);print('limits written for',len(now),'areas');sys.exit()
L=json.load(open(F));bad=[]
for k in json.load(open(H+'/../mumbai/src/names.json')):
    if k not in A:bad.append(f'{k}: not checked');continue
    bad+=[f'{k}: {e}' for e in [e for e in A[k].get('er',[]) if not e.startswith('404 /lm/')][:3]]   # most areas have no landmark file
    for q,m in L[k].items():
        n=now[k].get(q);room=max(15,m*.35) if q=='stuck' else 0   # traffic shifts a little with any change to the streets
        if n is None or n>m+room:bad.append(f'{k}: {q} {n}, allowed {int(m+room)}')
TOTAL=1500   # stuck vehicles in the whole city: 1093 on 26 Dec 2026 after the roundabout and full-street rules (2276 before); one area alone swings by a third with the luck of the traffic, the sum does not
n=sum(a.get('stuck',0) for a in now.values())
if n>TOTAL:bad.append(f'city: stuck {n}, allowed {TOTAL}')
print('areas checked',len(A),'; totals',{q:sum(a.get(q,0) for a in now.values()) for q in KEYS})
print('\n'.join(['NOT OK']+bad) if bad else 'OK to publish');sys.exit(bool(bad))
