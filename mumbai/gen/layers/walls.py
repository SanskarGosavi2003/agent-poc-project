"""walls: closes the open stretches round mapped societies, schools, colleges and hospitals. Walls that stand already stay; streets, driveways and mapped gates stay open; a place with no way in gets a gate on its street side.
walls: [{name, col, runs: [[x,z,x,z,…]], gates: [[x,z,angle]]}] in local metres; apply.py hands them to the page, which draws them, gives them their height and makes them solid."""
import math,colorsys,numpy as np,shapely
from core import h01
KIND={'residential','school','college','hospital'};STEP=2.
def big(g):
    p=[q for q in shapely.get_parts(g) if q.geom_type=='Polygon'];return max(p,key=lambda q:q.area) if p else None
def colour(*a):      # plastered walls of Mumbai: cream, ochre, pink, pale green, grey; every place its own shade
    h,s,v=((.11,.17,.84),(.09,.3,.78),(.04,.2,.8),(.3,.07,.76),(.12,.04,.74),(.13,.26,.86))[int(h01(*a,1)*6)];r=colorsys.hsv_to_rgb((h+(h01(*a,2)-.5)*.03)%1,s*(.8+.4*h01(*a,3)),v*(.94+.1*h01(*a,4)));return '#'+''.join(f'{int(min(1,c)*255):02x}' for c in r)
def make(A):
    walls,skip,n=[],{},0
    def no(r):skip[r]=skip.get(r,0)+1
    old=[g for g in A.wl.geometries];S=[];                                  # every standing wall as straight pieces with their direction
    def add(c):
        for a,b in zip(c,c[1:]):
            if math.dist(a,b)>.3:S.append((shapely.LineString([a,b]),math.atan2(b[1]-a[1],b[0]-a[0])))
    for g in old:add(list(g.coords))
    for q in A.plots:add(q)
    ST=shapely.STRtree([s for s,_ in S]);mine=[]
    gates=shapely.STRtree([shapely.Point(*g) for g in A.gates]);tk=shapely.STRtree(A.taken)
    par=lambda a,b:abs(math.sin(a-b))<.5
    def stands(m,ang):return any(par(S[i][1],ang) for i in ST.query(m.buffer(5),'intersects')) or any(par(b,ang) and l.distance(m)<5 for l,b in mine)
    for q in sorted((q for q in A.raw.cut('land_use',A.k) if q['class'] in KIND),key=lambda q:(round(q['g'].centroid.x,1),round(q['g'].centroid.y,1),round(q['g'].area))):
        p=big(q['g'])
        if p is None or p.area<250 or p.area>60000:continue
        n+=1;c=p.centroid
        if p.bounds[0]<-3860 or p.bounds[2]>3860 or p.bounds[1]<-2050 or p.bounds[3]>2050:no('over the edge of the area');continue
        ins=[int(i) for i in A.bt.query(p,'intersects') if A.ba[i]>4 and p.contains(A.bg[i].centroid)]
        if not ins:no('no building in it');continue
        if sum(A.ba[i] for i in ins)>.62*p.area:no('built up to its edge');continue
        # outlines are often drawn to the middle of the street: cut back to the plot, but not at its own inner roads
        cut=[A.rg[i].buffer(1.3) for i in A.rt.query(p,'intersects') if A.rd[i][2]<=4 and A.rd[i][0].intersection(p.buffer(-3)).length<.8*A.rd[i][0].length]
        z=big(shapely.difference(p,shapely.union_all(cut))) if cut else p
        if z is None or z.area<.5*p.area:no('a street runs through it');continue
        z=big(shapely.make_valid(z.simplify(.6)));L=list(shapely.orient_polygons(z).exterior.coords);run,runs,free,had=[],[],0,0
        ring=[]                                                   # steps along the edge: start, end, direction, state
        for a,b in zip(L,L[1:]):
            l=math.dist(a,b);k=max(1,round(l/STEP));ang=math.atan2(b[1]-a[1],b[0]-a[0])
            for j in range(k):
                P=(a[0]+(b[0]-a[0])*j/k,a[1]+(b[1]-a[1])*j/k);Q=(a[0]+(b[0]-a[0])*(j+1)/k,a[1]+(b[1]-a[1])*(j+1)/k);s=shapely.LineString([P,Q]);m=shapely.Point((P[0]+Q[0])/2,(P[1]+Q[1])/2)
                if len(A.rt.query(s,'dwithin',.9)):st='open'
                elif any(A.ba[i]>1 for i in A.bt.query(s,'dwithin',.4)):st='building'
                elif stands(m,ang):st='wall'
                elif len(gates.query(m,'dwithin',3.2)):st='open'
                elif len(A.rails.query(s,'dwithin',1.5)) or len(A.pl.query(s,'dwithin',1)) or len(A.wt.query(s,'dwithin',.5)) or len(A.ht.query(s,'dwithin',1)) or len(tk.query(s,'dwithin',.6)):st='blocked'
                else:st='new'
                ring.append([P,Q,ang,st])
        # stretches shorter than 5 m between two standing walls are most likely their entrance
        N=len(ring);i0=next((i for i in range(N) if ring[i][3]!='new'),None);R=ring if i0 is None else ring[i0:]+ring[:i0];G=[];i=0
        while i<N:
            j=i
            while j<N and R[j][3]==R[i][3]:j+=1
            G.append([R[i][3],i,j,sum(math.dist(r[0],r[1]) for r in R[i:j])]);i=j
        for g in G:
            if g[0]=='new' and g[3]<5:g[0]='open' if g[3]>2.4 else 'left'
        new=[g for g in G if g[0]=='new']
        if not new:no('has its wall already' if any(g[0]=='wall' for g in G) else 'no room for a wall');continue
        gt=[]
        if not any(g[0]=='open' and g[3]>2.4 for g in G) and not len(gates.query(z.exterior,'dwithin',7)):       # nobody could get in
            best=None
            for g in new:
                for i in range(g[1]+1,g[2]-2):
                    e=R[i-1:i+3]
                    if len(e)<4 or max(abs(math.sin(x[2]-e[0][2])) for x in e)>.05:continue
                    M=R[i][1];nx,nz=math.sin(R[i][2]),-math.cos(R[i][2]);O=shapely.LineString([(M[0]+nx*.5,M[1]+nz*.5),(M[0]+nx*4,M[1]+nz*4)]).buffer(1.4,cap_style='flat')
                    if any(A.ba[v]>1 for v in A.bt.query(O,'intersects')):continue
                    w=A.rt.query_nearest(shapely.Point(*M));d=float(A.rg[w[0]].distance(shapely.Point(*M))) if len(w) else 99
                    if best is None or d<best[0]-.01:best=(d,i,M,math.atan2(nx,nz),g)
            if best is None or best[0]>40:no('no place for a gate');continue
            _,i,M,a,g=best;gt=[[round(M[0],2),round(M[1],2),round(a,3)]];t=(math.cos(R[i][2]),math.sin(R[i][2]))
            new.remove(g);A0=(M[0]-t[0]*2.45,M[1]-t[1]*2.45);B0=(M[0]+t[0]*2.45,M[1]+t[1]*2.45)
            left=[r[0] for r in R[g[1]:g[2]] ]+[R[g[2]-1][1]];u=[x for x in left[:i-g[1]+1] if (x[0]-M[0])*t[0]+(x[1]-M[1])*t[1]<-2.6 or x in left[:max(0,i-g[1]-2)]]+[A0];v=[B0]+[x for x in left[i-g[1]+1:] if (x[0]-M[0])*t[0]+(x[1]-M[1])*t[1]>2.6 or x in left[i-g[1]+4:]];runs=[u,v]
        runs+=[[r[0] for r in R[g[1]:g[2]]]+[R[g[2]-1][1]] for g in new];o=[]
        for r in runs:
            if len(r)<2:continue
            l=shapely.LineString(r).simplify(.05);l=shapely.LineString([(round(x,1),round(y,1)) for x,y in l.coords])
            if l.length>.8:o.append([v for xy in l.coords for v in xy])
        if not o:no('no room for a wall');continue
        for r in o:
            c_=list(zip(r[::2],r[1::2]))
            for a,b in zip(c_,c_[1:]):
                if math.dist(a,b)>.3:mine.append((shapely.LineString([a,b]),math.atan2(b[1]-a[1],b[0]-a[0])))
        walls.append({'name':q['name'],'col':colour(round(c.x),round(c.y)),'runs':o,'gates':gt})
    return {'set':{},'items':[],'skip':skip,'src':n,'walls':walls}
