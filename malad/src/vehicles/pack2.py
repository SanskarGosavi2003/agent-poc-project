# pack2.py: puts the Pulsar, RX and Dio (conv.js output in work/veh/out) into veh.json, and their pictures into the free and old bike cells of vatlas.webp
import json,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));M=H+'/../../';W=M+'work/veh/out/'
V=json.load(open(M+'veh.json'));cl=lambda q:{a:b for a,b in q.items() if a not in('t','full','v')}
for n in('bike','rx','scoot'):
    j=json.load(open(W+n+'.json'));V[n]=dict(len=j['len'],w=j['w'],h=j['h'],mid=cl(j['mid']),wh=j['wh'],body=cl(j['body']),wheel=[cl(w) for w in j['wheel']])
json.dump(V,open(M+'veh.json','w'),separators=(',',':'))
a=Image.open(M+'vatlas.webp').convert('RGB');b=Image.open(W+'atlas.png').convert('RGB')
for x in range(4):
    c=(x*512,1024,x*512+512,1536);a.paste(b.crop(c),c)
a.save(M+'vatlas.webp',quality=88,method=6);print(os.path.getsize(M+'veh.json'),os.path.getsize(M+'vatlas.webp'))
