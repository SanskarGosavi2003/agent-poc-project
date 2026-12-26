# up93: routes across the whole city. The main-road network in city.json gives the way; inside each area the usual blue line leads to the right edge, and the trip goes on in the next area until you arrive
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
r("function setDest(x,z,n){","""let TRIP=null;
/* way through the city from one spot to another, both in this area's metres: points of the main roads */
function cityWay(x,z,X,Z){const N=CT.N,near=(a,b,st)=>{let m=1e18,k=-1;const fx=sin(pc.h),fz=cos(pc.h);for(let i=0;i<N.length;i++){const n=N[i];if(!n)continue;const u=n[0]-a,v=n[1]-b;let d=hypot(u,v);if(st){if(abs(n[0])>HX-25||abs(n[1])>HZ-25)d+=3e3;if(u*fx+v*fz<0)d+=120}if(d<m){m=d;k=i}}return k},A=near(x,z,1),B=near(X,Z);if(A<0||B<0)return null;
 const C=new Float64Array(N.length).fill(1e18),V=[],H=[],put=(c,n)=>{let i=H.push([c,n])-1;while(i){const p=i-1>>1;if(H[p][0]<=c)break;H[i]=H[p];i=p}H[i]=[c,n]},pop=()=>{const q=H[0],l=H.pop();if(H.length){let i=0;for(;;){let j=2*i+1;if(j>=H.length)break;if(j+1<H.length&&H[j+1][0]<H[j][0])j++;if(H[j][0]>=l[0])break;H[i]=H[j];i=j}H[i]=l}return q};
 C[A]=0;put(0,A);while(H.length){const[c,n]=pop();if(n==B)break;if(c>C[n])continue;for(const e of N[n][2]){const m=e.a==n?e.b:e.a,d=c+e.w;if(d<C[m]){C[m]=d;V[m]=[n,e];put(d,m)}}}if(C[B]>1e17)return null;
 const S=[];let L=0;for(let n=B;n!=A;){const[p,e]=V[n];S.push([e,e.a==p]);L+=e.L;n=p}S.reverse();const P=[[x,z]];for(const[e,fw]of S){const w=e.p,m=w.length;for(let i=0;i<m;i+=2){const j=fw?i:m-2-i;P.push([w[j]-CT.ox,w[j+1]-CT.oz])}}P.push([X,Z]);return{P,L:L+hypot(P[0][0]-P[1][0],P[0][1]-P[1][1])+hypot(P.at(-1)[0]-P.at(-2)[0],P.at(-1)[1]-P.at(-2)[1])}}
function endTrip(){TRIP=null;MEM.set('l','m3trip',null)}
/* T: {x,z,n} in metres from the centre of Malad */
function startTrip(T,quiet){if(!CT)return false;const X=T.x-CT.ox,Z=T.z-CT.oz;TRIP=T;MEM.set('l','m3trip',JSON.stringify(T));if(abs(X)<HX&&abs(Z)<HZ){T.way=null;navR=plan({x:X,z:Z,n:T.n});if(navR){rtT=1;return true}}
 const W=cityWay(pc.x,pc.z,X,Z);if(!W){endTrip();say('No road route to '+T.n);return false}T.way=W.P;T.L=W.L;let q=null;for(let i=1;i<W.P.length;i++){const[a,b]=W.P[i-1],[c,d]=W.P[i];if(abs(c)<HX&&abs(d)<HZ)continue;let u=1,ax=0,sg=1;if(abs(c)>=HX){u=(Math.sign(c)*HX-a)/(c-a);sg=Math.sign(c)}if(abs(d)>=HZ){const v=(Math.sign(d)*HZ-b)/(d-b);if(abs(c)<HX||v<u){u=v;ax=2;sg=Math.sign(d)}}q=[a+(c-a)*u,b+(d-b)*u,ax,sg];break}
 if(!q)return false;const[ex,ez,ax,sg]=q,E=ax?HZ:HX,al=ax?ex:ez,L=[];for(const o of RD){if(o[2]>5||o[2]<0||o[6]&&0)continue;const p=o.p,n=p.length-3;for(const[k,m,ok]of[[n,n-3,1],[0,3,!o[3]]]){if(!ok||p[k+ax]*sg<E-16||p[m+ax]*sg>=p[k+ax]*sg)continue;const h=hypot(p[k]-p[m],p[k+2]-p[m+2])||1,b=min(h*.7,14);L.push([abs(p[k+(ax?0:2)]-al)+o[2]*4,p[k]+(p[m]-p[k])/h*b,p[k+2]+(p[m+2]-p[k+2])/h*b])}}
 L.sort((a,b)=>a[0]-b[0]);navR=null;for(const[d,a,b]of L.slice(0,8)){navR=plan({x:a,z:b,n:T.n,out:1});if(navR)break}if(!navR){rtO.visible=false;say('No road route to '+T.n);endTrip();return false}rtT=1;if(!quiet)say('Driving to '+T.n+', '+dm(W.L)+'. The route goes on in every area');return true}
function setDest(x,z,n){endTrip();""")
r("if(left<14&&m<20){say('You have reached '+navR.D.n);","if(left<14&&m<20){if(navR.D.out){say('Straight on, the route continues in the next area');navR=null;rtO.visible=false;return}endTrip();say('You have reached '+navR.D.n);")
# the network as nodes and edges
r("CT=M;FM.ask?.()};","""const N=M.N=[],sp=[1,1.1,1.35,1.8];M.ox=ox;M.oz=oz;q.roads.forEach((R,k)=>R.forEach((w,i)=>{const a=q.ends?.[k][2*i]??-1,b=q.ends?.[k][2*i+1];if(a<0)return;let L=0;for(let j=2;j<w.length;j+=2)L+=hypot(w[j]-w[j-2],w[j+1]-w[j-1]);const e={a,b,p:w,L,w:L*sp[k]};(N[a]??=[w[0]-ox,w[1]-oz,[]])[2].push(e);(N[b]??=[w.at(-2)-ox,w.at(-1)-oz,[]])[2].push(e)}));for(let i=0;i<N.length;i++)N[i]??=null;CT=M;FM.ask?.();
 if(mode=='drive'){let T=null;try{T=JSON.parse(MEM.get('l','m3trip'))}catch{}if(T&&isFinite(T.x)&&isFinite(T.z)&&typeof T.n=='string')startTrip({x:T.x,z:T.z,n:T.n},1)}else MEM.set('l','m3trip',null)};
const tripTo=h=>({x:h[2]+CT.ox,z:h[3]+CT.oz,n:h[0]});""")
r("const R=prev||navR;if(R){","if(TRIP?.way){g.strokeStyle='#6fa8f5';g.lineWidth=5/s;g.beginPath();for(const p of TRIP.way)g.lineTo(p[0],p[1]);g.stroke()}const R=prev||navR;if(R){")
r('<button id="fme" hidden>Stop</button>','<button id="fme" hidden>Stop</button><button id="fmj" hidden>Jump there</button>')
r("$('fme').onclick=()=>{navR=null;","$('fmj').onclick=()=>{const h=FM.pick;if(!h?.sq)return;endTrip();navR=null;FM.close();goTo(h)};$('fme').onclick=()=>{endTrip();navR=null;")
r("idle=()=>{FM.pick=prev=null;","idle=()=>{$('fmj').hidden=true;FM.pick=prev=null;")
r("$('fmg').textContent='Start';text(h[0],(SQL.find(q=>q[0]==h.sq[0]&&q[1]==h.sq[1])?.[2]??'Mumbai')+' · Start puts your car there');","$('fmj').hidden=false;$('fmg').textContent='Drive there';{const f=me(),w=CT?.N&&cityWay(f[0],f[1],h[2],h[3]);text(h[0],(SQL.find(q=>q[0]==h.sq[0]&&q[1]==h.sq[1])?.[2]??'Mumbai')+(w?' · '+dm(w.L)+' by road':''));if(!w)$('fmg').hidden=true}")
r("ask();return}FM.pick=h;","ask();return}$('fmj').hidden=true;FM.pick=h;")
r("if(h.sq){FM.close();goTo(h);return}","if(h.sq){const T=tripTo(h);FM.close();if(mode!='drive')setMode('drive');startTrip(T);return}")
r("text('Driving to '+navR.D.n,dm(navR.L-(navR.s||0))+' left')","text('Driving to '+navR.D.n,dm(navR.L-(navR.s||0))+(navR.D.out?' to the next area':' left'))")
r("rt:()=>navR,","rt:()=>navR,trip:()=>TRIP,startTrip,cityWay,ct:()=>CT,")
open(f,'w').write(t)
