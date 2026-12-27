/* fly.js: runs in a worker with its own canvas, so it keeps moving while the page builds the city. Draws the light model of mumbai/src/fly.py and flies from high above Mumbai down to the car.
in: {c canvas, w,h,r size, X,Z,A the car in city metres and its heading, T expected waiting time ms, still}  {t:'land'}  {t:'size',w,h,r}   out: 'up' first picture shown, 'landed' */
let g,W=1,H=1,R=1,S=null,t0=0,M=null,B=null,Q=null,land=0,from=null,upSent=0,bt=0,dead=0;const {sin,cos,min,max,exp,PI,log,hypot}=Math;
const HEAD=`#version 300 es
precision highp float;uniform mat4 V;uniform vec3 E;uniform vec4 G;uniform sampler2D K;uniform float P,T;
vec2 at(vec2 p){return texture(K,(p-G.xy)/G.zw).rg;}float up(vec2 p){return at(p).g*510.;}
const vec3 HZ=vec3(.80,.87,.90);`,FOG=`vec3 fog(vec3 c,vec3 p){float d=length(p-E);float r=length((p.xz-vec2(3500.,12500.))*vec2(1.,.72));return mix(c,HZ,clamp(max(1.-exp(-d*d/1.1e10),smoothstep(10500.,16200.,r)),0.,1.));}`;
const prog=(v,f)=>{const p=g.createProgram();for(const[t,s]of[[g.VERTEX_SHADER,HEAD+v],[g.FRAGMENT_SHADER,HEAD+FOG+'out vec4 o;'+f]]){const s0=g.createShader(t);g.shaderSource(s0,s);g.compileShader(s0);if(!g.getShaderParameter(s0,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(s0));g.attachShader(p,s0)}g.linkProgram(p);const u={};for(const n of['V','E','G','K','P','T'])u[n]=g.getUniformLocation(p,n);return{p,u}};
const get=async n=>new Uint8Array(await new Response((await fetch(n)).body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
const attr=(va,i,data,n,type,norm)=>{g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,data,g.STATIC_DRAW);g.enableVertexAttribArray(i);g.vertexAttribPointer(i,n,type,norm,0,0);g.vertexAttribDivisor(i,1)};
/* columns one after the other → rows */
const rows=(A,n,k)=>{const o=new A.constructor(n*k);for(let j=0;j<k;j++)for(let i=0;i<n;i++)o[i*k+j]=A[j*n+i];return o};
let PT,PR,PB,tex,vr=[],vb,nb=0;
function roads(s,c,n){const va=g.createVertexArray();g.bindVertexArray(va);attr(va,0,rows(s,n,4),4,g.SHORT,false);attr(va,1,c,1,g.UNSIGNED_BYTE,false);vr.push([va,n])}
async function init(c){g=c.getContext('webgl2',{antialias:true,alpha:false,powerPreference:'low-power'});if(!g)throw Error('no webgl2');
 const a=get('fly0.bin'),b=get('fly1.bin');
 PT=prog(`out vec3 p;out vec2 q;void main(){vec2 i=vec2(gl_VertexID>>1,gl_InstanceID+(gl_VertexID&1));q=G.xy+(i+.5)*100.;p=vec3(q.x,up(q),q.y);gl_Position=V*vec4(p,1.);}`,
  `in vec3 p;in vec2 q;void main(){float l=at(q).r;float w=fwidth(l)*.8+.02;float k=smoothstep(.5-w,.5+w,l);float e=100.;vec3 n=normalize(vec3(up(q-vec2(e,0))-up(q+vec2(e,0)),e*1.1,up(q-vec2(0,e))-up(q+vec2(0,e))));float s=.55+.5*max(0.,dot(n,normalize(vec3(-.5,.75,-.45))));
  float h=p.y;vec3 c=mix(vec3(.70,.69,.60),vec3(.38,.50,.30),smoothstep(14.,60.,h));c*=s;vec3 z=mix(vec3(.17,.40,.48),vec3(.36,.60,.63),smoothstep(.0,.5,l));o=vec4(fog(mix(z,c,k),p),1.);}`);
 PR=prog(`layout(location=0)in vec4 s;layout(location=1)in float c;out vec3 p;out float k;void main(){vec2 a=s.xy,b=s.zw;a.y+=13000.;b.y+=13000.;vec2 d=normalize(b-a),n=vec2(-d.y,d.x);float e=float(gl_VertexID&1);vec2 m=mix(a-d*4.,b+d*4.,e);float y=up(m)+1.5;float D=length(vec3(m.x,y,m.y)-E);float w=max(c<.5?13.:c<1.5?10.:7.,D*P*(c<1.5?1.1:.6));m+=n*w*(gl_VertexID>1?1.:-1.)*.5;p=vec3(m.x,y,m.y);k=c;gl_Position=V*vec4(p,1.);gl_Position.z-=.0012*gl_Position.w;}`,
  `in vec3 p;in float k;void main(){o=vec4(fog(k<1.5?vec3(1.,.83,.48):vec3(.95,.94,.90),p),1.);}`);
 PB=prog(`layout(location=0)in vec2 s;layout(location=1)in vec4 z;layout(location=2)in vec3 c;out vec3 p;out vec3 k;
  const vec3 Q[30]=vec3[30](vec3(-1,0,1),vec3(1,0,1),vec3(1,1,1),vec3(-1,0,1),vec3(1,1,1),vec3(-1,1,1),vec3(1,0,-1),vec3(-1,0,-1),vec3(-1,1,-1),vec3(1,0,-1),vec3(-1,1,-1),vec3(1,1,-1),vec3(1,0,1),vec3(1,0,-1),vec3(1,1,-1),vec3(1,0,1),vec3(1,1,-1),vec3(1,1,1),vec3(-1,0,-1),vec3(-1,0,1),vec3(-1,1,1),vec3(-1,0,-1),vec3(-1,1,1),vec3(-1,1,-1),vec3(-1,1,1),vec3(1,1,1),vec3(1,1,-1),vec3(-1,1,1),vec3(1,1,-1),vec3(-1,1,-1));
  const vec3 N[5]=vec3[5](vec3(0,0,1),vec3(0,0,-1),vec3(1,0,0),vec3(-1,0,0),vec3(0,1,0));
  void main(){vec2 m=vec2(s.x,s.y+13000.);float r=fract(sin(float(gl_InstanceID)*12.9898)*43758.5);float gr=smoothstep(0.,1.,clamp(T*1.1-r*.9,0.,1.));vec3 v=Q[gl_VertexID]*vec3(z.x,z.z*1.5*gr,z.y);float a=z.w/255.*3.14159265;vec2 u=vec2(cos(a),sin(a));p=vec3(m.x+u.x*v.x-u.y*v.z,up(m)+v.y,m.y+u.y*v.x+u.x*v.z);vec3 n=N[gl_VertexID/6];n=vec3(u.x*n.x-u.y*n.z,n.y,u.y*n.x+u.x*n.z);k=mix(vec3(.86,.83,.76),c,.45)*(.52+.52*max(0.,dot(n,normalize(vec3(-.5,.75,-.45)))))*(v.y<.5&&n.y<.5?.8:1.);gl_Position=V*vec4(p,1.);}`,
  `in vec3 p;in vec3 k;void main(){o=vec4(fog(k,p),1.);}`);
 g.enable(g.DEPTH_TEST);const d=await a,hl=new DataView(d.buffer).getUint32(0,true);M=JSON.parse(new TextDecoder().decode(d.subarray(4,4+hl)));let o=4+hl;const n=M.w*M.d,px=new Uint8Array(n*2);for(let i=0;i<n;i++){px[i*2]=d[o+i];px[i*2+1]=d[o+n+i]}o+=2*n;
 S.y=px[2*(Math.floor((S.Z-M.z0)/M.c)*M.w+Math.floor((S.X-M.x0)/M.c))+1]*2||0;
 tex=g.createTexture();g.bindTexture(g.TEXTURE_2D,tex);g.pixelStorei(g.UNPACK_ALIGNMENT,1);g.texImage2D(g.TEXTURE_2D,0,g.RG8,M.w,M.d,0,g.RG,g.UNSIGNED_BYTE,px);for(const[k,v]of[[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,k,v);
 roads(new Int16Array(d.slice(o,o+M.n*8).buffer),d.slice(o+M.n*8,o+M.n*9),M.n);t0=performance.now();frame();
 b.then(d=>{if(dead)return;const v=new DataView(d.buffer),n=v.getUint32(0,true);let o=4;const p=new Int16Array(d.slice(o,o+n*4).buffer),z=d.slice(o+=n*4,o+n*4),c=d.slice(o+=n*4,o+n*3);o+=n*3;o+=(4-o%4)%4;vb=g.createVertexArray();g.bindVertexArray(vb);attr(vb,0,rows(p,n,2),2,g.SHORT,false);attr(vb,1,rows(z,n,4),4,g.UNSIGNED_BYTE,false);attr(vb,2,rows(c,n,3),3,g.UNSIGNED_BYTE,true);nb=n;bt=performance.now();const m=v.getUint32(o,true);o+=4;roads(new Int16Array(d.slice(o,o+m*8).buffer),d.slice(o+m*8,o+m*9),m)}).catch(()=>{})}
const raf=self.requestAnimationFrame?f=>self.requestAnimationFrame(f):f=>setTimeout(f,16),mix=(a,b,t)=>a+(b-a)*t,ease=t=>t*t*(3-2*t);
function where(t){const s=min(1,t/900),e=S.still?.62:.86*(1-exp(-2.3*max(0,t-500*s)/S.T)),k=ease(min(1,e*1.9));let da=(S.A-PI)%(2*PI);if(da>PI)da-=2*PI;if(da<-PI)da+=2*PI;
 return{x:mix(W>H?500:3300,S.X,k),z:mix(14500,S.Z,k),y:S.y*k,d:exp(mix(log(W<H?62000:44000),log(260),e)),p:mix(1.12,.5,e),a:PI+da*ease(min(1,e*1.15))+(S.still?0:.02*t/1000*e)}}
function frame(){if(dead)return;const now=performance.now(),t=now-t0;let v=where(t);
 if(land){from??=v;const u=min(1,(now-land)/(S.still?1:1250)),k=ease(u);let da=(S.A-from.a)%(2*PI);if(da>PI)da-=2*PI;if(da<-PI)da+=2*PI;v={x:mix(from.x,S.X,ease(min(1,u*1.5))),z:mix(from.z,S.Z,ease(min(1,u*1.5))),y:mix(from.y,S.y+1.5,k),d:exp(mix(log(from.d),log(11),k)),p:mix(from.p,.2,k*k),a:from.a+da*k};if(u>=1&&land>0){land=-1;postMessage('landed')}if(land<0)return}
 const c=g.canvas,w=max(1,Math.round(W*R)),h=max(1,Math.round(H*R));if(c.width!=w||c.height!=h){c.width=w;c.height=h}g.viewport(0,0,w,h);g.clearColor(.80,.87,.90,1);g.clear(g.COLOR_BUFFER_BIT|g.DEPTH_BUFFER_BIT);
 const E=[v.x-sin(v.a)*cos(v.p)*v.d,v.y+sin(v.p)*v.d,v.z-cos(v.a)*cos(v.p)*v.d],F=[v.x-E[0],v.y-E[1],v.z-E[2]],l=hypot(...F);for(let i=0;i<3;i++)F[i]/=l;const rx=-F[2],rz=F[0],rl=hypot(rx,rz),r=[rx/rl,0,rz/rl],U=[r[1]*F[2]-r[2]*F[1],r[2]*F[0]-r[0]*F[2],r[0]*F[1]-r[1]*F[0]],f=1/Math.tan(.42),as=w/h,n=max(1,v.d*.04),fr=140000,dot=a=>-(a[0]*E[0]+a[1]*E[1]+a[2]*E[2]),A=(fr+n)/(n-fr),C=2*fr*n/(n-fr),fd=-dot(F);
 const V=[f/as*r[0],f*U[0],-A*F[0],F[0],f/as*r[1],f*U[1],-A*F[1],F[1],f/as*r[2],f*U[2],-A*F[2],F[2],f/as*dot(r),f*dot(U),A*fd+C,-fd];
 const use=o=>{g.useProgram(o.p);g.uniformMatrix4fv(o.u.V,false,V);g.uniform3fv(o.u.E,E);g.uniform4f(o.u.G,M.x0,M.z0,M.w*M.c,M.d*M.c);g.uniform1i(o.u.K,0);g.uniform1f(o.u.P,2/(f*h)*R);g.uniform1f(o.u.T,(now-bt)/1600)};
 g.bindVertexArray(null);use(PT);g.drawArraysInstanced(g.TRIANGLE_STRIP,0,2*M.w-2,M.d-1);use(PR);for(const[a,n]of vr){g.bindVertexArray(a);g.drawArraysInstanced(g.TRIANGLE_STRIP,0,4,n)}if(nb){use(PB);g.bindVertexArray(vb);g.drawArraysInstanced(g.TRIANGLES,0,30,nb)}
 if(!upSent){upSent=1;raf(()=>postMessage('up'))}raf(frame)}
onmessage=e=>{const m=e.data;if(m.c){W=m.w;H=m.h;R=m.r;S=m;S.y=0;init(m.c).catch(x=>{dead=1;postMessage('no '+x)})}else if(m.t=='land'){if(!t0)postMessage('landed');else land=performance.now()}else if(m.t=='size'){W=m.w;H=m.h;R=m.r}};
