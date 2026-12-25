import sys,json
from pyproj import Transformer
P=Transformer.from_crs(4326,32643,always_xy=True).transform;I=Transformer.from_crs(32643,4326,always_xy=True).transform
cx,cy=P((72.8055+72.8785)/2,(19.1675+19.2055)/2)
if __name__=='__main__':
    o=[]
    for n,x,z,h,*r in json.loads(sys.argv[1]):
        lo,la=I(cx+x,cy-z);o.append([n,round(la,6),round(lo,6),h]+r)
    print(json.dumps(o))
