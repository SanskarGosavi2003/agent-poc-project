# up49: no animals placed by chance. Cows and dogs were scattered at random with no picture behind them; add them only where a picture shows them.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]);t=t.replace(a,b)
r("if(R()<.035)P[0].push([e,rr(5,r.L-5)]);if(R()<.3)P[1].push([e,rr(5,r.L-5)])","")
open(f,'w').write(t)
