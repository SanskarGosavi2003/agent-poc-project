# full-screen map: look around, tap anywhere, see the route, start navigation
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("Loading 35,000 buildings","Loading 49,000 buildings")
r(".dr,#touch{display:none}","""#fm{position:fixed;inset:0;z-index:20;display:none;background:#e9ebe4;color:#1a2324}
#fm.on{display:block}#fm canvas{position:absolute;inset:0;width:100%;height:100%;touch-action:none;cursor:grab}
#fmq{position:absolute;left:16px;top:16px;width:min(380px,calc(100vw - 96px));background:#fff;border-radius:14px;box-shadow:0 2px 12px rgba(20,30,30,.25);overflow:hidden}
#fmi{width:100%;height:48px;padding:0 14px;border:0;font:inherit;font-size:16px;color:#1a2324;background:none}#fmr{max-height:min(44vh,320px);overflow:auto}
#fm button{color:#1a2324;background:#fff}#fm button:hover{background:#eef1ec}
#fmr button{display:block;width:100%;text-align:left;white-space:normal;line-height:1.25;padding:8px 14px;border-radius:0}#fmr small{display:block;font-size:13px;color:#56635f}
#fmx{position:absolute;right:16px;top:16px;height:48px;border-radius:14px;box-shadow:0 2px 12px rgba(20,30,30,.25)}
#fmz{position:absolute;right:16px;bottom:120px;display:grid;gap:6px}#fmz button{min-width:48px;height:48px;border-radius:14px;font-size:20px;box-shadow:0 2px 12px rgba(20,30,30,.25)}#fmz #fmc{font-size:14px}
#fmp{position:absolute;left:50%;bottom:20px;transform:translateX(-50%);width:min(480px,calc(100vw - 32px));background:#fff;border-radius:16px;box-shadow:0 3px 18px rgba(20,30,30,.3);padding:12px 14px;display:flex;gap:12px;align-items:center}
#fmp div{flex:1;min-width:0}#fmt{font-size:18px;font-weight:600;overflow-wrap:anywhere}#fms{font-size:14px;color:#56635f}
#fm #fmg{background:#1769d2;color:#fff;font-weight:600;padding:0 18px}#fm #fmg:hover{background:#1159b5}#fm #fme{color:#b3261e}#fm :focus-visible{outline-color:#1769d2}
#fm [hidden]{display:none}#map{cursor:pointer}
.dr,#touch{display:none}""")
r('<div id="bar" class="glass">\n','''<div id="fm" role="dialog" aria-label="Map of Malad"><canvas id="fmv"></canvas>
<div id="fmq"><input id="fmi" type="text" autocomplete="off" placeholder="Where to?" aria-label="Where to?"><div id="fmr"></div></div>
<button id="fmx">Close</button><div id="fmz"><button id="fma" aria-label="Zoom in">+</button><button id="fmb" aria-label="Zoom out">−</button><button id="fmc">Me</button></div>
<div id="fmp" aria-live="polite"><div><div id="fmt"></div><div id="fms"></div></div><button id="fme" hidden>Stop</button><button id="fmg" hidden>Start</button></div></div>
<div id="bar" class="glass">
''')
r('<div class="seg"><button id="play"','<div class="seg"><button id="m-map">Map</button></div>\n  <div class="seg"><button id="play"')
r(".drive #bar .seg:not(:first-of-type){display:none}",".drive #bar .seg:nth-of-type(n+3){display:none}")
r("if(e.code=='KeyC')$('d-cam').onclick();if","if(FM.on)return;if(e.code=='KeyC')$('d-cam').onclick();if")
r("if(Z.hold)return;const raw","if(Z.hold||FM.on)return;const raw")
r("let last=0;const Z=window.__city={","""/* full-screen map */
const FM={on:false,x:0,z:0,s:.3,pick:null};{const C=$('fmv'),g=C.getContext('2d');let W=1,H=1,D=1,paths=null,rq=0,prev=null;
const css=v=>v[0]*D,build=()=>{const P={w:new Path2D,b:[],r:[]};for(const w of base.water){for(let i=0;i<w.length;i+=2)P.w[i?'lineTo':'moveTo'](w[i]/10,w[i+1]/10);P.w.closePath()}const G=new Map;for(const b of BL){const k=floor(b.c[0]/400)+','+floor(b.c[1]/400);let q=G.get(k);if(!q)G.set(k,q=[new Path2D,floor(b.c[0]/400)*400,floor(b.c[1]/400)*400]);const c=b[5];for(let i=0;i<c.length;i+=2)q[0][i?'lineTo':'moveTo'](c[i]/10,c[i+1]/10);q[0].closePath()}P.b=[...G.values()];for(let k=0;k<8;k++)P.r[k]=new Path2D;for(const r of RD){const q=P.r[min(7,r[2])],p=r.p;q.moveTo(p[0],p[2]);for(let i=3;i<p.length;i+=3)q.lineTo(p[i],p[i+2])}
 P.n=[];const seen={};for(const r of RD)if(r[4]&&r[2]<6&&r.L>25){const m=r.p.length/3>>1,a=Math.atan2(r.p[m*3+2]-r.p[m*3-1],r.p[m*3]-r.p[m*3-3]),x=(r.p[m*3]+r.p[m*3-3])/2,z=(r.p[m*3+2]+r.p[m*3-1])/2;P.n.push([r[4],x,z,abs(a)>PI/2?a+PI:a,r[2]])}
 P.t=IDX.filter(h=>h[1]!='Road').map(h=>[h,h[1]=='Station'||/mall|hospital|college|stadium|metro/i.test(h[1])?0:h[4]?1:2]).sort((a,b)=>a[1]-b[1]||a[0][0].length-b[0][0].length);return P};
const X=x=>(x-FM.x)*FM.s+W/2,Y=z=>(z-FM.z)*FM.s+H/2,draw=()=>{rq=0;if(!FM.on)return;const s=FM.s,x0=FM.x-W/2/s,x1=FM.x+W/2/s,z0=FM.z-H/2/s,z1=FM.z+H/2/s;g.setTransform(D,0,0,D,0,0);g.fillStyle='#eceee7';g.fillRect(0,0,W,H);g.setTransform(D*s,0,0,D*s,D*(W/2-FM.x*s),D*(H/2-FM.z*s));g.fillStyle='#a9d0de';g.fill(paths.w);if(s>.22){g.fillStyle='#d3d5cd';for(const[p,a,b]of paths.b)if(a<x1&&a+400>x0&&b<z1&&b+400>z0)g.fill(p)}
 g.lineCap=g.lineJoin='round';const wd=[17,15,13,11,7,5,3.5,3];for(const cs of[1,0])for(let k=7;k>=0;k--){if(k>4&&s<.16||k==7&&s<.6)continue;g.strokeStyle=cs?(k<2?'#d79a2b':'#b9bfb6'):k<2?'#ffd06b':'#fff';g.lineWidth=max(wd[k],(k<4?2.4:1)/s)+(cs?1.6/s:0);g.stroke(paths.r[k])}
 const R=prev||navR;if(R){for(const[c,w]of[['#0d47a1',9],['#2f8cff',6]]){g.strokeStyle=c;g.lineWidth=w/s;g.beginPath();for(let i=prev?0:R.i;i<R.P.length;i++)g.lineTo(R.P[i][0],R.P[i][2]);g.stroke()}}
 g.setTransform(D,0,0,D,0,0);const B=[],fits=(x,y,w,h)=>{for(const b of B)if(x<b[2]&&x+w>b[0]&&y<b[3]&&y+h>b[1])return false;B.push([x,y,x+w,y+h]);return true};g.textAlign='center';g.textBaseline='middle';g.lineWidth=3.5;g.strokeStyle='#ffffffe0';
 const tag=FM.pick;if(tag)B.push([X(tag[2])-14,Y(tag[3])-34,X(tag[2])+14,Y(tag[3])+6]);let n=0;for(const[h,k]of paths.t){if(n>90||k==1&&s<.55||k==2&&s<1.5)break;const x=X(h[2]),y=Y(h[3]);if(x<0||x>W||y<0||y>H)continue;g.font=(k?'500 12.5px ':'700 14px ')+'system-ui,sans-serif';const t=h[0].length>30?h[0].slice(0,29)+'…':h[0],w=g.measureText(t).width;if(!fits(x-w/2-4,y-5,w+8,24))continue;g.fillStyle=k==0?'#0d47a1':k==1?'#44504c':'#8a3c12';g.beginPath();g.arc(x,y,k?2.6:4.5,0,7);g.fill();g.strokeText(t,x,y+12);g.fillText(t,x,y+12);n++}
 g.font='600 12.5px system-ui,sans-serif';n=0;for(const[t,x,z,a,k]of paths.n){if(k>3&&s<.8||k==3&&s<.3||n>40)continue;const u=X(x),v=Y(z);if(u<0||u>W||v<0||v>H)continue;const w=g.measureText(t).width+40;if(!fits(u-abs(Math.cos(a))*w/2-8,v-abs(sin(a))*w/2-8,abs(Math.cos(a))*w+16,abs(sin(a))*w+16))continue;g.save();g.translate(u,v);g.rotate(a);g.strokeText(t,0,0);g.fillStyle='#3a423f';g.fillText(t,0,0);g.restore();n++}
 if(tag){const x=X(tag[2]),y=Y(tag[3]);g.fillStyle='#d93025';g.strokeStyle='#fff';g.lineWidth=2;g.beginPath();g.arc(x,y-22,11,PI*.85,PI*2.15);g.lineTo(x,y);g.closePath();g.stroke();g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x,y-22,4,0,7);g.fill()}
 const[mx,mz,mh]=me();g.save();g.translate(X(mx),Y(mz));g.rotate(PI-mh);g.fillStyle='#1769d2';g.strokeStyle='#fff';g.lineWidth=3;g.beginPath();g.moveTo(0,-14);g.lineTo(10,11);g.lineTo(0,6);g.lineTo(-10,11);g.closePath();g.stroke();g.fill();g.restore()},
me=()=>mode=='drive'?[pc.x,pc.z,pc.h]:mode=='walk'?[wk.x,wk.z,yaw]:mode=='orbit'?[ctl.target.x,ctl.target.z,Math.atan2(ctl.target.x-camera.position.x,ctl.target.z-camera.position.z)]:[camera.position.x,camera.position.z,Math.atan2(look.x-camera.position.x,look.z-camera.position.z)],
ask=()=>{if(!rq)rq=requestAnimationFrame(draw)},size=()=>{D=min(2,devicePixelRatio||1);W=innerWidth;H=innerHeight;C.width=W*D;C.height=H*D;ask()},lim=()=>{FM.s=clamp(FM.s,min(W/(HX*2),H/(HZ*2))*.9,6);FM.x=clamp(FM.x,-HX,HX);FM.z=clamp(FM.z,-HZ,HZ);ask()},
zoom=(f,x=W/2,y=H/2)=>{const a=FM.x+(x-W/2)/FM.s,b=FM.z+(y-H/2)/FM.s;FM.s*=f;lim();FM.x=a-(x-W/2)/FM.s;FM.z=b-(y-H/2)/FM.s;lim()},
text=(a,b)=>{$('fmt').textContent=a;$('fms').textContent=b},idle=()=>{FM.pick=prev=null;$('fmg').hidden=true;$('fme').hidden=!navR;navR?text('Driving to '+navR.D.n,dm(navR.L-(navR.s||0))+' left'):text('Tap anywhere on the map','Pick a shop, building or road and drive there')},
back=()=>{if(!prev)return;prev=null;if(navR)navR=plan(navR.D);else rtO.visible=false},
choose=(h,move)=>{back();FM.pick=h;$('fmr').textContent='';$('fmi').value='';$('fmi').blur();$('fmg').hidden=false;$('fme').hidden=true;$('fmg').textContent='Start';if(mode=='drive'){prev=plan({x:h[2],z:h[3],n:h[0]});if(prev){prev.D.n=h[0];text(h[0],(h[1]&&h[1]!=h[0]?h[1]+' · ':'')+dm(prev.L)+' by road')}else{text(h[0],'No road route from where you are');$('fmg').hidden=true}}else text(h[0],(h[1]||'')+(h[1]?' · ':'')+'Start gets you a car nearby');
 if(move){if(prev){let a=1e9,b=-1e9,c=1e9,d=-1e9;for(const p of prev.P){a=min(a,p[0]);b=max(b,p[0]);c=min(c,p[2]);d=max(d,p[2])}FM.x=(a+b)/2;FM.z=(c+d)/2;FM.s=min(W*.8/(b-a+60),(H-300)/(d-c+60),2)}else{FM.x=h[2];FM.z=h[3];FM.s=max(FM.s,1)}lim()}ask()},
tap=(x,y)=>{const a=FM.x+(x-W/2)/FM.s,b=FM.z+(y-H/2)/FM.s;let m=16/FM.s,o=null;for(const[h,k]of paths.t){if(k==1&&FM.s<.55||k==2&&FM.s<1.5)break;const d=hypot(h[2]-a,h[3]-b);if(d<m){m=d;o=h}}if(!o&&FM.s>.5){for(const h of IDX)if(h[4]&&hypot(h[2]-a,h[3]-b)<60){const c=h[4][5];let I=false;for(let i=0,j=c.length-2;i<c.length;j=i,i+=2){const u=c[i]/10,v=c[i+1]/10,U=c[j]/10,V=c[j+1]/10;if(v>b!=V>b&&a<(U-u)*(b-v)/(V-v)+u)I=!I}if(I){o=h;break}}}
 if(!o){const q=nearSeg(a,b,r=>r[4]);o=[q?.r?.[4]&&q.d<60?(q.d>6?'Near ':'')+q.r[4]:'Pinned spot','',a,b]}choose(o)};
FM.open=()=>{if(FM.on)return;paths??=build();FM.on=true;$('fm').classList.add('on');for(const k in inp)inp[k]=0;for(const k in keys)keys[k]=0;[FM.x,FM.z]=me();FM.s=navR?.5:max(.45,min(innerWidth,innerHeight)/1700);size();lim();idle();ask()};
FM.close=()=>{back();FM.on=false;FM.pick=null;$('fm').classList.remove('on');$('m-map').blur()};
FM.go=()=>{const h=FM.pick;if(!h)return;prev=null;FM.on=false;FM.pick=null;$('fm').classList.remove('on');if(mode!='drive')setMode('drive');setDest(h[2],h[3],h[0])};FM.choose=choose;FM.tap=tap;
$('m-map').onclick=FM.open;$('map').onclick=FM.open;$('fmx').onclick=FM.close;$('fmg').onclick=FM.go;$('fme').onclick=()=>{navR=null;rtO.visible=false;idle();ask()};$('fma').onclick=()=>zoom(1.6);$('fmb').onclick=()=>zoom(1/1.6);$('fmc').onclick=()=>{[FM.x,FM.z]=me();lim()};addEventListener('resize',()=>FM.on&&size());
C.addEventListener('wheel',e=>{e.preventDefault();zoom(Math.exp(-e.deltaY*.0016),e.clientX,e.clientY)},{passive:false});
const pt=new Map;let mv=0;C.onpointerdown=e=>{C.setPointerCapture?.(e.pointerId);if(!pt.size)mv=0;pt.set(e.pointerId,[e.clientX,e.clientY]);$('fmi').blur()};C.onpointermove=e=>{const p=pt.get(e.pointerId);if(!p)return;const dx=e.clientX-p[0],dy=e.clientY-p[1];mv+=abs(dx)+abs(dy);if(pt.size==1){FM.x-=dx/FM.s;FM.z-=dy/FM.s;lim()}else{const o=[...pt].find(q=>q[0]!=e.pointerId)[1],a=hypot(p[0]-o[0],p[1]-o[1])||1,b=hypot(e.clientX-o[0],e.clientY-o[1])||1;zoom(b/a,(e.clientX+o[0])/2,(e.clientY+o[1])/2);FM.x-=dx/2/FM.s;FM.z-=dy/2/FM.s;lim()}p[0]=e.clientX;p[1]=e.clientY};C.onpointerup=e=>{const one=pt.size==1;pt.delete(e.pointerId);if(one&&mv<8)tap(e.clientX,e.clientY)};C.onpointercancel=e=>pt.delete(e.pointerId);
let fh=[];$('fmi').oninput=()=>{const w=$('fmi').value.trim().toLowerCase().split(/\\s+/).filter(Boolean),q=$('fmr');q.textContent='';fh=[];if(w.join('').length<2)return;fh=IDX.filter(i=>w.every(v=>i.k.includes(v))).sort((a,b)=>(b.k.startsWith(w[0])-a.k.startsWith(w[0]))||a.k.length-b.k.length).slice(0,12);if(!fh.length){q.textContent='Nothing found';return}for(const h of fh){const b=document.createElement('button'),m=document.createElement('small');b.textContent=h[0];m.textContent=h[1];b.append(m);b.onclick=()=>choose(h,1);q.append(b)}};$('fmi').onkeydown=e=>{if(e.key=='Enter'&&fh[0])choose(fh[0],1)};
addEventListener('keydown',e=>{if(e.key=='Escape'&&FM.on)FM.close();else if(e.code=='KeyM'&&e.target.tagName!='INPUT')FM.on?FM.close():FM.open();else if(FM.on&&e.key=='Enter'&&e.target.tagName!='INPUT'&&e.target.tagName!='BUTTON'&&!$('fmg').hidden)FM.go()})}
let last=0;const Z=window.__city={FM,""")
open('app.html','w').write(s)
# compass: dial turns under a fixed pointer, reads the car's heading (or where you are looking)
s=open('app.html').read()
r("#fm{position:fixed;","""#cmp{position:fixed;left:16px;bottom:100px;width:76px;height:76px;border-radius:50%;padding:0;display:grid;place-items:center}
#cmp svg{position:absolute;inset:0;width:100%;height:100%}#cmpt{position:relative;font-size:14px;font-weight:600;line-height:1.1;text-align:center}#cmpt small{display:block;font-size:12px;font-weight:400;font-variant-numeric:tabular-nums}
.drive #cmp{bottom:280px}@media(pointer:coarse){.drive #cmp{bottom:364px}}@media(max-width:600px){#cmp,.drive #cmp{width:64px;height:64px}.drive #cmp{bottom:308px}}
#fm{position:fixed;""")
r('<canvas id="map" class="dr"','''<div id="cmp" class="glass" role="img" aria-label="Compass"><svg viewBox="-50 -50 100 100"><g id="cmpd"></g><path d="M0-49 5-40-5-40Z" fill="#fff"/></svg><div id="cmpt"></div></div>
<canvas id="map" class="dr"''')
r("/* full-screen map */\n","""/* compass */
{let q='';for(let a=0;a<360;a+=15)q+=`<path d="M0-38V${a%45?-34:-31}" stroke="${a?'#fff':'#ff6b5e'}" stroke-width="${a%90?1.2:2.4}" transform="rotate(${a})"/>`;for(const[t,a]of[['N',0],['E',90],['S',180],['W',270]])q+=`<text transform="rotate(${a})" y="-19" text-anchor="middle" font-size="13" font-weight="700" fill="${a?'#fff':'#ff6b5e'}">${t}</text>`;$('cmpd').innerHTML=q}
let cmpL=-1;const cmpV=new THREE.Vector3;function compass(){let h;if(mode=='drive')h=pc.h;else{camera.getWorldDirection(cmpV);h=Math.atan2(cmpV.x,cmpV.z)}const b=((180-h*180/PI)%360+360)%360,n=Math.round(b)%360;$('cmpd').setAttribute('transform',`rotate(${-b.toFixed(1)})`);if(n!=cmpL){cmpL=n;const t=['N','NE','E','SE','S','SW','W','NW'][Math.round(b/45)%8];$('cmpt').innerHTML='<small>'+n+'°</small>';$('cmp').setAttribute('aria-label','Heading '+t+', '+n+' degrees')}}
/* full-screen map */
""")
r("const dt=clamp(raw,.001,.1);tick(dt);","const dt=clamp(raw,.001,.1);tick(dt);compass();")
r("window.__city={FM,","window.__city={FM,compass,")
r("Search a place to get a route'","Open Map to pick where to go'",s.count("Search a place to get a route'"))
open('app.html','w').write(s)
