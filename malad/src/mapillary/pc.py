import json,zlib,sys,numpy as np
from cam import *
def load(tag):
    M=json.load(open(f'meta_{tag}.json'));out={};err=[]
    for ci in {m['cl'] for m in M.values() if 'cl' in m}:
        r=json.loads(zlib.decompress(open(f'cl/{ci}.z','rb').read()));r=r[0] if isinstance(r,list) else r;L=r['reference_lla'];x0,y0=P(L['longitude'],L['latitude'])
        x1,_=P(L['longitude']+.001,L['latitude']);_,y1=P(L['longitude'],L['latitude']+.001);kx=(x1-x0)/(111320*np.cos(np.radians(L['latitude']))*.001);ky=(y1-y0)/110650/.001
        p=np.array([q['coordinates'] for q in r['points'].values()]).reshape(-1,3);c=np.array([q['color'] for q in r['points'].values()]).reshape(-1,3)
        S={}
        for i,s in r['shots'].items():
            R=rot(s['rotation']);o=-R.T@np.array(s['translation']);S[i]=(R,np.array([x0-cx+o[0],o[2],cy-y0-o[1]]),r['cameras'][s['camera']],s)
        out[ci]=(np.stack([x0-cx+p[:,0],p[:,2],cy-y0-p[:,1]],1),c,S)
    return M,out
if __name__=='__main__':
    M,C=load(sys.argv[1]);ids=0;d=[]
    for ci,(p,c,S) in C.items():
        for i,(R,o,k,s) in S.items():
            m=M.get(i)
            if m:
                q=Cam(m);d.append(np.hypot(q.x-o[0],q.z-o[2]));ids+=1
    print('shots matched by id',ids,'pose mismatch m',np.percentile(d,[50,90,99]) if d else '')
    s=next(iter(C.values()))[2];i=next(iter(s));print(i,list(s[i][3])[:12],s[i][2])
    from PIL import Image,ImageDraw
    B=json.load(open(O_+'buildings.json'));Rd=json.load(open(O_+'roads.json'))
    X0,Z0,X1,Z1=map(float,sys.argv[3:7]);k=float(sys.argv[7]);W,H=int((X1-X0)*k),int((Z1-Z0)*k);im=Image.new('RGB',(W,H),(20,20,24));dr=ImageDraw.Draw(im)
    for r in Rd:
        co=r[5];w=(r[7] if len(r)>7 and r[7] else 60)/10
        dr.line([((co[j]/10-X0)*k,(co[j+1]/10-Z0)*k) for j in range(0,len(co),2)],fill=(60,60,66),width=max(1,int(w*k)))
    for b in B:
        co=b[5];q=[((co[j]/10-X0)*k,(co[j+1]/10-Z0)*k) for j in range(0,len(co),2)]
        if len(q)>2 and any(0<a<W and 0<e<H for a,e in q):dr.polygon(q,outline=(90,140,255) if not(len(b)>6 and b[6]=='front') and b[0]!=5 else (60,220,120))
    a=np.array(im)
    for ci,(p,c,S) in C.items():
        m=(p[:,1]>1)&(p[:,1]<30);u=((p[m,0]-X0)*k).astype(int);v=((p[m,2]-Z0)*k).astype(int);g=(u>=0)&(u<W)&(v>=0)&(v<H);np.maximum.at(a,(v[g],u[g]),np.array([255,90,60],np.uint8))
        for R,o,_,_ in S.values():
            u,v=int((o[0]-X0)*k),int((o[2]-Z0)*k)
            if 0<=u<W-2 and 0<=v<H-2:a[v:v+3,u:u+3]=(255,240,60)
    Image.fromarray(a).save(sys.argv[2])
