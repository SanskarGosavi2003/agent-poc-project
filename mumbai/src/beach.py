"""beach.py overpass.json: beach outlines from OpenStreetMap (natural=beach|sand, 'out geom') -> beach.json, in city metres (x east, z south) for wide.py"""
import json,sys,os
from shapely.geometry import Polygon
from grid import P,CX,CY
O=[]
for e in json.load(open(sys.argv[1]))['elements']:
    for g in [e['geometry']] if e['type']=='way' else [m['geometry'] for m in e['members'] if m.get('role')=='outer' and m.get('geometry')]:
        if len(g)<4:continue
        q=[P(p['lon'],p['lat']) for p in g];p=Polygon([(x-CX,CY-y) for x,y in q]).buffer(0)
        for s in getattr(p,'geoms',[p]):
            s=s.simplify(2)
            if s.area>800:O.append([round(v) for c in list(s.exterior.coords)[:-1] for v in c])
json.dump(O,open(os.path.dirname(os.path.abspath(__file__))+'/beach.json','w'),separators=(',',':'));print(len(O),'beaches')
