"""works: storage tanks, water towers, masts, helipads, statues and fountains, where the map has them."""
import math,shapely
from core import Fr,item,h01
def tank(f,R,t):
    h=min(14,max(5,R*(.9 if R>6 else 1.6)));c=['#dcdcd6','#cfd3d1','#e6e2d6'][int(t*3)];f.put('cyl',0,-1.6,0,R,h+1.6,R,c);f.put('hemi',0,h,0,R,R*.16,R,c)
    for q in(.33,.66,.97):f.put('cyl',0,h*q,0,R*1.012,.16,R*1.012,'#a9aca8')
    f.put('box',0,0,R*.99,.7,h+1,.12,'#8b9094')
def tower(f,R,t):
    R=min(max(R,3),9);h=14+t*8;c=['#d9d2c2','#c9cdd0','#e0d8c4'][int(t*3)];n=8
    for i in range(n):a=i*math.tau/n;f.put('box',math.sin(a)*R*.72,-1.6,math.cos(a)*R*.72,.5,h+1.6,.5,'#b9b2a4',a)
    for y in(h*.33,h*.66):f.put('cyl',0,y,0,R*.76,.35,R*.76,'#b9b2a4')
    f.put('cyl',0,-1.6,0,R*.22,h+1.6,R*.22,'#b0a99b');f.put('cyl',0,h,0,R,R*.85+2,R,c);f.put('cyl',0,h,0,R*1.06,.4,R*1.06,'#a59e90');f.put('hemi',0,h+R*.85+2,0,R,R*.32,R,c)
def mast(f,R,t):
    h=28+t*14;b=1.5
    for i in range(7):
        y0,y1=h*i/7,h*(i+1)/7;s=b*(1-i/9);c='#c8432f' if i%2 else '#e8e6e0'
        for e in(-1,1):
            for g in(-1,1):f.put('box',e*s,y0-(1.6 if i==0 else 0),g*s,.14,y1-y0+(1.6 if i==0 else 0),.14,c)
        f.put('box',0,y1-.1,s,s*2,.1,.1,c);f.put('box',0,y1-.1,-s,s*2,.1,.1,c);f.put('box',s,y1-.1,0,.1,.1,s*2,c);f.put('box',-s,y1-.1,0,.1,.1,s*2,c)
    for i in range(3):a=i*math.tau/3+t;f.put('box',math.sin(a)*.9,h-3.4,math.cos(a)*.9,.4,2.4,.16,'#eceae4',a)
    f.put('cyl',0,h,0,.05,3,.05,'#c8432f')
def helipad(f,R,t):
    R=min(max(R*.95,5),14);f.put('cyl',0,-1.6,0,R,1.75,R,'#6d7072');f.put('cyl',0,.12,0,R*.8,.05,R*.8,'#e9e7df');f.put('cyl',0,.14,0,R*.74,.05,R*.74,'#6d7072');s=R*.3
    for e in(-1,1):f.put('box',e*s*.7,.16,0,s*.3,.05,s*2.2,'#e9e7df')
    f.put('box',0,.16,0,s*1.4,.05,s*.35,'#e9e7df')
def statue(f,R,t):
    h=3.6+t*2;c=['#4a4338','#5a4a34','#3f4a44'][int(t*3)];f.put('box',0,-1.6,0,3,1.9,3,'#8f877b');f.put('box',0,.3,0,h*.42,h*.5,h*.42,'#a2978a');y=.3+h*.5;f.put('box',0,y,0,h*.5,.16,h*.5,'#c6bba9')
    f.put('cyl',0,y+.16,0,h*.09,h*.34,h*.09,c);f.put('box',0,y+h*.24,0,h*.27,h*.1,h*.12,c);f.put('hemi',0,y+h*.36,0,h*.055,h*.1,h*.055,c)
def fountain(f,R,t):
    R=min(max(R*.9,1.8),7);f.put('cyl',0,-1.6,0,R,2.1,R,'#b7ad9c');f.put('cyl',0,.5,0,R*.9,.05,R*.9,'#5d8f9f');f.put('cyl',0,.5,0,R*.12,1.5,R*.12,'#cfc6b5');f.put('cyl',0,1.9,0,R*.42,.22,R*.42,'#cfc6b5');f.put('cyl',0,2.1,0,R*.07,1,R*.07,'#cfc6b5');f.put('hemi',0,3,0,R*.1,R*.14,R*.1,'#cfc6b5')
M={'storage_tank':(tank,4),'silo':(tank,3),'water_tower':(tower,4.5),'communication_tower':(mast,2.2),'helipad':(helipad,9),'artwork':(statue,1.6),'fountain':(fountain,2.4)}
def make(A):
    items,skip,n=[],{},0
    for q in sorted((q for q in A.raw.cut('infrastructure',A.k) if q['class'] in M),key=lambda q:(q['class'],round(q['g'].centroid.x,1),round(q['g'].centroid.y,1))):
        n+=1;c=q['g'].centroid;m,R=M[q['class']]
        def no(r):skip[r]=skip.get(r,0)+1
        if q['class']=='artwork' and dict(q['source_tags'] or []).get('artwork_type')!='statue':no('art that is not a statue');continue
        gone=()
        if q['g'].area>1:
            r=shapely.minimum_rotated_rectangle(q['g'])
            if r.geom_type!='Polygon':no('no outline');continue
            R=math.sqrt(q['g'].area/math.pi);i=A.at(q['g'],.3);gone=() if i is None else (i,)
            if q['class']=='storage_tank' and q['g'].area/r.area>.9:no('a square tank: stays a plain building');continue
        if R>32:no('too large for this model');continue
        t=h01(A.k,round(c.x),round(c.y));f=Fr(c.x,c.y,0 if q['class']!='artwork' else (A.front(c.buffer(1.5)) or(0,)*5)[4]);k0=len(f.p);m(f,R,t)
        e=c.buffer(max(max(abs(p[1])+(p[4]/2 if p[0]==0 else p[4]) for p in f.p),max(abs(p[3])+(p[6]/2 if p[0]==0 else p[6]) for p in f.p)))
        w=A.why(e,gone,1.2 if q['class']=='helipad' else 3)
        if w:no('in the way: '+w);continue
        A.seat(f,e);A.taken.append(e);items.append(item(q['class'],'infrastructure',f,gone,q['name']))
    return {'set':{},'items':items,'skip':skip,'src':n}
