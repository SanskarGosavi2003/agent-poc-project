"""hide.py: a button and a key (U) that put every panel and control away and leave only the city. Used by host.py on both pages; the shell carries the choice over a border."""
CSS='''<style>.bare #stats,.bare #labs,.bare #find,.bare #info,.bare #go,.bare #turn,.bare #cmp,.bare #map,.bare #dash,.bare #touch,.bare #bar,.bare #src{display:none!important}
#unhide{position:fixed;right:16px;top:16px;z-index:6;display:none;opacity:0;pointer-events:none;transition:opacity .3s}.bare #unhide{display:block}.bare #unhide.see{opacity:1;pointer-events:auto}</style></head>'''
BTN='<div class="seg"><button id="m-map">Map</button><button id="m-hide" title="Hide every panel and control (U)">Hide</button></div>'
JS='''<button id="unhide" class="glass">Show panels (U)</button>
<script>{const $=i=>document.getElementById(i),B=document.body.classList,W=/^mb3:/.test(name)?JSON.parse(name.slice(4)):null;let T=0,d=null;
const see=()=>{$('unhide').classList.add('see');clearTimeout(T);T=setTimeout(()=>$('unhide').classList.remove('see'),2600)},put=(v,q)=>{B.toggle('bare',v);if(v&&!q)see();if(!q){document.activeElement?.blur?.();if(W)parent.postMessage({mb3:1,id:W.id,t:'bare',v},'*')}};
$('m-hide').onclick=()=>put(true);$('unhide').onclick=()=>put(false);if(W?.bare)put(true,1);
addEventListener('message',e=>{if(e.source===parent&&e.data?.mb3&&e.data.t=='go')put(!!e.data.bare,1)});
addEventListener('keydown',e=>{if(e.target.tagName=='INPUT'||e.repeat||e.ctrlKey||e.metaKey||e.altKey)return;if(e.code=='KeyU')put(!B.contains('bare'));else if(e.code=='Escape'&&B.contains('bare')&&getComputedStyle($('fm')).display=='none')put(false)});
/* a mouse that moves shows the way back for a moment; a tap on a touch screen brings the panels back, a drag only looks round */
addEventListener('pointermove',e=>{if(B.contains('bare')&&e.pointerType=='mouse')see()});addEventListener('pointerdown',e=>{d=[e.clientX,e.clientY]},true);
addEventListener('pointerup',e=>{if(B.contains('bare')&&e.pointerType!='mouse'&&d&&Math.hypot(e.clientX-d[0],e.clientY-d[1])<10&&e.target.tagName=='CANVAS'&&e.target.id!='fmv')put(false)},true)}</script>
'''
def apply(t):
    for a,b in(('</head>',CSS),('<div class="seg"><button id="m-map">Map</button></div>',BTN)):
        assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
    i=t.index('<div id="src">');return t[:i]+JS+t[i:]
