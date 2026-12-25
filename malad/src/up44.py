# up44: GMLR Dindoshi - Film City flyover: thick single piers on the median that open into the deck, solid to drive into
import sys
f='app.html';t=open(f).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]);t=t.replace(a,b)
r("if(y-g>3.4)piers.push([x,g,z,y,Math.atan2(p[i*3+3]-p[i*3],p[i*3+5]-p[i*3+2]),w]);d+=26}}",
"if(name?.startsWith('GMLR Dind')){if(a==8886&&y-g>4){const dx=p[i*3+3]-p[i*3],dz=p[i*3+5]-p[i*3+2],l=hypot(dx,dz)||1;piers.push([x-dz/l*5.2,g,z+dx/l*5.2,y,Math.atan2(dx,dz),w,1])}d+=32;continue}if(y-g>3.4)piers.push([x,g,z,y,Math.atan2(p[i*3+3]-p[i*3],p[i*3+5]-p[i*3+2]),w]);d+=26}}")
r("for(const[x,g,z,y,a,w]of piers){if(","for(const[x,g,z,y,a,w,big]of piers){if(big){mat(x,g-1,z,2.5,y-g-1.4,1.8,a);kit.put('#aaa69c');for(let q=0;q<4;q++){mat(x,y-3.1+q*.5,z,3.2+q*1.5,.52,2+q*.12,a);kit.put('#aea99e')}continue}if(")
r("MW=[]","MW=piers.filter(q=>q[6]).flatMap(([x,g,z,y,a])=>{const c=cos(a)*1.25,s=-sin(a)*1.25,e=sin(a)*.9,h=cos(a)*.9,P=[[x-c-e,z-s-h],[x+c-e,z+s-h],[x+c+e,z+s+h],[x-c+e,z-s+h]];return P.map((q,i)=>[...q,...P[(i+1)%4]])})")
r("s=lk?-1:R()<.5?1:-1,LO=","FG=name?.startsWith('GMLR Dind'),s=lk?-1:R()<.5&&!FG?1:-1,LO=")
r("?4:.5;lampA.push(","?4:.5;if(!FG||d>70&&d<L-70)lampA.push(")
# the flyover is open, so the work barricades that up38 put along Vaidya Marg are gone
a=t.index("{const q=new Quads;for(const r of RD){if(r[4]!='General A K Vaidya Marg'");e="q.mesh(std({map:t,roughness:.55,side:THREE.DoubleSide}))}}";b=t.index(e,a)+len(e);assert b-a<1800;t=t[:a]+t[b:]
open(f,'w').write(t)
