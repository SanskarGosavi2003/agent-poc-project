# up103: a place typed on the map before the list of all Mumbai's names has come in is looked up again when it arrives; until then it says so
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("h.pos=[x,z];h.k=k;IDX.push(h)}}).catch(()=>{nmQ=0})","h.pos=[x,z];h.k=k;IDX.push(h)}nmQ=2;if($('fmi').value&&!FM.pick)$('fmi').oninput()}).catch(()=>{nmQ=0})")
r("if(!fh.length){q.textContent='Nothing found';return}","if(!fh.length){q.textContent=nmQ==1?'Looking through all of Mumbai…':'Nothing found';return}")
r("for(const[n,y,x,z,c,q]of L){if(c==SQ[0]&&q==SQ[1])continue;","for(const[n,y,x,z,c,q]of L){const fam=y=='Famous place';if(c==SQ[0]&&q==SQ[1]){if(fam){const h=[n,y,x,z];h.k=n.toLowerCase();h.top=1;IDX.push(h)}continue}")
r("h.pos=[x,z];h.k=k;IDX.push(h)}nmQ=2;","h.pos=[x,z];h.k=k;h.top=fam?1:0;IDX.push(h)}nmQ=2;")
r("fh=IDX.filter(i=>w.every(v=>i.k.includes(v))).sort((a,b)=>","fh=IDX.filter(i=>w.every(v=>i.k.includes(v))).sort((a,b)=>(b.top?1:0)-(a.top?1:0)||")
open(f,'w').write(t)
