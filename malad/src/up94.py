# up94: ground colour. The satellite's dry-season soil came out orange once lit; soil keeps its brightness and loses part of its colour. Parks and maidans get worn grass
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
r("'{vec3 b=diffuseColor.rgb;vec3 ld=","'{vec3 b=diffuseColor.rgb;{float l0=dot(b,vec3(.33,.5,.17)),wr=smoothstep(1.02,1.45,b.r/(b.g+.004));b=mix(b,l0*vec3(1.1,1.,.84),wr*.72);}vec3 ld=")
r("so=mix(a,so,.6*nr0);","so=mix(a,so,.6*nr0);so=mix(so,dot(so,vec3(.33,.5,.17))*vec3(1.1,1.,.82),.55);")
# a fixed test camera also needs its near plane set
r("foc.copy(camera.position);return}","foc.copy(camera.position);if(camera.near!=.3){camera.near=.3;camera.updateProjectionMatrix()}return}")
# playing fields: worn grass with a bare middle, not one flat brown
r("m('#a9825a')]","(()=>{const q=m('#8d8468',{roughness:1});q.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 wp;').replace('#include <begin_vertex>','#include <begin_vertex>\\nwp=position;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 wp;\\n'+NOISE).replace('#include <color_fragment>','#include <color_fragment>\\n{float a=fbm(wp.xz*.035+5.),b=fbm(wp.xz*.4),d=vn(wp.xz*3.1),e=vn(wp.xz*13.),nr=1.-smoothstep(25.,120.,length(cameraPosition-wp));vec3 so=mix(vec3(.27,.225,.165),vec3(.34,.29,.215),b),gr=mix(vec3(.115,.15,.05),vec3(.2,.205,.085),fbm(wp.xz*.12+2.));float k=smoothstep(.4,.56,a+(b-.5)*.45+(d-.5)*.16*nr);diffuseColor.rgb=mix(so,gr,k)*(1.+nr*((d-.5)*.22+(e-.5)*.34));}')};return q})()]")
open(f,'w').write(t)
