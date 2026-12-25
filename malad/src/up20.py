# flyover decks get real vertical curves: resampled every 6 m, dips between crossings filled, crests rounded, ends pinned to the road they meet
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const nodes=[],lampA=[],piers=[];\n","""const nodes=[],lampA=[],piers=[];
{const V=[],N={},gnd=new Set;for(const r of RD)if(!r[6]&&r[2]<8){gnd.add(r[0]);gnd.add(r[1])}
 for(const r of RD){if(!r[6])continue;const c=r[5],h=r[6],n=h.length,C=[],id=[];const put=(x,z,y,node)=>{C.push(x,z);const X=x/10,Z=z/10;if(node!=null&&N[node]!=null){id.push(N[node]);return}const g=ter(X,Z);V.push({x:X,z:Z,y:max(y+g-ter0(X,Z),g),g,nb:[],fix:node!=null&&gnd.has(node)});if(node!=null)N[node]=V.length-1;id.push(V.length-1)};
  put(c[0],c[1],h[0],r[0]);for(let i=0;i<n-1;i++){const dx=c[2*i+2]-c[2*i],dz=c[2*i+3]-c[2*i+1],m=max(1,Math.round(hypot(dx,dz)/60));for(let k=1;k<=m;k++)put(c[2*i]+dx*k/m,c[2*i+1]+dz*k/m,lerp(h[i],h[i+1],k/m),k==m&&i==n-2?r[1]:null)}
  for(let i=1;i<id.length;i++){V[id[i]].nb.push(id[i-1]);V[id[i-1]].nb.push(id[i])}r[5]=C;r.ids=id}
 for(const v of V){v.y0=v.y;if(v.nb.length<2)v.fix=true}
 for(let q=0;q<70;q++){const Y=V.map(v=>{if(v.fix)return v.y;let t=0;for(const i of v.nb)t+=V[i].y;return max(v.y*.35+t/v.nb.length*.65,v.g)});V.forEach((v,i)=>v.y=q<60?clamp(Y[i],v.y0-.3,v.y0+1.3):Y[i])}
 for(const r of RD)if(r.ids){r[6]=r.ids.map(i=>V[i].y);delete r.ids}}
""")
r("p.push(x,lf?max(lf[i]+g-ter0(x,z),g):g,z)}","p.push(x,lf?lf[i]:g,z)}")
# the deck you are on is the one under you, not the one whose height happens to match the last frame
r("function surf(x,z,y,not){const g=ter(x,z);let b=null,bd=2.4;","function surf(x,z,y,not){const g=ter(x,z);let b=null,bd=1e9;")
r("e=abs(yy-y)+(r[6]?0:.05);if(e<bd)","dy=abs(yy-y),e=(dy<.6?0:dy)+d*.02+(t<=0||t>=1?.3:0);if(dy<2.4&&e<bd)")
open('app.html','w').write(s)
