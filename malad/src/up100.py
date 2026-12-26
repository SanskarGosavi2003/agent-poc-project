# up100: jump to any place (also inside the area one is in) with a loading screen that names it; roads marked 9 are not built yet and stay off the ground; landmark parts "rod" and "beam" between two points (cables, leaning towers), plain concrete
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("RD.forEach((r,i)=>{r.ix=i;","RD.forEach((r,i)=>{r.ix=i;if(r[2]==9)r.cut=1;")
# jump
r("upM({t:'jump',s:[c,r],h:","upM({t:'jump',s:[c,r],n:sqName||(SQL.find(s=>s[0]==c&&s[1]==r)?.[2]??'').split(', ')[0],h:")
r("+q});say('Getting '+(SQL.find(s=>s[0]==c&&s[1]==r)?.[2]??'the next area').split(', ')[0]+' ready, keep driving');return}","+q});return}")
r("function openSq(c,r,q=''){","let sqName='';if(FRM?.n)$('msg').textContent='Building '+FRM.n;\nfunction openSq(c,r,q=''){")
r("if(h.sq){openSq(...h.sq,sqAt(h));return}","if(h.sq){sqName=h[0];openSq(...h.sq,sqAt(h));return}")
r("$('msg').textContent='Building Mumbai'","$('msg').textContent='Building '+(FRM?.n||'Mumbai')")if t.count("$('msg').textContent='Building Mumbai'")==1 else r("document.getElementById('msg').textContent='Building Mumbai'","document.getElementById('msg').textContent='Building '+(FRM?.n||'Mumbai')")
r("$('fmj').hidden=true;FM.pick=h;$('fmr').textContent='';","$('fmj').hidden=false;FM.pick=h;$('fmr').textContent='';")
r("$('fmg').textContent='Start';if(mode=='drive'){","$('fmg').textContent=mode=='drive'?'Drive there':'Start';if(mode=='drive'){")
r("const h=FM.pick;if(!h?.sq)return;endTrip();navR=null;FM.close();goTo(h)}","const h=FM.pick;if(!h)return;endTrip();navR=null;rtO.visible=false;FM.close();if(h.sq){goTo(h);return}if(mode!='drive')setMode('drive');const X=pc.x,Z=pc.z;seat(h[2],h[3],undefined,6,60);say(hypot(pc.x-X,pc.z-Z)<1&&hypot(X-h[2],Z-h[3])>80?'No road close to '+h[0]:h[0])}")
# rods and beams
r("for(let i=0;i<L.length;i+=9)by[L[i]].push(","for(let i=0;i<L.length;i+=9)if(L[i]>16)RB[L[i]-17].push([X+L[i+1]*c+L[i+3]*s,Y+L[i+2],Z-L[i+1]*s+L[i+3]*c,L[i+4]*c+L[i+6]*s,L[i+5],-L[i+4]*s+L[i+6]*c,L[i+7],L[i+8]]);else by[L[i]].push(")
r("const by=LV.g.map(()=>[]),","const RB=[[],[]],by=LV.g.map(()=>[]),")
r(" for(const[X,Z,A,u,y,v,w,h,bg,fg,tx]of D.signs)",""" RB.forEach((a,k)=>{if(!a.length)return;const o=new THREE.InstancedMesh(k?new THREE.BoxGeometry(2,1,2).translate(0,.5,0):new THREE.CylinderGeometry(1,1,1,5,1,true).translate(0,.5,0),LV.pl??=std({roughness:.75}),a.length),d=new THREE.Vector3,Q=new THREE.Quaternion,up=new THREE.Vector3(0,1,0);a.forEach((p,i)=>{d.set(p[3],p[4],p[5]);const l=d.length();Q.setFromUnitVectors(up,d.divideScalar(l));o.setMatrixAt(i,new THREE.Matrix4().compose(new THREE.Vector3(p[0],p[1],p[2]),Q,new THREE.Vector3(p[6],l,p[6])));o.setColorAt(i,q.copy(C[p[7]]))});o.castShadow=!!k;o.receiveShadow=true;o.computeBoundingSphere();scene.add(o);LV.o.push(o)});
 for(const[X,Z,A,u,y,v,w,h,bg,fg,tx]of D.signs)""")
# the Sea Link stands on piers 50 m apart, and on none where the stays carry it (city metres)
r("if(y-g>3.4)piers.push([x,g,z,y,Math.atan2(p[i*3+3]-p[i*3],p[i*3+5]-p[i*3+2]),w]);d+=26}","{const SL=/Rajiv Gandhi Sea Link|Atal Setu/.test(name??''),X=x+SQ[0]*2*HX,Z=z-SQ[1]*2*HZ;if(y-g>3.4&&!(SL&&(hypot(X+2819.5,Z-16607)<244||hypot(X+3110,Z-17710)<146)))piers.push([x,g,z,y,Math.atan2(p[i*3+3]-p[i*3],p[i*3+5]-p[i*3+2]),w]);d+=SL?50:26}}")
open(f,'w').write(t)
