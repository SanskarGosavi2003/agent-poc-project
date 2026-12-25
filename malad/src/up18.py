# smooth ground: the 40 m survey grid becomes a curved surface on a 13 m grid; roads, decks and buildings follow it
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const [HX,HZ]=base.half,[GR,NX,NZ]=base.grid,TH=base.terrain;","""const [HX,HZ]=base.half,[G0,N0,M0]=base.grid,T0=base.terrain,GF=3,GR=G0/GF,NX=(N0-1)*GF+1,NZ=(M0-1)*GF+1;
// cubic B-spline through a lightly averaged copy of the survey heights: no creases, slopes change gradually
const TH=(()=>{const cl=(v,m)=>v<0?0:v>=m?m-1:v;let A=Float32Array.from(T0);for(let q=0;q<2;q++){const B=new Float32Array(A.length);for(let j=0;j<M0;j++)for(let i=0;i<N0;i++){let t=0;for(let b=-1;b<2;b++)for(let a=-1;a<2;a++)t+=A[cl(j+b,M0)*N0+cl(i+a,N0)]*(a?1:2)*(b?1:2);B[j*N0+i]=t/16}A=B}
 const W=[0,1,2].map(k=>{const t=k/GF,u=1-t;return[u*u*u/6,(3*t*t*t-6*t*t+4)/6,(-3*t*t*t+3*t*t+3*t+1)/6,t*t*t/6]}),X=new Float32Array(NX*M0),O=new Float32Array(NX*NZ);
 for(let j=0;j<M0;j++)for(let i=0;i<NX;i++){const c=i/GF|0,w=W[i%GF];let t=0;for(let a=0;a<4;a++)t+=w[a]*A[j*N0+cl(c+a-1,N0)];X[j*NX+i]=t}
 for(let j=0;j<NZ;j++){const c=j/GF|0,w=W[j%GF];for(let i=0;i<NX;i++){let t=0;for(let a=0;a<4;a++)t+=w[a]*X[cl(c+a-1,M0)*NX+i];O[j*NX+i]=t}}return O})();
function ter0(x,z){const u=clamp((x+HX)/G0,0,N0-1.001),v=clamp((z+HZ)/G0,0,M0-1.001),i=u|0,j=v|0,f=u-i,g=v-j,a=T0[j*N0+i],b=T0[j*N0+i+1],c=T0[(j+1)*N0+i],d=T0[(j+1)*N0+i+1];return(f+g<1?a+(b-a)*f+(c-a)*g:d+(c-d)*(1-f)+(b-d)*(1-g))/10}""")
r("const bg=new Map;BL.forEach(b=>{const c=b[5];","const bg=new Map;BL.forEach(b=>{const c=b[5];{let x=0,z=0;const n=c.length/2;for(let i=0;i<c.length;i+=2){x+=c[i];z+=c[i+1]}x/=10*n;z/=10*n;b[2]+=(ter(x,z)-ter0(x,z))*10}")
r("p.push(x,lf?max(lf[i],g):g,z)}","p.push(x,lf?max(lf[i]+g-ter0(x,z),g):g,z)}")
open('app.html','w').write(s)
