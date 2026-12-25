import json,sys,cv2,numpy as np
def sheet(B,out,W=1960,rh=104):
    rows=[];r=[];x=0
    for k,b in B:
        I=cv2.imread(b['f']);s=min((rh-16)/I.shape[0],330/I.shape[1]);I=cv2.resize(I,(max(8,int(I.shape[1]*s)),max(8,int(I.shape[0]*s))),interpolation=cv2.INTER_AREA);w=max(I.shape[1],44)+6
        if x+w>W:rows.append(r);r=[];x=0
        r.append((x,I,k));x+=w
    rows.append(r);S=np.full((rh*len(rows),W,3),40,np.uint8)
    for j,r in enumerate(rows):
        for x,I,k in r:S[j*rh+15:j*rh+15+I.shape[0],x:x+I.shape[1]]=I;cv2.putText(S,str(k),(x,j*rh+11),0,.42,(80,255,255),1)
    cv2.imwrite(out,S);print(S.shape)
if __name__=='__main__':
    B=json.load(open(sys.argv[1]));sheet(list(enumerate(B))[int(sys.argv[3]):int(sys.argv[4])],sys.argv[2])
