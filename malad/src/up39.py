# a car pressed against a corner or a parked vehicle pivots off it instead of standing still
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("if(c)pc.h+=clamp((ux*fz-uz*fx)*c*.02*l*min(1,abs(pc.v)*.3),-.04,.04);","if(c)pc.h+=clamp((ux*fz-uz*fx)*c*.02*l*min(1,abs(pc.v)*.3),-.04,.04)+(g||b?(ux*fz-uz*fx)*Math.sign(c)*1.1*dt:0);")
r("pc.x+=wx*dp;pc.z+=wz*dp;const vn=(pc.vx-vx)","pc.x+=wx*dp;pc.z+=wz*dp;if(k&&(g||b)&&!c)pc.h+=(wx*fz-wz*fx)*Math.sign(k)*1.1*dt;const vn=(pc.vx-vx)")
open('app.html','w').write(s)
