# each road carries its own width (r[7], dm)
import re
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
s=re.sub(r"WD\[((?:\w+\.)?r)\[2\]\]",r"\1.w",s)
r("r.p=p;r.L=L;r.sl=sl;const w=WD[k]/2,","r.p=p;r.L=L;r.sl=sl;r.w=(r[7]??WD[k]*10)/10;const w=r.w/2,")
r("N.k=min(N.k,k);N.cnt=","N.k=min(N.k,k);N.w=max(N.w||0,r.w);N.cnt=")
r("const r=WD[N.k]/2*.98,m=8","const r=N.w/2*.98,m=8")
r("WD[N.k]/2+1.6","N.w/2+1.6")
r("Math.atan2(dz*s,-dx*s)-PI/2,k])}","Math.atan2(dz*s,-dx*s)-PI/2,k,r.w])}")
r("for(let[x,y,z,a,k]of lampA)","for(let[x,y,z,a,k,rw]of lampA)");r("w=WD[k]/2+.5,ok","w=rw/2+.5,ok")
r("const w=WD[k],n=one?","const w=r.w,n=one?")
r("WD[e.k]","e.r.w",2)
open('app.html','w').write(s);print('left',re.findall(r"WD\[[^\]]*\]",s))
