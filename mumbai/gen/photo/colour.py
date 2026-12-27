"""colour.py: the wall colour of buildings, measured in street photos. No guessing: the camera's place, direction and lens say where in the picture a wall must be; the colour is what most of that patch has, sky, leaves and deep shade left out.
A building counts as measured only if two photos agree. colour.py exam [n]: tries it on the streets of Malad whose colours are known, and says how far off it is; nothing of the known colours goes in."""
import json,os,sys,math,io,time,numpy as np,shapely,urllib.request
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+'/..'];import core
F=os.environ.get('FACTS',H+'/../../work/facts/');TOK=os.environ.get('MAPILLARY_TOKEN','');C=F+'views/';os.makedirs(C,exist_ok=True)
UA={'User-Agent':'open-city-model/1.0'}
def get(u,head={}):
    for t in range(3):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers={**UA,**head}),timeout=25).read()
        except Exception as e:
            if getattr(e,'code',0) in(400,404):return None
            time.sleep(1.5*(t+1))
def meta(i):
    p=C+i+'.json'
    if not os.path.exists(p):
        d=get(f'https://graph.mapillary.com/{i}?fields=thumb_1024_url,camera_type,camera_parameters,computed_compass_angle,compass_angle,computed_geometry,computed_rotation,width,height',{'Authorization':'OAuth '+TOK} if TOK else {})
        if not d:return None
        open(p,'wb').write(d)
    return json.load(open(p))
def picture(i,m):
    from PIL import Image
    p=C+i+'.jpg'
    if not os.path.exists(p):
        d=get(m['thumb_1024_url'])
        if not d:return None
        open(p,'wb').write(d)
    return np.asarray(Image.open(p).convert('RGB'))
def lin(a):a=np.asarray(a,float)/255;return np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
def lab(a):
    x=lin(a)@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]])/np.array([.9505,1,1.089]);f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116);return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
LOW=lambda h:max(6.5,.3*h)          # below that it is signs, awnings, trees and lorries, not paint
def views(g,h,bt,bg,own,P,XY,T,hs,most=6):
    """photos that look at building g: (score, photo, corner a, corner b) with a free line to that wall"""
    c=np.array(g.exterior.coords)[:-1] if g.geom_type=='Polygon' else None;O=[]
    if c is None:return O
    s=1 if g.exterior.is_ccw else -1
    for j in T.query(g.buffer(60),'contains'):
        r=P[j]
        if r[3] is None and not r[5]:continue
        v=XY[j];best=None
        for a,b in zip(c,np.roll(c,-1,0)):
            e=b-a;L=np.hypot(*e)
            if L<3:continue
            m=(a+b)/2;w=m-v;D=np.hypot(*w);n=np.array([e[1],-e[0]])/L*s;face=-(w@n)/D
            if D<max(5,.55*(LOW(h)-2)) or face<.4:continue
            off=0 if r[5] else abs((math.degrees(math.atan2(w[0],-w[1]))-r[3]+180)%360-180)
            if off>40:continue
            q=abs(D-22)*.5+(1-face)*20+off*.25-(r[4]-17000)/500+6*bool(r[5])
            if best is None or q<best[0]:best=(q,j,a,b,m)
        if best is None:continue
        w=best[4]-v;D=np.hypot(*w);l=shapely.LineString([v,v+w*.97]);p=shapely.Point(*v);up=LOW(h)+.25*(h-LOW(h))
        if any(int(i)!=own and shapely.intersection(bg[i],l).length>.5 and hs[i]>2+(up-2)*shapely.distance(bg[i],p)/D-.5 for i in bt.query(l,'intersects')):continue          # something as tall as the line of sight stands between
        O.append(best[:4])
    return sorted(O,key=lambda o:(o[0],P[o[1]][0]))[:most]
def patch(I,m,v,a,b,h):
    """the pixels of the wall a-b (from the third floor to the roof) in picture I taken at v"""
    if m.get('camera_type') not in('perspective','fisheye','brown','spherical','equirectangular') or not(m.get('camera_parameters') or m['camera_type'] in('spherical','equirectangular')):return None
    ball=m['camera_type'] in('spherical','equirectangular');f=1 if ball else m['camera_parameters'][0];hh,ww=I.shape[:2];S=max(hh,ww);az=math.radians(m.get('computed_compass_angle',m.get('compass_angle',0)));rx=m.get('computed_rotation')
    pitch=0
    if rx:          # camera axis from the rotation vector: how far it looks up
        t=np.linalg.norm(rx);k=np.array(rx)/max(t,1e-9);K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]);R=np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K;pitch=math.asin(max(-1,min(1,R[2,2])))
    if abs(pitch)>.45:return None
    fw=np.array([math.sin(az),-math.cos(az)]);rt=np.array([math.cos(az),math.sin(az)]);X=[]
    low=LOW(h);top=min(h-.6,30)
    if top-low<2.2:return None
    for u in np.linspace(.12,.88,26):
        p=a+(b-a)*u-v;d=p@fw;r=p@rt
        if d<3 and not ball:continue
        for y in np.linspace(low,top,20):
            up=y-2.
            if ball:          # a whole turn: the middle is where it looks
                i=(.5+math.atan2(r,d)/math.tau)*ww;j=(.5-math.atan2(up,math.hypot(r,d))/math.pi)*hh
                if 2<i<ww-3 and 2<j<hh-3:X.append(I[int(j),int(i)])
                continue
            z=d*math.cos(pitch)+up*math.sin(pitch);q=up*math.cos(pitch)-d*math.sin(pitch);i=ww/2+f*S*r/z;j=hh/2-f*S*q/z
            if 2<i<ww-3 and 2<j<hh-3:X.append(I[int(j),int(i)])
    return np.array(X) if len(X)>=90 else None
def wall(X,I):
    """what most of the patch has: the fullest cell of a coarse colour grid, then its mean; None if it is mostly sky, leaves or shade"""
    x=X.astype(float);r,g,b=x.T;l=x@[.3,.59,.11];ok=~((b>r+12)&(b>150)&(l>150))&~((g>r+6)&(g>b+10))&(l>45)
    sky=np.asarray(I[:max(4,len(I)//8)]).reshape(-1,3).astype(float)
    if ok.mean()<.45:return None
    L=lab(x[ok]);k=np.round(L/[14,9,9]).astype(int);u,n=np.unique(k,axis=0,return_counts=True);c=u[n.argmax()];near=np.abs(L/[14,9,9]-c).max(1)<1.1
    if near.mean()<.3:return None
    return np.median(x[ok][near],0)
def measure(jobs,P,XY):
    """jobs: {key: (views, height)} -> {key: (colour, photos that agree, photos used)}"""
    ids=sorted({P[o[1]][0] for v,_ in jobs.values() for o in v})
    def load(i):
        try:
            m=meta(i);return i,m,picture(i,m) if m and m.get('thumb_1024_url') else None
        except Exception:return i,None,None
    with ThreadPoolExecutor(12) as e:D={i:(m,I) for i,m,I in e.map(load,ids)}
    out={}
    for k,(V,h) in jobs.items():
        S=[]
        for _,j,a,b in V:
            m,I=D[P[j][0]]
            if I is None:continue
            if m.get('computed_geometry'):x,z=core.P(np.array([m['computed_geometry']['coordinates'][0]]),np.array([m['computed_geometry']['coordinates'][1]]));v=np.array([x[0]-core.CX,core.CY-z[0]])
            else:v=XY[j]
            if np.hypot(*(v-XY[j]))>15:continue
            X=patch(I,m,v,a,b,h);w=None if X is None else wall(X,I)
            if w is not None:S.append(w)
        if not S:continue
        L=lab(np.array(S));dd=np.linalg.norm((L[:,None]-L[None])*[.5,1,1],axis=-1);n=(dd<9).sum(1);i=int(n.argmax());out[k]=(np.median(np.array(S)[dd[i]<9],0),int(n[i]),len(S))
    return out
def photos():
    r=json.load(open(F+'photos.raw.json'))['rows'];x,z=core.P(np.array([q[1] for q in r]),np.array([q[2] for q in r]));return r,np.column_stack([x-core.CX,core.CY-z])
def exam(n=150):
    t=time.time();P,XY=photos();R=H+'/../../../malad/site/';B=json.load(open(R+'buildings.json'));M=json.load(open(R+'match.json'))['b'];bg=np.array([core.poly(b[5]) for b in B],object);bt=shapely.STRtree(bg);hs=np.array([b[1]/10 for b in B]);near=np.nonzero((np.abs(XY)<4000).all(1))[0];P=[P[i] for i in near];XY=XY[near];T=shapely.STRtree(shapely.points(XY))
    jobs={}
    for i,v in M.items():
        i=int(i)
        if not v.get('c') or i>=len(B):continue
        h=v.get('h') or B[i][1]/10;o=views(bg[i],h,bt,bg,i,P,XY,T,hs) if h>=9.5 else 0
        if o:jobs[i]=(o,h)
    print('known colours',sum('c' in v for v in M.values()),'photos around',len(P),'buildings a photo looks at',len(jobs),round(time.time()-t),'s',flush=True)
    jobs=dict(sorted(jobs.items(),key=lambda a:core.h01(a[0]))[:n]);O=measure(jobs,P,XY);rgb=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],float);A=[(rgb(M[str(i)]['c']),*O[i]) for i in O]
    al=np.array([rgb(v['c']) for v in M.values() if v.get('c')]).mean(0)
    for q in(1,2,3):
        S=[a for a in A if a[2]>=q]
        if S:
            K=np.array([a[0] for a in S]);W=np.array([a[1] for a in S]);e=np.linalg.norm(K-W,axis=1);g=np.linalg.norm(K-al,axis=1);kl,wl=lab(K),lab(W);hue=np.linalg.norm(kl[:,1:]-wl[:,1:],axis=1);hg=np.linalg.norm(kl[:,1:]-lab(al)[1:],axis=1);print(f'{q}+ photos agree: {len(S)} of {len(jobs)}; off by {np.median(e):.0f} (one average colour: {np.median(g):.0f}); tint alone off by {np.median(hue):.1f} (average: {np.median(hg):.1f}); lighter/darker by {np.median(wl[:,0]-kl[:,0]):+.0f}')
    print(round(time.time()-t),'s');return A
if __name__=='__main__':exam(*map(int,sys.argv[2:3]))
