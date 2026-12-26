# lightcmp.py folder out variants(comma) names(comma): brightness levels and colour of the pictures against each variant, and one sheet
import sys
from PIL import Image
import numpy as np
d,o,V,N=sys.argv[1],sys.argv[2],sys.argv[3].split(','),sys.argv[4].split(',')
def st(f):
    a=np.asarray(Image.open(f).convert('RGB').resize((600,350))).astype(float);m=a.max(2)
    return np.r_[np.percentile(a@[.2126,.7152,.0722],[2,10,25,50,75,90,98]),a.reshape(-1,3).mean(0),100*np.where(m>0,(m-a.min(2))/np.maximum(m,1),0).mean()]
P=np.array([st(f'ref/{d}/{n}.jpg') for n in N]);print('levels 2 10 25 50 75 90 98 | R G B | saturation');print('photo',P.mean(0).round().astype(int))
S=Image.new('RGB',(480*(len(V)+1),280*len(N)))
for j,n in enumerate(N):S.paste(Image.open(f'ref/{d}/{n}.jpg').convert('RGB').resize((480,280)),(0,280*j))
for i,v in enumerate(V):
    Q=np.array([st(f'l_{v}_{n}.png') for n in N]);print(v,Q.mean(0).round().astype(int),'mean gap %.1f'%np.abs(Q-P).mean())
    for j,n in enumerate(N):S.paste(Image.open(f'l_{v}_{n}.png').convert('RGB').resize((480,280)),(480*(i+1),280*j))
S.save(o)
