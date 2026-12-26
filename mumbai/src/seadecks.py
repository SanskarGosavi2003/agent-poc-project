"""seadecks.py [--write]: bridges over open water. The map says "bridge" but not how high, so long ones lay on the sea. Works on all areas at once, in city metres, so heights agree across area edges.
A deck climbs from the shore at an easy slope to its clear height above the water. Known bridges have their own height. Writes roads.json of sq/<area> and page/s/<area>"""
import json,os,sys,math,heapq,re,glob,shutil
from shapely.geometry import Polygon,Point
from shapely.strtree import STRtree
from shapely import prepare
W=os.path.dirname(os.path.abspath(__file__))+'/../work/';HX,HZ=3866,2056;WR='--write' in sys.argv
# name part -> clear height over the water, metres (Sea Link: general knowledge of the bridge, not a survey)
KNOWN=[('Sea Link',17),('Sealink',17),('Atal',24),('Trans Harbour',24),('Coastal Road',9)];SLOPE=.035;MINL=90
SQ=[os.path.basename(p) for p in glob.glob(W+'page/s/*') if os.path.isdir(p)]
A={};polys=[];wy=[]
for s in SQ:
    c,r=map(int,s.split('_'));ox,oz=c*7732,-r*4112;p=W+f'page/s/{s}/'
    b=json.load(open(p+'base.json'));R=json.load(open(p+'roads.json'));A[s]=(ox,oz,R)
    for w,y in zip(b['water'],b['waterY']):
        k=1
        q=Polygon([(w[i]/10+ox,w[i+1]/10+oz) for i in range(0,len(w)-1,2)]).buffer(0)
        if q.area>2500:polys.append(q);wy.append(y)
T=STRtree(polys)
for q in polys:prepare(q)
def water(x,z):
    pt=Point(x,z);v=[wy[i] for i in T.query(pt) if polys[i].contains(pt)];return max(v) if v else None

def clear(n):return next((h for k,h in KNOWN if k in n),9)
def ground(s):
    b=json.load(open(W+f'page/s/{s}/base.json'));g,nx,nz=b['grid'];T0=b['terrain']
    def f(x,z):
        u=min(max((x+HX)/g,0),nx-1.001);v=min(max((z+HZ)/g,0),nz-1.001);i,j=int(u),int(v);a,c=u-i,v-j;q=lambda i,j:T0[min(j,nz-1)*nx+min(i,nx-1)]
        return ((q(i,j)*(1-a)+q(i+1,j)*a)*(1-c)+(q(i,j+1)*(1-a)+q(i+1,j+1)*a)*c)/10
    return f
def main():
    G={s:ground(s) for s in A};V={};N={};gone=[];work=[];K=lambda p:(round(p[0]*2),round(p[1]*2))
    for s,(ox,oz,R) in A.items():
        for i,r in enumerate(R):
            if r[4]=='Haji Ali Causeway':r[2]=6  # for walking only
            if r[2]>5:continue
            c=r[5];P=[(c[k]/10+ox,c[k+1]/10+oz) for k in range(0,len(c),2)]
            L=sum(math.dist(P[k],P[k-1]) for k in range(1,len(P)) if water((P[k][0]+P[k-1][0])/2,(P[k][1]+P[k-1][1])/2) is not None)
            if L>MINL and not r[6]:
                # still being built (Versova-Bandra link, the second part of the Coastal Road) and its work jetties: nothing to drive on yet
                if re.search('Versova - Bandra|Danda Conn|Phase II$',r[4]) or r[2]==5 and(s in('0_-2','0_-3','0_-4') or 'Sea Link' in r[4]):gone.append((s,i,r[4],round(L)));r[2]=9;continue
            if not r[6] and L<=MINL:continue
            # a road that meets a hill here is a tunnel in reality (Coastal Road under Malabar Hill): left alone
            if L>MINL and max(G[s](x-ox,z-oz) for x,z in P)>20:print('left alone',s,i,r[4]);continue
            # a point every 20 m at most, so that the climb has somewhere to happen
            H=list(r[6]) if r[6] else [G[s](x-ox,z-oz) for x,z in P];Q=[P[0]];h=[H[0]]
            for k in range(1,len(P)):
                m=max(1,math.ceil(math.dist(P[k],P[k-1])/20)) if L>MINL else 1
                for q in range(1,m+1):Q.append(tuple(P[k-1][a]+(P[k][a]-P[k-1][a])*q/m for a in(0,1)));h.append(H[k-1]+(H[k]-H[k-1])*q/m)
            top=clear(r[4]) if r[2]<5 else 3.6
            if r[4]=='' and r[2]<5:top=9
            work.append((s,i,r,Q,L));ks=[K(p) for p in Q]
            for k,p,y in zip(ks,Q,h):
                w=water(*p) if L>MINL else None;v=V.setdefault(k,[y,None,p]);v[0]=max(v[0],y)
                if w is not None:
                    if y<w-2:w=0
                    v[1]=max(v[1] or 0,w+top)
            for a,b in zip(ks,ks[1:]):
                if a!=b:d=math.dist(V[a][2],V[b][2]);N.setdefault(a,{})[b]=d;N.setdefault(b,{})[a]=d
    # nothing may rise faster than the slope from a point that stays where it is
    # land points of a deck close to the water may move too, unless a road on the ground ends there
    end=set()
    for s,(ox,oz,R) in A.items():
        for r in R:
            if not r[6] and r[2]<7:
                c=r[5]
                for x,z in((c[0],c[1]),(c[-2],c[-1])):end.add(K((x/10+ox,z/10+oz)))
    far={k:0 for k,v in V.items() if v[1] is not None};q=[(0,k) for k in far]
    while q:
        d,k=heapq.heappop(q)
        if d>far[k]:continue
        for o,l in N.get(k,{}).items():
            if d+l<min(110,far.get(o,1e9)):far[o]=d+l;heapq.heappush(q,(d+l,o))
    for k in far:
        v=V[k]
        if v[1] is None and k not in end and N.get(k) and len(N[k])>1:v[1]=v[0]
    D={};q=[]
    for k,v in V.items():
        if v[1] is None:D[k]=v[0];q.append((v[0],k))
    heapq.heapify(q)
    while q:
        d,k=heapq.heappop(q)
        if d>D[k]:continue
        for o,l in N.get(k,{}).items():
            if V[o][1] is not None and d+l*SLOPE<D.get(o,1e9):D[o]=d+l*SLOPE;heapq.heappush(q,(D[o],o))
    Y={k:v[0] if v[1] is None else min(max(v[0],v[1]),D.get(k,v[1])) for k,v in V.items()};fix={k for k,v in V.items() if v[1] is None}
    for _ in range(40):Y={k:y if k in fix or not N.get(k) else (y+sum(Y[o] for o in N[k])/len(N[k]))/2 for k,y in Y.items()}
    rows={}
    for s,i,r,Q,L in work:
        if L<=MINL:
            continue
        ox,oz,_=A[s];h=[round(Y[K(p)],1) for p in Q];o=[]
        for x,z in Q:o+=[round((x-ox)*10),round((z-oz)*10)]
        was=max(r[6]) if r[6] else None;r[5]=o;r[6]=h
        g=max(abs(h[k]-h[k-1])/max(1,math.dist(Q[k],Q[k-1])) for k in range(1,len(h)) if math.dist(Q[k],Q[k-1])>3)
        rows.setdefault(r[4] or '-',[]).append((s,i,round(L),was,max(h),round(g*100,1)))
    for n,v in sorted(rows.items()):print(n,v)
    print('taken out:',len(gone),gone)
    if WR:
        for s in ({w[0] for w in work if w[4]>MINL}|{g[0] for g in gone})-{'0_0'}:
            for p in(f'page/s/{s}/roads.json',f'sq/{s}/roads.json'):
                p=W+p
                if os.path.exists(p):
                    if not os.path.exists(p+'.flat'):shutil.copy(p,p+'.flat')
                    json.dump(A[s][2],open(p,'w'),ensure_ascii=False,separators=(',',':'))
main()
