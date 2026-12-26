# up106: precincts a landmark file marks as bare (LMD.bare: x0,z0,x1,z1,kind), e.g. round the Gateway of India: no guessed roadside stalls; kind 1 also no compound walls and gates; kind 2 also no map shop boards, because the model has its own
f='app.html';t=open(f).read()
def r(a,b):
    global t;assert t.count(a)==1,(t.count(a),a[:90]);t=t.replace(a,b)
r("||LMD&&(onFl(X,Z)||LMD.hide.some(","||LMD&&(onFl(X,Z)||LMD.bare?.some(q=>X>q[0]&&Z>q[1]&&X<q[2]&&Z<q[3])||LMD.hide.some(")
r("const seg=(x,z,X,Z,k,c)=>{const L=hypot(X-x,Z-z);if(L<.4)return;","const seg=(x,z,X,Z,k,c)=>{const L=hypot(X-x,Z-z);if(L<.4||inBare((x+X)/2,(z+Z)/2,1))return;")
r("for(const[x0,z0,a0]of XTR.gates){","for(const[x0,z0,a0]of XTR.gates){if(inBare(x0/10,z0/10,1))continue;")
r("const SGN=PLC.filter(p=>p[4]&&!(LMD&&","const SGN=PLC.filter(p=>p[4]&&!inBare(p[4][0]/10,p[4][1]/10,2)&&!(LMD&&")
r("for(const q of XTR.names){if(LMK.has(q[5]))continue;","for(const q of XTR.names){if(LMK.has(q[5])||inBare(q[1]/10,q[2]/10,2))continue;")
import re
m=re.findall(r'^if\(FLT\.length\)\{for\(let i=TR\.length-1',t,re.M);assert len(m)==1
t=t.replace(m[0],'const inBare=(x,z,k)=>!!LMD?.bare?.some(q=>q[4]>=k&&x>q[0]&&z>q[1]&&x<q[2]&&z<q[3]);\n'+m[0])
open(f,'w').write(t)
