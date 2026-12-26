# ground height tiles for the city box -> work/raw/dem.npz
import requests,numpy as np,io,math,os
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image
from grid import W,S,E,N
z=13;f=lambda lo,la:((lo+180)/360*2**z,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*2**z)
a,b=f(W-.03,N+.02);c,d=f(E+.05,S-.02);xs=range(int(a),int(c)+1);ys=range(int(b),int(d)+1)
g=lambda q:np.array(Image.open(io.BytesIO(requests.get(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{q[0]}/{q[1]}.png',timeout=60).content)).convert('RGB')).astype('f4')
L=list(T(6).map(g,[(x,y) for y in ys for x in xs]));n=len(xs);M=np.vstack([np.hstack(L[i*n:i*n+n]) for i in range(len(ys))])
H=M[...,0]*256+M[...,1]+M[...,2]/256-32768;np.savez(os.path.dirname(os.path.abspath(__file__))+'/../work/raw/dem.npz',E=H,x=xs[0],y=ys[0],z=z);print('ground',H.shape,H.min(),H.max())
