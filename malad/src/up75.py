# up75: street lighting. White LED lamps along every road and lane, and a light map of the whole map so the lamps light
# the ground, walls, trees, people and vehicles instead of painting a patch on the road. No stars, dim city glow in the sky.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
# every lit material reads the lamp maps (ground lamps, then lamps on raised roads)
r("camera.layers.enable(1);\n","""camera.layers.enable(1);
const LGV={x:0,y:0,z:0},LGW=3093,LGH=1645,LGS=2.5,lgTx=()=>{const t=new THREE.DataTexture(new Uint8Array(LGW*LGH*4),LGW,LGH,THREE.RGBAFormat);t.minFilter=t.magFilter=THREE.LinearFilter;t.needsUpdate=true;return t},lgT=lgTx(),lgU=lgTx();
Object.assign(THREE.ShaderLib.physical.uniforms,{lgT:{value:lgT},lgU:{value:lgU},lgV:{value:LGV}});
THREE.ShaderChunk.lights_pars_begin+=`
uniform sampler2D lgT,lgU;uniform vec3 lgV;
float lampAt(sampler2D T,vec3 p,vec3 n){vec4 a=texture2D(T,(p.xz+vec2(3866.,2056.))/vec2(${(LGW*LGS).toFixed(1)},${(LGH*LGS).toFixed(1)}));float h=p.y-(a.g*lgV.y+lgV.z);vec3 d=normalize(vec3((a.b-.5)*40.,7.6-h,(a.a-.5)*40.));return a.r*a.r*3.*smoothstep(-3.5,-1.,h)*smoothstep(17.,5.,h)*(max(0.,dot(n,d))+.22);}`;
THREE.ShaderChunk.lights_fragment_end+=`
#if defined(STANDARD)
if(lgV.x>.001){mat3 lgM=mat3(viewMatrix);vec3 lgP=cameraPosition-vViewPosition*lgM,lgN=normal*lgM;reflectedLight.directDiffuse+=(lampAt(lgT,lgP,lgN)+lampAt(lgU,lgP,lgN))*lgV.x*vec3(.93,.98,1.)*BRDF_Lambert(material.diffuseColor+.05*smoothstep(.85,1.,lgN.y)*(1.-smoothstep(.05,.2,material.diffuseColor.g)));}
#endif`;
""")
# the ground patches go; lamps are collected instead
r("{mat(x,ter(x,z)+.4,z,12,1,12);pool.put('#a87c48')}","LAMPS.push([x,ter(x,z),z,x,z,1,0]);")
r("const POSTS=[],lampP=","const LAMPS=[],POSTS=[],lampP=")
r("&&z<-160)continue;const hi=y-ter(x,z)","&&z<-160){LAMPS.push([x,ter(x,z),z,x,z,k<4?1.25:1.05,0]);continue}const hi=y-ter(x,z)")
r("if(!hit||!up&&isDone(x,z,3))continue;if(!up)y=ter(x,z)+.2;","if(!hit||!up&&isDone(x,z,3)){LAMPS.push([x,y,z,x,z,k<3?2.1:k<4?1.25:1.05,up?1:0]);continue}if(!up)y=ter(x,z)+.2;LAMPS.push([x-sin(a)*2.2,y,z-cos(a)*2.2,x,z,k<2?2.8:k<3?2.1:k<4?1.25:.95,up?1:0]);")
r("lampH.put(k<4?'#ffe2b8':'#ffd49a');mat(x+sin(a)*-2.4,y+.42,z+cos(a)*-2.4,k<4?17:12,1,k<4?17:12);pool.put(k<4?'#ffc98a':'#ffb469')}","""lampH.put('#f4f8ff')}
/* fill the gaps: walk every road and add a lamp wherever the nearest one is too far; lanes get short poles */
{const G=new Map,K=(x,z)=>Math.floor(x/16)+','+Math.floor(z/16),add=(x,z,y,e)=>{const k=K(x,z);(G.get(k)??G.set(k,[]).get(k)).push([x,z,y,e])},near=(x,z,y,d,e)=>{const I=Math.floor(x/16),J=Math.floor(z/16);for(let i=-2;i<3;i++)for(let j=-2;j<3;j++)for(const q of G.get((I+i)+','+(J+j))??[])if(q[3]>e&&abs(q[2]-y)<4&&hypot(q[0]-x,q[1]-z)<d)return 1};for(const q of LAMPS)add(q[0],q[2],q[1],q[5]);
 const JN=new Map,jn=(x,z)=>{const k=Math.floor(x/8)+','+Math.floor(z/8);(JN.get(k)??JN.set(k,[]).get(k)).push([x,z])},nj=(x,z)=>{const I=Math.floor(x/8),J=Math.floor(z/8);for(let i=-1;i<2;i++)for(let j=-1;j<2;j++)for(const q of JN.get((I+i)+','+(J+j))??[])if(hypot(q[0]-x,q[1]-z)<8)return 1};for(const k in nodes)if(nodes[k]?.cnt>2)jn(nodes[k].x,nodes[k].z);for(const r of RD){const p=r.p;for(let i=1;i<p.length/3-1;i++){const a=p[i*3]-p[i*3-3],b=p[i*3+2]-p[i*3-1],c=p[i*3+3]-p[i*3],d=p[i*3+5]-p[i*3+2];if(a*c+b*d<.9*hypot(a,b)*hypot(c,d))jn(p[i*3],p[i*3+2])}}
 const GAP=[17,17,18,18,18,17,18];for(const r of RD){const k=r[2];if(k>6||r.sub||r.L<5)continue;const p=r.p,sl=r.sl,w=r.w/2;let n=0;for(let d=min(4,r.L/2);d<r.L;d+=4){let i=0;while(sl[i+1]<d)i++;const t=(d-sl[i])/(sl[i+1]-sl[i]),X=lerp(p[i*3],p[i*3+3],t),Z=lerp(p[i*3+2],p[i*3+5],t),Y=lerp(p[i*3+1],p[i*3+4],t),g=ter(X,Z),up=Y-g>1;if(near(X,Z,Y,GAP[k],k<3?1.2:k<5?1:.5))continue;
  const dx=p[i*3+3]-p[i*3],dz=p[i*3+5]-p[i*3+2],l=hypot(dx,dz)||1,s=n++%2?1:-1,o=w+(k>4?.45:.6),big=k<4?1:k==4?.8:.62;let put=0;add(X,Z,Y,k<3?2:k<4?1.1:k==4?1.05:.9);/* no pole where cars turn, or beside a lane too slim to pass it */if(!up&&d>6&&d<r.L-6&&r.w>3.6)for(const q of[s,-s]){const x=X-dz/l*o*q,z=Z+dx/l*o*q;if(nj(x,z)||isDone(x,z,3)||x>1100&&x<1225&&z>-412&&z<-160)break;if((nearSeg(x,z,r=>!r[6])?.d??9)<.35||(nearSeg(x,z,o=>!o[6]&&o!==r)?.d??9)<1.3||inside(x,z)||[1.2,2.2].some(e=>inside(X+dz/l*(w+e-1)*q,Z-dx/l*(w+e-1)*q))||POSTS.some(P=>abs(P[0]-x)<7&&abs(P[1]-z)<7))continue;const a=Math.atan2(dz*q,-dx*q)-PI/2,y=ter(x,z)+.1;mat(x,y,z,big,big,big,a);lampP.put('#fff');lampH.put('#f4f8ff');POSTS.push([x,z,.1,y,8*big]);LAMPS.push([x-sin(a)*2.2*big,y,z-cos(a)*2.2*big,x,z,k<2?2.8:k<3?2.1:k<4?1.25:k==4?1.05:.95,0]);put=1;break}
  if(!put)LAMPS.push([X,up?Y:g,Z,X,Z,k<2?2.6:k<3?1.9:k<4?1.25:k==4?1.05:.9,up?1:0])}}}
/* the light map: strength, lamp foot height, mean direction to the lamps */
{let lo=1e9,hi=-1e9;for(const q of LAMPS){lo=min(lo,q[1]);hi=max(hi,q[1])}LGV.y=hi-lo;LGV.z=lo;for(const[T,u]of[[lgT,0],[lgU,1]]){const N=LGW*LGH,W=new Float32Array(N),Y=new Float32Array(N),A=new Float32Array(N),B=new Float32Array(N);for(const[x,y,z,,,e,U]of LAMPS){if(U!=u)continue;const ci=(x+3866)/LGS-.5,cj=(z+2056)/LGS-.5,R0=e<1?22:30,m=R0/LGS;for(let j=max(0,Math.ceil(cj-m));j<=min(LGH-1,cj+m);j++)for(let i=max(0,Math.ceil(ci-m));i<=min(LGW-1,ci+m);i++){const ox=(ci-i)*LGS,oz=(cj-j)*LGS,d=hypot(ox,oz),s=e<1?8.5:11,v=e*Math.pow(1+d*d/s/s,-1.6)*(1-smooth(R0*.7,R0,d));if(v<=0)continue;const n=j*LGW+i;W[n]+=v;Y[n]+=v*y;A[n]+=v*ox;B[n]+=v*oz}}
 const D=T.image.data;for(let n=0;n<N;n++){const w=W[n];if(!w)continue;D[n*4]=255*Math.sqrt(min(1,2.4*(1-Math.exp(-w/2.4))/3));D[n*4+1]=255*clamp((Y[n]/w-lo)/(hi-lo||1),0,1);D[n*4+2]=255*clamp(A[n]/w/40+.5,0,1);D[n*4+3]=255*clamp(B[n]/w/40+.5,0,1)}T.needsUpdate=true}}""")
r("far(pool.mesh(new THREE.PlaneGeometry(1.6,1.6).rotateX(-PI/2),poolM,{cast:false,recv:false}));","")
r("poolM.opacity=env.dark*.34;poolM.visible=env.dark>.03;","LGV.x=env.dark*LT.lamp;")
r("const LT={wide:1,","const LT={lamp:1.75,wide:1,")
# city glow instead of a black starry sky
r("[0,3,.02,.22,'#8ea6de','#121722',2.3]","[0,3,.035,.22,'#a9b4d0','#23262c',2.3]")
for h in('21','24'):r("["+h+",3,.02,.22,'#8ea6de','#121722',2.3]","["+h+",3,.035,.22,'#a9b4d0','#23262c',2.3]")
r("pU.st.value=env.night*(1-w)","pU.st.value=env.night*(1-w)*.12")
r('window.__city={','window.__city={LAMPS,lgT,lgU,LGV,')
open(f,'w').write(t)
