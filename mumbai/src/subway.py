# subway.py: road underpasses outside Malad. Milan Subway (area 0_-3): P V Avsare Marg dips under the seven Western and Harbour line tracks and comes up on both arms by the highway.
# Re-uses the walls, ceiling and signs that up40.py made for the Malad underpass; called by engine.py after tracks.py.
import re
SETUP="""const SUBW=[];if(SQ[0]==0&&SQ[1]==-3){/* [from, to] junctions; every piece runs west so that the footpath stays on the south side; D: metres east of the west mouth, <0 on the west ramp */
 const S=t=>(t=clamp(t,0,1),t*t*(3-2*t)),DP=4.1,W0=2,E0=42.5,WL=61,EL=57,MID=61.8,find=(a,b)=>RD.find(r=>r[2]<5&&!r[6]&&(r[0]==a&&r[1]==b||r[0]==b&&r[1]==a)&&(r[4]=='Milan Subway'||/Avsare/.test(r[4])||a==4627)),
 Q=[[4418,4342,d=>DP*(1-S((d-1)/WL)),0],[4536,4418,d=>DP*(1-S((MID-d-E0)/EL)),1],[4617,4536,(d,L)=>DP*(1-S((L-d+MID-E0)/EL)),0],[4627,4536,(d,L)=>DP*(1-S((L-d+MID-E0)/EL)),0]].map(q=>[find(q[0],q[1]),...q]);
 if(Q.every(q=>q[0]))for(const[r,a,b,h,mid]of Q){let c=r[5];if(r[0]!=a){const o=[];for(let i=c.length-2;i>=0;i-=2)o.push(c[i],c[i+1]);c=o;r[0]=a;r[1]=b}
  const C=[],Y=[],P=[];let L=0;for(let i=0;i<c.length/2;i++){if(i){const l=hypot(c[2*i]-c[2*i-2],c[2*i+1]-c[2*i-1])/10,m=max(1,Math.round(l/2.5));for(let q=1;q<=m;q++)P.push([lerp(c[2*i-2],c[2*i],q/m),lerp(c[2*i-1],c[2*i+1],q/m),L+l*q/m]);L+=l}else P.push([c[0],c[1],0])}
  for(const[x,z,d]of P){C.push(x,z);Y.push(ter(x/10,z/10)-h(d,L))}r[5]=C;r[6]=Y;r.sub=mid?[L-E0,L-W0]:[1e9,-1e9];r.nf=a==4627;SUBW.push(r)}
 else console.warn('Milan Subway: streets not found')}"""
SUBC="const SUBC=(x,z)=>{if(!SUBW.length||x<-90||x>0||z<-1730||z>-1680)return 1e9;const c=nearSeg(x,z,q=>q.sub);if(!c||c.d>2.2)return 1e9;const r=c.r,d=r.sl[c.i]+c.t*(r.sl[c.i+1]-r.sl[c.i]);return d>r.sub[0]-1&&d<r.sub[1]+1?c.y+.34+3.3:1e9};"
BOX="x>-140&&x<48&&z>-1730&&z<-1675"
def apply(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
    i=s.index("const SUBW=[];");e="r.sub=[s0,s1];SUBW.push(r)}";j=s.index(e,i)+len(e);s=s[:i]+SETUP+s[j:]
    r("(wp.xz-vec2(660.,-345.))/vec2(200.,80.)","(wp.xz-vec2(-150.,-1750.))/vec2(200.,80.)")
    r("(a[0]-660)*6,(a[1]+345)*6","(a[0]+150)*6,(a[1]+1750)*6")
    r('OL=-(w+1.95),','OL=-(w+(r.nf?.4:1.95)),')
    r('qt.add([b[0],y,b[1]],[a[0],y,a[1]],[a[0],y+1.05,a[1]],[b[0],y+1.05,b[1]])','qt.add([a[0],y,a[1]],[b[0],y,b[1]],[b[0],y+1.05,b[1]],[a[0],y+1.05,a[1]])')
    # where the two arms part, no wall of one stands in the other
    r("for(const r of SUBW){const p=r.p,n=p.length/3,[s0,s1]=r.sub,","for(const r of SUBW){const free=(i,o)=>{const a=off(r.p,i,o),b=off(r.p,i+1,o);return !SUBW.some(q=>q!==r&&[a,b].some(v=>{for(let k=0;k<q.p.length/3-1;k++){const x=q.p[k*3],z=q.p[k*3+2],dx=q.p[k*3+3]-x,dz=q.p[k*3+5]-z,t=((v[0]-x)*dx+(v[1]-z)*dz)/(dx*dx+dz*dz);if(t>=0&&t<=1&&hypot(v[0]-x-dx*t,v[1]-z-dz*t)<q.w/2+.35)return true}return false}))};const p=r.p,n=p.length/3,[s0,s1]=r.sub,")
    r("for(const o of[OL,OR]){const ya=","for(const o of[OL,OR]){if(!free(i,o))continue;const ya=")
    r("const e=-w-.12,ha=","if(!r.nf&&free(i,OL+.6)&&free(i,-w-.4)){const e=-w-.12,ha=");r("at(i,e-.06,ha+1.05),0,1,l/1.25);","at(i,e-.06,ha+1.05),0,1,l/1.25)}")
    r("qf.add(at(i,w-.02,rd(i)-.02)","if(free(i,OR-.1))qf.add(at(i,w-.02,rd(i)-.02)") if s.count("qf.add(at(i,w-.02,rd(i)-.02)")==1 else None
    r("for(const[i,f]of[[I0,-1],[I1,1]]){","if(s1>s0)for(const[i,f]of[[I0,-1],[I1,1]]){")
    r("const i=min(n-2,I0+3),a=off(p,i,OL+.03)","if(s1<s0)continue;const i=min(n-2,I0+3),a=off(p,i,OL+.03)")
    r("p[i*3]<p[I00*3]&&p[i*3]<766","false");r("const WS=p[i*3]<766;","const WS=false;")
    r("const SUBC=()=>1e9;",SUBC)
    s,k=re.subn(r"const inCut=\(x,z\)=>SUBW\.length>0&&(false&&)+",lambda m:"const inCut=(x,z)=>SUBW.length>0&&"+BOX+"&&",s);assert k==1
    s,k=re.subn(r"function cutOut\(p,dt\)\{return;if\([^)]*\)return;","function cutOut(p,dt){if(!SUBW.length||p.x<-140||p.x>48||p.z<-1730||p.z>-1675)return;",s);assert k==1
    return s
