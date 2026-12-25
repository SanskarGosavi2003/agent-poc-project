# ride.py: seats the open-source crowd people (Microsoft Rocketbox, MIT; crowd.json) on the motorbike, scooter and auto. Writes riders.json: ready-posed meshes using the crowd picture.
import json,base64,sys,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__));M=os.path.join(H,'..','..');J=json.load(open(M+'/crowd.json'))
B=['Pelvis','Spine','Spine1','Spine2','Neck','Head','L_Clavicle','L_UpperArm','L_Forearm','L_Hand','R_Clavicle','R_UpperArm','R_Forearm','R_Hand','L_Thigh','L_Calf','L_Foot','R_Thigh','R_Calf','R_Foot'];I={b:i for i,b in enumerate(B)}
PAR={'Spine':'Pelvis','Spine1':'Spine','Spine2':'Spine1','Neck':'Spine2','Head':'Neck','L_Thigh':'Pelvis','R_Thigh':'Pelvis'}
for s in 'LR':PAR.update({s+'_Clavicle':'Spine2',s+'_UpperArm':s+'_Clavicle',s+'_Forearm':s+'_UpperArm',s+'_Hand':s+'_Forearm',s+'_Calf':s+'_Thigh',s+'_Foot':s+'_Calf'})
u=lambda s,d:np.frombuffer(base64.b64decode(s),d)
AN=u(J['anim'],'<f4').reshape(len(J['cast']),J['frames'],20,3,4).astype(float)
def mesh(o):
    p=u(o['p'],'<i2').reshape(-1,3)/1e4;w=u(o['w'],'u1').reshape(-1,4).astype(float);return dict(p=p,n=u(o['n'],'i1').reshape(-1,3)/127,u=u(o['u'],'<u2').reshape(-1,2),j=u(o['j'],'u1').reshape(-1,4),w=w/w.sum(1,keepdims=True),i=u(o['i'],'<u2'))
def joints(c,m):
    # a joint is the point both bones move alike through the walk; the free direction along the hinge comes from the skin around it
    P={};W=np.zeros((len(m['p']),20))
    for k in range(4):np.add.at(W,(np.arange(len(W)),m['j'][:,k]),m['w'][:,k])
    for b,a in PAR.items():
        A=AN[c,:,I[a]]-AN[c,:,I[b]];s=W[:,I[a]]*W[:,I[b]];g=(m['p']*s[:,None]).sum(0)/s.sum() if s.sum()>.2 else m['p'][W[:,I[b]]>.3].mean(0)
        L=np.vstack([A[:,:,:3].reshape(-1,3),np.eye(3)*.02]);R=np.concatenate([-A[:,:,3].reshape(-1),g*.02]);P[b]=np.linalg.lstsq(L,R,rcond=None)[0]
    return P,W
nz=lambda v:v/np.linalg.norm(v)
def frame(d,h):
    d=nz(d);x=nz(np.cross(d,h));return np.stack([d,x,np.cross(d,x)],1)
def rx(a):c,s=np.cos(a),np.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def limb(S,T,a,b,pole):
    v=T-S;d=min(np.linalg.norm(v),(a+b)*.995);n=nz(v);x=(a*a-b*b+d*d)/(2*d);h=np.sqrt(max(a*a-x*x,0));q=nz(pole-n*(pole@n));return S+n*x+q*h,S+n*d
def pose(c,m,q):
    s_=q['s'];q=dict(q,**{k:list(np.array(q[k])/s_) for k in('hip','foot','hand')})
    P,W=joints(c,m);R=np.zeros((20,3,3));O=np.zeros((20,3));hip=(P['L_Thigh']+P['R_Thigh'])/2;k=q.get('k',1.)
    def put(b,rot,at):R[I[b]]=rot;O[I[b]]=at-rot@P.get(b,hip)
    seat=np.array(q['hip']);R0=rx(q['lean']*.5);R[0]=R0;O[0]=seat-R0@hip;pt=lambda b,x:R[I[b]]@x+O[I[b]]
    for b,l in(('Spine',.7),('Spine1',.9),('Spine2',1.),('Neck',.6),('Head',.15)):put(b,rx(q['lean']*l),pt(PAR[b],P[b]))
    F=np.array([0,0,1.])
    for s,g in(('L',1),('R',-1)):
        sx=np.sign(P[s+'_Thigh'][0]) or g
        put(s+'_Clavicle',R[I['Spine2']],pt('Spine2',P[s+'_Clavicle']))
        for up,lo,en,tgt,pole,h in((s+'_Thigh',s+'_Calf',s+'_Foot',np.array(q['foot'])*[sx,1,1],np.array([sx*q.get('knee',.25),.5,1.]),F),(s+'_UpperArm',s+'_Forearm',s+'_Hand',np.array(q['hand'])*[sx,1,1],np.array([sx*.7,-.9,-.35]),F)):
            a,b=np.linalg.norm(P[lo]-P[up]),np.linalg.norm(P[en]-P[lo]);S=pt(PAR[up],P[up]);K,E=limb(S,tgt,a,b,pole);h2=np.cross(nz(K-S),nz(E-K));h2=h2 if np.linalg.norm(h2)>.05 else np.array([sx,0,0]);bend=np.cross(nz(P[lo]-P[up]),nz(P[en]-P[lo]))
            # hinge of both joints: left-right in the standing pose for legs, and for arms the elbow folds forward
            h0=np.array([1.,0,0]) if 'Thigh' in up else np.array([-1.,0,0]);
            if h2@h0<0 and 'Thigh' in up:h2=-h2
            if 'Arm' in up and h2@np.array([-1.,0,0])<0:h2=-h2
            put(up,frame(K-S,h2)@frame(P[lo]-P[up],h0).T,S);put(lo,frame(E-K,h2)@frame(P[en]-P[lo],h0).T,K)
            put(en,rx(.12) if 'Foot' in en else R[I[lo]],E)
    v=np.zeros_like(m['p']);n=np.zeros_like(v)
    for b in range(20):
        w=W[:,b:b+1]
        v+=w*(m['p']@R[b].T+O[b]);n+=w*(m['n']@R[b].T)
    v=v*s_
    return v,n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-6),pt('Head',P['Head'])*s_
SEAT={'bike':dict(hip=[0,1.0,-.27],lean=.3,foot=[.17,.36,-.06],hand=[.33,1.06,.24],knee=.2,s=.95),'rx':dict(hip=[0,.9,-.34],lean=.18,foot=[.17,.35,-.1],hand=[.27,1.08,.13],knee=.2,s=.95),'scoot':dict(hip=[0,.87,-.33],lean=.12,foot=[.12,.4,.16],hand=[.29,1.01,.21],knee=.1,s=.95),'auto':dict(hip=[0,.7,.02],lean=.2,foot=[.16,.36,.45],hand=[.24,.98,.45],knee=.25,s=.92)}
if __name__=='__main__':
    b=lambda a:base64.b64encode(a.tobytes()).decode();out={}
    for k,q in SEAT.items():
        L=[]
        for name in ['Male_Adult_02','Male_Adult_07','Male_Adult_10','Male_Adult_15']:
            c=J['cast'].index(name);o=[]
            for lv in 'hl':
                m=mesh(J['m'][c][lv]);v,n,hd=pose(c,m,q);o.append(dict(p=b(np.round(v*1e4).astype('<i2')),n=b(np.round(n*127).astype('i1')),u=b(m['u']),i=b(m['i'])));
            L.append(dict(m=o,head=[round(float(x),3) for x in hd]))
            print(k,name,'head',hd.round(2),'box',v.min(0).round(2),v.max(0).round(2))
        out[k]=L
    json.dump(out,open(M+'/riders.json','w'),separators=(',',':'));print(os.path.getsize(M+'/riders.json'))
