"""apply.py: puts the generated layers on the areas: work/base + work/gen -> work/page/s. Things (temples, tanks …) go on with the landmarks, see src/lm/build.cjs. Needs nothing but Python."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))+'/../work/';os.makedirs(H+'page/s',exist_ok=True);n=0
for f in sorted(os.listdir(H+'base')):
    q=json.load(open(H+'base/'+f));g=H+'gen/'+f
    if os.path.exists(g):
        for o in json.load(open(g)).values():
            for i,(k,h) in o['set'].items():q['buildings.json'][int(i)][:2]=[k,h];n+=1
    json.dump(q,open(H+'page/s/'+f,'w'),ensure_ascii=False,separators=(',',':'))
print('generated layers put on',n,'buildings')
