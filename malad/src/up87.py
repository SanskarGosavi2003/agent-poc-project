# up87: roads matched to street views. match.json (made by match.py from match/*.json) gives building heights, types, colours, shop bays, real boards and extra objects; format in match.py
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("LAND,XTR]=await","LAND,XTR,MT]=await");r("'extra.json'].map(load));","'extra.json','match.json'].map(load));")
r("const ONR={n:0};RD.forEach(","""for(const q of MT.n??[])BL.push(q);for(const k in MT.b){const q=MT.b[k],b=BL[k];if(!b)continue;if(q.t!=null)b[0]=q.t;if(q.h)b[1]=Math.round(q.h*10);if(q.c||q.f!=null)b[7]=[q.c??b[7]?.[0]??0,q.f??b[7]?.[1]??0,q.c2??b[7]?.[2]];if(q.k)b[6]=q.k;if(q.a)b.mac=q.a}
{const S=MT.b,cut=MT.x.filter(q=>q[0]=='clear');if(cut.length){const K=TR.filter(q=>!cut.some(c=>(q[0]/10-c[1])**2+(q[1]/10-c[2])**2<c[3]*c[3]));TR.length=0;for(const q of K)TR.push(q)}for(const q of MT.x)if(q[0]=='tree')TR.push([Math.round(q[1]*10),Math.round(q[2]*10),q[3]])
 for(const s of MT.s){const c=BL[s[0]][5],n=c.length/2,i=s[1],j=(i+1)%n,x=c[2*i]/10,z=c[2*i+1]/10,dx=c[2*j]/10-x,dz=c[2*j+1]/10-z,l=Math.hypot(dx,dz)||1,u=(s[2]+s[3])/2;s.p=[x+dx/l*u,z+dz/l*u,Math.atan2(-dz/l,dx/l),s[3]-s[2]];(BL[s[0]].mb??=[]).push([i,s[2],s[3],s[4],s[5]])}for(const q of MT.x)if(q[0]=='awn')(BL[q[1]].mb??=[]).push([q[2],q[3],q[4],q[5]-.3,q[5]+.1])
 const hit=(x,z,w)=>MT.s.some(s=>Math.hypot(s.p[0]-x,s.p[1]-z)<(s.p[3]+w)*.5);XTR.names=XTR.names.filter(q=>!hit(q[1]/10,q[2]/10,q[4]/10));for(const p of PLC)if(p[4]&&hit(p[4][0]/10,p[4][1]/10,p[4][3]/10))p[4]=0;
 const own=new Set(MT.x.filter(q=>q[0]=='nowall').map(q=>q[1]));if(own.size)XTR.walls=XTR.walls.filter(([,c])=>!MT.x.some(q=>q[0]=='nowall'&&Math.hypot((c[0]+c[2])/20-q[1],(c[1]+c[3])/20-q[2])<q[3]));XTR.gates=XTR.gates.filter(c=>!MT.x.some(q=>q[0]=='nowall'&&Math.hypot(c[0]/10-q[1],c[1]/10-q[2])<q[3]))}
const ONR={n:0};RD.forEach(""")
# boards
r("/* shop boards drawn from the listed name:","for(const s of MT.s){const b=BL[s[0]],[x,z,a,w]=s.p;SGN.push({n:'',x,z,a,w,y:b[2]/10-.1,up:0,k:6,ly:s[4],hh:s[5]-s[4],of:(s[8]??.62)+.02,m:s,h:1,s:-1})}\n/* shop boards drawn from the listed name:")
r("of=s.ly!=null?.6:s.up?.62:.7,","of=s.of??(s.ly!=null?.6:s.up?.62:.7),")
r("function signBoard(g,X,Y,W,H,s){{","""function matchBoard(g,X,Y,W,H,s){const[, , , , , ,bg,L]=s.m,w=s.w,h=s.hh;g.save();g.beginPath();g.rect(X,Y,W,H);g.clip();g.translate(X,Y);g.scale(W/w,H/h);if(Array.isArray(bg)){const G=g.createLinearGradient(0,0,0,h);G.addColorStop(0,bg[0]);G.addColorStop(1,bg[1]);g.fillStyle=G}else g.fillStyle=bg;g.fillRect(0,0,w,h);g.textAlign='center';g.textBaseline='middle';
 for(const q of L){if(q[0]=='#'){g.fillStyle=q[5];g.fillRect(q[1]*w,q[2]*h,(q[3]-q[1])*w,(q[4]-q[2])*h);continue}if(q[0]=='o'){g.fillStyle=q[4];g.beginPath();g.arc(q[1]*w,q[2]*h,q[3]*h,0,7);g.fill();continue}
  const[tx,cx,cy,z,c,F='',mw=.94]=q,ff=F.includes('s')?'Georgia,"Noto Serif Devanagari","Mukta",serif':F.includes('a')?'Arial,"Mukta",sans-serif':F.includes('i')?'"Snell Roundhand","Brush Script MT",cursive':F.includes('d')?'"Mukta","Noto Sans Devanagari",sans-serif':'"Hanken Grotesk","Mukta",Arial,sans-serif',rot=F.includes('r'),S=rot?z*w:z*h;g.save();g.translate(cx*w,cy*h);if(rot)g.rotate(-Math.PI/2);g.scale(S/60,S/60);g.font=(F.includes('l')?'500 ':'800 ')+(F.includes('t')?'italic ':'')+'60px '+ff;const m=g.measureText(tx).width*S/60,lim=(rot?h:w)*mw;if(m>lim)g.scale(lim/m,1);g.fillStyle=c;g.fillText(tx,0,0);g.restore()}
 g.fillStyle='rgba(120,114,104,.17)';g.fillRect(0,0,w,h);g.restore();g.strokeStyle='rgba(40,34,28,.5)';g.lineWidth=2;g.strokeRect(X+1,Y+1,W-2,H-2)}
function signBoard(g,X,Y,W,H,s){if(s.m)return matchBoard(g,X,Y,W,H,s);{""")
# fascia behind each board, extra objects
r(" for(const q of XTR.names)if(q[7]!='shop'){const a=q[3]/100,",""" const ceil_=Math.ceil;for(const s of MT.s){const[x,z,a,w]=s.p,o=s[8]??.62,y=BL[s[0]][2]/10-.1+s[4],h=s[5]-s[4];inP(wallP,x+sin(a)*o/2,z+cos(a)*o/2,'#77726a',y-.03,w+.06,h+.06,o,a);BL[s[0]].nm=1}
 for(const q of MT.x){const k=q[0],x=q[1],z=q[2];if(k=='box'||k=='solid'){const[, , ,y,w,h,d,a,c]=q,A=a*PI/180;inP(wallP,x,z,c,ter(x,z)+y,w,h,d,A);if(k=='solid'){const ux=cos(A)*w/2,uz=-sin(A)*w/2,e=[x-ux,z-uz,x+ux,z+uz];for(let i=floor((min(e[0],e[2])-3)/RC);i<=floor((max(e[0],e[2])+3)/RC);i++)for(let j=floor((min(e[1],e[3])-3)/RC);j<=floor((max(e[1],e[3])+3)/RC);j++){const K=i+','+j;(wg.get(K)??wg.set(K,[]).get(K)).push(e)}}}
  else if(k=='awn'){const[,bi,e,l,R_,y,o,c,ty]=q,co=BL[bi][5],n=co.length/2,j=(e+1)%n,X=co[2*e]/10,Z=co[2*e+1]/10,L=hypot(co[2*j]/10-X,co[2*j+1]/10-Z)||1,dx=(co[2*j]/10-X)/L,dz=(co[2*j+1]/10-Z)/L,nx=-dz,nz=dx,g=BL[bi][2]/10-.1,dr=o*(ty=='flat'?.06:.34),sl=hypot(o,dr),m=ty=='tin'?max(1,Math.round((R_-l)/.22)):1,w=(R_-l)/m,P=(u,v,h)=>[X+dx*u+nx*v,g+h,Z+dz*u+nz*v];
   const lay=(p,ux,uy,uz,sx,sy,sz,c)=>{const vx=nx*o/sl,vy=-dr/sl,vz=nz*o/sl,tx=dx,tz=dz,wx=vy*tz-0*vz,wy=vz*tx-vx*tz,wz=0*vx-vy*tx,sg=wy<0?-1:1;M.set(tx*sx,wx*sg*sy,vx*sz,p[0],0,wy*sg*sy,vy*sz,p[1],tz*sx,wz*sg*sy,vz*sz,p[2],0,0,0,1);const K=floor(p[0]/900)+','+floor(p[2]/900);(wallP.get(K)??wallP.set(K,new Pool).get(K)).put(c)};
   const dk='#'+new THREE.Color(c).multiplyScalar(.72).getHexString();for(let i=0;i<m;i++)lay(P(l+w*(i+.5),o/2,y-dr/2+(i%2?.03:0)),0,0,0,w,.03,sl,ty=='tin'&&i%2?dk:c);if(ty=='cloth')inP(wallP,...(([a,,b])=>[a,b])(P((l+R_)/2,o,0)),c,g+y-dr-.2,R_-l,.22,.02,Math.atan2(nx,nz));
   for(let u=l+.1;u<R_;u+=max(1.6,(R_-l-.2)/ceil_((R_-l)/3))){const a=P(u,.05,y-.55),b=P(u,o*.92,y-dr*.92-.04);const mx=(a[0]+b[0])/2,mz=(a[2]+b[2])/2;inP(wallP,mx,mz,'#4d4f50',(a[1]+b[1])/2,.03,.03,hypot(b[0]-a[0],b[2]-a[2]),Math.atan2(nx,nz))}}
  else if(k=='wall')seg(x,z,q[3],q[4],0,q[5]);else if(k=='low')seg(x,z,q[3],q[4],1,q[5]);
  else if(k=='spire'||k=='dome'){const[, , ,y,w,h,c,a=0]=q,g=ter(x,z)+y,n=k=='dome'?9:12;for(let i=0;i<n;i++){const u=i/n,f=k=='dome'?Math.sqrt(1-u*u):(1-u)**.75;for(const o of k=='dome'?[0,PI/6,PI/3]:[0])inP(wallP,x,z,c,g+h*u,w*f*(o||k!='dome'?1:1)*(k=='dome'?.86:1),h/n*1.04,w*f*(k=='dome'?.86:1),a*PI/180+o)}inP(wallP,x,z,'#d9a441',g+h,.14,.7,.14,0);if(k=='spire'){inP(wallP,x,z,'#8a7a5a',g+h+.6,.05,1.4,.05,0);inP(wallP,x+.35,z,'#e0762c',g+h+1.45,.7,.42,.03,0)}}
  else if(k=='gate'){const[, , ,a,w,h,c,ir]=q,A=a*PI/180,tx=cos(A),tz=-sin(A);for(const o of[-1,1]){const X=x+tx*(w/2+.3)*o,Z=z+tz*(w/2+.3)*o,y=ter(X,Z);inP(wallP,X,Z,c,y-.3,.6,h+.3,.6,A);inP(wallP,X,Z,'#d9d0bf',y+h,.74,.1,.74,A)}if(ir)for(const o of[-1,1]){const X=x+tx*(w/2-.1)*o,Z=z+tz*(w/2-.1)*o,l=min(2.2,w/2),y=ter(X,Z);for(const v of[.18,1.05,1.95])inP(wallP,X-sin(A)*l/2,Z-cos(A)*l/2,ir,y+v,.05,.06,l,A);for(let i=0;i<=10;i++)inP(wallP,X-sin(A)*l*i/10,Z-cos(A)*l*i/10,ir,y+.15,.03,1.95,.03,A)}}}
 for(const q of XTR.names)if(q[7]!='shop'){const a=q[3]/100,""")
# accent colour chosen for a building
r("const a=c==9?ACC[Math.floor(fr1(b.sd/255*131.7)*8)]:AWC[c-2];","const a=c==9?(b.mac?b.mc??=new THREE.Color(b.mac):ACC[Math.floor(fr1(b.sd/255*131.7)*8)]):AWC[c-2];")
# no balcony, cage, cooler or guessed awning in front of a real board
r("low=f==0;\n","low=f==0,mk=b.mb!=null&&b.mb.some(m=>m[0]==i&&m[1]<cw*(a+1)-.15&&m[2]>cw*a+.15&&m[3]<(f+1)*fh+(low?.3:0)&&m[4]>f*fh-.1);\n")
r("bal=col>.62&&s==1&&!low;","bal=col>.62&&s==1&&!low&&!mk;")
r("if(kn<7&&h2>.6&&road>1.6)q('awn'","if(kn<7&&h2>.6&&road>1.6&&!mk)q('awn'");r("if(free&&b.un.has(i*200+a))q('board'","if(free&&!mk&&b.un.has(i*200+a))q('board'")
r("if(h>.7&&!low)q('ac')","if(h>.7&&!low&&!mk)q('ac')");r("if(h>.42&&h<.47&&!b.nm)q('wtarp'","if(h>.42&&h<.47&&!b.nm&&!mk)q('wtarp'")
r("if(low)continue;if(c<1)q('tbal'","if(low||mk)continue;if(c<1)q('tbal'")
r("if(!k||X>1131&&X<1204&&Z>-410&&Z<-300||isDone(X,Z))continue;","if(!k||X>1131&&X<1204&&Z>-410&&Z<-300||isDone(X,Z)||CLR.some(c=>hypot(c[1]-X,c[2]-Z)<c[3]))continue;")
r("const ONR={n:0};","const CLR=MT.x.filter(q=>q[0]=='clear'||q[0]=='nowall');const ONR={n:0};")
open(f,'w').write(t)
