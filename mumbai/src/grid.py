"""The city as squares the size of the Malad page. Malad is (0,0); c counts east, r counts north. Local metres of a square = city metres minus its centre."""
from pyproj import Transformer
P=Transformer.from_crs(4326,32643,always_xy=True).transform;INV=Transformer.from_crs(32643,4326,always_xy=True).transform
CX,CY=P((72.8055+72.8785)/2,(19.1675+19.2055)/2);HX,HZ=3866,2056
W,S,E,N=72.77,18.885,72.99,19.285          # Greater Mumbai with a margin
def centre(c,r):return CX+c*2*HX,CY+r*2*HZ
def key(c,r):return f'{c}_{r}'
