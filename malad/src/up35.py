# street stalls, handcarts and tin kiosks on the footpaths of the busy roads, as the street photos show; positions are estimated
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const treeL=[...PLOTM],LEAF={};","""const STL=[];{const ic=new THREE.IcosahedronGeometry(.5,0),cy=new THREE.CylinderGeometry(.5,.5,1,6),FR=['#e8862a','#d8342a','#7fae34','#f2c53a','#a3263c','#e9e2cf','#6f9b3a'],bag=['#e8e4da','#c9b79a','#d9d2c4'];
 const heap=(o,x0,x1,z0,z1,y,n,s)=>{const m=Math.ceil((x1-x0)/.42);for(let i=0;i<n;i++){const u=R(),c=FR[floor(u*m)%FR.length];o.push(part(ic,c,lerp(x0,x1,u),y+rr(0,.16),rr(z0,z1),s,s,s,R()*3))}};
 const sheet=(c,w,d,y0,y1)=>{const g=new THREE.PlaneGeometry(w,d,6,4).rotateX(-PI/2),P=g.attributes.position;for(let i=0;i<P.count;i++){const v=P.getZ(i)/d+.5,u=P.getX(i)/w;P.setY(i,lerp(y1,y0,v)-sin((u+.5)*PI*3)**2*.09-(v>.98?.12:0)+rr(-.02,.02))}g.computeVertexNormals();const h=g.toNonIndexed(),b=h.clone(),q=b.attributes.position;for(let i=0;i<q.count;i+=3){const a=[q.getX(i),q.getY(i),q.getZ(i)];q.setXYZ(i,q.getX(i+1),q.getY(i+1),q.getZ(i+1));q.setXYZ(i+1,...a)}b.computeVertexNormals();return[h,b].map(k=>part(k,c,0,0,0,1,1,1))};
 const stall=c=>{const o=[...sheet(c,3,2.5,2.15,2.7)];for(const[x,z,h]of[[-1.35,1,2.1],[1.35,1,2.1],[-1.35,-1,2.6],[1.35,-1,2.6]])o.push(part(cy,'#8a7355',x,h/2,z,.06,h,.06));o.push(part(box,'#7a6248',0,.78,.45,2.7,.05,1),part(box,pick(['#3d6b9a','#9a4a32','#6d7f4a']),0,.4,.93,2.7,.74,.03),part(box,'#5d4a36',0,.4,-.02,2.7,.72,.04));heap(o,-1.25,1.25,.05,.85,.86,46,.17);for(let i=0;i<5;i++)o.push(part(ic,pick(bag),-1.1+i*.55,.3,-.6+rr(-.1,.1),.52,.66,.46,R()*3));o.push(part(box,'#b98a4a',rr(-1,1),1.2,-.95,.7,.5,.1));return mergeGeometries(o)};
 const cart=c=>{const o=[part(box,'#8a6a44',0,.82,0,1.9,.06,1.05),part(box,'#6d5236',0,.72,.5,1.9,.12,.05),part(box,'#6d5236',0,.72,-.5,1.9,.12,.05),part(box,'#6d5236',1.25,.86,.42,.7,.05,.05),part(box,'#6d5236',1.25,.86,-.42,.7,.05,.05)],wh=new THREE.CylinderGeometry(.5,.5,1,12).rotateX(PI/2);for(const x of[-.6,.6])for(const z of[-.56,.56])o.push(part(wh,'#26282b',x,.34,z,.66,.66,.05));heap(o,-.85,.85,-.42,.42,.92,44,.17);o.push(part(cy,'#b9bcc0',-.2,1.6,0,.04,1.7,.04));const um=new THREE.ConeGeometry(1.25,.42,8,1).toNonIndexed();o.push(part(um,c,-.2,2.45,0,1,1,1));return mergeGeometries(o)};
 const kiosk=c=>{const o=[part(box,c,0,1.15,-.55,1.9,2.1,.06),part(box,c,-.95,1.15,0,.05,2.1,1.15),part(box,c,.95,1.15,0,.05,2.1,1.15),part(box,'#8d9296',0,2.26,.1,2.2,.05,1.6),part(box,c,0,.55,.55,1.9,.9,.06),part(box,'#6b5a45',0,1.02,.42,1.9,.05,.45)];for(let j=0;j<3;j++){o.push(part(box,'#7d6a50',0,1.25+j*.33,-.42,1.8,.03,.22));for(let i=0;i<9;i++)o.push(part(box,pick(['#c9342c','#2f6fb0','#e9c23a','#3c8a4e','#e8e6e0','#8c3f8a']),-.8+i*.2,1.36+j*.33,-.42,.15,.18,.14))}for(let i=0;i<8;i++)o.push(part(box,pick(['#d8342a','#e9c23a','#3a7fc2','#58a04a']),-.8+i*.23,1.95,.52,.13,.34,.03));return mergeGeometries(o)};
 const GEO=[stall('#2a63b8'),stall('#2f74c9'),stall('#d9a62a'),cart('#c9382e'),cart('#2f7fc0'),cart('#d8b13a'),kiosk('#3f7fae'),kiosk('#5d8a5a')],HW=[1.55,1.55,1.55,1.25,1.25,1.25,1.05,1.05],Q={};
 for(const e of RD){const main=KBL0(e);if(!main&&!(e.kerb&&(e[2]==2||e[2]==3)&&!e[6])||e[4]=='Link Road'||e[4]=='Western Express Highway'||e.L<9)continue;const p=e.p,n=p.length/3;for(const sd of e[3]?[1]:[1,-1])for(let d=rr(2,14);d<e.L-3;){const k=pick(main?[0,0,1,1,2,3,3,4,5,6,7]:[0,1,3,4,5,6,3]),hw=HW[k];let i=0;while(i<n-2&&e.sl[i+1]<d)i++;const t=(d-e.sl[i])/(e.sl[i+1]-e.sl[i]||1),dx=p[i*3+3]-p[i*3],dz=p[i*3+5]-p[i*3+2],l=hypot(dx,dz)||1,ux=dx/l,uz=dz/l,o=e.w/2+(k<3?2.55:2.05),X=lerp(p[i*3],p[i*3+3],t)+uz*o*sd,Z=lerp(p[i*3+2],p[i*3+5],t)-ux*o*sd;d+=hw*2+(R()<(main?.5:.2)?rr(.4,1.6):rr(9,main?30:80));
   let bad=0;for(const a of[-hw,0,hw])for(const b of[-1.1,1.1]){const x=X+ux*a+uz*b,z=Z+uz*a-ux*b;if(inside(x,z)||nearSeg(x,z,q=>q[2]<7)?.d<.3)bad=1}if(bad||TR.some(q=>abs(q[0]-X*10)<13&&abs(q[1]-Z*10)<13))continue;
   const a=Math.atan2(-uz*sd,ux*sd),y=ter(X,Z)+.16;STL.push({x:X,z:Z,a,V:{len:2,w:hw*2}});mat(X,y,Z,1,1,1,a+rr(-.05,.05));((Q[k+'|'+floor(X/250)+'|'+floor(Z/250)]??=[k,new Pool])[1]).put(pick(['#ffffff','#ece8e0','#d9d6d0']))}}
 for(const q in Q){const[k,P]=Q[q],o=far(P.mesh(GEO[k],vc));o.computeBoundingSphere();o.frustumCulled=true;PLOTM.push([o,null,260])}}
const treeL=[...PLOTM],LEAF={};""")
r("const PKG=new Map;for(const p of PK){","const PKG=new Map;for(const p of[...PK,...STL]){")
r("window.__city={PK,","window.__city={STL,PK,")
open('app.html','w').write(s)
s=open('app.html').read()
# no divider where another road crosses the gap
r("ga=g(A),gb=g(B);if(ga<.3||gb<.3)continue;const q=(P,o,h)=>","ga=g(A),gb=g(B);if(ga<.3||gb<.3)continue;{const X=(A[0]+B[0])/2-(A[3]+B[3])/2*(w+(ga+gb)/4),Z=(A[1]+B[1])/2+(A[2]+B[2])/2*(w+(ga+gb)/4);if(nearSeg(X,Z,Q=>Q!==r&&Q[2]<6&&!Q[6])?.d<-.25)continue}const q=(P,o,h)=>")
open('app.html','w').write(s)
s=open('app.html').read()
r("Rocketbox, MakeHuman.","Rocketbox, MakeHuman. Photo boards: Mapillary contributors, CC BY-SA 4.0.",s.count("Rocketbox, MakeHuman."))
open('app.html','w').write(s)
