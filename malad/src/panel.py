"""panel.py: the quiet look of the controls. While driving only the clock, five icons, the round map with the road's name, and the speed stay on screen; everything else sits behind the menu icon. Used by host.py on both pages, after hide.py. Elements keep their ids and only move, so the game's own code does not change."""
def ic(p):return f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
I=dict(find=ic('<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/>'),map=ic('<path d="M9 4 3.5 6.2v13.6L9 17.6l6 2.2 5.5-2.2V4L15 6.2zM9 4v13.6M15 6.2v13.6"/>'),
 snd=ic('<path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5z"/><path class="on" d="M15.5 9a4.2 4.2 0 0 1 0 6M18 6.5a7.8 7.8 0 0 1 0 11"/><path class="off" d="M16 9.5l5 5M21 9.5l-5 5"/>'),
 hide=ic('<path d="M2.5 12S6 5.8 12 5.8 21.500 12 21.500 12 18 18.200 12 18.200 2.500 12 2.500 12z"/><circle cx="12" cy="12" r="2.800"/>'),menu=ic('<path d="M4 7.500h9M18 7.500h2M4 16.500h2M11 16.500h9"/><circle cx="15.500" cy="7.500" r="2.500"/><circle cx="8.500" cy="16.500" r="2.500"/>'))
CSS='''<style>
#top{position:fixed;right:16px;top:14px;display:flex;padding:3px;z-index:4;border-radius:999px}
#top button{width:44px;height:44px;padding:0;display:grid;place-items:center;border-radius:50%}
#top svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
#top button[aria-pressed=true],#top button[aria-pressed=false]{background:none;color:#fff}#top button:hover{background:rgba(255,255,255,.14)}#top button[aria-expanded=true]{background:#fff;color:#1a2324}
#d-snd{display:none!important}.drive #d-snd{display:grid!important}#d-snd[aria-pressed=true] .off,#d-snd[aria-pressed=false] .on{display:none}
#clock{font-size:26px!important}
#find{display:none;top:72px;z-index:4}.finding #find{display:block}.finding #info{top:126px}
#menu{position:fixed;right:16px;top:72px;width:min(330px,calc(100vw - 32px));max-height:calc(100vh - 88px);max-height:calc(100dvh - 88px);overflow:auto;padding:14px 16px;display:none;z-index:5;background:rgba(18,25,26,.93)}
.menued #menu{display:block}.menued #info{display:none!important}
#menu h2{margin:14px 0 2px;font-size:13px;font-weight:600;color:#b9c6c4}#menu h2:first-child{margin-top:0}
#menu .row{display:flex;align-items:center;justify-content:space-between;min-height:46px;gap:12px}#menu label{display:flex;align-items:center;gap:12px;min-height:46px;flex:1}
#menu .row button{background:rgba(255,255,255,.12)}#menu .row button[aria-pressed]{width:52px;min-height:30px;height:30px;padding:0;border-radius:15px;font-size:0;position:relative;flex:none}
#menu .row button[aria-pressed]:after{content:"";position:absolute;top:4px;left:4px;width:22px;height:22px;border-radius:50%;background:#fff;transition:transform .15s}
#menu .row button[aria-pressed=true]{background:#4aa37c}#menu .row button[aria-pressed=true]:after{transform:translateX(22px)}
#modes{display:grid;grid-template-columns:repeat(5,1fr);gap:4px}#modes button{padding:0 4px;background:rgba(255,255,255,.1)}#modes button[aria-pressed=true]{background:#fff}
#menu p{margin:12px 0 0;font-size:13px;line-height:1.45;color:#c3cecd}
#menu .dro{display:none}.drive #menu .dro{display:flex}.drive #menu h2.dro{display:block}
#bar{width:auto;bottom:34px;padding:4px;border-radius:999px;flex-wrap:nowrap}#bar button{border-radius:999px;padding:0 15px}.drive #bar{display:none}
#src{font-size:12px;bottom:7px}#src a{color:inherit}
#cmp{bottom:34px}.drive #cmp{display:none}
.drive #map{width:140px;height:140px;border-radius:50%;inset:auto auto 26px 16px;box-shadow:0 0 0 3px rgba(255,255,255,.85),0 2px 14px rgba(0,0,0,.4)}
.drive #s1{position:fixed;left:172px;bottom:72px;margin:0;max-width:min(320px,34vw);font-size:19px;font-weight:600;line-height:1.2}
.drive #dash{width:auto;right:18px;bottom:26px;padding:0;background:none;backdrop-filter:none;-webkit-backdrop-filter:none;text-align:right;text-shadow:0 1px 8px rgba(0,0,0,.7);font-size:17px;pointer-events:none}
#spd{font-size:58px}#dbtn{margin:0 0 6px;justify-content:flex-end;gap:6px}#dbtn button{pointer-events:auto;background:rgba(22,30,31,.62);border-radius:999px;padding:0 16px}
#stick{position:relative;width:168px;height:76px;border-radius:38px;pointer-events:auto;touch-action:none;user-select:none;-webkit-user-select:none}
#stick:before,#stick:after{content:"";position:absolute;top:33px;border:5px solid transparent}#stick:before{left:12px;border-right:8px solid #fff9;border-left:0}#stick:after{right:12px;border-left:8px solid #fff9;border-right:0}
#knob{position:absolute;left:52px;top:6px;width:64px;height:64px;border-radius:50%;background:#fff;opacity:.92;pointer-events:none}
#t-l,#t-r{display:none}#touch{bottom:30px!important}#touch>div:last-child{align-items:flex-end}#touch #t-b,#touch #t-g{border-radius:50%}#touch #t-g{width:86px;height:86px;background:#fff;color:#1a2324;font-weight:600}
@media(pointer:coarse){.drive #map{inset:62px auto auto 16px;width:104px;height:104px}.drive #s1{left:132px;top:96px;bottom:auto;max-width:calc(100vw - 150px);font-size:17px}.drive #dash{bottom:128px}#spd{font-size:46px}.drive #turn{top:182px}}
@media(max-width:600px){#bar button{padding:0 12px}#top button{width:42px}.drive #dash{width:auto;max-width:none}#turn{top:72px}#find{left:16px}#info{top:72px}#go{bottom:96px}}
#top #d-snd{order:0!important}#menu #names{display:block!important}@media(max-width:600px){#cmp{bottom:100px}#s1{max-width:calc(100vw - 236px)}}
#news b{display:block;margin:10px 0 2px;font-size:13px}#news p{margin:2px 0;font-size:13px;overflow-wrap:anywhere}#news button{margin-top:8px;min-height:40px;background:rgba(255,255,255,.12)}
.bare #top,.bare #menu{display:none!important}
</style></head>'''
JS=r'''<div id="top" class="glass"><button id="p-find" aria-label="Search" title="Search">@find</button><button id="p-menu" aria-label="Settings" title="Settings (M)" aria-expanded="false">@menu</button></div>
<div id="menu" class="glass" role="dialog" aria-label="Settings"></div>
<script>{const $=i=>document.getElementById(i),B=document.body.classList,M=$('menu'),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e};
const icon=(id,svg,say,after)=>{const b=$(id);b.innerHTML=svg;b.setAttribute('aria-label',say);b.title=say;$('top').insertBefore(b,after)};
icon('m-map',`@map`,'Map',$('p-menu'));icon('d-snd',`@snd`,'Sound',$('p-menu'));icon('m-hide',`@hide`,'Hide everything (U)',$('p-menu'));
const row=(name,id,c)=>{const b=$(id);if(!b)return;const r=el('div','row'+(c?' '+c:''));r.append(el('span','',name),b);if(b.hasAttribute('aria-pressed'))b.setAttribute('aria-label',name);M.append(r)};
M.append(el('h2','','How to go about'));const G=el('div');G.id='modes';M.append(G);const P=['tour','orbit','walk','ride','drive'].map(k=>{const b=el('button','',k[0].toUpperCase()+k.slice(1));b.onclick=()=>{$('m-'+k).click();open(false)};G.append(b);return[k,b]});
M.append(el('h2','dro','Your car'));row('Car','d-car','dro');row('Colour','d-col','dro');row('Stuck? Back on the road','d-reset','dro');$('d-col').textContent='Next colour';
M.append(el('h2','','City'));const h=el('div','row');h.append(document.querySelector('label[for=hour]'));M.append(h);row('Clock runs','play');row('Monsoon','rain');row('Colour of the sky','sky');row('Names on buildings','names');
M.append(el('h2','','What is new'));const NW=el('div');NW.id='news';M.append(NW);let nwn=6,nwd=null;
const news=()=>{NW.textContent='';if(!nwd)return NW.append(el('p','','Loading'));if(!nwd.length)return NW.append(el('p','','Nothing yet'));for(const q of nwd.slice(0,nwn)){NW.append(el('b','',new Date(q.day.replace(' ','T')+'Z').toLocaleString([],{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'})));for(const[a,x]of q.news.slice(0,8))NW.append(el('p','',a+': '+x));if(q.news.length>8)NW.append(el('p','','and '+(q.news.length-8)+' more areas'))}if(nwd.length>nwn){const b=el('button','','Older changes');b.onclick=()=>{nwn+=12;news()};NW.append(b)}};
const getNews=()=>{if(nwd)return;news();fetch('changes.json').then(r=>r.ok?r.json():[]).catch(()=>[]).then(d=>{nwd=d;news()})};
const s=$('src'),full=el('p');full.innerHTML=s.innerHTML;if(!matchMedia('(pointer:coarse)').matches)M.append(el('p','','W A S D or arrows to drive, Space for the handbrake. C view, H horn, R back on the road, M settings, U hide everything.'));M.append(full);
s.innerHTML='© OpenStreetMap and others. <a href="credits.txt">Credits</a>';for(const q of document.querySelectorAll('#bar .seg:nth-of-type(n+2)'))q.remove();
const open=v=>{B.toggle('menued',v);$('p-menu').setAttribute('aria-expanded',v);if(v){getNews();B.remove('finding');for(const[k,b]of P)b.setAttribute('aria-pressed',$('m-'+k).getAttribute('aria-pressed'))}},find=v=>{B.toggle('finding',v);if(v){open(false);$('q').focus()}else $('q').blur()};
$('p-menu').onclick=e=>{open(!B.contains('menued'));e.currentTarget.blur()};$('p-find').onclick=()=>find(!B.contains('finding'));$('res').addEventListener('click',()=>setTimeout(find,0,false));
M.addEventListener('click',e=>{if(e.target.tagName=='BUTTON')e.target.blur()});$('hour').addEventListener('change',()=>$('hour').blur());
addEventListener('pointerdown',e=>{if(e.target.tagName=='CANVAS'){open(false);find(false)}},true);
addEventListener('keydown',e=>{if(e.code=='Escape'){open(false);find(false)}else if(e.code=='KeyM'&&e.target.tagName!='INPUT'&&!e.repeat&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&!B.contains('bare'))open(!B.contains('menued'))});
/* the stick: slide it sideways; it hands its amount to the page, which reads inp.l and inp.r */
const k=$('knob'),S=$('stick');let on=null;const put=x=>{k.style.transform=`translateX(${x*46}px)`;dispatchEvent(new CustomEvent('steer',{detail:x}))},at=e=>{const r=S.getBoundingClientRect(),v=Math.max(-1,Math.min(1,(e.clientX-r.left-r.width/2)/46));put(Math.abs(v)<.08?0:Math.sign(v)*Math.abs(v)**1.4)};
S.onpointerdown=e=>{e.preventDefault();on=e.pointerId;S.setPointerCapture(on);at(e)};S.onpointermove=e=>{if(e.pointerId==on)at(e)};S.onpointerup=S.onpointercancel=S.onlostpointercapture=()=>{on=null;put(0)};S.oncontextmenu=e=>e.preventDefault()}</script>
'''
for k,v in I.items():JS=JS.replace('@'+k,v)
def apply(t):
    for a,b in(('</head>',CSS),('<div id="touch"><div>','<div id="touch"><div><div id="stick" class="glass" role="slider" aria-label="Steer" aria-valuemin="-1" aria-valuemax="1" aria-valuenow="0"><div id="knob"></div></div>'),
               ('function driveUI(){',"function driveUI(){addEventListener('steer',e=>{inp.l=Math.max(0,-e.detail);inp.r=Math.max(0,e.detail)});")):
        assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
    i=t.index('</div>',t.index('<div id="src">'))+6;return t[:i]+'\n'+JS+t[i:]
