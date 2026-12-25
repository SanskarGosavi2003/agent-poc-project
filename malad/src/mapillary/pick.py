# pick.py tag -> cand_<tag>.json : best cut of each board, duplicates merged; review sheets rv_<tag>_<n>.png
import json,sys,glob,numpy as np,cv2

def review(B,out,W=1990,rh=172,mw=480):
    rows=[];r=[];x=0
    for k,b in B:
        I=cv2.imread(b['f']);s=min((rh-20)/I.shape[0],mw/I.shape[1]);x0,t0,x1,t1=[int(v*s) for v in b['bx']];I=cv2.resize(I,(int(I.shape[1]*s),int(I.shape[0]*s)),interpolation=cv2.INTER_AREA)
        cv2.rectangle(I,(x0,t0),(x1-1,t1-1),(60,255,60),1);w=I.shape[1]
        if x+w+8>W:rows.append(r);r=[];x=0
        r.append((x,I,k,b));x+=w+8
    rows.append(r);S=np.full((rh*len(rows),W,3),30,np.uint8)
    for j,r in enumerate(rows):
        for x,I,k,b in r:
            h,w=I.shape[:2];S[j*rh+16:j*rh+16+h,x:x+w]=I;cv2.putText(S,str(k),(x,j*rh+12),0,.5,(80,255,255),1)
            for q in range(1,10):
                cv2.line(S,(x+w*q//10,j*rh+16),(x+w*q//10,j*rh+16+(9 if q==5 else 5)),(80,255,255),1);cv2.line(S,(x,j*rh+16+h*q//10),(x+(9 if q==5 else 5),j*rh+16+h*q//10),(80,255,255),1)
    cv2.imwrite(out,S);print(out,S.shape)
tag=sys.argv[1];A=[b for f in sorted(glob.glob(f'bd_{tag}_*.json')) for b in json.load(open(f))]
def XZ(b):u=b.get('u',[0,1]);return b['x']*u[1]+b['z']*u[0],-b['x']*u[0]+b['z']*u[1]
def feat(b):
    I=cv2.imread(b['f']);x0,t0,x1,t1=b['bx'];I=I[t0:t1,x0:x1];b['a']=I.shape[1]/I.shape[0];S=cv2.resize(I,(48,16),interpolation=cv2.INTER_AREA);L=cv2.cvtColor(S,cv2.COLOR_BGR2LAB).astype(np.float32);b['L']=(L-L.mean((0,1))*[1,0,0]).ravel();return b
def q(b):
    r=min(b['px'],b['py'],110)/110;return .9*r+.35*b['fit']+.12*b['ed']-.5*abs(b['sl'])-.02*b['dl']+min(b['sh'],60)/150+.15*min(1.5,b['h'])
A=[feat(b) for b in A if b['px']>=16 and b['py']>=22 and .28<=b['h']<=3.4 and .8<=b['w']<=11 and b['ed']>=2 and b['w']/b['h']>.55 and b['sh']>5 and b['w']*b['h']>.35]
A.sort(key=lambda b:-q(b));K=[]
for b in A:
    d=0
    for k in K:
        dz=np.hypot(XZ(k)[0]-XZ(b)[0],XZ(k)[1]-XZ(b)[1]) if k.get('u')!=b.get('u') else abs(k['z']-b['z'])
        if k['n0'][0]*b['n0'][0]+k['n0'][1]*b['n0'][1]>.7 and dz<7 and abs(k['y']-b['y'])<1.3:
            same=np.abs(k['L']-b['L']).mean()<17
            ov=dz<(k['w']+b['w'])*.3 and abs(k['y']-b['y'])<(k['h']+b['h'])*.35
            if same or ov:d=1;k['n']+=1;k['zs'].append(b['z'] if k.get('u')==b.get('u') else k['z']);k['ys'].append(b['y']);break
    if not d:b['n']=1;b['zs']=[b['z']];b['ys']=[b['y']];K.append(b)
for b in K:b['z']=round(float(np.median(b['zs'])),2);b['q']=round(float(q(b)),2);[b.pop(k) for k in('L','zs','ys')]
K.sort(key=lambda b:(b['side'],b['z']));json.dump(K,open(f'cand_{tag}.json','w'));print(len(A),'usable cuts ->',len(K),'boards')
N=72
for j in range(0,len(K),N):review(list(enumerate(K))[j:j+N],f'rv_{tag}_{j//N}.png')
