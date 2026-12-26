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
const MOOD=(()=>{const n=(h,k=1)=>{const c=new THREE.Color(h),l=.3*c.r+.6*c.g+.1*c.b;return c.multiplyScalar(k/l)};return{real:null,clear:[n('#3f86c8'),n('#a9d3e6'),n('#fff3e2'),.55],golden:[n('#7f9ab8'),n('#ffbd6b'),n('#ffc987'),.8],pink:[n('#8f8fd0'),n('#ff9fb8'),n('#ffc0b4'),.85],purple:[n('#6c5cc0'),n('#d295d8'),n('#f0bfe0'),.88],blazing:[n('#7a6a9c'),n('#ff7a48'),n('#ffa070'),.9],misty:[n('#b9bfc2'),n('#d9d6cc'),n('#f4eee2'),.85]}})();
const SKY={k:MEM.get('l','m3sky')??'real',day:0,last:0,z:new THREE.Color,h:new THREE.Color,s:new THREE.Color,a:0};if(!(SKY.k in MOOD))SKY.k='real';
function mood(h){if(h<SKY.last-12)SKY.day++;SKY.last=h;const lit=smooth(5.2,6.2,h)*(1-smooth(18.7,19.7,h));let k=SKY.k,a;if(k=='real'){/* no two evenings alike: mostly gold, now and then pink, purple or ablaze */const q=(floor(Date.now()/864e5)*7+SKY.day*5+(h>12?3:0))%11;k=['golden','pink','golden','purple','golden','blazing','clear','pink','golden','misty','purple'][q];a=max(1-abs(h-6.35)/1.1,1-abs(h-18.35)/1.25,0)*.8}else a=MOOD[k][3]*(.18+.82*lit);const M=MOOD[k];SKY.z.copy(M[0]);SKY.h.copy(M[1]);SKY.s.copy(M[2]);SKY.a=a*(1-rainAmt)}
function photoSky(h){mood(h);""")
    r("pU.sc.value.copy(a[4]).lerp(b[4],t);","pU.sc.value.copy(a[4]).lerp(b[4],t);{const m=SKY.a,c=pU.hz.value,l=.3*c.r+.6*c.g+.1*c.b;pU.ma.value=m;c.r=lerp(c.r,l*SKY.h.r,m*.8);c.g=lerp(c.g,l*SKY.h.g,m*.8);c.b=lerp(c.b,l*SKY.h.b,m*.8);const s=pU.sc.value;s.r*=lerp(1,SKY.s.r,m*.5);s.g*=lerp(1,SKY.s.g,m*.5);s.b*=lerp(1,SKY.s.b,m*.5);pU.cl.value=dy*(1-w)*(1-m)}")
    r("hk:{value:0},dg:{value:1}};","hk:{value:0},dg:{value:1},mz:{value:SKY.z},mh:{value:SKY.h},ma:{value:0},cl:{value:0}};")
    r("const PF=`varying vec3 d;uniform float hk,dg;","const PF=`varying vec3 d;uniform float hk,dg,ma,cl;uniform vec3 mz,mh;")
    r("if(ev<.5)c*=dg;}","if(ev<.5)c*=dg;{float hi=max(c.r,max(c.g,c.b)),bl=smoothstep(.12,.5,(hi-min(c.r,min(c.g,c.b)))/(hi+.001));c*=mix(vec3(1.),vec3(.74,1.08,1.06),cl*bl);if(ma>0.){float L=dot(c,vec3(.3,.6,.1));vec3 g=mix(mh,mz,smoothstep(.02,.6,v.y)*(.35+.65*bl));g=mix(g,mh,.6*pow(max(0.,dot(v,uD)),4.));c=mix(c,L*g,ma);}}}")
    i=s.index("const MOOD=");j=s.index("function mood(h)");b=s[i:j];s=s[:i]+s[j:];r("const pU={a:{value:skT[0]}",b+"const pU={a:{value:skT[0]}")
    r("$('hour').oninput=","$('sky').onclick=()=>{const K=Object.keys(MOOD);SKY.k=K[(K.indexOf(SKY.k)+1)%K.length];MEM.set('l','m3sky',SKY.k);$('sky').textContent='Sky: '+SKY.k;baked=-9};$('sky').textContent='Sky: '+SKY.k;$('hour').oninput=")
    # ---- light: the shade takes its colour from the sky, corners go properly dark
    r("c=mix(vec3(l)*vec3(1.03,1.,.95),c,.42);","c=mix(vec3(l),c,.66);")
    r("ao:[.4,.43,.5]","ao:[.2,.235,.31]")
    # ---- leaves: Mumbai's trees are a deep green, and a palm frond lets light through
    r("color:new THREE.Color(1.2,1.12,2.15)/*recv*/","color:new THREE.Color(.74,.8,1.35)/*recv*/")
    r("mgM.color.set(5.2,5.6,8.5)","mgM.color.set(3.6,4.1,5.8)")
    r("palmM.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader","palmM.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')")
    r("window.__city={","window.__city={SKY,MOOD,rebake:()=>{baked=-9},")
    return s
if __name__=='__main__':
    f=sys.argv[1];t=open(f).read();open(sys.argv[2] if len(sys.argv)>2 else f,'w').write(apply(t));print('look.py ok')
