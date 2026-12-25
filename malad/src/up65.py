# up65: vehicles steer like vehicles. Small bends close together count as one bend and are taken slowly; near the viewer the back axle follows the front one, so nothing turns about its own middle. Roads are not changed.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
r("if(l<.05||m<.05)continue;const a=Math.acos(clamp((ax*bx+az*bz)/l/m,-1,1));if(a>.3)e.bn.push([e.rev?e.L-e.r.sl[i]:e.r.sl[i],vTurn(a,min(9,(l+m)/2))])}}",
  "if(l<.05||m<.05)continue;const a=Math.acos(clamp((ax*bx+az*bz)/l/m,-1,1)),S=e.r.sl;(e.r.an??=[])[i]=a;if(a>.3)e.bn.push([e.rev?e.L-S[i]:S[i],vTurn(a,min(9,(l+m)/2))])}const S=e.r.sl,an=e.r.an;if(an)for(let i=1;i<n-1;i++){let q=0,j=i;for(;j<n-1&&S[j]-S[i]<9;j++)q+=an[j]||0;const w=S[j-1]-S[i],v=clamp(1.05*(w+3.4)/max(q,.01),2.2,20);if(q>.2&&v<14)for(let k=i;k<j;k++)e.bn.push([e.rev?e.L-S[k]:S[k],v])}}")
# real steering near the viewer: the back axle rolls where the vehicle points, the heading changes only with distance rolled, never tighter than the vehicle's turning circle
r("const far0=c.x==null||hypot(c.x-x,c.z-z)>25;if(far0){c.x=x;c.z=z;c.ry=a;c.y=cy}else{",
  "const far0=c.x==null||hypot(c.x-x,c.z-z)>(nr?9:25);if(far0){c.x=x;c.z=z;c.ry=a;c.y=cy}else if(nr&&!(c.kn>0)){c.y+=(cy-c.y)*min(1,kx*2);const wb=c.len*.6,hx=sin(c.ry),hz=cos(c.ry);let X=c.x-hx*wb/2,Z=c.z-hz*wb/2;const lag=clamp((x-c.x)*hx+(z-c.z)*hz,-2,2),ds=max(0,c.v*dt*(1+lag*.35));if(ds>0){pathP(c,c.s-wb/2+max(wb*1.05,1.6+c.v*.4),pC);const tx=pC.X-X,tz=pC.Z-Z,D=hypot(tx,tz);let k=0;if(D>.5){let q=(Math.atan2(tx,tz)-c.ry)%(2*PI);if(q>PI)q-=2*PI;if(q<-PI)q+=2*PI;const K=1/TURN_R[c.t];k=clamp(2*sin(clamp(q,-PI/2,PI/2))/D,-K,K)}c.kk=(c.kk||0)+clamp(k-(c.kk||0),-ds*.35-dt*.12,ds*.35+dt*.12);c.ry+=c.kk*ds;X+=sin(c.ry)*ds;Z+=cos(c.ry)*ds;c.x=X+sin(c.ry)*wb/2;c.z=Z+cos(c.ry)*wb/2}c.dv=hypot(x-c.x,z-c.z)}else{")
r("const tipM=new THREE.Matrix4;","const tipM=new THREE.Matrix4;/* tightest turning circle, metres: car, rickshaw, two-wheeler, bus, van */const TURN_R=[4.6,2.9,1.9,8,5];")
# no turning round on the spot at a dead end: vehicles avoid dead ends, and one that is in one stops at its end and is moved elsewhere once out of sight
r("if(!O.length){if(e.op)set(e.op,0);else c.nx=null;c.turn=1;return}","if(!O.length){c.nx=null;c.turn=1;c.B=0;return}")
r("let s=dt*1.6-x.k*.55+R()*2.2;if(dt<-.6)s-=2;","let s=dt*1.6-x.k*.55+R()*2.2;if(dt<-.6)s-=6;if(x.dead)s-=5;")
r("function choose(c){","for(let k=0;k<12;k++)for(const e of DE)if(!e.dead&&nodes[e.b].out.every(x=>x===e.op||x.dead))e.dead=1;\nfunction choose(c){")
r("const e=rndE();if((c.t==3","const e=rndE();if(e.dead&&R()<.8)continue;if((c.t==3")
r("if(c.ag!=null&&c.ag<gap)","if(!c.nx&&!i&&d<40){const g=d-c.len/2-.6;if(g<gap){gap=g;vl=0}}if(c.ag!=null&&c.ag<gap)")
r("if(c.s>=e.L||c.q>70)mv.push([A,c])","if(c.s>=e.L||c.q>(c.nx?70:c.x==null||hypot(c.x-camera.position.x,c.z-camera.position.z)>130?5:150))mv.push([A,c])")
# a vehicle that swings wide of its lane slows until it is back
r("const ss=1.3+max(0,c.v*.9","if(c.dv>1.2)v0=min(v0,max(1.6,5-c.dv*1.1));const ss=1.3+max(0,c.v*.9")
open(f,'w').write(t)
