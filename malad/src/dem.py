import requests,numpy as np,io,math
from PIL import Image
z=13;f=lambda lo,la:((lo+180)/360*2**z,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*2**z)
a,b=f(72.80,19.215);c,d=f(72.885,19.155);xs=range(int(a),int(c)+1);ys=range(int(b),int(d)+1)
M=np.vstack([np.hstack([np.array(Image.open(io.BytesIO(requests.get(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png').content)).convert('RGB')).astype(float) for x in xs]) for y in ys])
E=M[...,0]*256+M[...,1]+M[...,2]/256-32768;np.savez('dem.npz',E=E,x=xs[0],y=ys[0],z=z);print(E.shape,E.min(),E.max())
