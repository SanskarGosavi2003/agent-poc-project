{ // one 20 m bay of an elevated station: concourse, platforms, louvred sides, arched steel roof
 const stG=red=>{const A=red?'#a83229':'#d9a51d',g=[],B=(k,x,y,z,w,h,d)=>g.push(part(box,k,x,y,z,w,h,d)),C='#b9b4a9',D='#cfcbc0';
  B(C,0,-5.6,0,17.6,.7,20.2);B(C,0,-1.55,0,20,.5,20.2);
  for(const s of[-1,1]){B(D,s*8.7,-4.85,0,.25,.9,20.2);B('#27363e',s*8.66,-3.4,0,.12,2.0,20.2);for(let i=0;i<10;i++)B('#d5d8d8',s*8.74,-3.4,-9.1+i*2.02,.14,2.0,.09);B(A,s*8.8,-2.1,0,.2,.6,20.2);
   B(D,s*9.85,-.6,0,.22,1.5,20.2);for(let i=0;i<20;i++)B('#c5cacb',s*9.9,1.25,-9.6+i*1.01,.28,2.2,.07);B(A,s*9.95,2.5,0,.34,.36,20.2);B('#9b978c',s*6.9,.1,0,5.2,.35,20.2);B('#e0c02e',s*4.5,.29,0,.35,.02,20.2);
   for(const z of[-8,0,8]){B('#dfe1e0',s*9.5,2.3,z,.3,5.0,.3);g.push(rodP([s*9.5,3.4,z],[s*6.2,5.9,z],.09,'#dfe1e0'))}
   for(const z of[-5,5])B('#6f7f86',s*7.4,.55,z,.5,.45,2.2)}
  const R=[];for(let i=0;i<=14;i++){const a=(i/14-.5)*2.1;R.push([sin(a)*12.4,4.6+(cos(a)-cos(1.05))*4.2])}
  const pos=[],face=(a,b,z0,z1,o)=>{pos.push(a[0],a[1]+o,z0,a[0],a[1]+o,z1,b[0],b[1]+o,z1,a[0],a[1]+o,z0,b[0],b[1]+o,z1,b[0],b[1]+o,z0)};
  const sh=(k,o,flip)=>{pos.length=0;for(let i=0;i<14;i++)flip?face(R[i+1],R[i],-10.1,10.1,o):face(R[i],R[i+1],-10.1,10.1,o);const q=new THREE.BufferGeometry;q.setAttribute('position',new THREE.Float32BufferAttribute(pos.slice(),3));q.setAttribute('uv',new THREE.Float32BufferAttribute(new Float32Array(pos.length/3*2),2));q.computeVertexNormals();g.push(part(q,k))};sh('#d3d7d7',.12,false);sh('#aeb3b2',-.02,true);
  for(const z of[-10,-5,0,5,10])for(let i=0;i<14;i++)g.push(rodP([R[i][0],R[i][1]-.1,z],[R[i+1][0],R[i+1][1]-.1,z],.1,'#eceeed'));for(const s of[-1,1])B(A,s*R[14][0],R[14][1]+.03,0,.22,.5,20.2);
  return MG(g.map(q=>{const u=q.index?q.toNonIndexed():q;return u}))};
 for(const red of[0,1]){const L=[];for(const[n,x,z]of MST){if((x>0)!=!!red)continue;const[T,i]=near(x,z,T=>T.met);for(let k=-4;k<=4;k++){const P=along(T,T.sl[i]+k*20,{}),a=Math.atan2(P.dx,P.dz);L.push([P.x+cos(a)*2.4,P.y,P.z-sin(a)*2.4,a,k])}}
  const m=new THREE.InstancedMesh(stG(red),vc,L.length);L.forEach(([x,y,z,a],j)=>{mat(x,y,z,1,1,1,a);m.setMatrixAt(j,M)});m.castShadow=m.receiveShadow=true;m.frustumCulled=false;scene.add(m);
}
}
