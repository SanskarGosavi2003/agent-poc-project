s=open('app2.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("/* lamps */\n","@@SITE@@\n/* lamps */\n");r("/* ---------- cameras ---------- */","@@DRIVE@@\n/* ---------- cameras ---------- */")
# point-in-building needed earlier by the site layer
a=s.index("/* walls stop walkers */");b=s.index("@@DRIVE@@");ws=s[a:b];s=s[:a]+s[b:]
r("/* ---------- roads, rails, viaducts ---------- */",ws+"const inside0=inside,treeL2=[];\n/* ---------- roads, rails, viaducts ---------- */")
# traffic
r("gap=max(gap,.1);","if(pc.on){const g=yieldTo(c);if(g<gap){gap=g;vl=max(0,(sin(c.ry)*pc.vx+cos(c.ry)*pc.vz))}}gap=max(gap,.1);")
r("if(A.some(o=>abs(o.s-s)<(o.len+c.len)/2+3))continue;","if(A.some(o=>abs(o.s-s)<(o.len+c.len)/2+3))continue;if(pc?.on){eAt(e,s,t2);if(hypot(t2.x-pc.x,t2.z-pc.z)<70)continue}")
r("p.z=t2.z+t2.dx*o;const s=Math.sign(p.v);","p.z=t2.z+t2.dx*o;if(pc.on){const fx=sin(pc.h),fz=cos(pc.h),X=p.x-pc.x,Zz=p.z-pc.z,f=X*fx+Zz*fz,l=-X*fz+Zz*fx,rq=f>-3&&f<4+abs(pc.v)*.9?1.9:0;const w=rq&&abs(l)<rq?(Math.sign(l)||1)*(rq-abs(l)):0;p.w=(p.w||0)+(w-(p.w||0))*(1-Math.exp(-dt*7));p.x-=fz*p.w;p.z+=fx*p.w}const s=Math.sign(p.v);")
# modes
r("mode=m;for(const k of['tour','orbit','walk','ride'])","const was=mode;mode=m;document.body.classList.toggle('drive',m=='drive');pc.on=rig.visible=m=='drive';if(m!='drive'){rtO.visible=false;navR=null;$('turn').style.display='none';spot.intensity=0;sound(0);if(camera.fov!=FOV0){camera.fov=FOV0;camera.updateProjectionMatrix()}}else{const f=was=='tour'?v3(-640,0,560):was=='ride'&&ride?v3(ride.x,0,ride.z):was=='walk'?wk:ctl.target;$('info').style.display='none';ol.visible=false;audio();seat(f.x,f.z);say(matchMedia('(pointer:coarse)').matches?'Search a place to get a route':'W A S D or arrows to drive, Space for handbrake. Search a place to get a route');msgT=7}for(const k of['tour','orbit','walk','ride','drive'])")
r("if(m=='orbit'){fly=null;","if(m=='orbit'){fly=null;if(mode=='drive')ctl.target.set(pc.x,pc.y+2,pc.z);")
r("const f=mode=='orbit'?ctl.target:","const f=mode=='orbit'?ctl.target:mode=='drive'?v3(pc.x,0,pc.z):")
r("for(const k of['tour','orbit','walk'])$('m-'+k)","for(const k of['tour','orbit','walk','drive'])$('m-'+k)");r(".onclick=()=>setMode(k);$('m-ride')",".onclick=e=>{setMode(k);e.currentTarget?.blur()};$('m-ride')")
r("if(mode=='walk'){yaw-=","if(mode=='drive'){pc.ox-=(e.clientX-dn[2])*.005;pc.oy=clamp(pc.oy-(e.clientY-dn[3])*.003,-.9,.35);dn[2]=e.clientX;dn[3]=e.clientY}else if(mode=='walk'){yaw-=")
r("dn=null;if(!d||hypot","dn=null;if(mode=='drive'||!d||hypot")
r("function goTo(h){","function goTo(h){if(mode=='drive'){$('res').textContent='';$('q').blur();$('q').value='';hits=[];setDest(h[2],h[3],h[0]);return}")
r("if(mode=='tour'){if(!calm)shotT","if(mode=='drive')driveCam(dt);else if(mode=='tour'){if(!calm)shotT")
r("st=mode=='ride'||mode=='walk'","st=mode=='ride'||mode=='walk'||mode=='drive'")
r("if(pc.on)","if(pc.on)",2)
r(" moveCam(dt);crowdNear(dt);"," if(mode=='drive'){stepDrive(dt);drawMap(dt)}moveCam(dt);crowdNear(dt);")
r("if(q)q.visible=!o.visible}","if(q)q.visible=!o.visible}for(const o of treeL2)o.visible=o.boundingSphere.center.distanceTo(camera.position)-o.boundingSphere.radius<1500;")
r("$('s1').textContent=`${moving} vehicles moving, ${wait} waiting`;","if(mode=='drive'){const n=pc.s?.r??nearSeg(pc.x,pc.z)?.r;$('s1').textContent=n?.[4]||'Unnamed '+(['highway','main road','road','road','street','lane','lane','path'][n?.[2]??5]);$('spd').textContent=Math.round(abs(pc.v)*3.6)}else $('s1').textContent=`${moving} vehicles moving, ${wait} waiting`;")
r("window.__city={","window.__city={pc,rt:()=>navR,setDest,seat,push,surf,nearSeg,GAR,inp,step:d=>{stepCars(d);drawCars(d);stepDrive(d)},")
# ui
r('<button id="m-ride" aria-pressed="false">Ride</button>','<button id="m-ride" aria-pressed="false">Ride</button><button id="m-drive" aria-pressed="false">Drive</button>')
r('<button id="go" class="glass">Forward</button>','''<button id="go" class="glass">Forward</button>
<div id="turn" class="glass" role="status"></div>
<canvas id="map" class="dr" width="340" height="340" aria-label="Map around your car"></canvas>
<div id="dash" class="glass dr"><div><b id="spd">0</b> km/h</div><div id="dbtn"><button id="d-cam">View</button><button id="d-horn">Horn</button><button id="d-reset">Reset</button><button id="d-car">Hatchback</button><button id="d-col">Colour</button><button id="d-snd" aria-pressed="true">Sound</button></div></div>
<div id="touch"><div><button id="t-l" class="glass" aria-label="Steer left">◀</button><button id="t-r" class="glass" aria-label="Steer right">▶</button></div><div><button id="t-b" class="glass">Brake</button><button id="t-g" class="glass">Go</button></div></div>''')
r("@media(max-width:600px){",""".dr,#touch{display:none}
#map{position:fixed;inset:auto auto 100px 16px;width:170px;height:170px;border-radius:14px}
.drive #map{display:block}
#dash{position:fixed;right:16px;bottom:100px;width:262px;padding:10px 12px}.drive #dash{display:block}
#spd{font-size:46px;line-height:1;font-weight:600;font-variant-numeric:tabular-nums}
#dbtn{display:flex;flex-wrap:wrap;gap:2px;margin:6px -6px 0}#dbtn button{padding:0 10px}
#turn{position:fixed;top:16px;left:50%;transform:translateX(-50%);max-width:min(460px,calc(100vw - 32px));padding:11px 16px;display:none;text-align:center;font-weight:600}
#touch{position:fixed;left:16px;right:16px;bottom:96px;justify-content:space-between;pointer-events:none}#touch div{display:flex;gap:10px}#touch button{width:74px;height:74px;pointer-events:auto;touch-action:none;user-select:none;-webkit-user-select:none;font-size:17px}
@media(pointer:coarse){.drive #touch{display:flex}.drive #map{bottom:184px}.drive #dash{bottom:184px}}
@media(max-width:980px){#turn{top:72px}}
@media(max-width:600px){.drive #map{inset:auto auto 172px 16px;width:112px;height:112px}.drive #dash{bottom:172px;right:16px;width:210px;padding:6px 10px}.drive #spd{font-size:32px}.drive #dbtn{margin:0 -6px}.drive #dbtn button{padding:0 8px;font-size:14px}.drive #bar label,.drive #names{display:none}.drive #touch{bottom:86px}#turn{top:144px;width:calc(100vw - 32px)}""")
r("It has about 34,000 real building footprints with satellite-measured heights, real streets,","Drive your own hatchback, SUV, auto rickshaw or motorbike on the real streets with route guidance, traffic, a minimap and touch controls. It has about 35,000 building blocks with satellite-measured heights, society walls and gates,")
r("ride in traffic, and change","ride in traffic, or change");r("Similar to a digital twin or a city flight simulator","Similar to a driving game, digital twin or city simulator");r("Loading 34,000 buildings","Loading 35,000 buildings")
s=s.replace('@@SITE@@',open('site.js').read()).replace('@@DRIVE@@',open('drive.js').read())
open('app.html','w').write(s)
