# up102: arriving on a raised road (area border on the Sea Link, a saved place on a flyover): the height travels along, so the car comes out on the deck and not under it
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("if(SQA.has('v')&&hypot(pc.x-x,pc.z-z)<60){","const y9=SQA.has('y')?+SQA.get('y'):NaN;if(SQA.has('v')&&(hypot(pc.x-x,pc.z-z)<60||y9>ter(x,z)+2)){")
r("pc.x=x;pc.z=z;pc.h=h;pc.y=surf(x,z,ter(x,z)+9).y;pc.dry=[x,z]","pc.x=x;pc.z=z;pc.h=h;pc.y=surf(x,z,isFinite(y9)?y9+1.5:ter(x,z)+9).y;pc.dry=[x,z]")
r("pc.x=s.x;pc.z=s.z;pc.h=s.h;pc.y=surf(s.x,s.z,ter(s.x,s.z)+9).y;","pc.x=s.x;pc.z=s.z;pc.h=s.h;pc.y=surf(s.x,s.z,s.y!=null?s.y+1.5:ter(s.x,s.z)+9).y;")
r("h:pc.h,v:pc.v,hour,car:pc.car","h:pc.h,y:pc.y,v:pc.v,hour,car:pc.car")
r("&h=${pc.h.toFixed(3)}&v=0`:''))}","&h=${pc.h.toFixed(3)}&y=${pc.y.toFixed(1)}&v=0`:''))}")
r("&v=${clamp(pc.v,0,14).toFixed(1)}`)}","&y=${pc.y.toFixed(1)}&v=${clamp(pc.v,0,14).toFixed(1)}`)}")
open(f,'w').write(t)
