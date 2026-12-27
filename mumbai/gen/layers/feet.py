"""feet: what stands at the foot of a building. Shops on a street get the raised step they are built on; every block of flats gets one entrance (steps, doorway, canopy, posts if it is tall) on the side people come from: its own gate if it has one, else the nearest street.
Nothing says where these really are: position and size are worked out from the outline, the street, the gates and the ground. feet: [{i building, t shop|door, x, z, dx, dz (along the wall), w, d, up (floor over the ground at x,z), h building, c colour, b boxes}].
fix() is the builder's half of the correction loop: run.py hands it the validator's words, it makes the piece smaller, and gives up after three tries."""
import math,numpy as np,shapely
from core import h01,HX,HZ
BUDGET=15500          # the check allows 16000 in one area
ST=['#8f887c','#9a9285','#7f7a70','#a39a8a','#86827a'];DR=['#4a2f22','#3a3f44','#5a3d28','#2f3b40','#6a4a30'];CP=['#d8d2c4','#cfc8b8','#c2bdb2','#e0dace','#b8b0a2']
def boxes(p):
    """[x,z,y over the ground there,w,h,d,degrees,colour] as the page takes them"""
    A=round(math.degrees(math.atan2(-p['dz'],p['dx'])),1);nx,nz=-p['dz'],p['dx'];O=[]
    def put(u,v,y,w,h,d,c):O.append([round(p['x']+p['dx']*u+nx*v,2),round(p['z']+p['dz']*u+nz*v,2),round(y,2),round(w,2),round(h,2),round(d,2),A,c])
    if p['t']=='shop':put(0,p['d']/2-.05,-.6,p['w'],p['up']+.6,p['d']+.1,p['c']);return O
    w,d,u=p['w'],p['d'],p['up'];put(0,d/2-.05,-.6,w,u+.6,d+.1,p['c'][0])                  # landing
    if d>1.1:put(0,d+.14,-.6,w*.8,u*.5+.6,.3,p['c'][0])                                    # one step down
    put(0,.22,u,w*.74,2.55,.54,p['c'][2]);put(0,.48,u,w*.5,2.2,.08,p['c'][1]);put(0,d/2,u+2.62,w+.3,.16,d+.1,p['c'][2])          # surround, door, canopy
    if p['h']>15 and d>1.1:
        for e in(-1,1):put(e*(w/2-.05),d-.15,u,.2,2.64,.2,p['c'][2])
    return O
def make(A):
    out,skip,n=[],{},0
    def no(r):skip[r]=skip.get(r,0)+1
    G=shapely.STRtree(shapely.points(A.gates)) if A.gates else None
    for i,b in enumerate(A.B):
        shop=bool(len(b)>6 and b[6]);flat=b[0] in(1,2) and b[1]>=90 and A.ba[i]>=70
        if not(shop or flat) or len(b[5])<6:continue
        n+=1;g=A.bg[i];c=np.array(b[5],float).reshape(-1,2)/10
        if g.is_empty or np.abs(c[:,0]).max()>HX-3 or np.abs(c[:,1]).max()>HZ-3:no('at the edge of the area');continue
        if len(A.ht.query(g.buffer(3),'intersects')):no('hand-made place');continue
        e=np.roll(c,-1,0)-c;L=np.hypot(*e.T);E=[]
        ccw=1 if .5*np.sum(c[:,0]*np.roll(c[:,1],-1)-np.roll(c[:,0],-1)*c[:,1])>0 else -1
        for j in np.nonzero(L>=2.4)[0]:
            u=e[j]/L[j]*-ccw;m=c[j]+e[j]/2;q=np.array([-u[1],u[0]])          # q points out of the building
            if g.contains(shapely.Point(*(m+q*.4))):continue
            s=shapely.LineString([c[j],c[j]+e[j]]);k=A.rt.query_nearest(s);D=99
            if len(k):          # a side counts for a street only if it looks at it
                D=A.rg[int(k[0])].distance(s);v=np.array(shapely.shortest_line(shapely.Point(*m),A.rd[int(k[0])][0]).coords[1])-m;v/=np.hypot(*v)+1e-9
                if v@q<.6:D+=40
            E.append((D,int(j),m,u,q,float(L[j])))
        if not E:no('no free side');continue
        t=h01(b[5][0],b[5][1],i,'feet');front=set()
        if shop:
            for dist,j,m,u,q,l in E:
                if dist>14:continue
                d=min(.55+.5*h01(i,j,'d'),dist-.3)
                if d<.3:no('shop straight on the street');continue
                front.add(j);k=max(1,round(l/8));w=l/k
                for a in range(k):
                    p=m+u*(a-(k-1)/2)*w;h=[A.ter(*(p+u*x+q*y)) for x in(-w/2,w/2) for y in(0,d)];up=max(h)-A.ter(*p)+.12+.2*t
                    if up+A.ter(*p)-min(h)>.95:no('too steep for a step');continue
                    out.append({'i':i,'t':'shop','x':p[0],'z':p[1],'dx':u[0],'dz':u[1],'w':w-.06,'d':d,'up':up,'h':b[1]/10,'c':ST[int(t*5)],'r':A.rd[int(A.rt.query_nearest(shapely.Point(*m))[0])][2]})
        if flat:
            def far(o):          # the way in: from the gate if one is near, else from the street; not through a shop
                y=9e9
                if G is not None:
                    r=G.query_nearest(shapely.Point(*(o[2]+o[4]*1.5)),max_distance=60)
                    if len(r):y=G.geometries[int(r[0])].distance(shapely.Point(*(o[2]+o[4]*1.5)))
                return (min(y,o[0]+8)+(30 if o[1] in front else 0),o[1])
            done=False
            for dist,j,m,u,q,l in sorted((o for o in E if o[5]>=3.4),key=far)[:4]:
                w=min(3.6,2.3+.8*t+(.5 if b[1]>200 else 0),l-.6);d=min(1.3+.7*h01(i,'dd'),dist-.8)
                if d<.6 or j in front:continue
                o=0;B=[]          # beside the name boards on this side, not under them
                if A.st is not None:
                    for r in A.st.query(shapely.LineString([m-u*l/2,m+u*l/2]).buffer(1.3),'intersects'):v=np.array(A.sg[int(r)][:2])-m;B.append((float(v@u),A.sg[int(r)][2]/2+w/2+.35))
                for o in sorted((x*.5 for x in range(-int(l),int(l)+1) if abs(x*.5)<=(l-w)/2-.25 or x==0),key=lambda x:(abs(x),x)):
                    if all(abs(o-v)>=r for v,r in B):break
                else:continue
                m=m+u*o
                y=shapely.box(-w/2,.12,w/2,d+.5);R=shapely.transform(y,lambda v:np.column_stack([m[0]+v[:,0]*u[0]+v[:,1]*q[0],m[1]+v[:,0]*u[1]+v[:,1]*q[1]]))
                if A.why(R,(i,),1.2):continue
                h=[A.ter(*(m+u*x+q*z)) for x in(-w/2,w/2) for z in(0,d)];up=max(h)-A.ter(*m)+.3+.15*t
                if up+A.ter(*m)-min(h)>1.3:continue
                out.append({'i':i,'t':'door','x':m[0],'z':m[1],'dx':u[0],'dz':u[1],'w':w,'d':d,'up':up,'h':b[1]/10,'c':[ST[int(t*5)],DR[int(h01(i,'c')*5)],CP[int(h01(i,'p')*5)]]});done=True;break
            if not done:no('no room for an entrance')
    shops=[q for q,p in enumerate(out) if p['t']=='shop'];over=len(out)-BUDGET
    if over>0:          # too much for one area: the steps on the smallest lanes go first
        gone=set(sorted(shops,key=lambda q:(-out[q]['r'],out[q]['w'],q))[:over]);out=[p for q,p in enumerate(out) if q not in gone];skip['over the budget of the area']=len(gone)
    for p in out:
        p.pop('r',None)
        for a in('x','z','dx','dz','w','d','up'):p[a]=round(float(p[a]),4)
        p['b']=boxes(p)
    return {'set':{},'items':[],'skip':skip,'src':n,'feet':out}
def fix(p,said,t):
    """one correction: the piece without the fault the validator named, or None"""
    p=dict(p);q=1-.35*t
    if any(s in said for s in('name board','broken','away from','no such','sunk')):return None
    if 'street' in said or 'wall' in said or 'railway' in said:p['d']=round(p['d']*q-.1,4)
    elif 'floats' in said:p['w']=round(p['w']*.55,4)
    else:p['w']=round(p['w']*q,4);p['d']=round(p['d']*.8,4)
    if p['d']<(.3 if p['t']=='shop' else .6) or p['w']<(1 if p['t']=='shop' else 1.9):return None
    p['b']=boxes(p);return p
