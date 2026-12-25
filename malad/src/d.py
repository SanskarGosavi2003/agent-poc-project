import pyarrow.parquet as pq,collections as C
from shapely import wkb
X0,Y0,X1,Y1=72.8055,19.1675,72.8785,19.2055
for t in('infrastructure','land_use','water','building_part','building','segment'):
    R=[r for r in pq.read_table(t+'.parquet').to_pylist() if r['bbox']['xmax']>X0 and r['bbox']['xmin']<X1 and r['bbox']['ymax']>Y0 and r['bbox']['ymin']<Y1]
    if t=='building':
        print(t,len(R),{k:sum(r[k] is not None for r in R) for k in('height','num_floors','roof_shape','facade_color','facade_material','roof_color','roof_material','has_parts','class','names')});print(C.Counter(r['class'] for r in R).most_common(25));continue
    if t=='segment':
        print(t,{k:sum(bool(r[k]) for r in R) for k in('road_surface','width_rules','speed_limits','names','prohibited_transitions')});print(C.Counter(r['subclass'] for r in R).most_common(9));continue
    print(t,len(R),C.Counter((r['class'],wkb.loads(r['geometry']).geom_type) for r in R).most_common(45))
