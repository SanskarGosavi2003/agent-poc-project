# up99.py: crossing into the next area without a loading screen. shell.html holds the game in a frame, builds the next area in a second hidden frame (its own process) and swaps them at the border
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("const MEM={","""const FRM=(()=>{try{return self!==parent&&window.name.startsWith('mb3:')?JSON.parse(window.name.slice(4)):null}catch{return null}})(),upM=m=>parent.postMessage({mb3:1,id:FRM.id,...m},'*');let frGo=null,frOn=!FRM?.wait;
if(FRM)addEventListener('message',e=>{if(e.source!==parent||!e.data?.mb3)return;const m=e.data;if(m.t=='go'){if(frGo)frGo(m)}else if(m.t=='say'&&typeof m.x=='string')self.frSay?.(m.x);else if(m.t=='free')self.frFree?.()});
const MEM=FRM?{get(s,k){return FRM.m[s+k]??null},set(s,k,v){FRM.m[s+k]=v==null?undefined:String(v);upM({t:'mem',k:s+k,v:v==null?null:String(v)})}}:{""")
r("SQ0=await(async()=>{","SQ0=FRM?FRM.h:await(async()=>{")
r("function openSq(c,r,q=''){if(sqGo)return;","function openSq(c,r,q=''){if(sqGo)return;if(FRM){sqGo=1;upM({t:'jump',s:[c,r],h:`o=${hour.toFixed(2)}&car=${pc.car}`+q});say('Getting '+(SQL.find(s=>s[0]==c&&s[1]==r)?.[2]??'the next area').split(', ')[0]+' ready, keep driving');return}")
r("function edge(){","""const sqAhead=()=>{const o=[],V=hypot(pc.vx,pc.vz);if(V>2)for(const[p,v,H,a]of[[pc.x,pc.vx,HX,1],[pc.z,pc.vz,HZ,0]]){const s=Math.sign(v),d=H-p*s,T=d/max(.1,abs(v));if(abs(v)>1.2&&d<1700&&T<170)o.push([T,a?[s,0]:[0,s]])}if(!o.length&&V<2)for(const[p,H,a]of[[pc.x,HX,1],[pc.z,HZ,0]])if(H-abs(p)<120)o.push([H-abs(p),a?[Math.sign(p),0]:[0,Math.sign(p)]]);o.sort((a,b)=>a[0]-b[0]);for(const[,q]of o){const c=SQ[0]+q[0],r=SQ[1]-q[1];if(SQL.some(s=>s[0]==c&&s[1]==r))return{s:[c,r],h:`o=${hour.toFixed(2)}&car=${pc.car}&d=1&x=${clamp(pc.x-q[0]*2*HX,-HX+30,HX-30).toFixed(0)}&z=${clamp(pc.z-q[1]*2*HZ,-HZ+30,HZ-30).toFixed(0)}&h=${pc.h.toFixed(2)}&v=0`}}return null};
if(FRM)setInterval(()=>{if(!frOn||mode!='drive'||sqGo)return;const n=sqAhead();if(n)upM({t:'want',...n})},1500);
self.frSay=x=>say(x);self.frFree=()=>{sqGo=0};
function edge(){""")
r("const k=26/max(.35,abs(o[0]?sin(pc.h):cos(pc.h)))*Math.sign(pc.v||1);openSq(c,r,","const k=26/max(.35,abs(o[0]?sin(pc.h):cos(pc.h)))*Math.sign(pc.v||1);if(FRM){sqGo=1;upM({t:'cross',s:[c,r],st:{x:pc.x-o[0]*2*HX+sin(pc.h)*k,z:pc.z-o[1]*2*HZ+cos(pc.h)*k,h:pc.h,v:pc.v,hour,car:pc.car,col:pc.col,view:pc.view,run,rain:raining,keys:Object.keys(keys).filter(k=>keys[k]),mute}});return}openSq(c,r,")
r("b.onclick=()=>{keep();location.reload()}","b.onclick=()=>{keep();FRM?setTimeout(()=>upM({t:'reload'}),50):location.reload()}")
r("setInterval(keep,2000);","setInterval(()=>{if(frOn)keep()},2000);")
r("renderer.setAnimationLoop(t=>{","""const place99=s=>{if(GAR[s.car]&&s.car!=pc.car||s.col!=null&&s.col!=pc.col){if(GAR[s.car])pc.car=s.car;if(s.col!=null)pc.col=s.col;fit()}seat(s.x,s.z,s.h,6);if(hypot(pc.x-s.x,pc.z-s.z)<60||nearSeg(s.x,s.z,r=>r[2]<7)?.d<9){if(!inside(s.x,s.z)&&nearSeg(s.x,s.z,r=>r[2]<7)?.d<9){pc.x=s.x;pc.z=s.z;pc.h=s.h;pc.y=surf(s.x,s.z,ter(s.x,s.z)+9).y;pc.dry=[s.x,s.z]}pc.v=s.v;pc.vx=sin(pc.h)*s.v;pc.vz=cos(pc.h)*s.v;snap=true;clearRoad()}};
if(FRM?.wait){/* built, but out of sight: draw once so everything is on the graphics chip, then rest until called */tick(.02);composer.render(.02);$('load').classList.add('off');frGo=m=>{if(frOn)return;Object.assign(FRM.m,m.m??{});if(m.st){const s=m.st;if(mode!='drive')setMode('drive');hour=s.hour;run=s.run;raining=s.rain;rainAmt=+s.rain;baked=-9;if(s.view!=null)pc.view=s.view;mute=s.mute;$('d-snd').setAttribute('aria-pressed',!mute);place99(s);for(const k of s.keys??[])keys[k]=1;$('hour').value=hour}
 let T=null;try{T=JSON.parse(MEM.get('l','m3trip'))}catch{}if(T&&CT)startTrip({x:T.x,z:T.z,n:T.n},1);else if(!T){TRIP=null;navR=null;rtO.visible=false}
 for(let i=0;i<3;i++)tick(.03);composer.render(.03);frOn=true;last=performance.now();upM({t:'shown'})};upM({t:'ready'})}else if(FRM)upM({t:'first'});
renderer.setAnimationLoop(t=>{if(!frOn){last=t;return}""")
open(f,'w').write(t)
