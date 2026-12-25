# lanes always let a car through: no wall stops you on the centre line, and nothing parks in the line cars drive
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("function push(o,R0,y){let hit=0;","function push(o,R0,y){let hit=0;if(y-ter(o.x,o.z)<2.6){const c=nearSeg(o.x,o.z,q=>q[2]<7&&!q[6]);if(c&&c.d<(c.r.w<4.5?.4:-.3))return 0}")
r("const h=PK.filter(ok);PK.length=0;for(const p of h)PK.push(p)}let pkT=0;","""const h=PK.filter(ok);PK.length=0;const pg=new Map,bad=new Set;for(const p of h){const k=floor(p.x/6)+','+floor(p.z/6);(pg.get(k)??pg.set(k,[]).get(k)).push(p)}
 for(const e of DE){if(e.k>5||e.r[6]||e.r[2]==0)continue;const f=e.of?.[0]??0;for(let q=1;q<e.L;q+=2.2){eAt(e,q,t1);const x=t1.x-t1.dz*f,z=t1.z+t1.dx*f,X=floor(x/6),Z=floor(z/6);for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)for(const p of pg.get((X+a)+','+(Z+b))??[]){const sx=sin(p.a),sz=cos(p.a),dx=p.x-x,dz=p.z-z,u=max(0,abs(dx*sx+dz*sz)-p.V.len/2),v=max(0,abs(dx*sz-dz*sx)-([.86,.62,.36,1.24,.95][p.k]??.86));if(u*u+v*v<1.21)bad.add(p)}}}
 for(const p of h)if(!bad.has(p))PK.push(p)}let pkT=0;""")
open('app.html','w').write(s)
