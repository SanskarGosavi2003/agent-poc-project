# up52: softer headlights. The road just ahead was lit to pure white; the light now falls off more evenly and the lamps glow less.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]);t=t.replace(a,b)
r("new THREE.SpotLight('#ffe9c8',0,75,.52,.6,1.4)","new THREE.SpotLight('#ffe9c8',0,75,.5,.85,.7)")
r("spot.intensity=env.dark*420","spot.intensity=env.dark*13")
r("lampG(0,new THREE.Color(4,3.7,3.1)),tl=lampG(0,new THREE.Color(3.4,.1,.05))","lampG(0,new THREE.Color(1.7,1.6,1.35)),tl=lampG(0,new THREE.Color(1.8,.05,.025))")
open(f,'w').write(t)
