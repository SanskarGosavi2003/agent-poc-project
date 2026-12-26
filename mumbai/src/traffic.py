# traffic.py: small roundabouts work as such: vehicles on the ring go first, and nobody enters a ring that has no room. Without this Regal Circle locked up. Called by engine.py step 8.
RING="""/* one-way rings up to 170 m round */
{const A=e=>Math.atan2(e.d1[0]*e.d0[1]-e.d1[1]*e.d0[0],e.d1[0]*e.d0[0]+e.d1[1]*e.d0[1]),J=(e,x)=>Math.atan2(e.d1[0]*x.d0[1]-e.d1[1]*x.d0[0],e.d1[0]*x.d0[0]+e.d1[1]*x.d0[1]);let n=0;
 for(const s of DE){if(s.op||s.k>4||s.rg||s.L>45)continue;const go=(P,L,t)=>{const e=P.at(-1);for(const x of nodes[e.b].out){if(x.op||x.k>4||x.L>45||L+x.L>170||Math.abs(J(e,x))>1.25)continue;const T=t+J(e,x)-A(x);if(x===s){if(P.length>3&&Math.abs(Math.abs(T)-2*PI)<.5){n++;for(const q of P){q.rg=n;nodes[q.b].rg=n;nodes[q.b].sig=null}return true}continue}if(P.includes(x)||P.length>13)continue;if(go([...P,x],L+x.L,T))return true}return false};go([s],s.L,0)}
 globalThis.RINGS=n}
"""
def apply(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
    r("const CY=34,ph=(N,d)=>",RING+"const ringHold=(c,N,e)=>{const x=c.nx;if(!x||!x.rg||e.rg===x.rg)return false;const T=x.ln[c.nl],o=T[T.length-1];if(o&&o.s-(o.len+c.len)/2<c.len+4&&o.v<2.5)return true;if(c.q>14)return false;for(const q of N.inn??[]){if(q.rg!==x.rg)continue;for(const A of q.ln){const o=A[0];if(o&&o.nx===x&&(o.v>.6&&(q.L-o.s)/o.v<2.4||q.L-o.s<6))return true}}return false};\nconst CY=34,ph=(N,d)=>")
    r("if(d<12&&d>1.5&&e.k>N.k&&giveWay(c,N,e))","if(d<14&&N.rg&&ringHold(c,N,e))gap=min(gap,max(.1,d-c.len/2-1));else if(d<12&&d>1.5&&e.k>N.k&&!e.rg&&giveWay(c,N,e))")
    # a street that is full is the last choice, and whoever waits first in line for a full street takes another one that has room
    r("if(x.ln.every(q=>q.length&&q.at(-1).s<9&&q.at(-1).v<.5))s-=1.5;","if(x.ln.every(full))s-=4.5;")
    r("function choose(c){","const full=q=>q.length&&q.at(-1).s<9&&q.at(-1).v<.5,detour=c=>{const e=c.e,d=e.L-c.s;if(!full(c.nx.ln[c.nl])||d<c.B&&c.x!=null&&hypot(c.x-camera.position.x,c.z-camera.position.z)<110)return;if(nodes[e.b].out.some(x=>x!==e.op&&!x.dead&&(c.t!=3&&!BIGV.has(c.V.k)||x.k<4)&&!x.ln.every(full)))choose(c)};\nfunction choose(c){")
    r("if(c.v<.5)wait++;else moving++;","if(c.v<.5)wait++;else moving++;if(!i&&c.nx&&c.q>5&&(c.dt=(c.dt||0)-dt)<=0){c.dt=3;detour(c)}")
    return s
