import json,base64,numpy as np,cv2,sys
V=json.load(open('/home/user/agent-poc-project/malad/veh.json'))['auto'];H=np.full((420,1500,3),200,np.uint8)
d=V['hi'];b=lambda k,t:np.frombuffer(base64.b64decode(d[k]),t);P=b('p',np.int16).reshape(-1,3)/1000.;C=b('c',np.uint8).reshape(-1,3).astype(float);I=b('i',np.uint16).reshape(-1,3)
if len(sys.argv)>1:
    lo,hi=P.min(0),P.max(0);h=(P[:,1]-lo[1])/(hi[1]-lo[1]);z=(P[:,2]-lo[2])/(hi[2]-lo[2]);c=C/255.;yl=(c[:,0]>c[:,1])&(c[:,1]>c[:,2]*1.7)&(c[:,0]>.12)
    print('range',lo,hi,'yellow',yl.sum(),len(yl),'hist h',np.histogram(h[yl],10)[0],'z',np.histogram(z[yl],10)[0])
    keep=((h>.3)&(h<.52))|((z>.72)&(h>.3)&(h<.86));C[yl&~keep]=[16,17,18]
for k,a in enumerate([.6,2.5,1.57]):
    R=np.array([[np.cos(a),0,-np.sin(a)],[0,1,0],[np.sin(a),0,np.cos(a)]]);q=P@R.T;s=230;x=250+500*k+q[:,0]*s;y=400-(q[:,1]-P[:,1].min())*s-q[:,2]*20
    n=np.cross(q[I[:,1]]-q[I[:,0]],q[I[:,2]]-q[I[:,0]]);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    for t in np.argsort(q[I,2].mean(1)):
        f=I[t];
        if n[t,2]<0:continue
        cv2.fillConvexPoly(H,np.stack([x[f],y[f]],1).astype(np.int32),(np.sqrt(C[f].mean(0)/255)*255*(.55+.45*max(0,n[t]@[.3,.7,.6])))[::-1].tolist())
cv2.imwrite('/tmp/claude-0/s/559722869345/scratchpad/out/auto.png',H)
