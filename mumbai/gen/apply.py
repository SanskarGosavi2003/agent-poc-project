"""apply.py: puts the generated layers on the areas: work/base + work/gen -> work/page/s. Things (temples, tanks …) go on with the landmarks, see src/lm/build.cjs. Needs nothing but Python."""
import json,os,math
H=os.path.dirname(os.path.abspath(__file__))+'/../work/';os.makedirs(H+'page/s',exist_ok=True);n=cl=0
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
    json.dump(q,open(H+'page/s/'+f,'w'),ensure_ascii=False,separators=(',',':'))
print('generated layers put on',n,'buildings;',cl,'trees and yard items cleared')
