def ed(f,L):
    s=open(f).read()
    for a,b in L:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(f,'w').write(s)
ed('prep.py',[("  h=max(h,3.0 if ar<60 else 3.6)","  mr=g.minimum_rotated_rectangle.exterior.coords;wd=min(math.dist(mr[0],mr[1]),math.dist(mr[1],mr[2]));h=min(h,max(5,wd*(5.5 if h<90 else 8)))\n  h=max(h,3.0 if ar<60 else 3.6)"),
("p=np.where(occ,0,np.clip((gr+1)/14,0,1)*np.clip((115-lum)/45,0,1))","p=np.where(occ,0,np.clip((gr+5)/14,.02,1)**1.3*np.clip((135-lum)/50,.03,1))"),("27000","58000")])
ed('app.html',[("float green=smoothstep(.0,.03,diffuseColor.g-max(diffuseColor.r,diffuseColor.b));","float green=smoothstep(.93,1.16,diffuseColor.g/(max(diffuseColor.r,diffuseColor.b)+.002));"),
("diffuseColor.rgb*1.25,mix(vec3(.30,.26,.21),vec3(.16,.21,.08),green),.55*dn+.08)","diffuseColor.rgb*mix(vec3(1.2),vec3(1.15,1.5,.9),green),mix(vec3(.25,.232,.205),vec3(.12,.19,.055),green),.5*dn+.12)"),
("scene.fog.near=lerp(500,80,rainAmt);scene.fog.far=lerp(6800,1900,rainAmt);","scene.fog.near=lerp(900,80,rainAmt);scene.fog.far=lerp(9500,2000,rainAmt);"),
("const NV=1700","const NV=2600"),
("for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),k=1+.2*sin(x*7+y*5)*cos(z*6+y*3);p.setXYZ(i,x*k,(y*k+1)*.5,z*k)}lg.computeVertexNormals();","const rn=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),k=1+.24*sin(x*7+y*5)*cos(z*6+y*3);p.setXYZ(i,x*k,(y*k+1)*.5,z*k)}lg.computeVertexNormals();{const n=lg.attributes.normal;for(let i=0;i<p.count;i++){V.set(p.getX(i),p.getY(i)*2-1,p.getZ(i)).normalize();S.fromBufferAttribute(n,i).lerp(V,.55).normalize();n.setXYZ(i,S.x,S.y,S.z)}}const soft=g=>{const p=g.attributes.position,n=g.attributes.normal;for(let i=0;i<p.count;i++){V.set(p.getX(i),p.getY(i)*1.6-.7,p.getZ(i)).normalize();n.setXYZ(i,V.x,V.y,V.z)}return g};\n const ll=soft(new THREE.IcosahedronGeometry(1.02,0).translate(0,1,0).scale(1,.5,1));"),
("new THREE.IcosahedronGeometry(1,0).translate(0,.8,0).scale(1,.55,1)","soft(new THREE.IcosahedronGeometry(1,0).translate(0,.8,0).scale(1,.55,1))"),
("o.computeBoundingSphere();o.frustumCulled=true}}}","o.computeBoundingSphere();o.frustumCulled=true;if(g==lg||g==tg||g==palm){let q=null;if(g==lg){q=far(new THREE.InstancedMesh(ll,m,o.count));q.instanceMatrix=o.instanceMatrix;q.instanceColor=o.instanceColor;q.castShadow=q.receiveShadow=true;q.boundingSphere=o.boundingSphere;scene.add(q)}treeL.push([o,q])}}}}"),
("/* trees, in tiles so the unseen ones cost nothing */","/* trees, in tiles so the unseen ones cost nothing; far tiles use a lighter shape */\nconst treeL=[];"),
("moveCam(dt);dome.position","moveCam(dt);for(const[o,q]of treeL){const d=o.boundingSphere.center.distanceTo(camera.position)-o.boundingSphere.radius;o.visible=d<(q?170:900);if(q)q.visible=!o.visible}dome.position"),
])
