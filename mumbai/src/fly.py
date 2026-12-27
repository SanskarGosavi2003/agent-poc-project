"""fly.py outFolder : the light model of all Mumbai that the start page flies over while the real city is being built. Two small gzip files:
fly0.bin  land and height every 100 m, main roads      fly1.bin  the largest buildings of the city as plain blocks, all of them round the starting place
Metres east and south of the middle of Malad; z is stored less OZ to fit 16 bits. Read by malad/src/fly.js."""
import json,os,sys,gzip,struct,math,numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__));S=H+'/../work/page/s/';Z=H+'/../../malad/';PX,PZ,OZ=3866,2056,13000;C=100;X0,Z0,W,D=-13000,-13500,360,520;START=(-1146,7*2*PZ-1456)
def area(k):
    c,r=map(int,k.split('_'));ox,oz=c*2*PX,-r*2*PZ
    if k=='0_0':d={f+'.json':json.load(open(Z+f+'.json')) for f in('base','buildings','roads')}
    else:d=json.load(open(f'{S}{k}.json'))
    b=d['base.json'];roads=[];B=[]
    for q in d['roads.json']:
        if q[2]>2 or (type(q[6])!=list and q[6] and q[6]<0):continue
        p=q[5];P=[(p[i]/10+ox,p[i+1]/10+oz) for i in range(0,len(p),2)];o=[P[0]]
        for a in P[1:-1]:
            if math.dist(a,o[-1])>70:o.append(a)
        o.append(P[-1]);roads+=[(*o[i],*o[i+1],q[2]) for i in range(len(o)-1) if math.dist(o[i],o[i+1])>4]
    for q in d['buildings.json']:
        if len(q)<6 or not q[5] or len(q[5])<6:continue
        p=np.array(q[5],float).reshape(-1,2)/10;e=np.roll(p,-1,0)-p;l=np.hypot(e[:,0],e[:,1]);u=e[l.argmax()]/(l.max() or 1);a=p@u;v=p@np.array([-u[1],u[0]]);w,t=np.ptp(a),np.ptp(v);h=q[2]/10
        m=u*(a.max()+a.min())/2+np.array([-u[1],u[0]])*(v.max()+v.min())/2;A=abs(np.dot(p[:,0],np.roll(p[:,1],-1))-np.dot(p[:,1],np.roll(p[:,0],-1)))/2;f=max(.55,min(1,math.sqrt(A/max(w*t,1))))
        if w*t>40:B.append((m[0]+ox,m[1]+oz,w*f,t*f,h,math.atan2(u[1],u[0])%math.pi,q[3] or 0))
    g,n,m=b['grid'];T=np.array(b['terrain'],float).reshape(m,n)/10;sea=[np.array(w,float).reshape(-1,2)/10+[ox,oz] for w in b['water'] if len(w)>5]
    F=d.get('far.json');return k,ox,oz,g,T,sea,roads,B,F and (ox,oz,{q:F[q] for q in('x','z','h','sea')})
if __name__=='__main__':
    out=sys.argv[1];N=json.load(open(H+'/names.json'));far=None
    with ProcessPoolExecutor(min(4,os.cpu_count() or 1)) as ex:R=list(ex.map(area,N))
    q=4;im=Image.new('L',(W*q,D*q),255);dr=ImageDraw.Draw(im);ht=np.zeros((D,W))
    # beyond the areas: the wide relief every pack carries; past that, open sea to the west and south
    gx=X0+(np.arange(W)+.5)*C;gz=Z0+(np.arange(D)+.5)*C;to=lambda P:[((x-X0)/C*q,(z-Z0)/C*q) for x,z in P];dr.rectangle([0,0,*to([(-2000,0)])[0][:1],D*q],fill=0);dr.rectangle([0,to([(0,34000)])[0][1],W*q,D*q],fill=0)
    fars=[a[8] for a in R if a[8]]
    for ox,oz,F in fars:dr.rectangle([*to([(F['x'][0]+ox,F['z'][0]+oz)])[0],*to([(F['x'][-1]+ox,F['z'][-1]+oz)])[0]],fill=255)
    for ox,oz,F in fars:
        fx,fz=np.array(F['x'],float)+ox,np.array(F['z'],float)+oz;fh=np.array(F['h'],float).reshape(len(fz),len(fx));I=np.where((gx>=fx[0])&(gx<=fx[-1]))[0];J=np.where((gz>=fz[0])&(gz<=fz[-1]))[0]
        ix=np.abs(gx[I][:,None]-fx).argmin(1);iz=np.abs(gz[J][:,None]-fz).argmin(1);ht[np.ix_(J,I)]=np.maximum(ht[np.ix_(J,I)],np.maximum(fh[np.ix_(iz,ix)],0)/10)
        for w in F['sea']:
            if len(w)>5:dr.polygon(to(np.array(w,float).reshape(-1,2)+[ox,oz]),fill=0)
    for k,ox,oz,g,T,sea,roads,B,_ in R:dr.rectangle([*to([(ox-PX,oz-PZ)])[0],*to([(ox+PX,oz+PZ)])[0]],fill=255)
    for k,ox,oz,g,T,sea,roads,B,_ in R:
        for w in sea:
            if len(w)>2:dr.polygon(to(w),fill=0)
        for j in np.where(abs(gz-oz)<=PZ)[0]:
            for i in np.where(abs(gx-ox)<=PX)[0]:ht[j,i]=T[min(int((gz[j]-oz+PZ)/g),T.shape[0]-1),min(int((gx[i]-ox+PX)/g),T.shape[1]-1)]
    land=np.asarray(im.resize((W,D),Image.BOX));ht=np.where(land<40,0,np.clip(ht,0,510))
    # nothing known beyond the relief: open sea to the west, land as it is to the east
    seg=sorted((r for a in R for r in a[6]),key=lambda r:r[4]);n0=sum(r[4]<2 for r in seg);B=[b for a in R for b in a[7]]
    near=[b for b in B if math.dist(b[:2],START)<1100];rest=sorted((b for b in B if math.dist(b[:2],START)>=1100),key=lambda b:-b[2]*b[3]*(b[4]+6))[:24000];BB=near+rest;print('areas',len(R),'road pieces',len(seg),'buildings',len(BB),'of',len(B),'top height',ht.max())
    s=np.array([(a,b-OZ,c,d-OZ) for a,b,c,d,_ in seg]).round().astype('<i2');cl=np.array([r[4] for r in seg],'u1')
    head=json.dumps(dict(x0=X0,z0=Z0,w=W,d=D,c=C,oz=OZ,n=n0)).encode();head+=b' '*(-len(head)%4)
    a=struct.pack('<I',len(head))+head+land.astype('u1').tobytes()+(ht/2).round().astype('u1').tobytes()+s[:n0].T.tobytes()+cl[:n0].tobytes()
    b=np.array(BB);pos=np.column_stack([b[:,0],b[:,1]-OZ]).round().astype('<i2');sz=np.column_stack([np.clip(b[:,2]/2,1,255),np.clip(b[:,3]/2,1,255),np.clip(b[:,4]/1.5,1,255),b[:,5]/math.pi*255]).round().astype('u1')
    c=b[:,6].astype(int);rgb=np.column_stack([c>>16&255,c>>8&255,c&255])
    e=struct.pack('<I',len(BB))+pos.T.tobytes()+sz.T.tobytes()+(rgb>>4<<4).astype('u1').T.tobytes()
    e+=b'\0'*(-len(e)%4)+struct.pack('<I',len(seg)-n0)+s[n0:].T.tobytes()+cl[n0:].tobytes()
    for n,v in(('fly0.bin',a),('fly1.bin',e)):open(f'{out}/{n}','wb').write(gzip.compress(v,9,mtime=0));print(n,os.path.getsize(f'{out}/{n}')//1024,'KB')
    if len(sys.argv)>2:Image.fromarray(np.dstack([land,np.clip(ht,0,255).astype('u1'),land])).save(sys.argv[2])
