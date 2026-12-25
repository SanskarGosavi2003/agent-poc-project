# pick.py tag -> cand_<tag>.json : best cut of each board, duplicates merged; review sheets rv_<tag>_<n>.png
import json,sys,glob,numpy as np,cv2
from sheet import sheet
tag=sys.argv[1];A=[b for f in sorted(glob.glob(f'bd_{tag}_*.json')) for b in json.load(open(f))]
def feat(b):
    I=cv2.imread(b['f']);b['a']=I.shape[1]/I.shape[0];S=cv2.resize(I,(48,16),interpolation=cv2.INTER_AREA);L=cv2.cvtColor(S,cv2.COLOR_BGR2LAB).astype(np.float32);b['L']=(L-L.mean((0,1))*[1,0,0]).ravel();return b
def q(b):
    r=min(b['px'],b['py'],110)/110;return .9*r+.35*b['fit']+.12*b['ed']-.5*abs(b['sl'])-.02*b['dl']+min(b['sh'],60)/150+.15*min(1.5,b['h'])
A=[feat(b) for b in A if b['px']>=16 and b['py']>=22 and .28<=b['h']<=3.4 and .8<=b['w']<=11 and b['ed']>=2 and b['w']/b['h']>.55 and b['sh']>5]
A.sort(key=lambda b:-q(b));K=[]
for b in A:
    d=0
    for k in K:
        if k['side']==b['side'] and abs(k['z']-b['z'])<7 and abs(k['y']-b['y'])<1.3:
            same=np.abs(k['L']-b['L']).mean()<17
            ov=abs(k['z']-b['z'])<(k['w']+b['w'])*.3 and abs(k['y']-b['y'])<(k['h']+b['h'])*.35
            if same or ov:d=1;k['n']+=1;k['zs'].append(b['z']);k['ys'].append(b['y']);break
    if not d:b['n']=1;b['zs']=[b['z']];b['ys']=[b['y']];K.append(b)
for b in K:b['z']=round(float(np.median(b['zs'])),2);b['q']=round(float(q(b)),2);[b.pop(k) for k in('L','zs','ys')]
K.sort(key=lambda b:(b['side'],b['z']));json.dump(K,open(f'cand_{tag}.json','w'));print(len(A),'usable cuts ->',len(K),'boards')
N=130
for j in range(0,len(K),N):sheet(list(enumerate(K))[j:j+N],f'rv_{tag}_{j//N}.png')
