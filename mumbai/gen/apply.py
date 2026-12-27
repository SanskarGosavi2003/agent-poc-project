"""apply.py: puts the generated layers on the areas: work/base + work/gen -> work/page/s. Things (temples, tanks …) go on with the landmarks, see src/lm/build.cjs. Needs nothing but Python."""
import json,os,math
H=os.path.dirname(os.path.abspath(__file__))+'/../work/';os.makedirs(H+'page/s',exist_ok=True);n=cl=wn=0
for f in sorted(os.listdir(H+'base')):
    q=json.load(open(H+'base/'+f));g=H+'gen/'+f
    if os.path.exists(g):
        for o in json.load(open(g)).values():
            for i,(k,h) in o['set'].items():q['buildings.json'][int(i)][:2]=[k,h];n+=1
        gone={i for o in json.load(open(g)).values() for i in o.get('drop',())}
        if gone:q['trees.json']=[v for i,v in enumerate(q['trees.json']) if i not in gone];cl+=len(gone)
        # (a yard item is a whole set, up to 10 m from its point)
        # nothing of the map grows through a generated thing: trees, scrub and yard items under it go
        C={}
        for o in json.load(open(g)).values():
            for t in o['items']:
                P=[p for p in t['parts'] if p[2]<4];W=[max(abs(p[1])+(p[4] if p[0] in(1,2,3,4,5,6,16) else p[4]/2) for p in P)+.6,max(abs(p[3])+(p[6] if p[0] in(1,2,3,4,5,6,16) else p[6]/2) for p in P)+.6];R=math.hypot(*W)+15
                for i in range(int((t['x']-R)//50),int((t['x']+R)//50)+1):
                    for j in range(int((t['z']-R)//50),int((t['z']+R)//50)+1):C.setdefault((i,j),[]).append((t['x'],t['z'],math.cos(t['a']),math.sin(t['a']),*W))
        def free(x,z,m=0):
            for X,Z,c,s,a,b in C.get((int(x//50),int(z//50)),()):
                if abs((x-X)*c-(z-Z)*s)<a+m and abs((x-X)*s+(z-Z)*c)<b+m:return False
            return True
        for d,k,e in((q,'trees.json',0),(q['land.json'],'plants',0),(q['land.json'],'items',1)):L=len(d[k]);d[k]=[v for v in d[k] if free(v[e]/10,v[e+1]/10,e*10)];cl+=L-len(d[k])
        for v in q['site.json']['areas']:          # a mapped play area under a court: the court is it, no swings in its middle
            c=v[2];m=len(c)//2
            if v[0]==0 and m and not free(sum(c[0::2])/m/10,sum(c[1::2])/m/10):v[1]='x'
    if os.path.exists(g):          # the fronts: [floor height, bay, balconies, window] as four small numbers behind the building's other data
        for o in json.load(open(g)).values():
            for i,(a,b,c,d,*_) in o.get('look',{}).items():
                w=q['buildings.json'][int(i)]
                while len(w)<8:w.append(0)
                w[8:]=[[min(255,max(1,round((a-2)*40))),min(255,max(1,round((b-1.4)*40))) if b else 0,round(c*200),round(d*500)]]
    if os.path.exists(g):          # lamps and poles from photos
        for o in json.load(open(g)).values():
            if o.get('lamps'):q['base.json']['lamps']=[[round(a*10),round(b*10),round(c*100),d,round(e*10)] for a,b,c,d,e in o['lamps']]
            for x,z,h in o.get('posts',()):q['match.json']['x']+=[['box',x,z,-.6,.2,h+.6,.2,0,'#8d8a82'],['box',x,z,h-.9,1.5,.1,.1,int(x*7)%180,'#6f6c66']]
    if os.path.exists(g):          # steps and entrances; a tree standing in one goes
        D={}
        for o in json.load(open(g)).values():
            for p in o.get('feet',()):
                q['match.json']['x']+=[['box',*b] for b in p['b']];b=p['b'][0];D.setdefault((int(b[0]//20),int(b[1]//20)),[]).append((b[0],b[1],math.cos(math.radians(b[6])),math.sin(math.radians(b[6])),b[3]/2+.4,b[5]/2+.6))
        if D:L=len(q['trees.json']);q['trees.json']=[v for v in q['trees.json'] if not any(abs((v[0]/10-x)*c-(v[1]/10-z)*s)<a and abs((v[0]/10-x)*s+(v[1]/10-z)*c)<b for i in(-1,0,1) for j in(-1,0,1) for x,z,c,s,a,b in D.get((int(v[0]/10//20)+i,int(v[1]/10//20)+j),()))];cl+=L-len(q['trees.json'])
    if os.path.exists(g):          # new compound walls and their gates
        W=[w for o in json.load(open(g)).values() for w in o.get('walls',())];SG={}
        for w in W:
            for r in w['runs']:
                q['site.json']['walls'].append([0,[round(v*10) for v in r],w['col']])
                for i in range(0,len(r)-2,2):
                    a,b,c,d=r[i:i+4];m=max(1,int(math.hypot(c-a,d-b)//4))
                    for j in range(m+1):SG.setdefault((int((a+(c-a)*j/m)//8),int((b+(d-b)*j/m)//8)),[]).append((a,b,c,d))
            q['extra.json']['gates']+=[[round(x*10),round(z*10),round(a*100)] for x,z,a in w['gates']];wn+=1
        def clear(x,z,m):
            for i in(-1,0,1):
                for j in(-1,0,1):
                    for a,b,c,d in SG.get((int(x//8)+i,int(z//8)+j),()):
                        L=(c-a)**2+(d-b)**2;t=min(1,max(0,((x-a)*(c-a)+(z-b)*(d-b))/L)) if L else 0
                        if math.hypot(a+(c-a)*t-x,b+(d-b)*t-z)<m:return False
            return True
        if SG:
            for d,k,e in((q,'trees.json',0),(q['land.json'],'plants',0),(q['land.json'],'items',1)):L=len(d[k]);d[k]=[v for v in d[k] if clear(v[e]/10,v[e+1]/10,.7+e*2.5)];cl+=L-len(d[k])
    json.dump(q,open(H+'page/s/'+f,'w'),ensure_ascii=False,separators=(',',':'))
print('generated layers put on',n,'buildings;',cl,'trees and yard items cleared;',wn,'places walled')
