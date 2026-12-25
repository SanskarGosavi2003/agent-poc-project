import pyarrow.parquet as pq,collections as C
B=pq.read_table('building.parquet').to_pylist();print(B[0].keys())
print('height',sum(b['height'] is not None for b in B),'floors',sum(b['num_floors'] is not None for b in B),C.Counter(b['sources'][0]['dataset'] for b in B),C.Counter(b['subtype'] for b in B).most_common(8))
print([b['names']['primary'] for b in B if b['names']][:150])
S=pq.read_table('segment.parquet').to_pylist();print(C.Counter((s['subtype'],s['class']) for s in S).most_common(30));print(S[0].keys())
P=pq.read_table('place.parquet').to_pylist();print(P[0].keys(),C.Counter(str(p.get('basic_category') or p.get('taxonomy'))[:40] for p in P).most_common(30))
for t in('land_use','land','water','infrastructure','land_cover'):
  R=pq.read_table(t+'.parquet').to_pylist();print(t,C.Counter((r['subtype'],r.get('class')) for r in R).most_common(25),[r['names']['primary'] for r in R if r.get('names')][:70])
