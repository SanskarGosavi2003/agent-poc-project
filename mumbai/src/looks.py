"""looks.py: how buildings look by part of the city (used by engine.py). apply(t,g) edits the page text.
look 1 Victorian stone with arched windows (Fort), 2 Art Deco with eyebrows and bands (Marine Drive, Oval, Dadar Hindu Colony, Matunga), 3 old houses with timber galleries and tiled roofs (Girgaon, Kalbadevi, Lalbaug), 4 cream classical towers (Powai)"""
JS=r'''
/* look of a building by part of the city: [south,west,north,east, [look,share,lowest,highest]…, other settings] */
{const Z=[[18.9215,72.8287,18.9465,72.8425,[[1,.72,8,36]],{old:1,ng:1}],[18.9225,72.8185,18.9535,72.8287,[[2,.78,9,34]],{old:1}],[18.904,72.8215,18.9225,72.8375,[[1,.3,8,24],[2,.42,8,30]],{old:1}],
 [18.9465,72.8165,18.973,72.8425,[[3,.62,6,21],[1,.12,8,26],[2,.12,9,26]],{old:1}],[18.9535,72.804,18.982,72.8165,[[2,.35,9,28]],{old:1}],[18.973,72.8215,19.0125,72.853,[[3,.42,7,19],[2,.12,9,22]],{old:.6}],
 [19.0125,72.8345,19.0345,72.8625,[[2,.55,8,22],[3,.12,7,15]],{old:.7}],[19.043,72.8175,19.0845,72.8385,[[2,.24,8,22]],{old:.35}],[19.1105,72.9035,19.1235,72.9195,[[4,.95,18,200]],{}],[19.056,72.8545,19.0725,72.8735,[],{glass:1}]],
 LX=72.842+SQ[0]*7732/105250,LZ=19.1865+SQ[1]*4112/110660;
 BL.forEach((b,bi)=>{if(LMK.has(bi)||b[0]==6)return;const c=b[5];let x=0,z=0,ar=0;const n=c.length/2;for(let i=0;i<n;i++){const j=(i+1)%n;x+=c[2*i];z+=c[2*i+1];ar+=c[2*i]*c[2*j+1]-c[2*j]*c[2*i+1]}x/=n*10;z/=n*10;ar=abs(ar)/200;const lo=LX+(x+(SQ[1]*-4112+z)*.0127)/105250,la=LZ-(z-(SQ[0]*7732+x)*.0127)/110660,h=b[1]/10,q=Z.find(a=>la>=a[0]&&la<a[2]&&lo>=a[1]&&lo<a[3]);if(b[0]==4&&h>8.5&&ar<1600&&(q?.[5].old||h>11)){b[0]=1}if(!q||b[0]==4)return;let r=h01(x*3.17+z*7.31);const o=q[5];if(o.ng&&b[0]==3&&h<=36&&!b[7]){b[0]=1;r*=.7}/* Fort: offices the map calls commercial are mostly old stone blocks, not glass */
  if(b[0]==0&&o.old&&h01(x*1.3+z*2.9)<o.old&&(ar>42||h>6.5))b[0]=ar>90&&h>6?1:5;if(o.glass&&h>16&&b[0]!=3&&r<.8){b[0]=3;return}if(b[0]!=1&&b[0]!=5&&!(b[0]==2&&h<40)&&q[4][0]?.[0]!=4||b[7])return;
  let a=0;for(const[k,s,m,M]of q[4]){if(r<a+s){if(r>=a&&h>=m&&h<=M&&(ar>55||k==3)){b.lk=k;if(k!=4)b[0]=1;else if(b[0]!=2)b[0]=1}break}a+=s}})}
const LKC={1:['#8f8268','#a39476','#7c715c','#b09a72','#6f6a5e','#9a7a5c','#8a5a48'],2:['#e9dfc6','#e6d3a8','#dcc7b0','#d6ddcb','#ecd9cf','#e8e3d6','#cfd8d8','#e2c892'],3:['#c9a66b','#b98a63','#c7b18e','#a9b7a4','#d0a98c','#b7b9a9','#d6bd8b','#a8b6c0'],4:['#e7d6b2','#e2cda3','#ead9bd','#dfc6a0']};
'''
GL=r'''   else if(lk>.5&&lk<1.5){vec2 e=(f-vec2(.5,.56))/vec2(.215,.25);float rx=bx(f,vec2(.285,.15),vec2(.715,.56),a),ro=step(.56,f.y)*(1.-smoothstep(1.-a.y*4.,1.+a.y*4.,length(e)));vec2 e2=(f-vec2(.5,.56))/vec2(.29,.33);float tr=max(bx(f,vec2(.21,.12),vec2(.79,.56),a),step(.56,f.y)*(1.-smoothstep(1.-a.y*4.,1.+a.y*4.,length(e2))));
     vec2 br=vec2(uv.x/.95+.5*mod(floor(uv.y/.42),2.),uv.y/.42),bf=fract(br),bw=fwidth(br);float jo=max(1.-smoothstep(.03,.03+bw.x+.02,bf.x),1.-smoothstep(.06,.06+bw.y+.02,bf.y))*(1.-smoothstep(.3,.8,max(bw.x,bw.y)));wall*=(.84+.3*h21(floor(br)+sd*9.))*(1.-.3*jo);wall=mix(wall,mix(wall,vec3(.62,.57,.47),.6)*1.12,tr);wall=mix(wall,wall*1.25,bx(f,vec2(0.),vec2(1.,.055),a));win=max(rx,ro);lo=vec2(.285,.15);hi=vec2(.715,.81);area=.24;dep=.42;gl=mix(vec3(.07,.08,.085),vec3(.2,.13,.08),step(.6,h));gk=win*(1.-far)*max(step(abs(f.x-.5),.018),step(abs(f.y-.56),.012))*.8;gl=mix(gl,vec3(.5,.44,.34),gk);}
   else if(lk>1.5&&lk<2.5){bool bc=col>.45;lo=bc?vec2(.0,.34):vec2(.10,.36);hi=bc?vec2(1.,.88):vec2(.90,.80);win=bx(f,lo,hi,a);area=bc?.5:.36;dep=bc?1.05:.14;vec3 ac2=mix(acc(sd),wall*1.15,.35);float ln=(bx(f,vec2(0.,.05),vec2(1.,.075),a)+bx(f,vec2(0.,.12),vec2(1.,.145),a)+bx(f,vec2(0.,.19),vec2(1.,.215),a));wall=mix(wall,ac2,clamp(ln,0.,1.)*.75*(1.-far));wall=mix(wall,min(wall*1.12+.03,vec3(1.)),bx(f,vec2(0.,.86),vec2(1.,.95),a));if(!bc){gk=win*(1.-far)*max(step(.93,fract(f.x*4.)),step(abs(f.y-.66),.012));gl=mix(gl,vec3(.7,.68,.62),gk);}}
   else if(lk>2.5&&lk<3.5){vec3 wd=mix(acc(sd),vec3(.2,.12,.07),step(.45,fract(sd*17.3)));float ho=bx(f,vec2(.035,.32),vec2(.965,.90),a),ra=bx(f,vec2(0.,.03),vec2(1.,.33),a);win=ho;lo=vec2(.035,.32);hi=vec2(.965,.90);dep=1.35;area=.4;float bl=smoothstep(.45,.55,abs(fract(uv.x*7.)-.5)*2.);vec3 rc=mix(vec3(.05,.045,.04),wd,bl);wall=mix(wall,mix(rc,wd*.55,far),ra);wall=mix(wall,wd,bx(f,vec2(0.,.29),vec2(1.,.335),a));wall=mix(wall,wd*.9,bx(f,vec2(0.,.90),vec2(1.,1.),a));wall=mix(wall,wd,(1.-smoothstep(.03,.045,min(f.x,1.-f.x)))*(1.-far));}
   else if(lk>3.5){vec2 e=(f-vec2(.5,.62))/vec2(.24,.2);win=max(bx(f,vec2(.26,.18),vec2(.74,.62),a),step(.62,f.y)*step(length(e),1.));area=.27;lo=vec2(.26,.18);hi=vec2(.74,.82);float pi=1.-smoothstep(.09,.11,min(f.x,1.-f.x));wall=mix(wall,wall*1.14+.03,pi);wall=mix(wall,wall*.82,bx(f,vec2(0.),vec2(1.,.05),a));}
'''
def apply(t,g0):
    def g(a,b,n=1):
        nonlocal t
        assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
    i=t.index("BL.forEach((b,bi)=>{if(LMK.has(bi)||MALL.has(bi)&&(bi<9200");t=t[:i]+JS+t[i:]
    # wall colour, attribute, roof
    g("C.offsetHSL(rr(-.015,.015),rr(-.05,.05),rr(-.05,.04));const sv=b[7]","if(b.lk)C.set(LKC[b.lk][floor(h01(cx*1.7+cz*.9)*LKC[b.lk].length)]);C.offsetHSL(rr(-.015,.015),rr(-.05,.05),rr(-.05,.04));const sv=b[7]")
    g("c.a.push(sd,s,0,w)","c.a.push(sd,s,(b.lk??0)*20,w)")
    g("const y1=y0+h+.1,GB=!(SF&6)&&(SF&1||","if((b.lk==3||b.lk==1)&&!SF&&h01(cx+cz*3.3)<.62){C.set(h01(cx*5.1+cz)<.7?'#9a5238':'#7d5547');[tc[0],tc[1],tc[2]]=[C.r*255,C.g*255,C.b*255];b.tile=1}const y1=y0+h+.1,GB=!(SF&6)&&(SF&1||b.tile||")
    g("if(GB){{const g=","if(GB){if(!b.tile){const g=")
    # shader
    g("float st=floor(vA.y*255.+.5),sd=vA.x,flr=vA.z;","float st=floor(vA.y*255.+.5),sd=vA.x,flr=vA.z,lk=flr<.5?floor(flr*12.75+.5):0.;")
    g("st<3.5?3.9:st<4.5?6.:3.05;","st<3.5?3.9:st<4.5?6.:3.05;if(lk>.5&&lk<1.5)fh=4.3;else if(lk>2.5&&lk<3.5)fh=3.3;")
    g("bool aon=fract(sd*57.3)>.35&&(","bool aon=lk<.5&&fract(sd*57.3)>.35&&(")
    g("   else if(bal){float hole=",GL+"   else if(bal){float hole=")
    g("  else if(st<2.5){ // residential","  else if(st<2.5&&lk>3.5){vec2 e=(f-vec2(.5,.62))/vec2(.24,.2);win=max(bx(f,vec2(.26,.18),vec2(.74,.62),a),step(.62,f.y)*step(length(e),1.));area=.27;lo=vec2(.26,.18);hi=vec2(.74,.82);float pi=1.-smoothstep(.09,.11,min(f.x,1.-f.x));wall=mix(wall,wall*1.14+.03,pi);wall=mix(wall,wall*.82,bx(f,vec2(0.),vec2(1.,.05),a));wall*=.9+.14*stain;}\n  else if(st<2.5){ // residential")
    # solid parts near the camera
    g("const GRC='#3b4145',KG={","""const arcB=(r,w,d,z,y,sx,sy)=>part(new THREE.TorusGeometry(r,w,4,10,PI),'#fff',0,y,z,sx,sy,d);
const GRC='#3b4145',KG={
 varch:[bx('#fff',-.255,.35,.09,.055,.44,.2),bx('#fff',.255,.35,.09,.055,.44,.2),arcB(.255,.03,2.4,.09,.56,1,1.12),bx('#fff',0,.135,.14,.62,.04,.3),bx('#fff',0,.012,.1,1,.05,.24),bx('#fff',-.5,.5,.07,.1,1,.16)],
 vcorn:[bx('#fff',0,.93,.3,1,.05,.62),bx('#fff',0,.87,.16,1,.05,.34),...rep(4,i=>bx('#fff',-.375+i*.25,.80,.18,.05,.09,.36))],
 deco:[bx('#fff',0,.9,.36,1,.035,.74),bx('#fff',0,.06,.03,1,.03,.09),bx('#fff',0,.13,.03,1,.03,.09)],
 dbal:[bx('#fff',0,.02,.5,1,.05,1.02),bx('#fff',0,.19,.98,1,.3,.09),bx('#fff',0,.11,1.04,1,.022,.05),bx('#fff',0,.2,1.04,1,.022,.05),bx('#fff',0,.29,1.04,1,.022,.05),bx('#fff',0,.9,.36,1,.035,.74)],
 gal:[bx('#fff',0,.0,.52,1,.05,1.1),bx('#fff',0,.33,1.02,1,.028,.07),bx('#fff',0,.07,1.02,1,.022,.05),...rep(9,i=>bx('#fff',-.45+i*.1125,.2,1.02,.018,.26,.03)),bx('#fff',-.5,.5,1.0,.04,1,.12),bx('#fff',0,.95,1.03,1,.1,.04),...rep(5,i=>bx('#fff',-.4+i*.2,.885,1.03,.1,.05,.03))],
 cpil:[bx('#fff',.5,.5,.12,.17,1,.26),bx('#fff',0,.02,.1,1,.05,.22)],""")
    g("KMX={shut:1900,","KMX={varch:4200,vcorn:900,deco:3600,dbal:2800,gal:4200,cpil:4200,shut:1900,");g("KD={shut:95,","KD={gal:150,varch:130,shut:95,")
    g("f0=s==0?2.9:s==3?3.9:3.05,nf=","f0=b.lk==1?4.3:b.lk==3?3.3:s==0?2.9:s==3?3.9:3.05,nf=")
    g("else if(s==2){const c=(a+floor(sd*3))%3;","else if(b.lk==4&&!(low&&b.shop)){q('cpil');if(h>.9&&!low)q('ac')}\n    else if(s==2){const c=(a+floor(sd*3))%3;")
    g("     else if(bal){q('balcony'","     else if(b.lk){if(low&&road<6&&(b.sd+es)%5<2)q('wires');if(b.lk==1){q('varch');if(f==nf-1)q('vcorn')}else if(b.lk==2){q(col>.45&&!low&&free?'dbal':'deco');if(h>.86&&!low)q('ac')}else if(b.lk==3){if(low)q('hdoor');else if(free||road>.2){q('gal',9);if(h<.28)q('cloth')}}}\n     else if(bal){q('balcony'")
    return t
