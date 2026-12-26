"""look.py [page.html [out.html]]: light and sky. engine.py calls apply().
Sky-coloured shadows, deeper corners, clear-day blue, darker leaves; and a Sky button: the real evening varies from day to day, or pick pink, purple, golden, blazing, clear or misty. No extra passes: every change sits in a shader that already runs."""
import sys
def apply(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
    # ---- sky choices
    r('<button id="rain" aria-pressed="false">Monsoon</button>','<button id="rain" aria-pressed="false">Monsoon</button><button id="sky" title="Change the colour of the sky">Sky: real</button>')
    r("function photoSky(h){","""/* sky moods: colour overhead, colour near the horizon and in the clouds, sunlight, strength by day */
const MOOD=(()=>{const n=(h,k=1)=>{const c=new THREE.Color(h),l=.3*c.r+.6*c.g+.1*c.b;return c.multiplyScalar(k/l)};return{real:null,clear:[n('#3f86c8'),n('#a9d3e6'),n('#fff3e2'),.55],golden:[n('#7f9cc0'),n('#ffcf96'),n('#ffd6a4'),.72],pink:[n('#86a0d6'),n('#ffb9c4'),n('#ffd6c4'),.74],purple:[n('#7476c8'),n('#e0b4dc'),n('#f6d2e2'),.76],blazing:[n('#7d86b4'),n('#ff9f6c'),n('#ffbf94'),.76],misty:[n('#b9bfc2'),n('#d9d6cc'),n('#f4eee2'),.85]}})();
const SKY={k:MEM.get('l','m3sky')??'real',day:0,last:0,z:new THREE.Color,h:new THREE.Color,s:new THREE.Color,a:0};if(!(SKY.k in MOOD))SKY.k='real';
function mood(h){if(h<SKY.last-12)SKY.day++;SKY.last=h;const lit=smooth(5.2,6.2,h)*(1-smooth(18.7,19.7,h));let k=SKY.k,a;if(k=='real'){/* no two evenings alike: mostly gold, now and then pink, purple or ablaze */const q=(floor(Date.now()/864e5)*7+SKY.day*5+(h>12?3:0))%11;k=['golden','pink','golden','purple','golden','blazing','clear','pink','golden','misty','purple'][q];a=max(1-abs(h-6.35)/1.1,1-abs(h-18.35)/1.25,0)*.8}else a=MOOD[k][3]*(.18+.82*lit);const M=MOOD[k];SKY.z.copy(M[0]);SKY.h.copy(M[1]);SKY.s.copy(M[2]);SKY.a=a*(1-rainAmt)}
function photoSky(h){mood(h);""")
    r("pU.sc.value.copy(a[4]).lerp(b[4],t);","pU.sc.value.copy(a[4]).lerp(b[4],t);{const m=SKY.a,c=pU.hz.value,l=.3*c.r+.6*c.g+.1*c.b;pU.ma.value=m;c.r=lerp(c.r,l*SKY.h.r,m*.6);c.g=lerp(c.g,l*SKY.h.g,m*.6);c.b=lerp(c.b,l*SKY.h.b,m*.6);const s=pU.sc.value;s.r*=lerp(1,SKY.s.r,m*.35);s.g*=lerp(1,SKY.s.g,m*.35);s.b*=lerp(1,SKY.s.b,m*.35);pU.cl.value=dy*(1-w)*(1-m)}")
    r("hk:{value:0},dg:{value:1}};","hk:{value:0},dg:{value:1},mz:{value:SKY.z},mh:{value:SKY.h},ma:{value:0},cl:{value:0}};")
    r("const PF=`varying vec3 d;uniform float hk,dg;","const PF=`varying vec3 d;uniform float hk,dg,ma,cl;uniform vec3 mz,mh;")
    r("if(ev<.5)c*=dg;}","if(ev<.5)c*=dg;{float hi=max(c.r,max(c.g,c.b)),bl=smoothstep(.12,.5,(hi-min(c.r,min(c.g,c.b)))/(hi+.001));c*=mix(vec3(1.),vec3(.74,1.08,1.06),cl*bl);if(ma>0.){float L=dot(c,vec3(.3,.6,.1));vec3 g=mix(mh,mz,smoothstep(.02,.6,v.y)*(.35+.65*bl));g=mix(g,mh,.6*pow(max(0.,dot(v,uD)),4.));c=mix(c,L*g,ma*mix(1.,.45,ev));}}}")
    i=s.index("const MOOD=");j=s.index("function mood(h)");b=s[i:j];s=s[:i]+s[j:];r("const pU={a:{value:skT[0]}",b+"const pU={a:{value:skT[0]}")
    r("$('hour').oninput=","$('sky').onclick=()=>{const K=Object.keys(MOOD);SKY.k=K[(K.indexOf(SKY.k)+1)%K.length];MEM.set('l','m3sky',SKY.k);$('sky').textContent='Sky: '+SKY.k;baked=-9};$('sky').textContent='Sky: '+SKY.k;$('hour').oninput=")
    # ---- light: the shade takes its colour from the sky, corners go properly dark
    r("c=mix(vec3(l)*vec3(1.03,1.,.95),c,.42);","c=mix(vec3(l),c,.66);")
    r("ao:[.4,.43,.5]","ao:[.2,.235,.31]")
    # ---- night: the sea goes dark, and so do the buildings beyond the edge, leaving their windows
    r("water.rotation.x=-PI/2;","{const M=water.material;M.uniforms.nk={value:1};M.fragmentShader=M.fragmentShader.replace('void main() {','uniform float nk;\\nvoid main() {').replace('vec3( 0.1 ) + reflectionSample','vec3( 0.1 )*nk + reflectionSample')}water.rotation.x=-PI/2;")
    # ---- the sea off Mumbai is silty and choppy: buildings smear into long soft streaks, never a mirror image, and the water shows its own grey-green
    r("water.rotation.x=-PI/2;water.position.y","""{const M=water.material,f=(a,b)=>{const n=M.fragmentShader.replace(a,()=>b);if(n==M.fragmentShader)console.warn('water: '+a.slice(0,40));M.fragmentShader=n};M.uniforms.hz=pU.hz;f('uniform float nk;','uniform float nk;uniform vec3 hz;');
f('vec3 reflectionSample = vec3( texture2D( mirrorSampler, mirrorCoord.xy / mirrorCoord.w + distortion ) );','vec2 mc=mirrorCoord.xy/mirrorCoord.w+distortion*1.4;float jt=fract(52.98*fract(dot(floor(gl_FragCoord.xy),vec2(.0671,.00584))));vec3 reflectionSample=vec3(0.);for(int i=0;i<12;i++){float k=(float(i)+jt)/12.-.5;reflectionSample+=min(texture2D(mirrorSampler,mc+vec2(k*(fract(float(i)*.618)-.5)*.05,k*.2)).rgb,vec3(1.6));}reflectionSample/=12.;');
f('float rf0 = 0.3;','float rf0 = 0.03;');f('float reflectance = rf0 + ( 1.0 - rf0 ) * pow( ( 1.0 - theta ), 5.0 );','float reflectance = .06 + .74 * pow( 1.0 - theta, 3.0 );');
f('( sunColor * diffuseLight * 0.3 + scatter ) * getShadowMask()','vec3(.17,.30,.31)*(hz*.95+sunColor*diffuseLight*.12)*(.75+.9*surfaceNormal.x+.25*surfaceNormal.y)*mix(.25,1.,nk)');f('vec3( 0.1 )*nk + reflectionSample * 0.9 + reflectionSample * specularLight','reflectionSample*1.08');f('vec3 outgoingLight = albedo;','float gl=max(0.,dot(eyeDirection,normalize(reflect(-sunDirection,normalize(surfaceNormal*vec3(1.,1.6,1.))))));vec3 outgoingLight=albedo+(hz*.5+sunColor*.5)*(pow(gl,420.)*2.2+pow(gl,40.)*.16)*smoothstep(-.02,.05,sunDirection.y);')}water.rotation.x=-PI/2;water.position.y""")
    r("wu.time.value=T*.3;","wu.time.value=T*.3;wu.nk.value=lerp(1,.03,env.night);if(globalThis.FARS)FARS.color.copy(pU.hz.value).multiplyScalar(.62);if(globalThis.FARM)FARM.color.setScalar(lerp(1,.16,env.dark));")
    r("far(o));PBM.push(m)}},50);","far(o));PBM.push(m);globalThis.FARM=m}},50);")
    # ---- a coloured dusk is metered for the sky, and the sea beyond the edge holds its colour
    r("*lerp(1,LT.exp,dy);pU.hk","*lerp(1,LT.exp,dy)*lerp(1,.66,SKY.a*(1-dy));pU.hk")
    r("std({color:'#5b6f78',roughness:.32,metalness:.1})","globalThis.FARS=std({color:'#4a5d66',roughness:.8,metalness:0,envMapIntensity:.42})")
    r("lerp(a[6],b[6],t)*(1+.25*w)","lerp(a[6],b[6],t)*(1-.3*w)");r("m.envMapIntensity=lerp(.6,1.1,rainAmt)","m.envMapIntensity=lerp(.6,.5,rainAmt)");r("m.color.setScalar(lerp(1,.6,rainAmt))","m.color.setScalar(lerp(1,.38,rainAmt))")
    # ---- leaves: Mumbai's trees are a deep green, and a palm frond lets light through
    r("color:new THREE.Color(1.2,1.12,2.15)/*recv*/","color:new THREE.Color(.74,.8,1.35)/*recv*/")
    r("mgM.color.set(5.2,5.6,8.5)","mgM.color.set(3.6,4.1,5.8)")
    r("palmM.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader","palmM.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')")
    r("window.__city={","window.__city={SKY,MOOD,rebake:()=>{baked=-9},")
    return s
if __name__=='__main__':
    f=sys.argv[1];t=open(f).read();open(sys.argv[2] if len(sys.argv)>2 else f,'w').write(apply(t));print('look.py ok')
