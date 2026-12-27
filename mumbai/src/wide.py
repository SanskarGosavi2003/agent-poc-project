"""wide.py: the page side of margin.py. HX, HZ: how far this area is loaded (its own ground and a strip of the neighbours); PX, PZ: half the spacing of the areas, where one ends and the next begins. The change to the next area comes just past the border, inside the strip both have."""
import re,os
from margin import PX,PZ,HX,HZ
def apply(t):
    def g(a,b,n=1):
        nonlocal t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
    g("const [HX,HZ]=base.half,",f"const PX={PX},PZ={PZ},[HX,HZ]=base.half,")
    # places of other areas, in spacings
    L=t.split('\n')
    for i,l in enumerate(L):
        if '2*HX' in l and any(q in l for q in('const BCH=','Rajiv Gandhi Sea Link|Atal Setu','const sqAhead=','const ox=SQ[0]*2*HX',"'Station',x-ox+c*2*HX",'const ox=(c-SQ[0])*2*HX','const x=(c-SQ[0])*2*HX','const h=[n,y,x+(c-SQ[0])*2*HX','const x=X((c-SQ[0])*2*HX)','a-ci*2*HX',"'Area of Mumbai',(c-SQ[0])*2*HX",'x:pc.x-o[0]*2*HX')):L[i]=l.replace('2*HX','2*PX').replace('2*HZ','2*PZ')
    t='\n'.join(L)
    for a,b in(("box:[ox-HX,oz-HZ,ox+HX,oz+HZ]","box:[ox-PX,oz-PZ,ox+PX,oz+PZ]"),("b:[ox-HX,oz-HZ,ox+HX,oz+HZ]","b:[ox-PX,oz-PZ,ox+PX,oz+PZ]"),("if(x+HX<x0||x-HX>x1||z+HZ<z0||z-HZ>z1)continue","if(x+PX<x0||x-PX>x1||z+PZ<z0||z-PZ>z1)continue"),
        ("(b-a+1)*HX*2","(b-a+1)*PX*2"),("(d-c+1)*HZ*2","(d-c+1)*PZ*2"),("(a*2-1)*HX,(b*2+1)*HX","(a*2-1)*PX,(b*2+1)*PX"),("(c*2-1)*HZ,(d*2+1)*HZ","(c*2-1)*PZ,(d*2+1)*PZ"),("Math.round(a/2/HX),ri=Math.round(b/2/HZ)","Math.round(a/2/PX),ri=Math.round(b/2/PZ)")):g(a,b)
    left=[l[max(0,m.start()-50):m.start()+20] for l in t.split('\n') for m in re.finditer(r'2\*HX|/2/HX|HX\*2',l)];assert len(left)==5,left       # sea picture, ground picture, small map
    # pictures laid over the ground
    t=t.replace('vec2(3866.,2056.)',f'vec2({HX}.,{HZ}.)').replace('vec2(7732.,4112.)',f'vec2({2*HX}.,{2*HZ}.)');cw,ch=4608,round(4608*HZ/HX)
    g("k=4096/7732;c.width=4096;c.height=2178;",f"k={cw}/{2*HX};c.width={cw};c.height={ch};");g("fillRect(0,0,4096,2178)",f"fillRect(0,0,{cw},{ch})");g("((x+3866)*k,(z+2056)*k)",f"((x+{HX})*k,(z+{HZ})*k)");g("getImageData(0,0,4096,2178).data,o=new Uint8Array(4096*2178)",f"getImageData(0,0,{cw},{ch}).data,o=new Uint8Array({cw}*{ch})");g("DataTexture(o,4096,2178,",f"DataTexture(o,{cw},{ch},")
    g("LGW=3093,LGH=1645,",f"LGW={int(2*HX/2.5)+1},LGH={int(2*HZ/2.5)+1},");g("(x+3866)/LGS-.5,cj=(z+2056)/LGS",f"(x+{HX})/LGS-.5,cj=(z+{HZ})/LGS")
    # the next area is fetched by the distance to the border and taken 20 m past it, at the very spot where the car is
    g("[[pc.x,pc.vx,HX,1],[pc.z,pc.vz,HZ,0]]","[[pc.x,pc.vx,PX,1],[pc.z,pc.vz,PZ,0]]");g("[[pc.x,HX,1],[pc.z,HZ,0]]","[[pc.x,PX,1],[pc.z,PZ,0]]");g("-HX+30,HX-30","-PX+30,PX-30");g("-HZ+30,HZ-30","-PZ+30,PZ-30")
    g("function edge(){const a=pc.x>HX-9?1:pc.x<9-HX?-1:0,b=pc.z>HZ-9?1:pc.z<9-HZ?-1:0;","function edge(){const a=pc.x>PX+20?1:pc.x<-PX-20?-1:0,b=pc.z>PZ+20?1:pc.z<-PZ-20?-1:0;")
    g("{say('The next area is not built yet');return}const k=26/max(.35,abs(o[0]?sin(pc.h):cos(pc.h)))*Math.sign(pc.v||1);","{if(o[0])pc.x=o[0]*(PX+20);else pc.z=o[1]*(PZ+20);say('The next area is not built yet');return}const k=0;")
    g("st:{x:pc.x-","st:{at:Date.now(),vx:pc.vx,vz:pc.vz,x:pc.x-")
    # while the other page was called the car drove on
    g("const place99=s=>{","const place99=s=>{if(s.at){const t=clamp((Date.now()-s.at)/1000+.09,0,1.2);s.x+=s.vx*t;s.z+=s.vz*t}")
    # whatever is thrown for a house, a tree, a street or a wall is thrown by its place on the city map, so that both areas come to the same
    g("const rr=(a,b)=>a+(b-a)*R(),","const RS=(x,z)=>{seed=Math.imul(Math.round((x+SQ[0]*7732)*10),73856093)^Math.imul(Math.round((z-SQ[1]*4112)*10),19349663)};const rr=(a,b)=>a+(b-a)*R(),")
    g("b.c=[x*.2/c.length,z*.2/c.length];return}const","b.c=[x*.2/c.length,z*.2/c.length];return}RS(b[5][0]/10,b[5][1]/10);const")
    P="RS(r.p[0],r.p[2]);";E="RS(e.p[0],e.p[2]);"
    g("if(k<5&&L>14&&!r.sub&&r.ix!=-1){","if(k<5&&L>14&&!r.sub&&r.ix!=-1){"+P);g("for(const r of RD){if(!KBL0(r))continue;const p=r.p,n=p.length/3,c0=","for(const r of RD){if(!KBL0(r))continue;"+P+"run=0;on=false;const p=r.p,n=p.length/3,c0=")
    g("for(const r of RD){if(!r.kerb||r[2]>3||LKD(r)||r.L<20)continue;","for(const r of RD){if(!r.kerb||r[2]>3||LKD(r)||r.L<20)continue;"+P)
    g("e[4]=='Western Express Highway'||e.L<9)continue;","e[4]=='Western Express Highway'||e.L<9)continue;"+E)
    g("for(const[k,c]of SITE.walls){const col","for(const[k,c,C]of SITE.walls){RS(c[0]/10,c[1]/10);const col");g("c[i+3]/10,k,col)","c[i+3]/10,k,C??col)");g("for(const[x,z]of SITE.gates){const s=nearSeg(x,z);","for(const[x,z]of SITE.gates){RS(x,z);const s=nearSeg(x,z);")
    g("for(const[x,z,m]of T[k]){const y=ter(x,z),t=R();","for(const[x,z,m]of T[k]){RS(x,z);const y=ter(x,z),t=R();")
    g("for(const b of BL){const s=b[0];if(s==0||s==4||s==6||R()<.4)continue;","for(const b of BL){const s=b[0];if(s==0||s==4||s==6)continue;if(b[5]?.length)RS(b[5][0]/10,b[5][1]/10+7);if(R()<.4)continue;")
    g("for(const r of RD)for(const[a,b]of r.sh??[])for(let d=a+rr(0,4);d<b;d+=rr(5.4,9)){if(R()<.35)continue;","for(const r of RD)for(const[a,b]of r.sh??[])for(let d=(RS(r.p[0]+a,r.p[2]+3),a+rr(0,4));d<b;d+=rr(5.4,9)){if(R()<.35)continue;")
    g("for(const p of PK){p.V=p.vk?","for(const p of PK){RS(p.x,p.z);p.V=p.vk?")
    # the same for all that is worked out from a position: the position in the city, not in the area; and a number for each house and street that is the same everywhere
    g("const RS=(x,z)=>{","const WX=SQ[0]*7732,WZ=-SQ[1]*4112,GI=(x,z)=>abs(Math.imul(Math.round((x+WX)*10),73856093)^Math.imul(Math.round((z+WZ)*10),19349663))%99991,RS=(x,z)=>{")
    for q in("x*3.17+z*7.31","x*1.3+z*2.9","cx*1.7+cz*.9","cx+cz*3.3","cx*5.1+cz","x*3.1+z","gx+gz*3","X*12.9898+Z*78.233","X*39.34+Z*11.13","X*7.1+Z*3.7","X+Z*5.3"):
        m=re.fullmatch(r"([a-zA-Z]+)(\*[\d.]+)?\+([a-zA-Z]+)(\*[\d.]+)?",q);g(f"h01({q})",f"h01(({m[1]}+WX){m[2] or ''}+({m[3]}+WZ){m[4] or ''})")
    g("h01(c[0]*.7+c[1])","h01((c[0]+WX*10)*.7+c[1]+WZ*10)");g("%9973:ri)*1.7","%9973:GI(r.p[0],r.p[2]))*1.7");g("floor(X/220)*3.1+floor(Z/220)*7.7","floor((X+WX)/220)*3.1+floor((Z+WZ)/220)*7.7");g("h01(ri*3.7+","h01(GI(r.p[0],r.p[2])*3.7+")
    g("(bi*7919%100)","(GI(cx,cz)*7919%100)",2);g("(bi*31%97)","(GI(cx,cz)*31%97)");g("(bi*53%89)","(GI(cx,cz)*53%89)")
    # as many vehicles and people to the kilometre as before
    g("NV=2600,","NV=3500,");g("NP=1700,","NP=2250,")
    # locked in a jam for longer than a whole turn of the signals (34 s): out of the player's sight the vehicle goes to another street
    g("c.q>(c.nx?70:c.x==null||hypot(c.x-camera.position.x,c.z-camera.position.z)>130?5:150))mv.push([A,c])","(c.w>35||c.q>5&&!c.nx)&&(c.x==null||hypot(c.x-camera.position.x,c.z-camera.position.z)>130)||c.q>(c.nx?70:150)){c.off=c.w>35&&c.s<e.L||c.q>70;mv.push([A,c])}")
    g("if(c.v<.5)wait++;else moving++;","if(c.v<.5)wait++;else moving++;if(c.we!==e||abs(c.s-c.ws)>3){c.we=e;c.ws=c.s;c.w=0}else c.w+=dt;")   # c.w: seconds without getting 3 m further; c.q starts again with every little creep
    g("if(c.q>70||!c.nx){c.q=0;","if(c.off||!c.nx){c.q=0;c.off=false;c.w=0;")
    # a ring of short lanes in which everybody waits for the next one: whoever has waited 9 s for a tail that waits as long squeezes in
    g("o=T[T.length-1];if(o){const g=d+o.s","o=T[T.length-1];if(o&&!(c.w>9&&o.w>9)){const g=d+o.s")
    # a bus or truck where only small lanes go on takes one of them, instead of standing in the way for ever
    g("O=nodes[e.b].out.filter(x=>x!==e.op&&(c.t!=3&&!BIGV.has(c.V.k)||x.k<4));if(!O.length)","O=nodes[e.b].out.filter(x=>x!==e.op&&(c.t!=3&&!BIGV.has(c.V.k)||x.k<4));if(!O.length)O.push(...nodes[e.b].out.filter(x=>x!==e.op&&x.k<6));if(!O.length)")
    # lane lines of the concrete main roads: they were there at a fifth of their strength
    g("paint*MAJ)","paint*step(wp.y,cameraPosition.y)*max(MAJ,step(.1,MAJ)*.85))")
    g("g.fillStyle='#b4b3ae';for(const q of[1,2])g.fillRect(w*q/3-.9,0,1.8,h*.26);g.globalAlpha=.6;","g.fillStyle='#dedcd2';for(const q of[1,2])g.fillRect(w*q/3-2.2,0,4.4,h*.4);g.globalAlpha=.85;")
    # two carriageways side by side get the width that is really between them (they used to lie over each other), and lamps never stand in bunches
    g("for(const r of RD){const[a,b,k,one,name,co,lf]=r,n=co.length/2,p=[];",r"""{const G=new Map,O=RD.filter(r=>r[2]<4&&r[3]&&r[5].length>3),Y=(r,i,x,z)=>r[6]?r[6][i]:ter(x,z);
 for(const r of O){const c=r[5];for(let i=0;i<c.length-2;i+=2){const x=c[i]/10,z=c[i+1]/10,X=c[i+2]/10-x,Z=c[i+3]/10-z,l=hypot(X,Z);if(l<.5)continue;const s=[r,x,z,X/l,Z/l,l,Y(r,i/2,x,z)],n=Math.ceil(l/12),S=new Set;for(let q=0;q<=n;q++)S.add(floor((x+X*q/n)/20)+','+floor((z+Z*q/n)/20));for(const q of S)(G.get(q)??G.set(q,[]).get(q)).push(s)}}
 for(const r of O){const c=r[5],D=[];for(let i=0;i<c.length-2;i+=2){const x=c[i]/10,z=c[i+1]/10,X=c[i+2]/10-x,Z=c[i+3]/10-z,l=hypot(X,Z);if(l<.5)continue;const n=max(1,Math.round(l/12)),y=Y(r,i/2,x,z);for(let q=0;q<n;q++){const a=x+X*(q+.5)/n,b=z+Z*(q+.5)/n,I=floor(a/20),J=floor(b/20);let m=99;for(let u=-1;u<2;u++)for(let v=-1;v<2;v++)for(const s of G.get((I+u)+','+(J+v))??[]){if(s[0]===r||abs(s[6]-y)>2||(s[3]*X+s[4]*Z)/l>-.9)continue;const t=(a-s[1])*s[3]+(b-s[2])*s[4];if(t<-3||t>s[5]+3)continue;m=min(m,abs((a-s[1])*s[4]-(b-s[2])*s[3]))}D.push(m)}}
  if(D.length){D.sort((a,b)=>a-b);const m=D[D.length>>1],w=(r[7]??WD[r[2]]*10)/10;if(m<w-.3)r.fw=max(min(w,6),m-.4)}}}
for(const r of RD){const[a,b,k,one,name,co,lf]=r,n=co.length/2,p=[];""")
    g("r.w=(r[7]??WD[k]*10)/10;","r.w=r.fw??(r[7]??WD[k]*10)/10;")
    g("&&r.w>7.9&&!LKD(r)","&&r.w>7.9&&!(r.fw<9)&&!LKD(r)")   # no parking bay where two lanes would not fit beside it
    # stalls only where somebody lives nearby; no grass on the water
    g("if(bad||TG(X,Z)||","if(bad||![-1,0,1].some(u=>[-1,0,1].some(v=>bg.get(floor(X/40)+u+','+(floor(Z/40)+v))))||TG(X,Z)||")
    g("if(s<.08||inCut(x,z)||","if(s<.08||inCut(x,z)||inWater(x,z)||")
    # the grass looked its ground up on the map without the border strips: everything 520 m off
    g("floor((z+2056)/4)))*w+min(w-1,max(0,floor((x+3866)/4)))",f"floor((z+{HZ})/4)))*w+min(w-1,max(0,floor((x+{HX})/4)))")
    # beaches from their outlines on OpenStreetMap: open sand, no scrub, fences or rubble. Kept in the spare channel of the ground classes
    g("return t})();\nconst SEAP=","return t})();\nconst BMK=(()=>{const c=document.createElement('canvas'),w=c.width=landI.width,h=c.height=landI.height,g=c.getContext('2d',{willReadFrequently:true}),k=w/(2*HX);g.fillStyle='#fff';let n=0;for(const p of BEACH){g.beginPath();let on=0;for(let i=0;i<p.length;i+=2){const x=p[i]-SQ[0]*2*PX,z=p[i+1]+SQ[1]*2*PZ;if(abs(x)<HX+200&&abs(z)<HZ+200)on=1;g.lineTo((x+HX)*k,(z+HZ)*k)}if(on){g.closePath();g.strokeStyle='#f00';g.lineWidth=110*k;g.lineJoin='round';g.stroke();n++}}for(const p of BEACH){g.beginPath();for(let i=0;i<p.length;i+=2)g.lineTo((p[i]-SQ[0]*2*PX+HX)*k,(p[i+1]+SQ[1]*2*PZ+HZ)*k);g.fill()}const o=n?g.getImageData(0,0,w,h).data:null;if(o){const d=landT.image.data;for(let i=0;i<w*h;i++)if(o[i*4+3]>127){if(o[i*4+1]>127)d[i*4]=d[i*4+1]=d[i*4+2]=d[i*4+3]=0;else d[i*4+3]=140}landT.needsUpdate=true}return(x,z)=>!!o&&o[(min(h-1,max(0,floor((z+HZ)*k)))*w+min(w-1,max(0,floor((x+HX)*k))))*4+1]>127})();\nconst SEAP=")
    t=t.replace("const BMK=","const BEACH="+open(os.path.dirname(os.path.abspath(__file__))+'/beach.json').read()+";const BMK=",1)
    g("if(FLT.length){for(let i=TR.length-1;","for(const k of['plants','items','plots'])if(LAND[k])LAND[k]=LAND[k].filter(p=>{const c=k=='plots'?p.find(Array.isArray)??p:k=='items'?[p[1],p[2]]:p;for(let i=0;i<(k=='plots'?c.length:2);i+=2)for(const u of[-30,0,30])for(const v of[-30,0,30])if(BMK(c[i]/10+u,c[i+1]/10+v))return false;return true});if(FLT.length){for(let i=TR.length-1;")
    g("if(!k||false","if(!k||BMK(X,Z)||false")
    g("float dk=texture2D(pvd,","float bc=smoothstep(.62,.85,1.-texture2D(lnd,(wp.xz+vec2(4386.,2576.))/vec2(8772.,5152.)).a);bc=max(bc,smoothstep(.15,.4,1.-texture2D(lnd,(wp.xz+vec2(4386.,2576.))/vec2(8772.,5152.)).a)*smoothstep(2.9,2.,wp.y));float dk=texture2D(pvd,")
    g("mix(a,gr,gm),op)*.82;}'","mix(a,gr,gm),op)*.82;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.40,.325,.225)*(.8+.35*n2+.12*nz)*mix(.62,1.,smoothstep(.5,1.7,wp.y+.5*nz)),bc);}'")
    # the ground between houses is concrete and paving in Mumbai, not sand
    g("a0=a0/(dot(b,vec3(.33))+.02)*vec3(.27,.262,.245);","a0=mix(vec3(dot(a0,vec3(.33,.5,.17))),a0,.3)/(dot(b,vec3(.33))+.02)*vec3(.205,.203,.197);")
    g("float pv=max(dk,smoothstep(.72,.5,fbm(wp.xz*.035+7.))*(1.-smoothstep(.15,.6,op)));","float pv=max(dk,mix(.55,1.,smoothstep(.74,.5,fbm(wp.xz*.035+7.)))*(1.-smoothstep(.15,.6,op)));")
    g("lm=std({color:'#8d9160'})","lm=std({color:'#5b7038'})")   # far trees in the green of the near ones
    # woods beyond the edge: rough treetops where the far picture is green, near the area first
    g("T.colorSpace=THREE.SRGBColorSpace;T.anisotropy=4;",r"""T.colorSpace=THREE.SRGBColorSpace;T.anisotropy=4;{const I=new Image;I.onload=()=>{const c=document.createElement('canvas'),w=c.width=I.width,h=c.height=I.height,g=c.getContext('2d',{willReadFrequently:true});g.drawImage(I,0,0);const d=g.getImageData(0,0,w,h).data,P=[],S=46,H=(x,z)=>{let i=0,j=0;while(i<nx-2&&X[i+1]<x)i++;while(j<nz-2&&Zs[j+1]<z)j++;const a=F.h[j*nx+i],b=F.h[j*nx+i+1],e=F.h[(j+1)*nx+i],f=F.h[(j+1)*nx+i+1];if(min(a,b,e,f)<-900)return null;const u=(x-X[i])/(X[i+1]-X[i]),v=(z-Zs[j])/(Zs[j+1]-Zs[j]);return((a*(1-u)+b*u)*(1-v)+(e*(1-u)+f*u)*v)/10-.4};
  for(let z=-HZ-2600;z<HZ+2600;z+=S)for(let x=-HX-2600;x<HX+2600;x+=S){const X0=x+S*h01(x*1.3+z*7.7),Z0=z+S*h01(x*5.1-z*3.3),q=max(abs(X0)-HX,abs(Z0)-HZ);if(q<12||abs(X0)>W||abs(Z0)>D)continue;const k=(min(h-1,floor((Z0/D/2+.5)*h))*w+min(w-1,floor((X0/W/2+.5)*w)))*4,r=d[k],G=d[k+1],b=d[k+2];if(G<max(r,b)*1.06||h01(x*2.9+z*.7)<(q-600)/2600)continue;const y=H(X0,Z0);if(y!=null)P.push([X0,y,Z0,r,G,b])}
  const n=min(P.length,9000);if(!n)return;const o=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1,1),std({}),n),M=new THREE.Matrix4,Q=new THREE.Quaternion,U=v3(0,1,0),C=new THREE.Color;for(let i=0;i<n;i++){const[x,y,z,r,G,b]=P[floor(i*P.length/n)],e=h01(x*.37+z*.91);o.setMatrixAt(i,M.compose(v3(x,y+1.5,z),Q.setFromAxisAngle(U,e*6),v3(15+13*e,6.5+5*h01(x+z*.3),15+11*h01(z*.7))));C.setRGB(r/255,G/255,b/255,THREE.SRGBColorSpace).multiplyScalar(.3+.26*e);C.r*=.8;C.b*=.75;o.setColorAt(i,C)}o.frustumCulled=false;scene.add(far(o));globalThis.FWOOD=n};I.src=F.img}""")
    g("ribbon(k<4?DARK(r)?qMaj:qMaB:","ribbon(k<4?r.w<9?DARK(r)?qMj2:qMb2:DARK(r)?qMaj:qMaB:")
    g("const qMaj=new Quads,","const qMj2=new Quads,qMb2=new Quads,qMaj=new Quads,")
    g("n=one?(k<3?3:k<4?2:1)","n=one?(k<3?w<5.6?1:w<9?2:3:k<4?w<5.6?1:2:1)")
    g("const majT=tex(256,256,(g,w,h)=>{","const maj2=tex(256,256,(g,w,h)=>{speck(g,w,h,'#4c5059',['#4a4e57'],10);g.fillStyle='rgba(112,104,92,.3)';g.fillRect(0,0,20,h);g.fillRect(w-20,0,20,h);g.fillStyle='#dedcd2';g.fillRect(w/2-2.6,0,5.2,h*.4);g.globalAlpha=.85;g.fillRect(12,0,4,h);g.fillRect(w-16,0,4,h)}),majT=tex(256,256,(g,w,h)=>{")
    g("const qDN=new Quads;for(const r of RD)","{const G=new Map,h=lampA.filter(q=>{const I=floor(q[0]/12),J=floor(q[2]/12);for(let u=-1;u<2;u++)for(let v=-1;v<2;v++)for(const o of G.get((I+u)+','+(J+v))??[])if(abs(o[1]-q[1])<4&&hypot(o[0]-q[0],o[2]-q[2])<12)return false;const k=I+','+J;(G.get(k)??G.set(k,[]).get(k)).push(q);return true});lampA.length=0;for(const q of h)lampA.push(q)}const qDN=new Quads;for(const r of RD)")
    i=t.index("qMaj.mesh((m=>{");j=t.index(".castShadow=true;",t.index("qMaB.mesh("))+len(".castShadow=true;");s=t[i:j]
    t=t[:j]+s.replace('qMaj','qMj2').replace('qMaB','qMb2').replace('majT','maj2')+t[j:]
    g("PK.length=0;PK.push(...h);","PK.length=0;for(const p of h)PK.push(p);")   # over 100000 in the largest areas: too many to spread
    # the traffic round the car goes along into the next area
    g("hour,car:pc.car,col:pc.col,","hour,cars:giveCars(o[0]*2*PX,o[1]*2*PZ),car:pc.car,col:pc.col,")
    g("function edge(){","""function giveCars(ox,oz){const L=[];for(const c of cars){if(c===ride||!c.e)continue;eAt(c.e,c.s,t1);if(hypot(t1.x-pc.x,t1.z-pc.z)<320)L.push([c.t,c.V.k,c.c,+((c.x==null?t1:c).x-ox).toFixed(2),+((c.x==null?t1:c).z-oz).toFixed(2),+t1.y.toFixed(2),+t1.dx.toFixed(3),+t1.dz.toFixed(3),+c.v.toFixed(2),c.rv,c.m])}return L}
function takeCars(L,dt){const out=c=>{const A=c.e.ln[c.l],i=A.indexOf(c);if(i>=0)A.splice(i,1)},D=cars.filter(c=>c!==ride).map(c=>{eAt(c.e,c.s,t1);return[hypot(t1.x-pc.x,t1.z-pc.z),c]}).sort((a,b)=>a[0]-b[0]),N=D.filter(q=>q[0]<330).map(q=>q[1]),F=D.filter(q=>q[0]>=330).map(q=>q[1]),ofR=new Map;for(const e of DE)(ofR.get(e.r)??ofR.set(e.r,[]).get(e.r)).push(e);for(const c of N)out(c);
 for(const[t,k,col,x,z,y,dx,dz,v,rv,m]of L){if(!VM[k])continue;let e=null,l=0,s=0,b=6;const X0=x+dx*v*dt,Z0=z+dz*v*dt,seen=new Set;for(let gx=-1;gx<2;gx++)for(let gz=-1;gz<2;gz++)for(const[r]of roadG.get(floor(x/RC)+gx+','+(floor(z/RC)+gz))??[]){if(seen.has(r))continue;seen.add(r);for(const E of ofR.get(r)??[]){const p=r.p;let d0=1e9,at=0,h=0,k=0;
   for(let i=0;i<p.length/3-1;i++){const ax=p[i*3],az=p[i*3+2],ux=p[i*3+3]-ax,uz=p[i*3+5]-az,q=clamp(((X0-ax)*ux+(Z0-az)*uz)/(ux*ux+uz*uz||1),0,1),d=hypot(ax+ux*q-X0,az+uz*q-Z0);if(d<d0){d0=d;at=r.sl[i]+q*(r.sl[i+1]-r.sl[i]);h=lerp(p[i*3+1],p[i*3+4],q)}}
   if(d0>r.w/2+4)continue;const S=clamp(E.rev?r.L-at:at,.1,max(.1,E.L-.1));eAt(E,S,t1);if(abs(t1.y-y)>4||t1.dx*dx+t1.dz*dz<.5)continue;for(let j=0;j<E.ln.length;j++){const d=hypot(t1.x-t1.dz*E.of[j]-X0,t1.z+t1.dx*E.of[j]-Z0)+abs(t1.y-y);if(d<b){b=d;e=E;l=j;s=S}}}}if(!e)continue;
  let c=N.pop();if(!c){c=F.pop();if(!c)break;out(c)}if(c.V.k!=k){c.V=VM[k];c.len=c.V.len}c.t=t;c.c=col;c.rv=rv;c.m=m??c.m;c.v=v;c.e=e;c.l=l;c.s=s;const A=e.ln[l];if(A.some(o=>abs(o.s-s)<(o.len+c.len)/2)){N.push(c);continue}A.push(c);A.sort((a,b)=>b.s-a.s);c.pe=null;choose(c);c.x=null}
 for(const c of N){let ok=0;for(let q=0;q<30&&!ok;q++){if(!place(c))break;eAt(c.e,c.s,t1);if(hypot(t1.x-pc.x,t1.z-pc.z)>330)ok=1;else out(c)}if(!ok)cars.splice(cars.indexOf(c),1)}}
let edT=0;
function edge(){""")
    g("if(FRM){sqGo=1;upM({t:'cross'","if(FRM){const T=performance.now();if(T-edT<300)return;edT=T;sqGo=1;upM({t:'cross'")
    g("pc.dry=[s.x,s.z]}pc.v=s.v;","pc.dry=[s.x,s.z]}if(s.cars)takeCars(s.cars,clamp((Date.now()-s.at)/1000+.09,0,1.2));pc.v=s.v;")
    return t
