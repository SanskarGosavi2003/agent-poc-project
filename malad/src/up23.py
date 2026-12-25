# second pass against the footage: coloured reflective glass, station box and beams, tints
import re
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# glass that keeps its own colour, with slim mullions and a few lit panes at night
i=s.index("/* ---- Link Road, building by building ---- */");j=s.index(" const wm=(o,l,sc,k,ex='')=>")
c=s[i:j].replace("'glass','#","'gl','#").replace("L.sg=[];","L.sg=[];L.gl=[];")
c=re.sub(r"(F|G)\.Q\((\w+=>[^;]*?|\(\)=>[^;]*?|cw|u=>[^;]*?),([^;]*?),(\d+)\)(?=[;}])",lambda m:f"{m[1]}.Q({m[2]},{m[3]},{m[4]},'gl','#56666b')" if "'" not in m[3] else m[0],c)
c=c.replace("RD_='#8a4b3d'","RD_='#7d5347'").replace("'#7d4236'","'#6f483d'").replace("'#94594a'","'#8a6153'").replace("'#6d382d'","'#5d4037'")
# the podium wraps the junction corner too
c=c.replace("const G=E_(-882,-976.5,y),wv=","const K=frame(-878,-1006.9,-1,0,y);K.B('plain','#d5d6d4',0,27,4.6,5.4,-1,1);K.Q(()=>.3,.2,26.8,.4,9.6,10,'gl','#56666b');K.B('plain','#e4e5e3',0,27,9.6,10.6,-1,.9);for(let v=10.6;v<25.5;v+=5){for(let i=0;i<90;i++)K.B('metal','#eceeed',.1+i*.3,.25+i*.3,v,v+3.6,.2,.7);K.B('plain','#6f7579',0,27,v,v+3.6,-.5,.15);K.B('plain','#eef0ee',-.2,27,v+3.6,v+5,-.5,.95)}\n  const G=E_(-882,-976.5,y),wv=")
s=s[:i]+c+s[j:]
r("M.sg=std({","M.gl=wm({roughness:.09,metalness:.45,envMapIntensity:1.35,side:THREE.DoubleSide},-1,1,'0.',`vec2 e=mU/vec2(1.5,1.65),f=fract(e),w=fwidth(e)+.02;float j=max(smoothstep(w.x+.02,w.x,min(f.x,1.-f.x)),smoothstep(w.y+.015,w.y,min(f.y,1.-f.y)));float h=h21(floor(e));diffuseColor.rgb*=.72+.5*h*h;diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*.45+.03,j*.8);gK=j;gE=uNight*(1.-j)*vec3(1.,.82,.56)*step(.42,h)*(.1+.45*h*h);`);M.sg=std({")
# station: dark clad concourse box on concrete beams
r("C='#b9b4a9',D='#cfcbc0';","C='#a3a8ab',D='#9a9fa2';for(const x of[-7.6,-4.6,-1.6,1.6,4.6,7.6])g.push(part(box,'#a6abae',x,-6.3,0,.75,.75,20.2));for(const z of[-5,5])g.push(part(box,'#b4b8ba',0,-6.85,z,15.5,.75,1.5));for(const s of[-1,1]){g.push(part(box,'#595f63',s*8.76,-4.2,0,.2,2.6,20.2),part(box,'#454a4e',s*8.8,-3.1,0,.1,1,16),part(box,'#eceeee',s*9.4,-4.6,-4.5,1.3,.18,4.4),part(box,'#eceeee',s*9.4,-2,-4.5,1.4,.16,4.6));for(let i=0;i<9;i++)g.push(part(box,'#f2f3f3',s*10,-4.05,-6.6+i*.53,.07,1,.07));g.push(part(box,'#f2f3f3',s*10,-3.55,-4.5,.09,.08,4.4))}")
r("mat(P.x+cos(a)*2.4,P.y-12,P.z-sin(a)*2.4,2.6,6.4,2.6,a);kit.put('#b4aea2')","mat(P.x+cos(a)*2.4,P.y-12,P.z-sin(a)*2.4,2.5,5.6,3.6,a);kit.put('#d2d5d6')")
r("for(const[x,y,z,h,pa,cx,cz]of MPR){","for(const[x,y,z,h,pa,cx,cz]of MPR){if([[-725,1880],[-605,1490],[-647,126],[-851,-1154],[1743,1923],[1705,768],[1732,-67],[1961,-1267]].some(q=>hypot(q[0]-x,q[1]-z)<90))continue;")
r("side:THREE.DoubleSide,envMapIntensity:.7});leafM.","side:THREE.DoubleSide,roughness:1,envMapIntensity:.38});leafM.")
open('app.html','w').write(s)
