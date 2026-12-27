"""Turns the Malad page (malad/work/app.html, after its patches) into city.html: the same engine for any square, without what was modelled for Malad alone."""
import os,re,subprocess,sys
H=os.path.dirname(os.path.abspath(__file__));W=H+'/../../malad/work/';O=os.path.abspath(H+'/../work/page')+'/';os.makedirs(O,exist_ok=True)
t=open(W+'app.html').read();L=t.split('\n');V='-v' in sys.argv
def ln(s,start=0,n=1):
    k=[i for i,l in enumerate(L) if s in l and i>=start];assert len(k)==n,(len(k),s[:80]);return k[0]
def r(i,a,b,n=1):assert L[i].count(a)==n,(L[i].count(a),a[:90]);L[i]=L[i].replace(a,b)
def cut(i,j,new=''): # lines i..j inclusive
    L[i:j+1]=[new]
# 1. malls, Link Road, Khandwala Lane, Daftary Road: one block
a=ln('/* ---------- the two malls, modelled one by one');b=ln('/* people keep to the streets around the camera */');cut(a,b-1,'const ROWF=[];')
# 2. edits of single Malad buildings
a=ln('{const f=(x,z)=>x>1840&&x<2032&&z>1352');b=ln("LMK.add(i)});for(const i of LMK)BL[i].length=6}");cut(a,b,'const MALL=new Set,LMK=new Set;')
a=ln('const FR_=[');b=next(i for i in range(a,a+60) if L[i].startswith('];') or L[i].rstrip().endswith('];'));cut(a,b,'const FR_=[];')
i=ln("const ONR={n:0}");L[i],n=re.subn(r"if\(i==\d+\)r\[5\]=\[[^\]]*\];","",L[i]);assert n==4,n
# 3. metro: line and stations from the map, one pillar row under each pair of tracks
i=ln('const ML=[[');L[i]='const ML=[];'
a=ln('const Gd=GIRD.find(p=>p[0]>1000)');b=ln('MCOL.at=at;MCOL.L0=');cut(a,b)
i=ln("const MST=[['Bangur Nagar'");L[i]=''
i=ln('const PORT=[],MPR=[],MDK=new Set');L[i]="""const MST=[];{const M=base.rails2.filter(q=>q[0]=='m'&&q[1]),nr=(x,z)=>{let m=1e9;for(const[,,c]of M)for(let i=0;i<c.length-2;i+=2){const a=c[i]/10,b=c[i+1]/10,X=c[i+2]/10-a,Z=c[i+3]/10-b,t=clamp(((x-a)*X+(z-b)*Z)/(X*X+Z*Z||1),0,1);m=min(m,hypot(a+X*t-x,b+Z*t-z))}return m};
for(const[k,n,x,z]of base.stations)if(k=='subway_station'&&n&&abs(x)<HX-110&&abs(z)<HZ-110&&!MST.some(q=>hypot(q[1]-x,q[2]-z)<220)&&nr(x,z)<45)MST.push([n.replace(/ metro station$/i,''),x,z])}
"""+L[i]
S4='[[-725,1880],[-605,1490],[-647,126],[-851,-1154],[1734,1916],[1695,779],[1726,-53],[1971,-1272]]';n=sum(l.count(S4) for l in L);assert n==2,n;L=[l.replace(S4,'MST.map(q=>[q[1],q[2]])') for l in L]
# 4. the station platforms and boards of Malad
a=ln('{const TK=tracks.filter(T=>!T.met),xs=z=>');b=ln("if(NB)qN.mesh(std({map:tex(384,256");
while b+1<len(L) and not L[b].rstrip().endswith('}'):b+=1
if V:print('station block',a,b,L[b][-60:],'| next:',L[b+1][:80])
S='\n'.join(L[a:b+1])
def q(x,y,n=1):
    global S
    assert S.count(x)==n,(S.count(x),x[:80]);S=S.replace(x,y)
q("{const TK=tracks.filter(T=>!T.met),","""const terW=ter,insW=(...a)=>inside(...a),matW=mat;function stn(NM,X0,ZC,ang){const ca=cos(ang),sa=sin(ang),wo=(x,z)=>[X0+x*ca+z*sa,ZC-x*sa+z*ca],ter=(x,z)=>terW(...wo(x,z)),inside=(x,z)=>insW(...wo(x,z)),mat=(x,y,z,a,b,c,ry=0)=>{const[X,Z]=wo(x,z);matW(X,y,Z,a,b,c,ry+ang)},turn=q=>{const p=q.p;for(let i=0;i<p.length;i+=3){const[X,Z]=wo(p[i],p[i+2]);p[i]=X;p[i+2]=Z}return q},TK=tracks.filter(T=>!T.met).map(T=>({q:T.q.map(([x,z])=>[(x-X0)*ca-(z-ZC)*sa,(x-X0)*sa+(z-ZC)*ca]).filter(q=>abs(q[0])<140&&abs(q[1])<260)})).filter(T=>T.q.length>1),""")
q("x>680&&x<790","abs(x)<58");q("const N0=PL(-20).length;let NB=0;","const N0=PL(0).length;if(!N0)return;let NB=0;")
S,k=re.subn(r"\b(q[TSCFYRN])\.mesh\(",r"turn(\1).mesh(",S);assert k==7,k
q("G.fillText('मालाड',w/2,h/2+3)","G.fillText(NM[1]||NM[0],w/2,h/2+3,w-50)");q("G.fillText('मालाड',w/2,42)","NM[1]&&G.fillText(NM[1],w/2,42,126)");q("G.fillText('MALAD',w/2,h-40)","G.fillText(NM[0].toUpperCase(),w/2,h-40,w-50)");q("G.fillRect(w/2-80,h-64,160,46)","{const W=min(w-40,NM[0].length*32+20);G.fillRect(w/2-W/2,h-64,W,46)}")
q("rk","rk",0) if 0 else None
# per platform, from its mapped outline: the same parts, following the real edges
q("function stn(NM,X0,ZC,ang){","function stn(NM,X0,ZC,ang,OUT){")
q("PL=z=>{const x=xs(z),o=[];","OL=OUT?.map(([x,z])=>[(x-X0)*ca-(z-ZC)*sa,(x-X0)*sa+(z-ZC)*ca]),PL=z=>{if(OL){const o=[];for(let i=0,j=OL.length-1;i<OL.length;j=i++){const a=OL[j],b=OL[i];if((a[1]>z)!=(b[1]>z))o.push(a[0]+(b[0]-a[0])*(z-a[1])/(b[1]-a[1]))}if(o.length<2)return[];o.sort((a,b)=>a-b);return o.at(-1)-o[0]>1.2?[[o[0],o.at(-1)]]:[]}const x=xs(z),o=[];")
q("const Z0=-150,Z1=120,ST=5,","let Z0=-150,Z1=120;if(OUT){Z0=1e9;Z1=-1e9;for(const[x,z]of OUT){const l=(x-X0)*sa+(z-ZC)*ca;Z0=min(Z0,l);Z1=max(Z1,l)}Z0+=.3;Z1-=5.2}const ST=5,RF=OUT?[lerp(Z0,Z1,.1),lerp(Z0,Z1,.9)]:[-115,95],")
q("const N0=PL(0).length;if(!N0)return;","const N0=OUT?1:PL(0).length;if(!N0)return;")
q("if(z>=-115&&z<95){","if(z>=RF[0]&&z<RF[1]){")
q("if(k==0&&!ok(a+1)&&!ok(b-1))continue;","if(!OUT&&k==0&&!ok(a+1)&&!ok(b-1))continue;")
q("if(k||f<0)qY.add","if(OUT?onRail(...wo(x-3*f,z),3.4):k||f<0)qY.add")
q("for(const[z,W]of[[82,10],[-16,5],[-104,5]]){","if(!OUT)for(const[z,W]of[[82,10],[-16,5],[-104,5]]){")
# what makes them Mumbai stations: diamond signs on pillars, ochre boards at both ends, striped or weathered roofs, steel portals over the tracks
q("if(((z-Z0)/ST)%7==3){","""if(OUT&&z>=RF[0]&&z<RF[1]&&((z-Z0)/ST)%6==2){const x=(a+b)/2,y=g(x,z)+2.75,h=.62;for(const f of[-1,1]){const X=x+f*.17;qN.add([X,y,z+h*f],[X,y,z-h*f],[X,y+h*2,z-h*f],[X,y+h*2,z+h*f]);const Z=z+f*.17;qN.add([x-h*f,y,Z],[x+h*f,y,Z],[x+h*f,y+h*2,Z],[x-h*f,y+h*2,Z])}NB++}
   if(OUT&&w>2.4&&(z==Z0+ST*3||z+ST*4>=Z1&&z+ST*3<Z1)){const x=(a+b)/2,y=g(x,z)+1.75,h=min(1.9,w/2-.35);for(const o of[-1,1])B(x+o*(h-.25),y-1.75,z,.12,1.8,.12,'#d9d4c8');B(x,y-.05,z,h*2+.1,1.45,.06,'#8a5a16');for(const f of[-1,1])qE.add([x-h*f,y,z+f*.05],[x+h*f,y,z+f*.05],[x+h*f,y+1.35,z+f*.05],[x-h*f,y+1.35,z+f*.05]);NE++}
   if(!OUT&&((z-Z0)/ST)%7==3){""")
q("const N0=OUT?1:PL(0).length;","const qE=new Quads;let NE=0;const N0=OUT?1:PL(0).length;")
q("P(Q,z+ST,Y),P(q,z,Y),z/3,(z+ST)/3,w/6)","P(Q,z+ST,Y),P(q,z,Y),OUT?0:z/3,OUT?1:(z+ST)/3,OUT?1:w/6)")
q("turn(qC).mesh(std({map:cg,side:D,metalness:.2}),true)","""turn(qC).mesh(std({map:OUT&&(abs(X0*7+ZC*13|0)%10<3)?tex(128,128,(G,w,h)=>{for(let i=0;i<4;i++){G.fillStyle=i%2?'#d9dde0':'#2f86c6';G.fillRect(i*w/4,0,w/4,h)}for(let x=0;x<w;x+=8){G.fillStyle='rgba(0,0,0,.13)';G.fillRect(x,0,3,h)}}):cg,side:D,metalness:.2}),true)""")
i=S.index(" if(NB)turn(qN).mesh(");old=S[i:]
S=S.replace(old,""" const DV='"Noto Sans Devanagari","Nirmala UI","Kohinoor Devanagari",sans-serif',EN=NM[0].toUpperCase();
 if(NB)turn(qN).mesh(std({alphaTest:.5,map:tex(256,256,(G,w,h)=>{G.clearRect(0,0,w,h);G.fillStyle='#eceae2';G.beginPath();G.moveTo(w/2,2);G.lineTo(w-2,h/2);G.lineTo(w/2,h-2);G.lineTo(2,h/2);G.closePath();G.fill();G.strokeStyle='#b9322c';G.lineWidth=17;G.beginPath();G.arc(w/2,h/2,52,0,7);G.stroke();G.fillStyle='#23356e';G.fillRect(34,h/2-22,w-68,44);G.textAlign='center';G.textBaseline='middle';G.fillStyle='#fff';G.font='700 34px '+DV;G.fillText(NM[1]||NM[0],w/2,h/2+2,w-80);G.fillStyle='#16181a';G.font='700 21px sans-serif';G.fillText(EN,w/2,h/2+76,EN.length>7?104:92)})}));
 if(NE)turn(qE).mesh(std({map:tex(512,180,(G,w,h)=>{speck(G,w,h,'#f4c02e',['#ecb524','#f9cb45'],300,3);G.textAlign='center';G.textBaseline='middle';G.fillStyle='#17140e';const L=[NM[1],NM[4]&&NM[4]!=NM[1]?NM[4]:'',EN].filter(Boolean);L.forEach((s,i)=>{G.font='800 '+(L.length>2?46:58)+'px '+(s==EN?'Arial,sans-serif':DV);G.fillText(s,w/2,h*(i+.5)/L.length+3,w-50)})})}));
 /* steel portals across every track beside the platform */
 if(OUT&&!OUT.done){for(let z=Z0+24;z<Z1-10;z+=52){const x=xs(z);if(x.length<2)continue;const k=z*0,[X,Z]=wo(k,z);if(PORTS.some(p=>hypot(p[0]-X,p[1]-Z)<44))continue;PORTS.push([X,Z]);const runs=[[x[0]]];for(let i=1;i<x.length;i++)x[i]-x[i-1]>26?runs.push([x[i]]):runs.at(-1).push(x[i]);for(const r of runs){const a=r[0]-2.6,b=r.at(-1)+2.6,y=g((a+b)/2,z)-1.2;for(const e of[a,b]){for(const o of[-.17,.17])for(const u of[-.17,.17])B(e+o,ter(e,z)-.3,z+u,.07,8.4,.07,'#8f9692');for(let h=.4;h<7.8;h+=.75)B(e,ter(e,z)+h,z,.36,.05,.36,'#8f9692')}const Y=y+7.4;for(const o of[0,.75])for(const u of[-.2,.2])B((a+b)/2,Y+o,z+u,b-a,.08,.08,'#8f9692');for(let q=a+.6;q<b;q+=1.1)B(q,Y,z,.05,.8,.42,'#8f9692');for(const q of r){B(q,Y-1.3,z,.07,1.3,.07,'#7b807c');B(q,Y-1.3,z,1.5,.06,.06,'#7b807c')}}}}
}""")
S=S.replace("const terW=ter,","""const rG=new Map;for(const T of tracks)if(!T.met)for(let i=1;i<T.q.length;i++){const[a,b]=T.q[i-1],[c,d]=T.q[i],n=Math.ceil(hypot(c-a,d-b)/3)||1;for(let k=0;k<=n;k++){const x=lerp(a,c,k/n),z=lerp(b,d,k/n),q=floor(x/6)+','+floor(z/6);(rG.get(q)??rG.set(q,[]).get(q)).push(x,z)}}const PORTS=[],onRail=(x,z,r=4)=>{for(let u=-1;u<2;u++)for(let v=-1;v<2;v++){const q=rG.get((floor(x/6)+u)+','+(floor(z/6)+v));if(q)for(let k=0;k<q.length;k+=2)if(hypot(q[k]-x,q[k+1]-z)<r)return 1}return 0};
const terW=ter,""",1)
S+="""
{const hasP=new Set((base.plat??[]).map(q=>q[0]));for(const[k,c]of base.plat??[]){const o=[];for(let i=0;i<c.length;i+=2)o.push([c[i]/10,c[i+1]/10]);let mx=0,mz=0;for(const[x,z]of o){mx+=x/o.length;mz+=z/o.length}let a=0,b=0,d=0;for(const[x,z]of o){a+=(x-mx)**2;b+=(z-mz)**2;d+=(x-mx)*(z-mz)}let h=PI/2-.5*Math.atan2(2*d,a-b);if(cos(h)<0)h+=PI;stn(base.rst[k],mx,mz,h,o)}
 (base.rst??[]).forEach(([n,m,x,z],k)=>{if(hasP.has(k))return;let b=null,d=70;for(const T of tracks)if(!T.met)for(let i=1;i<T.q.length;i++){const e=hypot(T.q[i][0]-x,T.q[i][1]-z);if(e<d){d=e;b=[T,i]}}if(!b||abs(x)>HX-190||abs(z)>HZ-190)return;const[T,i]=b,A=T.q[max(0,i-3)],B=T.q[min(T.q.length-1,i+3)];let h=Math.atan2(B[0]-A[0],B[1]-A[1]);if(cos(h)<0)h+=PI;stn([n,m],T.q[i][0],T.q[i][1],h)})}
{const v=[];for(const T of tracks)if(!T.met)for(const h of[5.45,6.5])for(let i=1;i<T.q.length;i++){const p=T.p,a=i*3;v.push(p[a-3],p[a-2]+h,p[a-1],p[a],p[a+1]+h,p[a+2])}if(v.length){const g=new THREE.BufferGeometry;g.setAttribute('position',new THREE.Float32BufferAttribute(v,3));scene.add(new THREE.LineSegments(g,new THREE.LineBasicMaterial({color:'#2c2f31',transparent:true,opacity:.75})))}}
/* foot bridges and their stairs where the map has them: over tracks and over roads */
{const F=(base.fob??[]).map(([c,r])=>{const p=[];for(let i=0;i<c.length;i+=2)p.push([c[i]/10,c[i+1]/10]);return{p,r,y:max(...p.map(q=>ter(q[0],q[1])))+(r?6.6:5.9)}}),qT=new Quads,qC=new Quads,qR=new Quads,qF=new Quads,B=(x,y,z,a,b,c,k,ry=0)=>{mat(x,y,z,a,b,c,ry);kit.put(k)};
 for(let k=0,go=1;go&&k<12;k++){go=0;for(const a of F)for(const b of F)if(a!==b&&abs(a.y-b.y)>.01&&[a.p[0],a.p.at(-1)].some(u=>b.p.some(v=>hypot(u[0]-v[0],u[1]-v[1])<1.6))){a.y=b.y=max(a.y,b.y);go=1}}
 const strip=(p,w,f)=>{let s=0;for(let i=0;i<p.length-1;i++){const[a,b]=[p[i],p[i+1]],l=hypot(b[0]-a[0],b[1]-a[1]);if(l<.3)continue;const ux=(b[0]-a[0])/l,uz=(b[1]-a[1])/l;f(a,b,ux,uz,l,s,i);s+=l}};
 for(const o of F){const w=o.r?2.1:1.5,y=o.y;strip(o.p,w,(a,b,ux,uz,l,s)=>{const nx=-uz,nz=ux,e=.6,A=[a[0]-ux*e,a[1]-uz*e],C=[b[0]+ux*e,b[1]+uz*e],P=(q,o,h)=>[q[0]+nx*o,y+h,q[1]+nz*o],ry=Math.atan2(ux,uz);
   qT.add(P(A,w,0),P(C,w,0),P(C,-w,0),P(A,-w,0),0,l/2,w);B((A[0]+C[0])/2,y-.62,(A[1]+C[1])/2,w*2,.6,l+e*2,'#8d9296',ry);for(const f of[-1,1]){qR.add(P(A,w*f,0),P(C,w*f,0),P(C,w*f,1.3),P(A,w*f,1.3),0,1,l/1.4);qF.add(P(A,(w+.45)*f,2.75),P(C,(w+.45)*f,2.75),P(C,(w+.45)*f,3),P(A,(w+.45)*f,3),0,1,l)}
   qC.add(P(A,-w-.45,2.85),P(C,-w-.45,2.85),P(C,0,3.5),P(A,0,3.5),0,w/3,l/6);qC.add(P(A,0,3.5),P(C,0,3.5),P(C,w+.45,2.85),P(A,w+.45,2.85),0,w/3,l/6);
   for(let d=1;d<l;d+=4)for(const f of[-1,1]){const x=a[0]+ux*d+nx*w*f,z=a[1]+uz*d+nz*w*f;B(x,y,z,.09,2.85,.09,'#4f93b8',ry)}
   for(let d=min(2,l/2);d<l;d+=13){const x=a[0]+ux*d,z=a[1]+uz*d,g=ter(x,z);if(onRail(x,z,2.6)||(nearSeg(x,z,r=>r[2]<7)?.d??9)<.6)continue;for(const f of[-1,1])B(x+nx*(w-.3)*f,g-.6,z+nz*(w-.3)*f,.38,y-g,.38,'#4f93b8',ry)}})}
 const top=(x,z)=>{let b=null,m=12;for(const o of F)strip(o.p,0,(a,c,ux,uz,l)=>{const t=clamp((x-a[0])*ux+(z-a[1])*uz,0,l),d=hypot(a[0]+ux*t-x,a[1]+uz*t-z);if(d<m){m=d;b=o.y}});return b},pl=(x,z)=>{for(const[,c]of base.plat??[]){let q=false;for(let i=0,j=c.length-2;i<c.length;j=i,i+=2)if(c[i+1]>z*10!=c[j+1]>z*10&&x*10<(c[j]-c[i])*(z*10-c[i+1])/(c[j+1]-c[i+1])+c[i])q=!q;if(q)return 1.25}return.1};
 for(const c of base.stp??[]){const p=[];for(let i=0;i<c.length;i+=2)p.push([c[i]/10,c[i+1]/10]);const y0=top(...p[0]);if(y0==null)continue;const e=p.at(-1),y1=ter(e[0],e[1])+pl(e[0],e[1]);let L=0;for(let i=1;i<p.length;i++)L+=hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);const w=1.25;if(L<(y0-y1)*.9){const q=p.at(-2),l=hypot(e[0]-q[0],e[1]-q[1])||1,k=(y0-y1)*1.6-L;p.push([e[0]+(e[0]-q[0])/l*k,e[1]+(e[1]-q[1])/l*k]);L+=k}
  strip(p,w,(a,b,ux,uz,l,s)=>{const nx=-uz,nz=ux,ry=Math.atan2(ux,uz),H=d=>lerp(y0,y1,d/L),n=Math.ceil(l/.5);for(let k=0;k<n;k++){const d=(k+.5)*l/n;B(a[0]+ux*d,H(s+d)-.42,a[1]+uz*d,w*2,.36,l/n*1.04,'#8f8a80',ry)}for(const f of[-1,1]){const P=(q,d,h)=>[q[0]+nx*w*f,H(d)+h,q[1]+nz*w*f];qR.add(P(a,s,0),P(b,s+l,0),P(b,s+l,1.1),P(a,s,1.1),0,1,l/1.4)}
   const P=(q,d,o,h)=>[q[0]+nx*o,H(d)+h,q[1]+nz*o];qC.add(P(a,s,-w-.3,2.9),P(b,s+l,-w-.3,2.9),P(b,s+l,w+.3,2.9),P(a,s,w+.3,2.9),0,w/3,l/6);for(let d=1;d<l;d+=4)for(const f of[-1,1])B(a[0]+ux*d+nx*w*f,H(s+d)-.1,a[1]+uz*d+nz*w*f,.08,3,.08,'#4f93b8',ry)})}
 const D=THREE.DoubleSide;if(qT.p.length)qT.mesh(std({color:'#8f8d86',side:D}),true);if(qC.p.length)qC.mesh(std({side:D,metalness:.2,map:tex(128,128,(G,w,h)=>{speck(G,w,h,'#7d9fb4',['#7296ab','#8aaabd','#6b8ea3'],500,3);for(let x=0;x<w;x+=8){G.fillStyle='rgba(0,0,0,.16)';G.fillRect(x,0,3,h)}})}),true);if(qF.p.length)qF.mesh(std({color:'#3f7ea3',side:D}));
 if(qR.p.length)qR.mesh(std({side:D,alphaTest:.4,map:tex(128,128,(G,w,h)=>{G.clearRect(0,0,w,h);G.strokeStyle=G.fillStyle='#4a87ad';G.fillRect(0,0,w,9);G.fillRect(0,h-9,w,9);G.lineWidth=6;for(let x=0;x<w;x+=16)G.fillRect(x,0,5,h)})}))}"""
cut(a,b,S)
i=ln("IDX.unshift(['Malad railway station'");L[i]=L[i].replace(";IDX.unshift(['Malad railway station','Station',700,-16])",";for(const[n,,x,z]of base.rst??[])IDX.unshift([n+' railway station','Station',x,z])").replace("n+' metro station'","n+' metro'")
i=ln('const SUBC=(x,z)=>');L[i]=re.sub(r'const SUBC=\(x,z\)=>\{.*?\};','const SUBC=()=>1e9;',L[i],count=1) if L[i].count('};')else 'const SUBC=()=>1e9;'
i=ln('function cutOut(p,dt){');r(i,'function cutOut(p,dt){','function cutOut(p,dt){return;')
i=ln('const DONE=[[');L[i],n=re.subn(r'const DONE=\[\[.*?\]\],isDone=\(x,z,m=0\)=>.*?;return hypot\([^;]*\}\);','const isDone=()=>false,DONE=[];',L[i]);assert n==1
L[i],n=re.subn(r'for\(const\[x,z\]of\[\[1137,-187\].*?\]\]\)LAMPS\.push\(\[x,ter\(x,z\),z,x,z,1,0\]\);','',L[i]);assert n==1
i=ln('for(const[x,z,k]of[[1162,-297,5]');L[i]='for(const p of LAND.plants)TR.push(p);'
i=ln('for(let z=134;z<204;z+=9.4)');r(i,'for(let z=134;z<204;z+=9.4)TR.push([-6334,z*10,3]);','')
i=ln('LKD=r=>r.opp&&r[2]==1&&r.p[0]<0');r(i,'LKD=r=>r.opp&&r[2]==1&&r.p[0]<0','LKD=r=>false')
# 5. every other "inside this box of Malad" test is off
P=re.compile(r"(?<![\w.$])((?:t2\.|p\.|pc\.|h\.|r\.|s\.|q\.|P\.)?[xXzZ]|A\[[01]\]|q\[[01]\]|C\[[02]\]|q\[0\]\[0\]|p\[0\]|T\[2\]\[0\]|TR\[i\]\[[01]\])(>=?|<=?)-?\d{3,5}(?:\.\d+)?(?![\d.]|;)");n=0
for i,l in enumerate(L):
    m=P.findall(l)
    if m:
        if V:print(i+1,len(m),' ## '.join(l[max(0,q.start()-30):q.start()+50] for q in list(P.finditer(l))[:3]))
        L[i]=P.sub('false',l);n+=len(m)
t='\n'.join(L);print('box tests off',n)
for a in('Khandwala Road','Daftary Road','Datta Mandir Road','Malad Underpass'):t=t.replace(f"=='{a}'",f"=='~{a}'").replace(f"!='{a}'",f"!='~{a}'")
t=re.sub(r"r\.ix([!=]=)\d{4}",r"r.ix\1-1",t);t=re.sub(r"/\^Shivaji road/i\.test\(r\[4\]\)","false",t)
def g(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
g("{const h=PK.filter(p=>!(","{const h=PK.filter(p=>!onRail(p.x,p.z)&&!(")
LMF=open(os.path.dirname(os.path.abspath(__file__))+'/landmarks.js').read()
i=t.index("/* foot bridges and their stairs where");t=t[:i]+LMF+t[i:];g("const PBM=[];","const PBM=[...LMG];")
g("const MALL=new Set,LMK=new Set;","const MALL=new Set,LMK=new Set;{const Q={'0,-7':[[-1906,-865,-1850,-750]],'0,-4':[[-399,-1908,-364,-1880]]}[SQ.join(',')]??[];BL.forEach((b,i)=>{const c=b[5];let x=0,z=0;for(let k=0;k<c.length;k+=2){x+=c[k];z+=c[k+1]}x/=c.length*5;z/=c.length*5;if(Q.some(q=>x>q[0]&&z>q[1]&&x<q[2]&&z<q[3]))LMK.add(i)})}")
# autorickshaws stop at Mahim and Sion: south of there black and yellow taxis take their place
g("const vpick=t=>{let x=R();","const SOUTH=SQ[1]<=-5;if(SOUTH){VT[0].sh+=VT[1].sh;VT[1].sh=0;for(const q of VK[0])q[1]=q[0]=='taxi'?.42:q[1]*.62}const vpick=t=>{if(SOUTH&&t==1)return VM.taxi;let x=R();")
# the sea beyond the edge of the area; floating names of this area instead of Malad's
i=t.index("const LAB=[[");j=t.index("].map(([n,x,z,h])",i)+1
t=t[:i]+"const LAB=(base.rst??[]).map(q=>[q[0]+' station',q[2],q[3],16]).concat((base.lab??[]).map(q=>[q[0],q[1],q[2],24]))"+t[j:]
# 5b. looks by part of the city
import looks;t=looks.apply(t,g)
# 6. data of the square asked for in the address; shared pictures and models beside the page
g("async function load(f){","""const bar=n=>document.getElementById('prog').style.setProperty('--p',Math.min(100,n/SIZE*100)+'%'),PACK=await(async()=>{const r=await fetch('s/'+SQ.join('_')+'.json');if(!r.ok)throw Error('area '+SQ+' '+r.status);const rd=r.body.getReader(),ch=[];for(;;){const{done,value}=await rd.read();if(done)break;ch.push(value);got+=value.length;bar(got)}return JSON.parse(await new Blob(ch).text())})();async function load(f){if(PACK[f])return PACK[f];""")
g("i.src=f})","i.src=PACK[f]||f})");g("load('ground.jpg')","load(PACK['ground.jpg'])");g("fetch('boards.json').then(r=>r.ok?r.json():{p:0,b:[]}).catch(()=>({p:0,b:[]}))","PACK['boards.json']??{p:0,b:[]}")
t=t.replace("await fetch('survey.json').then(r=>r.ok?r.json():{}).catch(()=>({}))","PACK['survey.json']??{}");assert "'survey.json')" not in t
# 7. words, opening views, starting place
t=re.sub(r'<title>.*?</title>','<title>Mumbai in 3D</title>',t);t=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="claude:search" content="An interactive 3D model of Mumbai, in 27 areas from Colaba to Dahisar, built from open map data and satellite heights. Drive, ride or walk on the real streets with traffic, railway stations, day and night; driving past the edge opens the next area. Similar to a driving game or digital twin.">',t)
g('Malad could not start','Mumbai could not start');g('aria-label="Map of Malad"','aria-label="Map"')
i=t.index('const SHOTS=[');j=t.index(';\n',i);t=t[:i]+"""const HOME=(()=>{let b=null,m=1e9;for(const r of RD)if(r[2]>1&&r[2]<4&&!r[6]&&r.L>50){const k=(r.p.length/6|0)*3,d=hypot(r.p[k],r.p[k+2])*(r[2]==2?.6:1);if(d<m){m=d;b=[r.p[k],r.p[k+2],r.p[k+3]-r.p[k],r.p[k+5]-r.p[k+2]]}}return b??[0,0,1,0]})(),MAINR=RD.filter(r=>r[2]<4&&r[2]>0&&!r[6]&&r.L>90&&r[4]).sort((a,b)=>hypot(a.p[0],a.p[2])-hypot(b.p[0],b.p[2])),SHOTS=(MAINR.length?[0,.12,.3,.5,.7]:[]).map((q,i)=>{const r=MAINR[floor(q*(MAINR.length-1))],p=r.p,n=p.length-3,l=hypot(p[n]-p[0],p[n+2]-p[2])||1,ux=(p[n]-p[0])/l,uz=(p[n+2]-p[2])/l,h=[90,48,60,130,70][i];return[G3(p[0]-ux*170-uz*60,p[2]-uz*170+ux*60,h),G3(p[0]-ux*70-uz*30,p[2]-uz*70+ux*30,h*.8),v3(p[0]+ux*120,ter(p[0],p[2]),p[2]+uz*120),v3(p[0]+ux*260,ter(p[0],p[2]),p[2]+uz*260),16]});while(SHOTS.length<5)SHOTS.push([G3(HOME[0],HOME[1]+300,200),G3(HOME[0]+200,HOME[1]+100,160),v3(HOME[0],0,HOME[1]),v3(HOME[0],0,HOME[1]-100),18])"""+t[j:]
g("was=='tour'?v3(-640,0,560)","was=='tour'?v3(HOME[0],0,HOME[1])");g("mode=='tour'?v3(520,0,40)","mode=='tour'?v3(HOME[0],0,HOME[1])")
W2=O+'build/';os.makedirs(W2,exist_ok=True);open(W2+'app.html','w').write(t)
b=open(W+'build.py').read();M=os.path.abspath(W+'..')+'/'
b=re.sub(r"open\('[^']*?/app\.html'\)",f"open('{W2}app.html')",b);b=b.replace("open(O+'index.html','w')",f"open('{O}city.html','w')")
open(W2+'build.py','w').write(b);p=subprocess.run([sys.executable,W2+'build.py'],capture_output=True,text=True);print(p.stdout,p.stderr[-600:])
# 8. tracks on viaducts and banks, open flyover ramps, lamp posts, then light and sky choices
import tracks,look,subway,traffic;s=look.apply(traffic.apply(subway.apply(tracks.apply(open(O+'city.html').read()))));# no guessed name boards on the hand-made landmarks
a="for(const q of XTR.names)if(q[7]!='shop'){const a=q[3]/100";assert s.count(a)==1;s=s.replace(a,"for(const q of XTR.names)if(q[7]!='shop'&&!LMK.has(q[5])){const a=q[3]/100")
# landmark parts "quads": flat four-cornered panels (folded plates, shells, cloth). Their own field, so that a page opened before this change passes over them
a=" for(const[X,Z,A,u,y,v,w,h,bg,fg,tx]of D.signs)";assert s.count(a)==1;s=s.replace(a,""" if(D.quads?.length){const P=[],K=[];for(const[X,Z,A,L]of D.quads){const c=cos(A),s=sin(A),Y=ter(X,Z);for(let i=0;i<L.length;i+=13){const k=C[L[i+12]];for(const j of[0,1,2,0,2,3]){const a=i+j*3;P.push(X+L[a]*c+L[a+2]*s,Y+L[a+1],Z-L[a]*s+L[a+2]*c);K.push(k.r,k.g,k.b)}}}
  const g=new THREE.BufferGeometry;g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('color',new THREE.Float32BufferAttribute(K,3));g.computeVertexNormals();const o=new THREE.Mesh(g,LV.qm??=std({roughness:.85,side:THREE.DoubleSide,vertexColors:true}));o.castShadow=o.receiveShadow=true;o.userData.own=1;scene.add(o);LV.o.push(o)}
"""+a)
open(O+'city.html','w').write(s)
# 9. a strip of the neighbours in full detail round every area
import wide,recipe;s=recipe.apply(wide.apply(open(O+'city.html').read()));open(O+'city.html','w').write(s)
s=open(O+'city.html').read();open(W2+'chk.mjs','w').write(s[s.index('<script type="module">')+22:s.rindex('</script>')]);print(subprocess.run(['node','--check',W2+'chk.mjs'],capture_output=True,text=True).stderr[:900] or 'syntax ok')
