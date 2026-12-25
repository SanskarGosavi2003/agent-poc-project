# yellow BMC barricades along the middle of Vaidya Marg, where street photos of 2026 show them (link road works)
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const PBM=[];{","""{const q=new Quads;for(const r of RD){if(r[4]!='General A K Vaidya Marg'||!r[3]||r[6])continue;const p=r.p,n=p.length/3,N0=nodes[r[0]],N1=nodes[r[1]],c0=N0.cnt>2?N0.w/2+3:0,c1=r.L-(N1.cnt>2?N1.w/2+3:0);
 const at=d=>{let i=0;while(i<n-2&&r.sl[i+1]<d)i++;const t=(d-r.sl[i])/(r.sl[i+1]-r.sl[i]||1),dx=p[i*3+3]-p[i*3],dz=p[i*3+5]-p[i*3+2],l=hypot(dx,dz)||1,o=r.w/2+.12,x=lerp(p[i*3],p[i*3+3],t)-dz/l*o,z=lerp(p[i*3+2],p[i*3+5],t)+dx/l*o;return[x,ter(x,z)+.12,z]},m=max(1,Math.round((c1-c0)/2.45)),g=(c1-c0)/m;if(c1-c0<2)continue;
 for(let i=0;i<m;i++){const b=at(c0+i*g),a=at(c0+(i+1)*g);if(a[0]<2080||a[0]>3220||nearSeg((a[0]+b[0])/2,(a[2]+b[2])/2,q=>q!==r&&q[2]<6)?.d<-.2)continue;const h=2.4;q.add(a,b,[b[0],b[1]+h,b[2]],[a[0],a[1]+h,a[2]],0,1,1)}}
 if(q.p.length){const t=new THREE.TextureLoader().load('barr.webp');t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;q.mesh(std({map:t,roughness:.55,side:THREE.DoubleSide}))}}
const PBM=[];{""")
open('app.html','w').write(s)
