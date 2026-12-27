"""margin.py outFolder [c_r …] : gives every area a strip of its neighbours, MG metres wide, in full detail. The page goes over to the next area just past the border; with the strips both areas show the same city around the car there, so nothing changes at the change-over.
Reads work/page/s/*.json (and malad/*.json as neighbour 0_0), writes the wider packs. The middle and the axes of an area stay as they were; its own things keep their places in the lists, the neighbours' follow after them.
Not taken over from neighbours: hand-matched photo boards (match, boards, survey)."""
import json,os,sys,io,base64,math,numpy as np,shapely
from concurrent.futures import ProcessPoolExecutor
from shapely.geometry import Polygon,box
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));S=H+'/../work/page/s/';Z=H+'/../../malad/';PX,PZ,MG,G=3866,2056,520,40;HX,HZ=PX+MG,PZ+MG
FILES='base buildings roads trees places site land extra'.split()
def pack(c,r):
    if (c,r)==(0,0):
        d={f+'.json':json.load(open(Z+f+'.json')) for f in FILES}
        for f,m in(('ground.jpg','jpeg'),('land.png','png')):d[f]=f'data:image/{m};base64,'+base64.b64encode(open(Z+f,'rb').read()).decode()
        return d
    p=f'{S}{c}_{r}.json';return json.load(open(p)) if os.path.exists(p) else None
pic=lambda s:Image.open(io.BytesIO(base64.b64decode(s.split(',',1)[1])))
inn=lambda x,z:abs(x)<=HX and abs(z)<=HZ
own=lambda x,z:abs(x)<=PX and abs(z)<=PZ
def parts(g):
    """simple rings of an area without holes: an area with a hole is cut in two through it"""
    o=[];todo=[g]
    while todo:
        q=todo.pop()
        if q.is_empty:continue
        if hasattr(q,'geoms'):todo+=[z for z in q.geoms if z.geom_type in('Polygon','MultiPolygon')];continue
        if q.geom_type!='Polygon' or q.area<20:continue
        if q.interiors:
            x=q.interiors[0].centroid.x;a,b,c,d=q.bounds;todo+=[q.intersection(box(a-1,b-1,x,d+1)),q.intersection(box(x,b-1,c+1,d+1))]
        else:o.append(q)
    return o
def main(k,out):
    c,r=map(int,k.split('_'));A=pack(c,r);B=A['base.json'];N={}
    for i in(-1,0,1):
        for j in(-1,0,1):
            if (i or j) and (d:=pack(c+i,r-j)):N[i,j]=d            # j counts southwards, as z does
    F=A['far.json'];fx,fz=np.array(F['x'],float),np.array(F['z'],float);fh=np.array(F['h'],float).reshape(len(fz),len(fx));sea=[Polygon(np.array(w,float).reshape(-1,2)).buffer(0) for w in F['sea']]
    miss=[box(max(-HX,-PX+i*2*PX),max(-HZ,-PZ+j*2*PZ),min(HX,PX+i*2*PX),min(HZ,PZ+j*2*PZ)) for i in(-1,0,1) for j in(-1,0,1) if (i or j) and (i,j) not in N]
    # ground heights
    g0,n0,m0=B['grid'];T=np.array(B['terrain'],float).reshape(m0,n0);e=MG//G;n1,m1=n0+2*e,m0+2*e;x=np.arange(n1)*G-HX;z=np.arange(m1)*G-HZ;X,Y=np.meshgrid(x,z)
    def lin(t,ox,oz,X,Y,sx,sz):
        u=np.clip((X-ox)/sx,0,t.shape[1]-1.001);v=np.clip((Y-oz)/sz,0,t.shape[0]-1.001);i=u.astype(int);j=v.astype(int);f=u-i;g=v-j
        return (t[j,i]*(1-f)+t[j,i+1]*f)*(1-g)+(t[j+1,i]*(1-f)+t[j+1,i+1]*f)*g
    O=lin(T,-PX,-PZ,X,Y,G,G);I=np.where(X<-PX,-1,np.where(X>PX,1,0));J=np.where(Y<-PZ,-1,np.where(Y>PZ,1,0))
    for i in(-1,0,1):
        for j in(-1,0,1):
            w=(I==i)&(J==j)
            if not(i or j) or not w.any():continue
            if (i,j) in N:
                b=N[i,j]['base.json'];t=np.array(b['terrain'],float).reshape(b['grid'][2],b['grid'][1]);O[w]=lin(t,-PX,-PZ,X[w]-i*2*PX,Y[w]-j*2*PZ,G,G)
            else:
                a=np.abs(fx[None,:]-X[w][:,None]).argmin(1);b=np.abs(fz[None,:]-Y[w][:,None]).argmin(1);h=fh[b,a];O[w]=np.where(h<-900,0,np.maximum(h,0))
    # the seam: neighbours measured their edge by themselves; let the step fade out over the strip
    L=lin(T,-PX,-PZ,np.clip(X,-PX,PX),np.clip(Y,-PZ,PZ),G,G)
    for a,b in N:
        w=(I==a)&(J==b);b_=N[a,b]['base.json'];t=np.array(b_['terrain'],float).reshape(b_['grid'][2],b_['grid'][1]);cx,cz=np.clip(X[w],-PX,PX),np.clip(Y[w],-PZ,PZ)
        D=np.hypot(X[w]-cx,Y[w]-cz);O[w]+=(L[w]-lin(t,-PX,-PZ,cx-a*2*PX,cz-b*2*PZ,G,G))*np.clip(1-D/160,0,1)
    B['grid']=[G,n1,m1];B['terrain']=[int(v) for v in np.rint(O).ravel()];B['half']=[HX,HZ]
    sh=lambda L,dx,dz:[round(v+(dz if q%2 else dx)) for q,v in enumerate(L)];mid=lambda L:(sum(L[0::2])/len(L[0::2])/10,sum(L[1::2])/len(L[1::2])/10)
    strip=lambda x,z:inn(x,z) and not own(x,z)
    # water: pieces that meet at a border become one, so that no bank rises there
    W=[(Polygon(np.array(w,float).reshape(-1,2)/10).buffer(0),y) for w,y in zip(B['water'],B['waterY'])]
    for(i,j),d in N.items():
        b=d['base.json'];W+=[(Polygon(np.array(w,float).reshape(-1,2)/10+[i*2*PX,j*2*PZ]).buffer(0),y) for w,y in zip(b['water'],b['waterY']) if len(w)>5]
    W=[(g,y) for g,y in W if g.intersects(box(-HX,-HZ,HX,HZ))];M=box(-HX,-HZ,HX,HZ);w0=[g for g,y in W if not y];w1=[(g,y) for g,y in W if y]
    w0+=[s.intersection(m) for s in sea for m in miss if s.intersects(m)]
    u=shapely.unary_union([g.buffer(.25,join_style=2) for g in w0]).buffer(-.25,join_style=2).intersection(M) if w0 else None;K=[(q,0) for q in parts(u)] if u is not None else []
    for g,y in w1:
        for q in parts(g.intersection(M)):K.append((q,y))
    ring=lambda q:[round(v*10) for p in list(q.exterior.coords)[:-1] for v in p[:2]]
    B['water']=[ring(q) for q,_ in K];B['waterY']=[y for _,y in K]
    # streets: the ones over a border are in both areas, point for point; their ends join the two nets
    R=A['roads.json'];nid=max([v for q in R for v in q[:2]] or [0])+1;key=lambda q,p,dx,dz:(q,round((p[0]+dx)/8),round((p[1]+dz)/8),round((p[-2]+dx)/8),round((p[-1]+dz)/8));E={key(q[2],q[5],0,0):q for q in R}
    def find(k0):
        for v in np.ndindex(3,3,3,3):
            q=E.get((k0[0],)+tuple(a+(0,1,-1)[b] for a,b in zip(k0[1:],v)))
            if q:return q
    rl=lambda q,L:(q[0],)+tuple(round(v/8) for v in(L[0],L[1],L[-2],L[-1]));rails={rl(q,q[2]) for q in B['rails']};rails2={rl(q,q[2]) for q in B['rails2']};BLD=A['buildings.json'];njoin=0
    for(i,j),d in N.items():
        ox,oz=i*2*PX,j*2*PZ;dx,dz=ox*10,oz*10;b=d['base.json'];mp={};ad=[]
        for q in d['roads.json']:
            p=q[5];X_=p[0::2];Z_=p[1::2]
            if max(X_)+dx<-HX*10 or min(X_)+dx>HX*10 or max(Z_)+dz<-HZ*10 or min(Z_)+dz>HZ*10:continue
            t=find(key(q[2],p,dx,dz)) if max(max(X_),-min(X_))>PX*10-50 or max(max(Z_),-min(Z_))>PZ*10-50 else None
            if t:mp[q[0]]=t[0];mp[q[1]]=t[1];njoin+=1
            else:ad.append(q)
        for q in ad:
            v=list(q)
            for a in(0,1):
                if q[a] not in mp:mp[q[a]]=nid;nid+=1
                v[a]=mp[q[a]]
            v[5]=sh(q[5],dx,dz);R.append(v);E[key(v[2],v[5],0,0)]=v
        ix={}
        for a,q in enumerate(d['buildings.json']):
            if len(q[5])<6:continue
            x_,z_=mid(q[5])
            if strip(x_+ox,z_+oz):v=list(q);v[5]=sh(q[5],dx,dz);ix[a]=len(BLD);BLD.append(v)
        pt=lambda q,a,s=1:strip(q[a]/s+ox,q[a+1]/s+oz)
        def mv(q,a,s=1):v=list(q);v[a]=round(q[a]+ox*s);v[a+1]=round(q[a+1]+oz*s);return v
        A['trees.json']+=[mv(q,0,10) for q in d['trees.json'] if pt(q,0,10)]
        for q in d['places.json']:
            if pt(q,2):
                v=mv(q,2)
                if len(v)>4 and v[4] and isinstance(v[4],list):v[4]=mv(v[4],0,10)
                if len(v)>5 and isinstance(v[5],dict) and 'b' in v[5]:v[5]=None
                A['places.json'].append(v)
        s,t=A['site.json'],d['site.json']
        for f,a in(('walls',1),('areas',2)):
            for q in t.get(f,[]):
                if strip(mid(q[a])[0]+ox,mid(q[a])[1]+oz):v=list(q);v[a]=sh(q[a],dx,dz);s[f].append(v)
        for f in('pylons','masts','stops','gates'):s.setdefault(f,[]).extend(mv(q,0) for q in t.get(f,[]) if pt(q,0))
        s.setdefault('lines',[]).extend(sh(q,dx,dz) for q in t.get('lines',[]) if any(inn(q[a]/10+ox,q[a+1]/10+oz) for a in range(0,len(q)-1,2)))
        s,t=A['land.json'],d['land.json'];s.setdefault('plants',[]).extend(mv(q,0,10) for q in t.get('plants',[]) if pt(q,0,10));s.setdefault('items',[]).extend(mv(q,1,10) for q in t.get('items',[]) if pt(q,1,10))
        for q in t.get('plots',[]):
            x_,z_=mid(q[2])
            if strip(x_+ox,z_+oz):
                v=list(q);v[2]=sh(q[2],dx,dz)
                if len(v)>4:v[3]=q[3]+ox;v[4]=q[4]+oz
                s.setdefault('plots',[]).append(v)
        s,t=A['extra.json'],d['extra.json']
        for q in t['names']:
            if q[5] in ix:v=mv(q,1,10);v[5]=ix[q[5]];s['names'].append(v)
        s['walls']+=[[q[0],sh(q[1],dx,dz)] for q in t['walls'] if strip(mid(q[1])[0]+ox,mid(q[1])[1]+oz)];s['gates']+=[mv(q,0,10) for q in t['gates'] if pt(q,0,10)]
        # the railway, stations and names of quarters
        for f,have in(('rails',rails),('rails2',rails2)):
            for q in b.get(f,[]):
                p=sh(q[2],dx,dz)
                if len(p)<4 or not any(inn(p[a]/10,p[a+1]/10) for a in range(0,len(p)-1,2)) or rl(q,p) in have:continue
                v=list(q);v[2]=p;have.add(rl(q,p));B[f].append(v)
        si=len(B.get('rst',[]));sm={}
        for a,q in enumerate(b.get('rst',[])):
            if pt(q,2):sm[a]=len(B['rst']);B['rst'].append(mv(q,2))
        B.setdefault('plat',[]).extend([sm[q[0]],sh(q[1],dx,dz)] for q in b.get('plat',[]) if q[0] in sm)
        B.setdefault('fob',[]).extend([sh(q[0],dx,dz)]+q[1:] for q in b.get('fob',[]) if strip(mid(q[0])[0]+ox,mid(q[0])[1]+oz));B.setdefault('stp',[]).extend(sh(q,dx,dz) for q in b.get('stp',[]) if strip(mid(q)[0]+ox,mid(q)[1]+oz))
        B['signals']+=[mv(q,0) for q in b.get('signals',[]) if pt(q,0)];B['stations']+=[mv(q,2) for q in b.get('stations',[]) if pt(q,2)]
        for f,a in(('sbl',0),('lab',1)):B.setdefault(f,[]).extend(mv(q,a) for q in b.get(f,[]) if pt(q,a))
    # pictures of the ground, cut and joined
    for f,mode in(('ground.jpg','RGB'),('land.png',None)):
        p=pic(A[f]);mode=mode or p.mode;s=(p.width/(2*PX),p.height/(2*PZ));w,h=round(2*HX*s[0]),round(2*HZ*s[1]);C=Image.new(mode,(w,h));px=lambda x:round((x+HX)*s[0]);pz=lambda z:round((z+HZ)*s[1])
        if f=='ground.jpg' and miss:
            q=pic(F['img']).convert(mode);W_,D_=fx[-1],fz[-1];C.paste(q.crop((round((1-HX/W_)/2*q.width),round((1-HZ/D_)/2*q.height),round((1+HX/W_)/2*q.width),round((1+HZ/D_)/2*q.height))).resize((w,h),Image.BICUBIC))
        for(i,j),d in[*N.items(),((0,0),{f:A[f]})]:
            q=pic(d[f]).convert(mode);a=(px(i*2*PX-PX),pz(j*2*PZ-PZ),px(i*2*PX+PX),pz(j*2*PZ+PZ));C.paste(q.resize((a[2]-a[0],a[3]-a[1]),Image.NEAREST if f=='land.png' else Image.BICUBIC) if q.size!=(a[2]-a[0],a[3]-a[1]) else q,a[:2])
        b=io.BytesIO();C.save(b,*(('JPEG',) if f=='ground.jpg' else ('PNG',)),**({'quality':80} if f=='ground.jpg' else {'optimize':True}));A[f]=f"data:image/{'jpeg' if f=='ground.jpg' else 'png'};base64,"+base64.b64encode(b.getvalue()).decode()
    # what lies beyond now starts further out
    ax=lambda W,h,n,m:np.r_[np.linspace(-W,-h,n,endpoint=False),np.linspace(-h,h,m,endpoint=False),np.linspace(h,W,n+1)];gx,gz=ax(fx[-1],HX,42,36),ax(fz[-1],HZ,26,24);ia=np.abs(fx[None]-gx[:,None]).argmin(1);ja=np.abs(fz[None]-gz[:,None]).argmin(1);GX,GZ=np.meshgrid(gx,gz)
    near=fh[np.ix_(ja,ia)];u=np.clip(np.searchsorted(fx,GX)-1,0,len(fx)-2);v=np.clip(np.searchsorted(fz,GZ)-1,0,len(fz)-2);f=(GX-fx[u])/(fx[u+1]-fx[u]);g=(GZ-fz[v])/(fz[v+1]-fz[v]);q4=[fh[v,u],fh[v,u+1],fh[v+1,u],fh[v+1,u+1]]
    bl=(q4[0]*(1-f)+q4[1]*f)*(1-g)+(q4[2]*(1-f)+q4[3]*f)*g;h=np.where(np.min(q4,0)<-900,near,bl)
    F['x']=[round(v) for v in gx];F['z']=[round(v) for v in gz];F['h']=[round(v) for v in h.ravel()];F['sea']=[[round(v) for p in list(q.exterior.coords)[:-1] for v in p] for s in sea for q in parts(s.difference(M)) if q.area>2e4]
    b=np.array(F['b']).reshape(-1,7);F['b']=[int(v) for v in b[~((np.abs(b[:,0])<=HX)&(np.abs(b[:,1])<=HZ))].ravel()] if len(b) else []
    json.dump(A,open(f'{out}/{k}.json','w'),ensure_ascii=False,separators=(',',':'));return f'{k}: {len(N)} neighbours, {njoin} streets joined, {len(BLD)} buildings, {len(R)} streets, {os.path.getsize(f"{out}/{k}.json")/1e6:.1f} MB'
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True);ks=sys.argv[2:] or sorted(f[:-5] for f in os.listdir(S) if f.endswith('.json'))
    with ProcessPoolExecutor(min(4,os.cpu_count() or 2)) as e:
        for s in e.map(main,ks,[out]*len(ks)):print(s,flush=True)
