# Mumbai autos: black hood and body, yellow only at the waist and round the windscreen (street photos)
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("if((P.getY(i)-b.min.y)/h<.56&&r>g&&g>B*1.7&&r>.12)","const hy=(P.getY(i)-b.min.y)/h,hz=(P.getZ(i)-b.min.z)/(b.max.z-b.min.z);if(!(hy>.3&&hy<.52||hz>.72&&hy>.3&&hy<.86)&&r>g&&g>B*1.7&&r>.12)")
open('app.html','w').write(s)
s=open('app.html').read()
# closed shops: ribbed rolling shutters in the usual colours, rust and dirt at the foot, a lock and a roller box
r("vec3 rol=mix(vec3(.36,.38,.39),vec3(.17,.27,.36),step(.7,h2));if(sh>.5&&open<.5)scan(rol,uv/1.9+h,7.,1.-far);","""float rk=fract(h2*7.3+h*3.1);vec3 rol=rk<.34?vec3(.40,.41,.41):rk<.52?vec3(.13,.24,.38):rk<.66?vec3(.36,.19,.12):rk<.8?vec3(.47,.44,.36):rk<.9?vec3(.15,.28,.22):vec3(.52,.53,.52);if(sh>.5&&open<.5){float sy=uv.y*9.5,fy=fwidth(sy),nf=1.-smoothstep(.25,.8,fy);rol*=mix(.86,.62+.5*smoothstep(0.,.55,fract(sy))*(1.-.75*smoothstep(.82,1.,fract(sy))),nf);float dr=fbm(vec2(uv.x*2.2+h*31.,uv.y*.6))*.7+fbm(uv*3.+h*9.)*.3;rol*=.72+.55*dr;rol=mix(rol,vec3(.23,.13,.08),smoothstep(.58,.8,dr)*.55*smoothstep(1.6,0.,uv.y));rol*=1.-.45*smoothstep(.35,0.,uv.y);rol=mix(rol,vec3(.28,.28,.27),step(.655,f.y));rol*=1.-.4*bx(f,vec2(.0,.645),vec2(1.,.66),a);rol=mix(rol,vec3(.22),step(abs(f.x-.5)*cw,.09)*step(uv.y,.22)*step(.1,uv.y));rol*=1.-.45*step(.455,abs(f.x-.5)*.99);}""")
# nothing parks inside a tree
r("const STL=[];{","let TG;const STL=[];{");r("const TG=(X,Z)=>","TG=(X,Z)=>")
r("const ok=p=>{if(p.kb)return!inside(p.x,p.z);const sx=sin(p.a),sz=cos(p.a)","const ok=p=>{const sx=sin(p.a),sz=cos(p.a);if(p.k!=2&&!p.kb)for(const l of[-1,0,1])if(TG(p.x+sx*l*1.5,p.z+sz*l*1.5))return false;if(p.kb)return!inside(p.x,p.z);const")
s=s.replace("return!inside(p.x,p.z);const,","return!inside(p.x,p.z);const ")
open('app.html','w').write(s)
