# up81: people stand on what is under their feet: carriageway, rebuilt pavement or raised footpath (they were always drawn at footpath height on kerbed roads and floated when they stepped down).
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
# every row notes the ground slabs it lays (at least .5 x .3 m, top near the ground), in an 8 m grid
r("function nearSeg(x,z,","const SLAB=new Map,slabAt=(x,z)=>{let m=-1e9;for(const s of SLAB.get(floor(x/8)+','+floor(z/8))??[]){const a=x-s[0],b=z-s[1],u=a*s[2]+b*s[3],w=b*s[2]-a*s[3];if(u>s[4]&&u<s[5]&&w>s[6]&&w<s[7]){const h=s[8]??ter(x,z)+.52;if(h>m)m=h}}return m};\nfunction nearSeg(x,z,")
r("FS={at:F0.at,B:(k,c,...a)=>F0.B(lk(k,a[3],a[5]),ds(c),...a),","sl=(k,[x0,x1,y0,y1,w0,w1])=>{if(!det||k!='conc'&&k!='stone'&&k!='pave'||y1>.3||y1<-.35||x1-x0<.5||w1-w0<.3||w1<-1)return;const e=(Z1-Z0)/ln,d=(X1-X0)/ln,s=[X0,Z0,d,e,x0,x1,w0,w1,Y+y1],K=new Set;for(let u=x0;;u=min(x1,u+3)){for(let w=w0;;w=min(w1,w+3)){K.add(floor((X0+d*u-e*w)/8)+','+floor((Z0+e*u+d*w)/8));if(w>=w1)break}if(u>=x1)break}for(const k of K)(SLAB.get(k)??SLAB.set(k,[]).get(k)).push(s)},FS={at:F0.at,B:(k,c,...a)=>{sl(k,a);F0.B(lk(k,a[3],a[5]),ds(c),...a)},")
r("const gy=ter(p.x,p.z)+(p.tr?.34:p.r.kerb?.52:.28);","""let gh=p.tr?.34:p.r.kerb?.52:.28;if(abs(p.x-camera.position.x)<90&&abs(p.z-camera.position.z)<90){if((p.ht=(p.ht??0)-dt)<=0){p.ht=.2+R()*.2;const c=nearSeg(p.x,p.z,o=>!o[6]),s=slabAt(p.x,p.z)-ter(p.x,p.z),e=c&&c.d<0?c.r[2]<4?.34:c.r[2]==4?.3:.26:c&&c.d<1.7&&c.r[4]=='Khandwala Road'&&p.x>1122&&p.z<-184&&p.z>-404?.48:0;p.gt=s<1.2?max(s,e):e}p.gu??=p.gt;p.gu+=clamp(p.gt-p.gu,-1.5*dt,1.5*dt);gh=p.gu}else p.gu=undefined;const gy=ter(p.x,p.z)+gh;""")
r("const[E,F,Br]=ES[s],h=h01(ri*3.7+i*1.31+s),","{const dx=b[0]-a[0],dz=b[2]-a[2],l=hypot(dx,dz);if(l>.1){const S=[a[0],a[2],dx/l,dz/l,0,l,s<0?-wd(r[2]):0,s<0?0:wd(r[2]),null],K=new Set;for(const P of[a,b,c,d,[(a[0]+c[0])/2,0,(a[2]+c[2])/2]])K.add(floor(P[0]/8)+','+floor(P[2]/8));for(const k of K)(SLAB.get(k)??SLAB.set(k,[]).get(k)).push(S)}}const[E,F,Br]=ES[s],h=h01(ri*3.7+i*1.31+s),")
r('window.__city={','window.__city={near:(x,z)=>nearSeg(x,z,o=>!o[6]),done:isDone,PPL:[man,wom,...RH,...RL,...PH,...PL],')
open(f,'w').write(t)
