/* how many people are out, by place and hour. These are estimates from the kind of place, not counts:
   w = people on the pavement outside at the busiest hour; the curve scales that through the day. */
const FC={ // hour 0..23, share of peak
 rail:[.06,.02,.01,.02,.1,.25,.5,.8,1,.95,.7,.5,.45,.45,.45,.5,.65,.85,1,1,.9,.65,.4,.18],
 mall:[0,0,0,0,0,0,0,.02,.04,.08,.2,.35,.45,.5,.5,.55,.65,.8,.95,1,1,.8,.35,.08],
 shop:[.01,0,0,0,0,.02,.05,.1,.2,.35,.55,.65,.6,.5,.4,.45,.6,.8,1,1,.9,.55,.2,.05],
 food:[.12,.05,.02,.01,.02,.06,.2,.4,.5,.4,.35,.45,.75,.85,.6,.4,.5,.65,.75,.9,1,.95,.65,.3],
 pray:[0,0,0,.02,.1,.4,.8,.9,.7,.5,.4,.4,.35,.2,.15,.2,.35,.6,.95,1,.8,.4,.1,.02],
 learn:[0,0,0,0,0,.02,.25,1,.6,.25,.2,.35,.8,.75,.35,.35,.6,.7,.5,.3,.15,.03,0,0],
 work:[.01,0,0,0,0,.02,.08,.25,.6,1,.8,.55,.6,.75,.55,.5,.55,.8,.9,.55,.25,.1,.05,.02],
 care:[.1,.08,.06,.06,.06,.1,.2,.4,.6,.9,1,.95,.8,.6,.5,.55,.7,.9,1,.9,.6,.35,.2,.12],
 park:[0,0,0,.02,.15,.7,1,.9,.5,.2,.1,.08,.05,.05,.08,.15,.4,.8,1,.8,.5,.2,.05,0],
 home:[.04,.02,.01,.02,.06,.2,.5,.8,.85,.65,.5,.45,.45,.4,.35,.4,.55,.8,1,.95,.8,.55,.3,.12]};
const FK=Object.keys(FC),FT=[[/train station/,'rail',60],[/transit/,'rail',14],[/shopping mall|department|warehouse club/,'mall',9],[/movie|music venue|performing|event venue|stadium|amusement/,'mall',8],[/fast food|casual|juice|non alcoholic|food service/,'food',7],[/restaurant|cafe|coffee|bar$|lounge/,'food',4],[/food and bev|convenience|pharmacy|fashion|shopping|electronics|store|gifts/,'shop',3.4],[/muslim|hindu|christian|religious/,'pray',7],[/high school|elementary|college|campus/,'learn',16],[/preschool|tutoring|learning|specialty school|education/,'learn',4],[/hospital|clinic|care|diagnos|medic|surgery/,'care',2.6],[/park$|beach/,'park',9],[/bank|financial|office|b2b|manufact|professional|government|police/,'work',1.8],[/event or party|real estate|personal|travel|service|gym|fitness|atm/,'shop',1]],
 BIG=[['Inorbit Mall',-700,1490,'mall',110],['Infiniti Mall',-800,172,'mall',95],['Malad (West) metro',-647,126,'rail',45],['Lower Malad metro',-605,1490,'rail',45],['Valnai metro',-851,-1154,'rail',30],['Bangur Nagar metro',-725,1880,'rail',30],['Malad station west',650,-16,'rail',170],['Malad station east',800,-16,'rail',110],['Dindoshi metro',1705,768,'rail',45],['Kurar metro',1732,-67,'rail',40]];
/* pull of each road, plus passers-by per 100 m for its class */
const PASS=[0,3.2,4,3.6,2.6,1.5,.7],ffAt=(x,z,k,w,sp)=>{const q=nearSeg(x,z,r=>r[2]>0&&r[2]<7&&!r[6]);if(!q||q.d>45)return 0;const r=q.r,d=r.sl[q.i]+q.t*(r.sl[q.i+1]-r.sl[q.i]);(r.ff??=[]).push([d,w,FK.indexOf(k),sp]);return 1};
for(const p of PLC){const t=FT.find(q=>q[0].test(p[1]));if(t&&!/in ?orbit|infiniti/i.test(p[0]))ffAt(p[2],p[3],t[1],t[2],9+t[2])}
for(const[,x,z,k,w]of BIG)for(let i=0;i<8;i++){const a=i*2.4,s=8+i*7;ffAt(x+cos(a)*s,z+sin(a)*s,k,w/8,26)}
const ffC=(k,h)=>{const c=FC[k],a=floor(h)%24;return lerp(c[a],c[(a+1)%24],h-floor(h))};
let ffT=0,ffL=[],ffS=0,ffN=0;
function footfall(h,rain){const c=FK.map(k=>ffC(k,h)*(k=='rail'||k=='mall'?1:1-.6*rain)),X=floor(foc.x/EG),Z=floor(foc.z/EG);ffL=[];ffS=0;for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(const r of eg.get((X+a)+','+(Z+b))??[]){let w=r.L/100*PASS[r[2]]*c[9],n=w;for(const f of r.ff??[])n+=f[1]*c[f[2]];ffS+=n;ffL.push([ffS,r,w,c])}ffN=min(NP,Math.round(ffS))}
function ffPut(p){if(!ffS)return p.r=null;const v=R()*ffS;let a=0,b=ffL.length-1;while(a<b){const m=a+b>>1;ffL[m][0]<v?a=m+1:b=m}const[,r,w,c]=ffL[a];let q=R()*(ffL[a][0]-(a?ffL[a-1][0]:0))-w;p.r=r;p.e={r,rev:0};p.at=null;if(q<0)p.d=R()*r.L;else for(const f of r.ff??[])if((q-=f[1]*c[f[2]])<=0){p.at=f;p.d=clamp(f[0]+(R()+R()-1)*f[3],0,r.L);break}p.d??=R()*r.L;return r}
