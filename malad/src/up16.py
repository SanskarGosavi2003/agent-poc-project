# the car no longer jams: parked vehicles clear of the carriageway, forgiving narrow lanes, rescue when wedged
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("w=r.w/2+(k==2?.75:1.05);if(inside(","w=r.w/2+(k==2?1:1.2);if(inside(")
r("let pkT=0;\n","""{// whole footprint off the road surface, not just the middle of it
 const ok=p=>{const sx=sin(p.a),sz=cos(p.a),hl=p.V.len/2,hw=[.86,.62,.36,1.24,.95][p.k]??.86;for(const l of[-1,0,1])for(const w of[-1,1]){const n=nearSeg(p.x+sx*hl*l+sz*hw*w,p.z+sz*hl*l-sx*hw*w,q=>q[2]<6&&!q[6]);if(n&&n.d<(n.r.w>7?-.25:.05))return false}return true};const h=PK.filter(ok);PK.length=0;for(const p of h)PK.push(p)}let pkT=0;
""")
r("function seat(x,z,h){","function seat(x,z,h,K=4,far=0){")
r("if(e.k>4||e.k<1||","if(e.k>K||e.k<1||")
r("if(inside(X,Z))continue;m=q;","if(inside(X,Z)||far&&hypot(X-x,Z-z)<far)continue;m=q;")
r(" for(let q=0;q<n;q++){let fx=sin(pc.h),fz=cos(pc.h),v="," const DT=dt*n;for(let q=0;q<n;q++){let fx=sin(pc.h),fz=cos(pc.h),v=")
r("lim=.58/(1+abs(v)*.085)","lim=.7/(1+abs(v)*.11)")
r("  const cs=[-1,0,1].map(i=>i*(G.len/2-G.w));","""  // on the road surface itself nothing solid can stand, so there the body slims down to the gap that is left
  const RR=o=>{const s=surf(o.x,o.z,pc.y);return s.r?clamp(s.w-s.d+.03,s.w<2.6?.2:.6,G.w):G.w};
  const cs=[-1,0,1].map(i=>i*(G.len/2-G.w));""")
r("if(push(o,G.w,pc.y+.5))","if(push(o,RR(o),pc.y+.5))",2)
r("  for(const w of wg.get(floor(o.x/RC)","  if(y-ter(o.x,o.z)<2.6)for(const w of wg.get(floor(o.x/RC)")
r(" const F=surf(pc.x+sin(pc.h)*G.wb/2",""" // wedged with a pedal down: back onto the nearest lane. Waiting behind traffic is given longer
 if(g||b){const d=hypot(pc.x-(pc.jx??1e9),pc.z-(pc.jz??0));if(d>.8){pc.jx=pc.x;pc.jz=pc.z;pc.jt=0}else if((pc.jt+=DT)>(pc.why=='traffic'?6:2.5)){const X=pc.x,Z=pc.z;pc.jt=0;seat(X,Z,pc.h,5,5);pc.jx=pc.x;pc.jz=pc.z;pc.res=(pc.res||0)+1;say('Back on the road')}}else pc.jt=0;
 const F=surf(pc.x+sin(pc.h)*G.wb/2""")
open('app.html','w').write(s)
