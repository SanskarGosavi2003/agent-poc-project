# main roads as the street photos show them: parked autos, tempos and bikes at the kerb, pale dusty tarmac, iron railings, big trees
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# kerb lane for parking on divided main roads; traffic uses the lanes beside it
r("const f=mk(a,b,0);if(!one)","const f=mk(a,b,0);if(KBL(r)){const m=2.25,w=r.w-m;f.ln=[[],[]];f.of=[0,1].map(i=>m/2+(i-.5)*w/2.3)}if(!one)")
r("const CARC=[","const KBL=r=>(r[2]==1||r[2]==2)&&r[3]&&!r[6]&&r.w>7.9&&!LKD(r)&&r[4]!='Link Road'&&r[4]!='Western Express Highway';const CARC=[")
r("const PK=[];for(const r of RD)if(","""const PK=[];{let gap=0;for(const r of RD)if(KBL(r)){const e0=nodes[r[0]].cnt>2?nodes[r[0]].w/2+5:0,e1=nodes[r[1]].cnt>2?nodes[r[1]].w/2+7:0;for(let d=e0+gap;d<r.L-e1;){const t=R(),k=t<.4?1:t<.62?0:t<.76?4:2,L=[4.6,3.2,1.05,0,5.4][k],m=k==2?3+R()*6|0:1;if(R()<.24){d+=rr(3,11);continue}for(let j=0;j<m&&d+L<r.L-e1;j++,d+=k==2?rr(.7,.95):L+rr(.5,1.6)){eAt({r,rev:0},d+L/2,t1);const w=r.w/2-(k==2?1.05:k==4?1.2:.98);PK.push({r,kb:1,x:t1.x+t1.dz*w,z:t1.z-t1.dx*w,k,a:Math.atan2(t1.dx,t1.dz)+(k==2?PI/2*.82+rr(-.08,.08):rr(-.05,.05)),c:new THREE.Color(k==1?'#fff':k==4?pick(['#d8d2c2','#a5432c','#c9a33a','#4a6d8c','#e8e6e0']):pick(k==2?['#1d1f22','#8c2323','#2b4a7a','#62676b','#b9bbb8']:CARC)).toArray()})}}gap=rr(0,2)}}for(const r of RD)if(""")
r("const h=PK.filter(p=>p.y||","const h=PK.filter(p=>p.kb||p.y||")
r("const ok=p=>{const sx=","const ok=p=>{if(p.kb)return!inside(p.x,p.z);const sx=")
# tarmac: only Link Road and the highway are fresh black
r("const qMaj=new Quads,","const qMaj=new Quads,qMaB=new Quads,DARK=r=>r[2]==0||r[4]=='Link Road',")
r("ribbon(k<4?qMaj:","ribbon(k<4?DARK(r)?qMaj:qMaB:")
i=s.index("qMaj.mesh(");j=s.index(";",i);L=s[i:j]
assert "castShadow=true" in L,L
B="RO('.22','1.')";W="qMaB.mesh(scanMat(rm(majT,4),"+B+".replace('*.35*.22','*.38').replace('.2,.18,.15','.27,.235,.19'))).castShadow=true"
r(L+";",L+";"+W+";")
r("const qJn=new Quads;","const qJn=new Quads,qJb=new Quads,JD=(x,z)=>nearSeg(x,z,q=>DARK(q)&&!q[6])?.d<12;")
r("const r=N.w/2*1.3+.6,m=14;","const r=N.w/2*1.3+.6,m=14,qj=JD(N.x,N.z)?qJn:qJb;");r("if(P[0]&&P[1])qJn.add(","if(P[0]&&P[1])qj.add(")
r("if(ga>.2&&gb>.2)qJn.add(","if(ga>.2&&gb>.2)(DARK(r)?qJn:qJb).add(")
r("ribbon(qJn,r.p,r.w/2+.25","ribbon(DARK(r)?qJn:qJb,r.p,r.w/2+.25")
i=s.index("for(let i=0;i<qJn.u.length;i++)qJn.u[i]=.5;qJn.mesh(");j=s.index(";\n",i);L=s[i:j+1]
r(L,L+L.replace("qJn","qJb").replace("RO('1.','.6')",B))
# iron railing between footpath and road, in runs
r("const XN=new Map,qGap=new Quads;","""{const qR=new Quads,rt=tex(256,128,(g,w,h)=>{g.clearRect(0,0,w,h);g.fillStyle='#17191c';g.fillRect(0,8,w,7);g.fillRect(0,34,w,5);g.fillRect(0,104,w,6);for(let x=0;x<w;x+=16)g.fillRect(x+6,10,4,98);g.fillRect(0,0,9,h);g.strokeStyle='#17191c';g.lineWidth=3;for(let x=24;x<w;x+=32){g.beginPath();g.arc(x,24,8,0,7);g.stroke()}});let run=0,on=false;
for(const r of RD){if(!KBL0(r))continue;const p=r.p,n=p.length/3,c0=nodes[r[0]].cnt>2?nodes[r[0]].w/2+4:0,c1=r.L-(nodes[r[1]].cnt>2?nodes[r[1]].w/2+4:0);for(let d=c0;d<c1-1.9;d+=2){if((run-=2)<0){on=!on;run=on?rr(14,46):rr(8,26)}if(!on)continue;const at=d=>{let i=0;while(i<n-2&&r.sl[i+1]<d)i++;const t=(d-r.sl[i])/(r.sl[i+1]-r.sl[i]||1),dx=p[i*3+3]-p[i*3],dz=p[i*3+5]-p[i*3+2],l=hypot(dx,dz)||1,o=r.w/2+.42,x=lerp(p[i*3],p[i*3+3],t)+dz/l*o,z=lerp(p[i*3+2],p[i*3+5],t)-dx/l*o;return[x,ter(x,z),z]},A=at(d),B=at(d+2);if(inside(A[0],A[2])||nearSeg(A[0],A[2],q=>q!==r&&q[2]<7)?.d<.6)continue;qR.add([A[0],A[1]+.45,A[2]],[B[0],B[1]+.45,B[2]],[B[0],B[1]+1.45,B[2]],[A[0],A[1]+1.45,A[2]],0,1,1)}}
if(qR.p.length)qR.mesh(std({map:rt,alphaTest:.45,side:THREE.DoubleSide,roughness:.6}))}
const XN=new Map,qGap=new Quads;""")
r("const qJn=new Quads,qJb","const KBL0=r=>(r[2]==1||r[2]==2)&&r[3]&&!r[6]&&r.kerb&&!LKD(r)&&r[4]!='Link Road';const qJn=new Quads,qJb")
# trees: close and large along these roads
r("d<r.L-9;d+=rr(10,24)){if(R()<.42)continue;","d<r.L-9;d+=KBL0(r)?rr(7,15):rr(10,24)){if(R()<(KBL0(r)?.18:.42))continue;")
r("TR.push([X*10,Z*10,R()<.12?3:5])","TR.push([X*10,Z*10,KBL0(r)?R()<.45?2:5:R()<.12?3:5])")
r("for(const sd of r[3]?[1]:[1,-1])for(let d=rr(9,20);","for(const sd of r[3]?[1]:[1,-1])for(let d=KBL0(r)?rr(2,9):rr(9,20);")
# late afternoon: warm and open instead of dark
r("[17,1,.85,3.7,'#ffc083','#cfc0ab',1.05]","[17,1,1.1,4.4,'#ffbe80','#dcc6a6',1.32]");r("[18,2,.55,1.5,'#ff8a48','#c49a82',1.2]","[18,2,.75,2.1,'#ff9450','#d3a688',1.45]")
open('app.html','w').write(s)
s=open('app.html').read()
r("window.__city={FM,","window.__city={PK,RD,HEDGE,r_op:(...a)=>r_op(...a),FM,")
open('app.html','w').write(s)
