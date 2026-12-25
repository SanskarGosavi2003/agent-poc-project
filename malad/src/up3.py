# applied to app.html after up2
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
T="s.vertexShader=s.vertexShader.replace('#include <color_vertex>','#include <color_vertex>\\n#ifdef USE_INSTANCING_COLOR\\nvColor=mix(color,color*instanceColor,step(.98,min(color.r,min(color.g,color.b))));\\n#endif');"
r("walkM.onBeforeCompile=s=>{","walkM.onBeforeCompile=s=>{"+T)
r("const NV=2600;VT.forEach(t=>t.mesh=dyn(t.g,std({vertexColors:true,roughness:.32,metalness:.25,envMapIntensity:1.15}),NV));",
"""const NV=2600,carM=std({vertexColors:true,roughness:.32,metalness:.25,envMapIntensity:1.15});carM.onBeforeCompile=s=>{"""+T+"""};
const LOW=[[part(box,'#fff',0,.3,0,1.68,.62,3.8),part(box,'#12181c',0,.92,-.35,1.4,.5,2.2),part(box,'#fff',0,1.42,-.4,1.25,.05,1.5)],[part(box,'#1b1d1d',0,.3,-.2,1.2,.65,2.1),part(box,'#1b1d1d',0,.35,1,.5,.6,.7),part(box,'#e6b01c',0,1.55,-.2,1.25,.22,2.1),part(box,'#5a5040',0,.95,-.3,1.1,.6,1.5)],[part(box,'#fff',0,.35,0,.26,.55,1.7),part(box,'#39434f',0,.85,-.15,.42,.65,.4),part(box,'#1b1d20',0,1.45,-.1,.28,.3,.3)],[part(box,'#fff',0,.4,0,2.45,2.65,10.9),part(box,'#12181c',0,1.7,0,2.5,.9,10)],[part(box,'#fff',0,.45,1.8,1.8,1.4,1.4),part(box,'#c9c2b4',0,.7,-.8,1.95,1.75,3.6)]];
VT.forEach((t,i)=>{t.mesh=dyn(t.g,carM,900);t.low=dyn(MG(LOW[i]),carM,NV)});const carN=1<<0;""")
r("const n=[0,0,0,0,0];let h=0;","const n=[0,0,0,0,0],nl=[0,0,0,0,0];let h=0;const CX=camera.position.x,CZ=camera.position.z;")
r("const T=VT[c.t],i=n[c.t]++;mat(c.x,c.y+.36,c.z,1,1,1,c.ry,-Math.atan(t1.g));T.mesh.setMatrixAt(i,M);T.mesh.instanceColor.array.set(c.c,i*3);(T.mesh.userData.r??=[])[i]=c;","const cd=hypot(c.x-CX,c.z-CZ);if(cd>3800&&c!==ride)continue;const T=VT[c.t],nearC=cd<140&&n[c.t]<900,m=nearC?T.mesh:T.low,i=nearC?n[c.t]++:nl[c.t]++;mat(c.x,c.y+.36,c.z,1,1,1,c.ry,-Math.atan(t1.g));m.setMatrixAt(i,M);m.instanceColor.array.set(c.c,i*3);(m.userData.r??=[])[i]=c;")
r("t.mesh.boundingSphere=null}","t.mesh.boundingSphere=null;t.low.count=nl[i];t.low.instanceMatrix.needsUpdate=t.low.instanceColor.needsUpdate=true;t.low.boundingSphere=null}")
r("...VT.map(t=>t.mesh)]","...VT.map(t=>t.mesh),...VT.map(t=>t.low)]")
r("dyn(i==2?scoot:VT[i].g,VT[0].mesh.material,700)","dyn(i==2?scoot:VT[i].g,carM,500)")
r("if(abs(p.x-foc.x)>330||abs(p.z-foc.z)>330||n[p.k]>=700)","if(abs(p.x-foc.x)>190||abs(p.z-foc.z)>190||n[p.k]>=500)")
r("part(box,'#7d1512',.72,.8,-1.84,.16,.26,.08),part(box,'#7d1512',-.72,.8,-1.84,.16,.26,.08)","part(box,'#a3140f',.7,.7,-1.9,.2,.24,.07),part(box,'#a3140f',-.7,.7,-1.9,.2,.24,.07),part(box,'#c9ced2',0,.8,-1.92,.5,.03,.04)")
r("rr(.93,1.06),r:null","rr(.86,1.04),r:null")
r("function sound(g){if(!AC)return;","function sound(g){if(!AC)return;")
r("...PLC.map(p=>[p[0],p[1]=='None'?'Place':p[1],p[2],p[3]])]","...PLC.filter(p=>!(/^in ?orbit mall/i.test(p[0])&&hypot(p[2]+700,p[3]-1490)>400)).map(p=>[p[0],p[1]=='None'?'Place':p[1],p[2],p[3]])]")
open('app.html','w').write(s)
