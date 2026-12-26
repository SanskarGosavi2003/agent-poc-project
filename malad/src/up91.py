# up91: the full-screen map shows the whole city (city.json, made by mumbai/src/citymap.py); a tap outside this area opens that area and puts you on the nearest road
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
r("function goTo(h){if(h.sq){openSq(...h.sq,mode=='drive'?'&d=1':'');return}","const sqAt=h=>h.pos?`&d=1&x=${h.pos[0].toFixed(1)}&z=${h.pos[1].toFixed(1)}`:'&d=1';\nfunction goTo(h){if(h.sq){openSq(...h.sq,sqAt(h));return}")
r("if(SQA.has('x')&&hypot(pc.x-x,pc.z-z)<60)","if(SQA.has('v')&&hypot(pc.x-x,pc.z-z)<60)")
r("const FM={on:false,x:0,z:0,s:.3,pick:null};","""let CT=null;const FM={on:false,x:0,z:0,s:.3,pick:null},cityMap=async()=>{const q=await fetch('city.json').then(r=>r.ok?r.json():null).catch(()=>null);if(!q)return;const ox=SQ[0]*2*HX,oz=-SQ[1]*2*HZ,L=(P,w)=>{for(let i=0;i<w.length;i+=2)P[i?'lineTo':'moveTo'](w[i]-ox,w[i+1]-oz)},M={sea:new Path2D,r:[],rail:new Path2D,st:[]};
 for(const g of q.sea)for(const w of g){L(M.sea,w);M.sea.closePath()}q.roads.forEach((R,k)=>{const P=M.r[k]=new Path2D;for(const w of R)L(P,w)});for(const w of q.rail)L(M.rail,w);
 for(const[n,x,z,c,r]of q.st){const h=[/station|terminus/i.test(n)?n:n+' station','Station',x-ox+c*2*HX,z-oz-r*2*HZ];h.pos=[x,z];h.sq=[c,r];h.k=h[0].toLowerCase();h.n=n;if(c==SQ[0]&&r==SQ[1])continue;M.st.push(h);IDX.push(h)}CT=M;FM.ask?.()};""")
r("P.t=IDX.filter(h=>h[1]!='Road')","P.t=IDX.filter(h=>h[1]!='Road'&&!h.sq)")
r("g.fillStyle='#a9d0de';g.fill(paths.w);","""if(CT){g.fillStyle='#a9d0de';g.fill(CT.sea,'evenodd');g.lineCap=g.lineJoin='round';g.strokeStyle='#8b9296';g.lineWidth=1.6/s;g.stroke(CT.rail);for(let k=3;k>=0;k--){if(k==3&&s<.035)continue;g.strokeStyle=k<2?'#f0b84a':'#fff';g.lineWidth=max([15,13,11,9][k],(k<2?2.2:1.3)/s);g.stroke(CT.r[k])}}g.fillStyle='#a9d0de';g.fill(paths.w);""")
r("let n=0;for(const[h,k]of paths.t){","""let n=0;
 if(CT){if(s<.12){g.font='700 13px system-ui,sans-serif';for(const[c,r,t]of SQL){const x=X((c-SQ[0])*2*HX),y=Y((SQ[1]-r)*2*HZ),a=t.split(', ')[0],w=g.measureText(a).width;if(x<0||x>W||y<0||y>H||!fits(x-w/2-3,y-9,w+6,18))continue;g.fillStyle='#5a3d8c';g.strokeText(a,x,y);g.fillText(a,x,y)}}
  g.font='600 12.5px system-ui,sans-serif';for(const h of CT.st){const x=X(h[2]),y=Y(h[3]);if(x<0||x>W||y<0||y>H)continue;g.fillStyle='#0d47a1';g.beginPath();g.arc(x,y,s<.05?2.4:4,0,7);g.fill();const w=g.measureText(h.n).width;if(!fits(x-w/2-4,y-5,w+8,23))continue;g.strokeText(h.n,x,y+12);g.fillText(h.n,x,y+12)}}
 for(const[h,k]of paths.t){if(s<.1)break;""")
r("lim=()=>{FM.s=clamp(FM.s,min(W/(HX*2),H/(HZ*2))*.9,6);FM.x=clamp(FM.x,-HX,HX);FM.z=clamp(FM.z,-HZ,HZ);ask()}","lim=()=>{let a=0,b=0,c=0,d=0;if(CT)for(const[i,j]of SQL){a=min(a,i-SQ[0]);b=max(b,i-SQ[0]);c=min(c,SQ[1]-j);d=max(d,SQ[1]-j)}FM.s=clamp(FM.s,min(W/((b-a+1)*HX*2),H/((d-c+1)*HZ*2))*.9,6);FM.x=clamp(FM.x,(a*2-1)*HX,(b*2+1)*HX);FM.z=clamp(FM.z,(c*2-1)*HZ,(d*2+1)*HZ);ask()}")
r("choose=(h,move)=>{back();FM.pick=h;","""choose=(h,move)=>{back();if(h.sq){FM.pick=h;$('fmr').textContent='';$('fmi').value='';$('fmi').blur();$('fme').hidden=true;$('fmg').hidden=false;$('fmg').textContent='Start';text(h[0],(SQL.find(q=>q[0]==h.sq[0]&&q[1]==h.sq[1])?.[2]??'Mumbai')+' · Start puts your car there');if(move){FM.x=h[2];FM.z=h[3];FM.s=min(FM.s,.12);lim()}ask();return}FM.pick=h;""")
r("let m=16/FM.s,o=null;for(const[h,k]of paths.t){","""let m=16/FM.s,o=null;const ci=Math.round(a/2/HX),ri=Math.round(b/2/HZ);if(ci||ri){const c=SQ[0]+ci,q=SQ[1]-ri;if(!SQL.some(s=>s[0]==c&&s[1]==q)){idle();text('Not built yet','Pick a place inside Mumbai');ask();return}for(const h of CT?.st??[]){const d=hypot(h[2]-a,h[3]-b);if(d<m){m=d;o=h}}if(!o){o=['Pinned spot','',a,b];o.sq=[c,q];o.pos=[a-ci*2*HX,b-ri*2*HZ]}return choose(o)}
 for(const[h,k]of paths.t){""")
r("FM.go=()=>{const h=FM.pick;if(!h)return;","FM.ask=ask;FM.go=()=>{const h=FM.pick;if(!h)return;if(h.sq){FM.close();goTo(h);return}")
r("text('Tap anywhere on the map','Pick a shop, building or road and drive there')","text('Tap anywhere in Mumbai','Zoom out to see the whole city')")
r("h.k=w.toLowerCase();IDX.push(h)}});","h.k=w.toLowerCase();IDX.push(h)}setTimeout(cityMap,400)});")
open(f,'w').write(t)
