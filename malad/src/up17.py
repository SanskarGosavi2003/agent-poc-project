# railings open where another road leaves or joins the deck at the same height
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("function surf(x,z,y){","function surf(x,z,y,not){")
r("{if(r[2]>6)continue;const p=r.p,ax=p[i*3],az=p[i*3+2],dx=p[i*3+3]-ax,dz=p[i*3+5]-az,l2=dx*dx+dz*dz||1,t=clamp(((x-ax)*dx+(z-az)*dz)/l2,0,1),px=","{if(r[2]>6||r===not)continue;const p=r.p,ax=p[i*3],az=p[i*3+2],dx=p[i*3+3]-ax,dz=p[i*3+5]-az,l2=dx*dx+dz*dz||1,t=clamp(((x-ax)*dx+(z-az)*dz)/l2,0,1),px=")
r("const old=pc.s;if(!S1.r||(S1.r===old.r&&S1.d>S1.w-G.w-.25)){","const old=pc.s,al=!S1.r||S1.r===old.r&&S1.d>S1.w-G.w-.25?surf(pc.x,pc.z,pc.y,old.r):null;if(al&&!(al.r&&abs(al.y-pc.y)<1.2)){")
open('app.html','w').write(s)
