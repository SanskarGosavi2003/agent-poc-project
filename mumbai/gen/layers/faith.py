"""faith: temples, mosques and churches of the quarters, each with the shape that tells it from afar, on the outline of its own building."""
import math,re,shapely
from core import Fr,item,h01
def sort(q):
    n=q['name'].lower();c=q.get('class') or q.get('basic_category') or ''
    if re.search(r'masjid|mosque|dargah|madras+a|jamat ?khana|eidgah',n) or c in('mosque','muslim_place_of_worship'):return 'mosque'
    if re.search(r'church|cathedral|chapel|our lady|\bst\.? ',n) or c in('church','chapel','cathedral','christian_place_of_worship'):return 'church'
    if re.search(r'gurudwara|gurdwara|agiary|atash|synagogue|vihar|buddh|derasar|jain',n) or c in('buddhist_place_of_worship','jewish_place_of_worship'):return 'other'
    if re.search(r'mandir|temple|devasthan|ganesh|hanuman|shiv\b|sai baba|\bmata\b',n) or c in('temple','hindu_place_of_worship'):return 'temple'
    return None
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
        if s in(None,'other'):no('kind of worship not known, or without a model yet');continue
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
        f=Fr(x,z,a);{'temple':temple,'mosque':mosque,'church':church}[s](f,w,d,h01(A.k,round(x),round(z)));A.seat(f,r);used.add(i);A.taken.append(r);items.append(item(s,'place' if far else 'building',f,(i,),q['name']))
    return {'set':{},'items':items,'skip':skip,'src':len(L)}
import shapely.affinity
