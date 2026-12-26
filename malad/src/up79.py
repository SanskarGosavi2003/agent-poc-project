# up79: daylight like recent games do it, at no extra cost per frame: warm sun against cool sky fill, surfaces no brighter than real materials,
# film curve with a soft shoulder instead of gains that clip to white, contrast and colour graded afterwards.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
r("const LT={lamp:1.75,wide:1,tm:1,dome:1.7,sun:1,sky:.6,bounce:.26,exp:.8,haze:.55,con:.55,gam:1,sat:1,wb:[1.07,1.09,1.15],ao:[.5,.5,.52],far:5200};",
"""const LT={lamp:1.75,wide:1,tm:1,dome:1.7,sun:1,sky:.6,bounce:.26,exp:.8,haze:.55,con:.55,gam:1,sat:1,wb:[1.07,1.09,1.15],ao:[.5,.5,.52],far:5200,sc:[1,1,1]};
// paint, plaster and concrete reflect at most about 65% of the light: brighter colours are eased down to that
THREE.ShaderChunk.lights_physical_fragment='{float mx=max(diffuseColor.r,max(diffuseColor.g,diffuseColor.b));if(mx>.3)diffuseColor.rgb*=(.3+.4*(1.-exp((.3-mx)/.4)))/mx;}\\n'+THREE.ShaderChunk.lights_physical_fragment;""")
r("sun.color.copy(pU.sc.value);","sun.color.copy(pU.sc.value);sun.color.r*=lerp(1,LT.sc[0],dy);sun.color.g*=lerp(1,LT.sc[1],dy);sun.color.b*=lerp(1,LT.sc[2],dy);")
open(f,'w').write(t)
t=open(f).read()
r("tm:1,dome:1.7,sun:1,sky:.6,bounce:.26,exp:.8,haze:.55,con:.55,gam:1,sat:1,wb:[1.07,1.09,1.15],ao:[.5,.5,.52],far:5200,sc:[1,1,1]}","tm:1,dome:1.5,sun:1,sky:.65,bounce:.28,exp:1,haze:.2,con:.42,gam:1.03,sat:1.12,wb:[1,1,1],ao:[.4,.43,.5],far:5200,sc:[1.02,.98,.92]}")
r("hour=13.8,","hour=15.8,") # opens in the afternoon: raking sun shows the shape of things
open(f,'w').write(t)
