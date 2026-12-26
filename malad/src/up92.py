# up92: remembers where you were (area, spot, car, hour) in this browser, so a reload or an update puts you back there; a jump to another area carries its target the same way
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
r("const SQA=new URLSearchParams(location.hash.slice(1)),","""const MEM={get(s,k){try{return s=='s'?sessionStorage.getItem(k):localStorage.getItem(k)}catch{return null}},set(s,k,v){try{const S=s=='s'?sessionStorage:localStorage;v==null?S.removeItem(k):S.setItem(k,v)}catch{}}};
const ISCITY=/\\/city(\\.html)?$/.test(location.pathname),SQ0=await(async()=>{let h=location.hash.slice(1);const go=MEM.get('s','m3go'),was=MEM.get('l','m3at');MEM.set('s','m3go',null);
 if(go)h=go;else if(was&&/^s=-?\\d+_-?\\d+&/.test(was))h=was;if(!/(^|&)s=-?\\d+_-?\\d+(&|$)/.test(h))return h;
 const home=/(^|&)s=0_0(&|$)/.test(h),n=+(MEM.get('s','m3hop')??0);if(home==ISCITY&&(ISCITY||n<1)){MEM.set('s','m3hop',n+1);MEM.set('s','m3go',h);location.replace((home?'index.html':'city.html')+'#'+h);await new Promise(q=>setTimeout(q,6000))}
 return home==ISCITY?'':h})();
const SQA=new URLSearchParams(SQ0),""")
r("setTimeout(()=>{if(same){location.hash=h;location.reload()}else location.href=p+h},60)}","MEM.set('s','m3go',h.slice(1));MEM.set('s','m3hop',null);noMem=1;setTimeout(()=>{if(same){location.hash=h;location.reload()}else location.href=p+h},60)}\nlet noMem=0;const keep=()=>{if(noMem)return;const d=mode=='drive';MEM.set('l','m3at',`s=${SQ[0]}_${SQ[1]}&o=${hour.toFixed(2)}&car=${pc.car}`+(d?`&d=1&x=${pc.x.toFixed(1)}&z=${pc.z.toFixed(1)}&h=${pc.h.toFixed(3)}&v=0`:''))};")
r("renderer.setAnimationLoop(t=>{if(Z.hold","MEM.set('s','m3hop',null);setInterval(keep,2000);addEventListener('pagehide',keep);\nrenderer.setAnimationLoop(t=>{if(Z.hold")
open(f,'w').write(t)
