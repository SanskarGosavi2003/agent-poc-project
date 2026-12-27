"""courts: tennis, badminton, basketball, volleyball and small hard courts, in their own place and size: coloured floor, white lines, net or hoops, fence."""
import math,shapely
from core import Fr,item,h01
SIZE={'tennis':(10.97,23.77,18,36),'padel':(10,20,11,21),'badminton':(6.1,13.4,9,17),'volleyball':(9,18,14,25),'basketball':(15,28,17,31),'multi':(15,28,17,31)}   # lines: width, length; whole floor at most
def court(f,s,w,d,t):
    lw,ll,_,_=SIZE[s];k=min(1,(w-.8)/lw,(d-.8)/ll);lw*=k;ll*=k;out,ins={'tennis':('#3f7d4e','#2f6f9f'),'padel':('#2f6f9f','#2f6f9f'),'badminton':('#3b7a57','#3b7a57'),'volleyball':('#c98a4a','#3f7fa8')}.get(s,(('#8c4a3a','#b8643f'),('#3f6f8f','#4a86a8'))[t>.5]);W='#f2f1ea'
    f.put('box',0,-1.6,0,w,1.75,d,out);f.put('box',0,.15,0,lw,.03,ll,ins);L=lambda u,v,a,b:f.put('box',u,.18,v,a,.02,b,W)
    for e in(-1,1):L(e*lw/2,0,.08,ll);L(0,e*ll/2,lw,.08)
    if s in('basketball','multi'):
        L(0,0,lw,.08)
        for e in(-1,1):
            L(0,e*(ll/2-5.8*k),4.9*k,.08)
            for g in(-1,1):L(g*2.45*k,e*(ll/2-2.9*k),.08,5.8*k)
            v=e*(ll/2+.1);f.put('cyl',0,.15,v,.09,3.3,.09,'#3a4046');f.put('box',0,2.95,v-e*.55,1.8,1.05,.06,W);f.put('box',0,3.2,v-e*.25,.1,.1,.6,'#3a4046');f.put('cyl',0,3.05,v-e*.85,.23,.04,.23,'#d8562a')
    else:
        if s=='tennis':
            for e in(-1,1):L(e*lw*.375,0,.06,ll);L(0,e*6.4*k,lw*.75,.06)
            L(0,0,.06,12.8*k)
        elif s=='badminton':
            for e in(-1,1):L(0,e*1.98*k,lw,.05)
        h={'tennis':1,'padel':.95,'badminton':1.55,'volleyball':2.4}[s];n={'badminton':.76,'volleyball':1}.get(s,h)
        for e in(-1,1):f.put('cyl',e*(lw/2+.25),.15,0,.05,h+.05,.05,'#3a4046')
        f.put('box',0,.15+h-n,0,lw+.4,n,.03,'#3d4348');f.put('box',0,.15+h-.06,0,lw+.4,.07,.05,W)
    if s in('tennis','padel','basketball'):
        H=3;c='#4f6a58'
        for e in(-1,1):
            for q in range(5):f.put('cyl',e*(w/2-.08),.1,(q/4-.5)*(d-.16),.04,H,.04,c)
            for q in range(1,4):f.put('cyl',(q/4-.5)*w,.1,e*(d/2-.08),.04,H,.04,c)
            for y in(1.2,H):f.put('box',e*(w/2-.08),y,0,.05,.05,d-.16,c);f.put('box',0,y,e*(d/2-.08),w-.16,.05,.05,c)
def make(A):
    items,skip,n,used=[],{},0,set()
    def no(r):skip[r]=skip.get(r,0)+1
    for q in sorted((q for q in A.raw.cut('land_use',A.k) if q['class']=='pitch'),key=lambda q:(round(q['g'].centroid.x,1),round(q['g'].centroid.y,1))):
        s=dict(q['source_tags'] or []).get('sport')
        if s not in SIZE:continue
        n+=1;r=shapely.minimum_rotated_rectangle(q['g'])
        if r.geom_type!='Polygon' or q['g'].area/r.area<.8:no('not a rectangle');continue
        p=list(r.exterior.coords);a,b=math.dist(p[0],p[1]),math.dist(p[1],p[2]);i=0 if a>b else 1;w,d=min(a,b),max(a,b);_,_,mw,ml=SIZE[s]
        if w<4.5 or d<9:no('too small');continue
        nx=max(1,round(w/(mw*.86))) if w>mw else 1;nl=max(1,round(d/(ml*.86))) if d>ml else 1          # one outline round several courts side by side
        if nx*nl>8:no('a whole ground, not a court');continue
        t=math.atan2(p[i+1][0]-p[i][0],p[i+1][1]-p[i][1]);c=r.centroid;W,D=w/nx,d/nl
        for x in range(nx):
            for y in range(nl):
                u=((x+.5)/nx-.5)*w;v=((y+.5)/nl-.5)*d;X=c.x+u*math.cos(t)+v*math.sin(t);Z=c.y-u*math.sin(t)+v*math.cos(t);e=shapely.affinity.translate(shapely.affinity.rotate(shapely.box(-W/2+.15,-D/2+.15,W/2-.15,D/2-.15),-math.degrees(t),origin=(0,0)),X,Z);G=tuple(int(j) for j in A.bt.query(e,'intersects') if A.ba[j]>1 and int(j) not in used and not A.B[j][4] and A.B[j][1]<130 and shapely.intersection(A.bg[j],e).area>.7*A.ba[j]);z=A.why(e,G,1.1)   # a low nameless building seen from space right on a mapped court is the court
                if z:no('in the way: '+z);continue
                f=Fr(X,Z,t);court(f,s,W-.3,D-.3,h01(round(c.x),round(c.y)));A.seat(f,e,-.12);A.taken.append(e);used.update(G);items.append(item('court','land_use',f,G,q['name'] or s))
    return {'set':{},'items':items,'skip':skip,'src':n}
import shapely.affinity
