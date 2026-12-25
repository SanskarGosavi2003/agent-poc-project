# deck heights for every flyover: roads.json r[6] = absolute deck height (m) per vertex. --write to save
import json,math,sys,heapq,collections as C,re
import numpy as np
from shapely import STRtree
from shapely.geometry import LineString,Point
src=open('prep_v2.py').read();a=src.index('# terrain');b=src.index('# roads → graph');c=src.index('lift=np.zeros(len(NP))')
head=src[:a].replace("seg,wat,lu,inf,pl,bl,ln=[load(n) for n in('segment','water','land_use','infrastructure','place','building','land')]","seg=load('segment');wat=load('water')")
body=src[b:c].replace("dict(a=node","dict(lv=max([v for v,be in lv if be[0]<e-1e-4 and be[1]>s+1e-4]or[0]),lo=min([v for v,be in lv if be[0]<e-1e-4 and be[1]>s+1e-4]or[0]),a=node")
G={};exec(head+body,G);E=G['edges'];rails=G['rails'];O='/home/user/agent-poc-project/malad/'
R=json.load(open(O+'roads.json'));B=json.load(open(O+'base.json'));GR,NX,NZ=B['grid'];HX,HZ=B['half'];T=B['terrain']
sc=1
def ter(x,z):
    a=min(max((x+HX)/GR,0),NX-1.001);b=min(max((z+HZ)/GR,0),NZ-1.001);i,j=int(a),int(b);u,v=a-i,b-j;g=lambda i,j:T[j*NX+i]*TS;return (g(i,j)*(1-u)+g(i+1,j)*u)*(1-v)+(g(i,j+1)*(1-u)+g(i+1,j+1)*u)*v
app=open('app.html').read();m=re.search(r'TH=base\.terrain[^;]*;',app).group(0);i=app.index('ter=');
TS=.1
assert len(E)==len(R),(len(E),len(R))
P=[[(r[5][i]/10,r[5][i+1]/10) for i in range(0,len(r[5]),2)] for r in R]
bad=sum(1 for e,p in zip(E,P) if len(e['c'])!=len(p) or abs(e['c'][0][0]-p[0][0])>.2 or abs(-e['c'][0][1]-p[0][1])>.2);print('edges',len(E),'mismatch',bad)
L=[LineString(p) for p in P];el=[k for k,e in enumerate(E) if e['lv']>0 and e['k']<5]
print('elevated',len(el),'levels',C.Counter(E[k]['lv'] for k in el),'not lifted before',sum(1 for k in el if not R[k][6]),'underpass',sum(1 for e in E if e['lo']<0 and e['k']<5))
RL=[(LineString([(x,-y) for x,y in g.coords]),n,c,lv) for c,n,gg,lv in rails for g in getattr(gg,'geoms',[gg])]
tr=STRtree(L);rt=STRtree([r[0] for r in RL])
wtr=G['unary_union']([transform(lambda x,y:(x,-np.asarray(y)),r['g']) for r in G['wat']]) if 0 else G['unary_union']([G['transform'](lambda x,y:(x,-np.asarray(y)),r['g']) for r in G['wat'] if r['class']!='swimming_pool'])
# vertex graph
vid={};V=[];adj=C.defaultdict(list);ev=[]
def vv(key,p):
    if key not in vid:vid[key]=len(V);V.append(p)
    return vid[key]
for k,p in enumerate(P):
    e=R[k];q=[vv(('n',e[0]),p[0])]+[vv((k,i),p[i]) for i in range(1,len(p)-1)]+[vv(('n',e[1]),p[-1])];ev.append(q)
    if e[2]<7:
        for a,b in zip(q,q[1:]):
            w=math.dist(V[a],V[b]);adj[a].append((b,w,k));adj[b].append((a,w,k))
gnd=[ter(*p) for p in V];isel=set(el)
# connected elevated chains, with what they cross
nb=C.defaultdict(list)
for k in el:nb[R[k][0]].append(k);nb[R[k][1]].append(k)
seen=set();chains=[]
for k in el:
    if k in seen:continue
    st=[k];ch=[];seen.add(k)
    while st:
        j=st.pop();ch.append(j)
        for n in R[j][:2]:
            for q in nb[n]:
                if q not in seen:seen.add(q);st.append(q)
    chains.append(ch)
req={}  # vertex -> absolute height needed
def need(k,pt,y,out):
    s=L[k].project(pt);acc=0;best=None
    for i in range(len(P[k])-1):
        d=math.dist(P[k][i],P[k][i+1])
        if acc+d>=s-1e-6 or i==len(P[k])-2:
            for q in(ev[k][i],ev[k][i+1]):req[q]=max(req.get(q,-9),y);out.add(q)
            return
        acc+=d
rep=[]
for ch in sorted(chains,key=lambda c:min(E[k]['lv'] for k in c)):
    cs=set(ch);src=set();what=C.Counter();ends={n for k in ch for n in R[k][:2]}
    for k in ch:
        for j in tr.query(L[k],predicate='intersects'):
            j=int(j)
            if j in cs or E[j]['lo']<0 or R[j][2]>6 or E[j]['lv']>=E[k]['lv'] or set(R[j][:2])&set(R[k][:2]):continue
            q=L[k].intersection(L[j]);q=q.centroid
            hj=max([req.get(v,-9) for v in ev[j]]+[ter(q.x,q.y)]) if j in isel else ter(q.x,q.y)
            need(k,q,hj+(6.4 if R[j][2]<5 else 4.6),src);what[R[j][4] or 'lane']+=1
        for j in rt.query(L[k],predicate='intersects'):
            if RL[j][2]=='subway' or RL[j][3]>=E[k]['lv']+0:continue
            q=L[k].intersection(RL[j][0]).centroid;need(k,q,ter(q.x,q.y)+8,src);what['RAIL']+=1
    ln=sum(L[k].length for k in ch);wx=any(L[k].intersects(wtr) for k in ch);nmz=' '.join(R[k][4] for k in ch);rep.append((round(ln),'WATER' if wx else '',sorted({R[k][4] for k in ch}),dict(what),[round(v) for v in P[ch[0]][0]]))
    if not src and (re.search('flyover|Highway|Coastal',nmz,re.I) or ln>150 and not wx):   # long deck with nothing mapped below: a viaduct, clear a normal street
        for k in ch:
            q=L[k].interpolate(.5,normalized=True);need(k,q,ter(q.x,q.y)+6,src)
    # level deck between crossings of the same chain
    sub=C.defaultdict(list)
    for k in ch:
        for a,b in zip(ev[k],ev[k][1:]):w=math.dist(V[a],V[b]);sub[a].append((b,w));sub[b].append((a,w))
    D={}
    for s in src:
        d={s:0};h=[(0,s)]
        while h:
            x,u=heapq.heappop(h)
            if x>d[u]:continue
            for v,w in sub[u]:
                if x+w<d.get(v,1e9):d[v]=x+w;heapq.heappush(h,(x+w,v))
        D[s]=d
    S=list(src);base={s:req[s] for s in S}
    for i,a in enumerate(S):
        for b in S[i+1:]:
            t=D[a].get(b)
            if not t:continue
            for v,x in D[a].items():
                if v in D[b] and x+D[b][v]<t+.5:req[v]=max(req.get(v,-9),base[a]+(base[b]-base[a])*x/t)
for r_ in sorted(rep,key=lambda r:-r[0]):print(r_)
# ramps: 5.5% along the road, steeper where a side street leaves the ramp
y=dict(req);par={};h=[(-(v),u) for u,v in y.items()];heapq.heapify(h);dirn={}
while h:
    x,u=heapq.heappop(h);x=-x
    if x<y.get(u,-9)-1e-6:continue
    for v,w,k in adj[u]:
        g=.055
        if u in dirn:
            a=dirn[u];b=((V[v][0]-V[u][0])/(w or 1),(V[v][1]-V[u][1])/(w or 1))
            if a[0]*b[0]+a[1]*b[1]<.8 and k not in isel:g=.14
        elif k not in isel and R[k][2]>3:g=.14
        n=x-g*w
        if n>gnd[v]+.02 and n>y.get(v,gnd[v])+.02:y[v]=n;dirn[v]=((V[v][0]-V[u][0])/(w or 1),(V[v][1]-V[u][1])/(w or 1));heapq.heappush(h,(-n,v))
# round the crests and the foot of each ramp
yy=[max(gnd[i],y.get(i,-9)) for i in range(len(V))];lifted={i for i in y if y[i]>gnd[i]+.05}
for _ in range(12):
    n={}
    for i in lifted:
        a=[(yy[v],w) for v,w,k in adj[i] if R[k][2]<5]
        if len(a)==2:n[i]=max(req.get(i,-9) if i in req else gnd[i],yy[i]*.5+.5*(a[0][0]*a[1][1]+a[1][0]*a[0][1])/((a[0][1]+a[1][1]) or 1))
    for i,v in n.items():yy[i]=v
N=0
for k,q in enumerate(ev):
    up=R[k][2]<7 and any(i in lifted for i in q);old=R[k][6]
    if up:N+=1
    R[k][6]=[round(yy[i],1) for i in q] if up else 0
print('raised edges',N)
low=0;gr=C.Counter()
for k in el:
    for a,b in zip(ev[k],ev[k][1:]):
        w=math.dist(V[a],V[b])
        if w>5:gr[int(abs(yy[a]-yy[b])/w*50)*2]+=1
print('deck grades %',sorted(gr.items()))
if '--write' in sys.argv:open(O+'roads.json','w').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in R)+'\n]')
