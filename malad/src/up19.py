# one continuous driving surface: at grade the car rides the ground itself, and changes of road level are eased
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("yy=(r[6]?lerp(p[i*3+1],p[i*3+4],t):lerp(ter(px+uz,pz-ux),ter(px-uz,pz+ux),o*.5+.5))+roadH(r[2])","h=roadH(r[2]),yy=(r[6]?lerp(p[i*3+1],p[i*3+4],t):g)+h")
r("b={y:yy,r,i,t,","b={y:yy,h,r,i,t,")
r("return b??{y:g+(y-g>.4?.34:.3),r:null,deck:false}","return b??{y:g+.3,h:.3,r:null,deck:false}")
r("pc.s=S1;pc.gy=S1.y;pc.y+=(S1.y-pc.y)*(1-Math.exp(-dt*14));if(S1.y>pc.y+.0)pc.y=max(pc.y,S1.y-.25);","""pc.s=S1;pc.rh=(pc.rh??S1.h)+(S1.h-(pc.rh??S1.h))*(1-Math.exp(-dt*4));const gy=S1.y-S1.h+pc.rh;pc.gy=gy;if(abs(gy-pc.y)>1.5||snap)pc.y=gy;else{pc.y+=(gy-pc.y)*(1-Math.exp(-dt*16));pc.y=max(pc.y,gy-.12)}""")
r(" const F=surf(pc.x+sin(pc.h)*G.wb/2,pc.z+cos(pc.h)*G.wb/2,pc.y).y,Bk=surf(pc.x-sin(pc.h)*G.wb/2,pc.z-cos(pc.h)*G.wb/2,pc.y).y;"," const Fs=surf(pc.x+sin(pc.h)*G.wb/2,pc.z+cos(pc.h)*G.wb/2,pc.y),Bs=surf(pc.x-sin(pc.h)*G.wb/2,pc.z-cos(pc.h)*G.wb/2,pc.y),F=Fs.y-Fs.h,Bk=Bs.y-Bs.h;")
r("(1-Math.exp(-dt*n*9));\n const lat","(1-Math.exp(-dt*n*7));\n const lat")
open('app.html','w').write(s)
s=open('bump.js').read()
s=s.replace("y=q.y;line.push([y,","y=q.y;line.push([y-(q.h||0),")
open('bump.js','w').write(s)
