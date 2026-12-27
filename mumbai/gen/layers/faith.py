"""faith: temples, mosques, churches, gurdwaras, Jain and Buddhist temples, fire temples and synagogues of the quarters, each with the shape that tells it from afar, on the outline of its own building."""
import math,re,shapely
from core import Fr,item,h01
NAME=[('gurdwara',r'gurudwara|gurdwara|guru nanak|singh sabha|khalsa sabha|sachkh?and darbar'),('jain',r'derasar|deshsar|\bjain\b|sthanak'),('buddhist',r'buddh|soka gakkai'),('agiary',r'agiary|agiyari|agyari|atash'),('synagogue',r'synagogue'),
 ('mosque',r'masjid|mosque|dargah|madras+a|jamat ?khana|eidgah'),('church',r'church|cathedral|chapel|our lady|\bst\.? '),('temple',r'mandir|temple|devasthan|ganesh|hanuman|shiv\b|sai baba|\bmata\b')]
CLASS={'mosque':'mosque','muslim_place_of_worship':'mosque','church':'church','chapel':'church','cathedral':'church','christian_place_of_worship':'church','buddhist_place_of_worship':'buddhist','jewish_place_of_worship':'synagogue','temple':'temple','hindu_place_of_worship':'temple'}
def sort(q):
    """by its name first, then by what the map calls it"""
    n=q['name'].lower()
    if 'chabad' in n:return None          # rooms in an ordinary house
    return next((k for k,r in NAME if re.search(r,n)),None) or CLASS.get(q.get('class') or q.get('basic_category') or '')
def hall(f,w,d,h,c,tr,base='#a59c8d'):
    f.put('box',0,-1.8,0,w,2.3,d,base);f.put('box',0,.5,0,w-.8,h,d-.8,c);f.put('box',0,h+.4,0,w-.3,.35,d-.3,tr)
def openings(f,w,d,h,fr,dk,k='arch',s=3):
    """a door in the middle of the front, windows beside it and along the sides"""
    V=d/2-.4;g={'arch':('rarch','arch'),'parch':('rpar','parch')}[k]
    f.put(g[0],0,.5,V,2,min(3,h*.8),.3,fr);f.put(g[1],0,.5,V+.1,2,min(3,h*.8),1,dk)
    for u in range(1,int((w/2-1.8)//s)+1):
        for e in(-1,1):f.put(g[0],e*(u*s-.1),1.3,V,1.2,h*.55,.25,fr);f.put(g[1],e*(u*s-.1),1.3,V+.1,1.2,h*.55,1,dk)
    n=max(1,round((d-2)/3.4))
    for i in range(n):
        v=((i+.5)/n-.5)*(d-2)
        for e in(-1,1):f.put(g[0],e*(w/2-.4),1.3,v,1.2,h*.55,.25,fr,e*math.pi/2);f.put(g[1],e*(w/2-.3),1.3,v,1.2,h*.55,1,dk,e*math.pi/2)
def gurdwara(f,w,d,t):
    c='#f4f2ea';g='#d9a93a' if t>.35 else '#f7f5ee';h=5.5+t*2.5;R=min(w,d)*.21;y=h+.75
    hall(f,w,d,h,c,'#e2c98a','#c9c2b4');openings(f,w,d,h,'#e2c98a','#38485c','parch')
    f.put('oct',0,y,0,R*1.1,R*.55,R*1.1,c);f.put('onion',0,y+R*.55,0,R*1.12,R*1.75,R*1.12,g);f.put('cyl',0,y+R*2.2,0,.06,1.2,.06,'#d2a63a')
    r=min(.9,w*.08)
    for a in(-1,1):
        for b in(-1,1):f.put('oct',a*(w/2-r-.4),y,b*(d/2-r-.4),r,1.5,r,c);f.put('onion',a*(w/2-r-.4),y+1.5,b*(d/2-r-.4),r*1.25,r*1.9,r*1.25,g)
    u=w/2-r*2-1.2;v=d/2-.8;f.put('cyl',u,y,v,.09,7.5,.09,'#e8871e');f.put('box',u-.75,y+5.9,v,1.4,1.1,.05,'#e8871e')      # the Nishan Sahib, seen from afar
def jain(f,w,d,t):
    c=['#f3f0e8','#ece4d6','#f6f4ef'][int(t*3)];tr='#d9cdb8';h=3.8+t*1.2;hall(f,w,d,h,c,tr,'#d8d0c2');openings(f,w,d,h,tr,'#4a3b30',s=2.6);y=h+.75
    for u,v,s in((0,-d*.18,min(w*.4,d*.42,5.5)),(-w*.32,-d*.18,min(w*.22,d*.3,3)),(w*.32,-d*.18,min(w*.22,d*.3,3))):       # three marble spires in a row, a dome before them
        H=s*2+1.6
        for i in range(6):
            q=i/6;a=s*(1-q*q*.5-q*.28);f.put('box',u,y+H*q*.86,v,a,H*.86/6+.05,a,c);f.put('box',u,y+H*q*.86,v,a*1.08,.14,a*1.08,tr)
        f.put('cyl',u,y+H*.86,v,s*.2,H*.05,s*.2,tr);f.put('cone',u,y+H*.91,v,s*.08,H*.13,s*.08,'#d2a63a')
    f.put('cyl',.6,y,-d*.18,.04,min(w*.4,d*.42,5.5)*2+3.4,.04,'#8b8f8c');R=min(w*.22,d*.17);f.put('oct',0,y,d*.24,R*1.08,.5,R*1.08,tr);f.put('hemi',0,y+.5,d*.24,R,R*.8,R,c)
    for e in(-1,1):f.put('cyl',e*1.5,.5,d/2-.3,.2,h-.2,.2,tr)
def buddhist(f,w,d,t):
    c='#f4f0e2';h=4+t*1.4;y=h+.75;R=min(w,d)*.27;hall(f,w,d,h,c,'#2f5fa8');openings(f,w,d,h,'#d9a93a','#3a2f2a')
    f.put('cyl',0,y,0,R*1.12,R*.28,R*1.12,'#e9dfc6');f.put('hemi',0,y+R*.28,0,R,R*.95,R,'#fbfaf4');f.put('box',0,y+R*1.18,0,R*.5,R*.28,R*.5,'#d9a93a');f.put('cone',0,y+R*1.46,0,R*.17,R*.75,R*.17,'#d9a93a')
    u=w/2-.9;v=d/2-.9;f.put('cyl',u,y,v,.05,4.6,.05,'#d7d9da')
    for i,k in enumerate(('#2f5fa8','#f1c232','#c8202c','#f4f4f0','#e8871e')):f.put('box',u-.17-i*.3,y+3.5,v,.3,1,.05,k)
def agiary(f,w,d,t):
    c=['#e4dccb','#cfc6b4','#e9e2d0'][int(t*3)];tr='#b9ab90';h=6+t*1.5;hall(f,w,d,h,c,tr,'#8f8779');f.put('box',0,h+.7,d/2-.7,w-.6,.9,.4,c)
    n=4 if w>9 else 2;s=min(2.6,(w-1.6)/(n-.001));V=d/2-.25
    for i in range(n):
        u=(i-(n-1)/2)*s*(1.12 if n==4 else 1.5);f.put('cyl',u,.5,V,.28,h-1,.28,c);f.put('box',u,h-.6,V,.9,.5,.5,tr);f.put('box',u,.5,V,.75,.4,.5,tr)
    f.put('arch',0,.5,d/2-.32,1.6,3,1,'#2f2a26');f.put('disc',0,h+1,d/2-.45,.5,.5,.12,'#d2a63a');f.put('box',0,h+1,d/2-.45,min(4,w*.4),.28,.14,'#d2a63a')  # the winged figure over the door, as a plain sign
    for e in(-1,1):f.put('box',e*(w/2-.7),h+.7,d/2-.7,.9,1.5,.9,tr);f.put('hemi',e*(w/2-.7),h+2.2,d/2-.7,.4,.5,.4,tr)
def synagogue(f,w,d,t):
    c=['#7fa9c4','#e8dfc8','#a9c3d1'][int(t*3)];tr='#f4f1e6';h=7+t*2;hall(f,w,d,h,c,tr);openings(f,w,d,h,tr,'#33505e')
    f.put('gab',0,h+.7,0,w-.4,w*.24,d-.6,'#8d6a55');f.put('gab',0,h+.7,d/2-.7,w-.6,w*.28,.3,tr);f.put('disc',0,h-.9,d/2-.35,.95,.95,.2,tr);f.put('disc',0,h-.9,d/2-.27,.72,.72,.2,'#33505e')
    for e in(-1,1):f.put('box',e*(w/2-.55),.5,d/2-.35,.5,h,.4,tr)
def temple(f,w,d,t):
    c=['#e8dcc4','#e6b98a','#f0e6d2','#d9a06a','#e9d2d0','#dfe3d6'][int(t*6)];tr=['#b5532f','#c9803a','#a8452f'][int(t*60)%3];h=3.6+t*1.2;s=min(w*.62,d*.5,7);v=-d/2+s/2+.3;H=s*1.7+2
    f.put('box',0,-1.8,0,w,2.3,d,'#a59c8d');f.put('box',0,.5,0,w-.8,h,d-.8,c);f.put('box',0,h+.4,0,w-.3,.3,d-.3,tr)
    n=6
    for i in range(n):
        q=i/n;a=s*(1-q*q*.45-q*.3);f.put('box',0,h+.7+H*q*.86,v,a,H*.86/n+.05,a,c);f.put('box',0,h+.7+H*q*.86,v,a*1.07,.16,a*1.07,tr)
    y=h+.7+H*.86;f.put('cyl',0,y,v,s*.2,H*.05,s*.2,tr);f.put('hemi',0,y+H*.05,v,s*.14,H*.07,s*.14,'#d2a63a');f.put('cone',0,y+H*.1,v,s*.05,H*.1,s*.05,'#d2a63a')
    f.put('cyl',s*.3,y-H*.1,v,.04,H*.42,.04,'#8b8f8c');f.put('box',s*.3+.5,y+H*.2,v,1,.55,.04,'#e07b1a')
    V=d/2-.4;f.put('rarch',0,.5,V,min(2.2,w*.4),min(2.9,h*.8),.3,tr);f.put('arch',0,.5,V+.1,min(2.2,w*.4),min(2.9,h*.8),1,'#3a2a20')
    for e in(-1,1):f.put('cyl',e*(w/2-.7),.5,V+.1,.2,h-.2,.2,tr)
def mosque(f,w,d,t):
    c=['#f1ede2','#e6efe6','#f4efe0'][int(t*3)];g=['#3f8a62','#2f7f6d','#e9e5d8','#4c9a5c'][int(t*40)%4];h=5+t*2.5;R=min(w,d)*.2;H=h+9+t*5
    f.put('box',0,-1.8,0,w,2.1,d,'#b0a797');f.put('box',0,.3,0,w-.6,h,d-.6,c);f.put('box',0,h+.3,0,w-.2,.7,d-.2,g if t>.5 else c)
    f.put('oct',0,h+1,0,R*1.03,R*.5,R*1.03,c);f.put('onion',0,h+1+R*.5,0,R*1.06,R*1.7,R*1.06,g);f.put('cyl',0,h+1+R*2.1,0,.05,1.3,.05,'#c9a64a')
    r=min(.85,w*.09)
    for e in(-1,1) if w>9 else(1,):
        u=e*(w/2-r-.3);v=d/2-r-.3;f.put('oct',u,0,v,r,H*.86,r,c)
        for y in(.5,.8):f.put('oct',u,H*y,v,r*1.5,.35,r*1.5,g)
        f.put('onion',u,H*.86,v,r*1.15,H*.12,r*1.15,g)
    n=max(1,round((w-3)/3.2))
    for i in range(n):
        u=((i+.5)/n-.5)*(w-3);f.put('rpar',u,.3,d/2-.3,1.9,h*.7,.25,g);f.put('parch',u,.3,d/2-.2,1.9,h*.7,1,'#2b3036')
def church(f,w,d,t):
    c=['#f0ece1','#ded6c6','#e8d9b8','#8f8779'][int(t*4)];tr='#c9bfae' if c!='#8f8779' else '#d8d0c0';rf=['#a5472f','#8d4a38','#7b5648'][int(t*40)%3];h=5.5+t*2.5;s=min(4.4,w*.34);H=h*1.5+3
    f.put('box',0,-1.8,0,w,2.2,d,'#9b9284');f.put('box',0,.4,-.4,w-.8,h,d-1.2,c);f.put('gab',0,h+.4,-.4,w-.2,w*.36,d-.8,rf);f.put('gab',0,h+.4,d/2-1,w-.8,w*.38,.3,c)
    f.put('box',0,.4,d/2-s/2-.2,s,H,s-.2,c);f.put('box',0,H+.2,d/2-s/2-.2,s+.4,.35,s,tr);f.put('pyr',0,H+.5,d/2-s/2-.2,s,s*1.2,s-.2,rf)
    y=H+.5+s*1.15;V=d/2-s/2-.2;f.put('box',0,y,V,.13,1.7,.13,tr);f.put('box',0,y+1,V,.95,.13,.13,tr)
    f.put('rpar',0,.4,d/2-.3,1.7,3,.25,tr);f.put('parch',0,.4,d/2-.2,1.7,3,1,'#3a2c22');f.put('disc',0,h,d/2-.3,.8,.8,.2,tr);f.put('disc',0,h,d/2-.22,.6,.6,.2,'#33505e')
    n=max(1,round((d-s-2)/3.2))
    for i in range(n):
        v=((i+.5)/n-.5)*(d-s-2)-s/2
        for e in(-1,1):f.put('rpar',e*(w/2-.4),1.6,v,1.1,h*.6,.2,tr,e*math.pi/2);f.put('parch',e*(w/2-.32),1.6,v,1.1,h*.6,1,'#33505e',e*math.pi/2)
def make(A):
    items,skip,L=[],{},[];no=lambda r:skip.__setitem__(r,skip.get(r,0)+1)
    for q in A.raw.cut('building',A.k):
        if q['subtype']=='religious' or q['class'] in('mosque','temple','church','chapel','cathedral','religious','shrine'):L.append((0,q,A.at(q['g'],.3)))
    for q in A.raw.cut('place',A.k):
        c=q['basic_category'] or ''
        if 'place_of_worship' in c and (q['confidence'] or 0)>=.8 and q['operating_status']!='permanently_closed':L.append((1,q,None))
    L.sort(key=lambda a:(a[0],round(a[1]['g'].centroid.x,1),round(a[1]['g'].centroid.y,1)));used=set()
    for far,q,i in L:
        s=sort(q);c=q['g'].centroid
        if s is None:no('kind of worship not known');continue
        if far:                # a point beside or in a small low building of its own
            b=[(A.bg[j].distance(c),int(j)) for j in A.bt.query(c.buffer(9))];b=[x for x in b if x[0]<9]
            if any(j in used for _,j in b):no('the same place twice');continue
            b=[x for x in b if 25<=A.ba[x[1]]<=420 and A.B[x[1]][0] in(0,5,6) and A.B[x[1]][1]<105 and not A.B[x[1]][4]];i=min(b)[1] if b else None
        if i is None:no('no small building of its own at that point' if far else 'not in the area\'s data');continue
        if i in used:no('the same place twice');continue
        F=A.front(A.bg[i])
        if not F:no('outline too thin');continue
        x,z,w,d,a=F
        if A.ba[i]>1100 or max(w,d)>42:no('large: keeps its own outline');continue
        if min(w,d)<4 or max(w,d)/min(w,d)>3.2:no('outline too thin');continue
        r=shapely.minimum_rotated_rectangle(A.bg[i]);y=A.why(r,(i,))
        if y:                  # a smaller one inside the outline
            r=shapely.affinity.scale(r,.8,.8);w*=.8;d*=.8;y=A.why(r,(i,)) if min(w,d)>=4 else y
        if y:no('in the way: '+y);continue
        f=Fr(x,z,a);globals()[s](f,w,d,h01(A.k,round(x),round(z)));A.seat(f,r);used.add(i);A.taken.append(r);items.append(item(s,'place' if far else 'building',f,(i,),q['name']))
    return {'set':{},'items':items,'skip':skip,'src':len(L)}
import shapely.affinity
