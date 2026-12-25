# shopfronts from real listings only
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
a=s.index("/* painted and flex shop boards, one sheet of 64");b=s.index("const uB={...scU,",a);s=s[:a]+s[b:]
r(",bdT:{value:boardT}","");r("uniform sampler2D shT,bdT;","uniform sampler2D shT;")
r("float open=step(.45,h);","float kn=floor(vA.w*25.5-15.5),open=step(-.5,kn)*step(kn,7.5),gf8=step(7.5,kn);")
r("shopk=open*sh;","shopk=open*sh;if(gf8>.5){win=sh;wall=mix(wall,vec3(.5,.52,.53),sh);}")
i=s.index("float k0=floor(fract(h2*91.7+h*13.3)*63.99);");j=s.index("if(sg>.5){gC=bc*1.5+.05;",i);k=s.index("}}}",j)
s=s[:i]+"wall=mix(wall,mix(vec3(.50,.47,.42),wall,.55)*(.86+.14*step(.12,fract(f.y*30.))),sg);}"+s[k+2:]
r("floor(fract(h*41.7+h2*7.)*7.99)","clamp(floor(vA.w*25.5-15.5),0.,7.)")
r("(nearRoad.get(Math.round(cx/RG)+','+Math.round(cz/RG))??9)<5?255:0;","(b[6]||(nearRoad.get(Math.round(cx/RG)+','+Math.round(cz/RG))??9)<4)?140:0;b.cl=new Map;for(let i=0;i<(b[6]?.length??0);i+=3)b.cl.set(b[6][i]*200+b[6][i+1],b[6][i+2]);")
i=s.index("const v=c.p.length/3,nx=-(Z-z)/L,nz=(X-x)/L;");e="c.i.push(v,v+1,v+2,v,v+2,v+3)}";j=s.index(e,i)+len(e)
s=s[:i]+"""const nx=-(Z-z)/L,nz=(X-x)/L,nb=max(1,floor(L/(s==1?3.1:2.9)+1e-4)),cu=[0];if(b.cl.size&&(s==1||s==5))for(let q=0;q<nb;q++)if(b.cl.has(i*200+q)){if(cu.at(-1)<q)cu.push(q);cu.push(q+1)}if(cu.at(-1)<nb)cu.push(nb);
  for(let e=0;e<cu.length-1;e++){const v=c.p.length/3,f0=cu[e]/nb,f1=cu[e+1]/nb,xa=lerp(x,X,f0),za=lerp(z,Z,f0),xb=lerp(x,X,f1),zb=lerp(z,Z,f1),k0=b.cl.get(i*200+cu[e]),w=shop?k0!=null&&cu[e+1]==cu[e]+1?160+k0*10:140:0;
  c.p.push(xa,y0-2,za,xb,y0-2,zb,xb,top,zb,xa,top,za);for(let q=0;q<4;q++){c.n.push(nx*127,0,nz*127,0);c.c.push(...wc,i&255);c.a.push(sd,s,0,w)}c.u.push(f0*L,-2,L,top-y0,f1*L,-2,L,top-y0,f1*L,top-y0,L,top-y0,f0*L,top-y0,L,top-y0);c.i.push(v,v+1,v+2,v,v+2,v+3)}}"""+s[j:]
# nearby 3D pieces only on bays with a listed shop
r("if(shop){if(free){q('shop');if(h<.42&&road>1.2)q('stuff');if(h2>.55&&road>1.6)q('awn',2+floor(h*6))}}","if(shop){const kn=b.cl.get(i*200+a);if(free&&kn!=null){q('shop');if((kn==0||kn==4||kn==6)&&road>1.2)q('stuff');if(kn<7&&h2>.6&&road>1.6)q('awn',2+floor(h*6))}}")
# boards
a=s.index("const SGN=PLC.filter");b=s.index("\nconst SCOL",a)
s=s[:a]+"const SGN=PLC.filter(p=>p[4]).map(p=>({n:p[0],b:p[5]?.b,x:p[4][0]/10,z:p[4][1]/10,a:p[4][2]/100,w:p[4][3]/10*.97,y:p[4][4]/10,up:p[4][5],k:p[4][6],h:[...p[0]].reduce((a,c)=>a*31+c.charCodeAt(0)|0,7)>>>0,s:-1}));"+s[b:]
a=s.index("const SCOL=");b=s.index("\n",a);s=s[:a]+open('signs.js').read()+s[b:]
a=s.index("[b,c]=SCOL[s.h%10];");b=s.index("sx.fillText(s.n,X+SW/2,Y+SH/2-1,SW-14);",a)+len("sx.fillText(s.n,X+SW/2,Y+SH/2-1,SW-14);")
s=s[:a].rstrip(',')+";signBoard(sx,X,Y,SW,SH,s);"+s[b:]
r("h=w*.44,y=s.y+2.75+s.up*1.35+min(.6,s.w*.05)","h=.74,y=s.y+2.36+s.up*3.0")
r("y+min(h,1.25)","y+h",2)
r("sP.set([px","const sh0=0;sP.set([px")
open('app.html','w').write(s)
