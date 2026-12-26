# up107: bare boxes of kind 1 and up lose the guessed bus shelter as well, kind 3 also every tree the photos do not show (the landmark's own stay); ground kind 3 is asphalt, for the gaps between the lanes of a wide junction (lay it at -.06, just under the road)
import sys
f='app.html' if len(sys.argv)<2 else sys.argv[1];t=open(f).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("if(FLT.length){const pl=new Set(","if(FLT.length||LMD?.bare?.length){const pl=new Set(")
r("if(onFl(q[0]/10,q[1]/10)&&!pl.has(q[0]+','+q[1]))TR.splice(i,1)","if((onFl(q[0]/10,q[1]/10)||inBare(q[0]/10,q[1]/10,3))&&!pl.has(q[0]+','+q[1]))TR.splice(i,1)")
r("X=s.x-s.dz*w*sd,Z=s.z+s.dx*w*sd;if(inside0(X,Z))continue;","X=s.x-s.dz*w*sd,Z=s.z+s.dx*w*sd;if(inside0(X,Z)||inBare(X,Z,1))continue;")
r("c*=1.-.45*j*nr;}else if(vk<1.5){","c*=1.-.45*j*nr;}else if(vk>2.5){c=vec3(.1,.098,.094)*(.74+.4*a+.16*b)*(1.+(vn(wp.xz*14.)-.5)*.22*nr);}else if(vk<1.5){")
# mapped gates are in metres, not tenths: up101 divided them by ten, so none was ever cleared from a landmark's ground
r("SITE.gates=SITE.gates.filter(g=>!onFl(g[0]/10,g[1]/10));","SITE.gates=SITE.gates.filter(g=>!onFl(g[0],g[1])&&!LMD.bare?.some(q=>q[4]>=1&&g[0]>q[0]&&g[1]>q[1]&&g[0]<q[2]&&g[1]<q[3]));")
open(f,'w').write(t)
