import json,cv2,numpy as np,sys
r=[]
for t in sys.argv[2:]:
    K=json.load(open(f'cand_{t}.json'))
    for k,c in json.load(open(f'ok_{t}.json')):
        I=cv2.imread(K[k]['f']);h,w=I.shape[:2];I=I[int(c[1]*h):int(c[3]*h),int(c[0]*w):int(c[2]*w)];s=min(240/I.shape[1],74/I.shape[0]);I=cv2.resize(I,None,fx=s,fy=s);r.append((f'{t}{k}',I))
S=np.zeros((92*((len(r)+6)//7),1736,3),np.uint8)
for i,(n,I) in enumerate(r):
    y,x=i//7*92,i%7*248;S[y+14:y+14+I.shape[0],x:x+I.shape[1]]=I;cv2.putText(S,n,(x,y+11),0,.4,(0,255,255),1)
cv2.imwrite(sys.argv[1],S);print(len(r),S.shape)
