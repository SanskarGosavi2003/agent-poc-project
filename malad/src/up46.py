# up46: pillars. None in a lane, on a lower deck or in the mouth of a junction; metro columns keep one line instead of hopping side to side; flyover spans whose middle is over a road get a pair of legs and a beam
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]);t=t.replace(a,b)
r("for(const[r,A,B,y,Y,ga,gb]of WALLS)",r"""const NDG=new Map;for(const N of nodes)if(N&&N.k<5&&N.cnt>2){const k=floor(N.x/40)+','+floor(N.z/40);(NDG.get(k)??NDG.set(k,[]).get(k)).push(N)}
/* clear distance from a spot to the nearest lane that runs below height Y; junction mouths count as lane */
const PILS=[],clr=(x,z,Y)=>{let m=9;const I=floor(x/40),J=floor(z/40);for(const[r,i]of roadG.get(I+','+J)??[]){if(r[2]>5)continue;const p=r.p,ax=p[i*3],az=p[i*3+2],dx=p[i*3+3]-ax,dz=p[i*3+5]-az,t=clamp(((x-ax)*dx+(z-az)*dz)/(dx*dx+dz*dz||1),0,1),y=p[i*3+1]+(p[i*3+4]-p[i*3+1])*t;if(y>Y-2.4)continue;m=min(m,hypot(ax+dx*t-x,az+dz*t-z)-r.w/2)}
 for(let u=-1;u<2;u++)for(let v=-1;v<2;v++)for(const N of NDG.get((I+u)+','+(J+v))??[])if(N.y<Y-2.4)m=min(m,hypot(N.x-x,N.z-z)-N.w/2-1.5);return m};
for(const[r,A,B,y,Y,ga,gb]of WALLS)""")
r("if((nearSeg(x,z,r=>!r[6])?.d??9)<1.2)continue;mat(x,g-1,z,2,y-g-1.2,1.6,a);kit.put('#aaa69c');mat(x,y-1.7,z,w*1.7,1.1,1.9,a);kit.put('#b2ada2')",
r"""let ok=0;const ex=cos(a),ez=-sin(a),fx=sin(a),fz=cos(a);for(const s of[0,3,-3,6,-6,9,-9]){const X=x+fx*s,Z=z+fz*s,fr=o=>clr(X+ex*o,Z+ez*o,y)>1.35;let o=null;for(let q=0;q<w-.9&&o==null;q+=.5)o=fr(q)?q:fr(-q)?-q:null;if(o!=null&&abs(o)<w*.55){const x0=X+ex*o,z0=Z+ez*o,g0=ter(x0,z0);mat(x0,g0-1,z0,2,y-g0-.5,1.6,a);kit.put('#aaa69c');mat(X,y-1.7,Z,w*1.7,1.1,1.9,a);kit.put('#b2ada2');PILS.push([x0,z0,y,'f']);ok=1;break}
 let A=0,B=0;for(let q=max(2,w*.55);q<w+9&&!A;q+=.5)if(fr(q))A=q;for(let q=max(2,w*.55);q<w+9&&!B;q+=.5)if(fr(-q))B=-q;if(A&&B){for(const q of[A,B]){const x0=X+ex*q,z0=Z+ez*q,g0=ter(x0,z0);mat(x0,g0-1,z0,1.6,y-g0-.6,1.6,a);kit.put('#aaa69c');PILS.push([x0,z0,y,'f'])}mat(X+ex*(A+B)/2,y-1.8,Z+ez*(A+B)/2,max(A-B+1.6,w*1.7),1.2,1.9,a);kit.put('#b2ada2');ok=1;break}}if(!ok)PILS.push([x,z,y,'none'])""")
# metro columns
r("free=(X,Z)=>{const c=nearSeg(X,Z,r=>r[2]<7);return(c?.d??9)};let done=0;for(const sh of[0,-4,4,-8,8,-11])","free=(X,Z)=>clr(X,Z,p[i*3+1]-1);let done=0;for(const sh of[0,-4,4,-8,8,-11])")
r("for(const o of[0,.8,-.8,1.6,-1.6,2.4,-2.4,3.2,-3.2]){","for(const o of[0,.8,-.8,1.6,-1.6,2.4,-2.4,3.2,-3.2].sort((a,b)=>abs(a)*.45+abs(a-(MPR.lo||0))-abs(b)*.45-abs(b-(MPR.lo||0)))){")
r("MPR.push([X,ter(X,Z),Z,Y-ter(X,Z),pa,X0,Z0]);","MPR.lo=o;PILS.push([X,Z,Y,'m']);MPR.push([X,ter(X,Z),Z,Y-ter(X,Z),pa,X0,Z0]);")
r("PORT.push([X0,Y,Z0,pa,a,b,uz,-ux]);","PILS.push([X0+uz*a,Z0-ux*a,Y,'p'],[X0+uz*b,Z0-ux*b,Y,'p']);PORT.push([X0,Y,Z0,pa,a,b,uz,-ux]);")
r("fr=o=>(nearSeg(X+ex*o,Z+ez*o,r=>r[2]<7)?.d??9)>1.3","fr=o=>clr(X+ex*o,Z+ez*o,T0)>1.3");r("mat(x,g,z,1.8,T0-g,2.2,a);","PILS.push([x,z,T0,'s']);mat(x,g,z,1.8,T0-g,2.2,a);")
r("const MST=[['Bangur","globalThis.PILT=()=>PILS.map(([x,z,y,k])=>[+x.toFixed(1),+z.toFixed(1),+y.toFixed(1),k,+clr(x,z,y).toFixed(2)]);\nconst MST=[['Bangur")
open(f,'w').write(t)
