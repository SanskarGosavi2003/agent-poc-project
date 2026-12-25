# lane_road.py: Khandwala Road's north half moved onto its real line (about 9 m of carriageway), read off the overhead picture. Run once on roads.json.
import json,os
p=os.path.dirname(os.path.abspath(__file__))+'/../roads.json';R=json.load(open(p))
N={-2960:11205,-3145:11215,-3331:11222,-3517:11228,-3708:11236,-3899:11242}
for r in R:
    if r[4]=='Khandwala Road' and -4090 in r[5]:
        c=r[5]
        for i in range(0,len(c),2):c[i]=N.get(c[i+1],c[i])
        r[7]=90
    elif r[4]=='Khandwala Road':
        c=r[5]
        if c[-1]==-2960:c[-2]=N[-2960]
json.dump(R,open(p,'w'),separators=(',',':'),ensure_ascii=False)
