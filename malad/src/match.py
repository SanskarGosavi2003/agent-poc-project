"""match.py [out] : checks and joins match/*.json (one file per road, one writer each) into ../match.json

A road file: {"b":{...},"s":[...],"x":[...]}   metres; heights are above the building's own ground line
b  "<building index>": {"h":height, "t":type, "c":"#wall", "a":"#accent (balcony/ledge)", "f":flags, "k":{"<edge>":[kind per bay, left to right as seen from the street]}, "seen":"short note"}
   type 0 small house, 1 mid-rise flats, 2 tower, 3 big plain block, 4 shed, 5 low-rise with shops, 6 worship. Only 1 and 5 can have shops.
   flags 1 pitched tin roof, 2 green building net, 4 flat roof for sure, 8 darker/dirtier wall (add them up)
   kind 0 kirana 1 pharmacy 2 phones 3 clothes 4 hardware 5 food 6 general 7 boutique 8 glass front; 29 shut; 99 leave to the page. No boards come from kinds: write boards in s
n  [type,h,x,z,X,Z,depth,"#wall",flags] a building the map lacks (a shop row, a stall block, a chowky): x,z is the left end of its front and X,Z the right end as seen from the street,
   depth goes back. Call the first one "n0", the next "n1" ... in b, s and awn; its front is edge 0. Keep clear of the road: see.py at gives x,z for a place in a picture
s  [building, edge, left m, right m, bottom m, top m, background "#rrggbb" or ["#top","#bottom"], [lines], depth m (default .62)]
   line: [words, centre x 0..1, centre y 0..1 from the top, letter height as part of board height, "#colour", font letters, widest part 0..1]
   font letters: "" plain bold, "a" Arial, "s" serif, "i" script, "d" Marathi/Hindi, add "l" light, "t" slanted, "r" turned upright (letter height is then part of board WIDTH)
   ["#",x0,y0,x1,y1,"#colour"] a filled band; ["o",x,y,radius as part of height,"#colour"] a dot
x  ["tree",x,z,kind 0..5 (1 palm)] ["clear",x,z,radius] removes trees and wild grass  ["wall",x,z,X,Z,"#c"] 1.9 m  ["low",x,z,X,Z,"#c"] 1.1 m  ["nowall",x,z,radius] removes estimated walls, gates and wild grass
   ["awn",building,edge,left m,right m,height where it meets the wall,out m,"#colour","tin"|"cloth"|"flat"]  awning over a shop front (flat = concrete ledge)
   ["gate",x,z,angle,clear width,pillar height,"#pillar","#iron" or null]  ["box",x,z,y,w,h,d,angle,"#c"] y = bottom above ground; "solid" = same but cannot be driven through
   ["spire",x,z,y,width,height,"#c",angle] temple tower with flag  ["dome",x,z,y,width,height,"#c"]
   angle in degrees: 0 = width runs east-west and front faces south, 90 = front faces east
"""
import json,sys,glob,re,os
from math import hypot
H=os.path.dirname(os.path.abspath(__file__));H=H if os.path.exists(H+'/../src/match') else os.path.join(H,'..','src')
BL=json.load(open(H+'/../buildings.json'));C=re.compile(r'#[0-9a-fA-F]{6}$');E=[]
MADE=json.load(open(H+'/match_done.json'))
BAD=re.compile(r'\bdr\.?\b|डॉ|\b\d{8,}\b|\bgst|\blic\b|licen[cs]e|\bmob\b|advocate',re.I)
def col(c):return isinstance(c,str) and C.match(c)
out={'b':{},'s':[],'x':[],'n':[]};N0=len(BL);RL=[r for r in json.load(open(H+'/../roads.json')) if r[2]<=5];own={}
for f in ([H+'/match/'+os.path.basename(sys.argv[2])] if len(sys.argv)>2 else sorted(glob.glob(H+'/match/*.json'))):
    n=os.path.basename(f)
    try:M=json.load(open(f))
    except Exception as e:E.append(f'{n}: not readable JSON: {e}');continue
    def bad(*a):E.append(n+': '+' '.join(map(str,a)))
    base=len(BL)
    for q in M.get('n',[]):
        try:
            t,h,x,z,X,Z,dp,c,fl=q;l=hypot(X-x,Z-z);nx,nz=-(Z-z)/l,(X-x)/l;assert t in range(7) and 2<=h<=180 and 1.6<=l<=150 and 1<=dp<=60 and col(c)
            P=[(x,z),(X,Z),(X-nx*dp,Z-nz*dp),(x-nx*dp,z-nz*dp)]
            nr=min(range(N0),key=lambda k:abs(BL[k][5][0]/10-x)+abs(BL[k][5][1]/10-z));BL.append([t,round(h*10),BL[nr][2],9273965,'',[round(v*10) for p in P for v in p],[],[c,fl,0]]);out['n'].append(BL[-1])
            for r in RL:
                a=r[5]
                if abs(a[0]/10-x)>1500 or abs(a[1]/10-z)>1500:continue
                for i in range(0,len(a)-2,2):
                    A,B,U,V=a[i]/10,a[i+1]/10,a[i+2]/10-a[i]/10,a[i+3]/10-a[i+1]/10
                    for k in range(5):
                        px,pz=x+(X-x)*k/4,z+(Z-z)*k/4;w=max(0,min(1,((px-A)*U+(pz-B)*V)/(U*U+V*V or 1)))
                        if hypot(A+U*w-px,B+V*w-pz)<2.6:raise ValueError(f'front is on the road "{r[4]}"')
        except Exception as e:sys.exit(f'{n}: new building {q} {e!r}: move it or take it out (numbers after it would slip)')
    num=lambda i:base+int(i[1:]) if isinstance(i,str) and i[0]=='n' else int(i)
    def bld(i):
        i=num(i)
        if not 0<=i<len(BL):bad('no building',i);return 0
        c=BL[i][5];x=sum(c[0::2])/len(c)*.2;z=sum(c[1::2])/len(c)*.2
        if any(a<x<b and p<z<q for a,p,b,q in MADE):bad('building',i,'is in a finished stretch, leave it');return 0
        return 1
    for k,q in M.get('b',{}).items():
        if not bld(k):continue
        k=str(num(k))
        if k in own:bad('building',k,'already in',own[k]);continue
        own[k]=n;o={}
        for a,v in q.items():
            if a=='h' and (not isinstance(v,(int,float)) or not 2<=v<=180):bad(k,'height',v)
            elif a in('c','a') and not col(v):bad(k,'colour',v)
            elif a=='t' and v not in range(7):bad(k,'type',v)
            elif a=='k':
                c=BL[int(k)][5];m=len(c)//2;L=[];t=q.get('t',BL[int(k)][0])
                if t not in(1,5):bad(k,'has shops but type',t)
                for e,b in v.items():
                    e=int(e)
                    if e>=m:bad(k,'no edge',e);continue
                    j=(e+1)%m;l=hypot(c[2*j]-c[2*e],c[2*j+1]-c[2*e+1])/10;nb=max(1,int(l/(3.1 if t==1 else 2.9)+1e-4))
                    if len(b)!=nb:bad(k,'edge',e,'has',nb,'bays, got',len(b))
                    for i,w in enumerate(b[:nb]):
                        if w!=99:L+=[e,i,w]
                o['k']=L
            elif a in('h','c','a','t','f'):o[a]=v
        out['b'][k]=o
    for s in M.get('s',[]):
        try:
            i,e,a,b,y,Y,bg,L=s[:8]
            if not bld(i):continue
            i=s[0]=num(i);c=BL[i][5];m=len(c)//2;j=(e+1)%m;l=hypot(c[2*j]-c[2*e],c[2*j+1]-c[2*e+1])/10
            if e>=m or not -1<=a<b<=l+1:bad('board',s[:6],'off the edge, length',round(l,1))
            if not .1<=Y-y<=12:bad('board height',s[:6])
            for g in(bg if isinstance(bg,list) else [bg]):
                if not col(g):bad('board colour',s[:6],g)
            for q in L:
                if q[0]=='#':assert len(q)==6 and col(q[5]);continue
                if q[0]=='o':assert len(q)==5 and col(q[4]);continue
                assert len(q)>=5 and col(q[4]) and q[3]>0
                if BAD.search(q[0]):bad('leave these words out:',q[0])
            out['s'].append(s)
        except Exception as x:bad('board not understood',json.dumps(s,ensure_ascii=False)[:160],repr(x))
    LEN={'tree':4,'clear':4,'wall':6,'low':6,'nowall':4,'gate':8,'box':9,'solid':9,'spire':8,'dome':7,'awn':9}
    for q in M.get('x',[]):
        if q[0] not in LEN or len(q)!=LEN[q[0]]:bad('object',q,'needs',LEN.get(q[0]),'values')
        elif q[0]=='awn':
            if not bld(q[1]):continue
            q[1]=num(q[1]);c=BL[q[1]][5];mm=len(c)//2;e=q[2];j=(e+1)%mm;l=hypot(c[2*j]-c[2*e],c[2*j+1]-c[2*e+1])/10 if e<mm else 0
            if not -1<=q[3]<q[4]<=l+1 or not .3<=q[6]<=4 or not col(q[7]) or q[8] not in('tin','cloth','flat'):bad('awning',q,'edge length',round(l,1))
            else:out['x'].append(q)
        elif any(a<q[1]<b and p<q[2]<r for a,p,b,r in MADE):bad('object in a finished stretch',q)
        else:out['x'].append([q[0],q[1],q[2],q[3],*q[4:]])
O=sys.argv[1] if len(sys.argv)>1 else H+'/../match.json'
if E:print('\n'.join(E))
json.dump(out,open(O,'w'),ensure_ascii=False,separators=(',',':'))
print(len(out['n']),'new',len(out['b']),'buildings',len(out['s']),'boards',len(out['x']),'objects',os.path.getsize(O),'bytes',len(E),'problems');sys.exit(1 if E else 0)
