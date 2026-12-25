s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("['Informal or single-storey home','Housing society block','Residential tower','Office or mall','Shed or warehouse','Low-rise building','Place of worship']","['Small low building','Mid-rise building','High-rise building','Large block','Shed or large low building','Low-rise building','Place of worship']")
r("color:'#5d6650'","color:'#8b8d78'")
r("D=max(110,H*2.4);","D=max(110,H*2.4)*(camera.aspect<1?1.9:1);")
r("#info{top:142px}","#info{top:142px;left:16px;right:16px;width:auto}")
r("setSky(hour);\n","setSky(hour);hemi.intensity*=1+1.3*env.night;\n")
r("if(m=='tour')shotT=0}","if(m=='tour'){shotT=0;$('info').style.display='none';ol.visible=false}}")
r("/* ---------- cameras ---------- */","""/* walls stop walkers */
const bg=new Map;BL.forEach(b=>{const c=b[5];let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;for(let i=0;i<c.length;i+=2){x0=min(x0,c[i]);x1=max(x1,c[i]);z0=min(z0,c[i+1]);z1=max(z1,c[i+1])}for(let i=floor(x0/400);i<=floor(x1/400);i++)for(let j=floor(z0/400);j<=floor(z1/400);j++){const k=i+','+j;(bg.get(k)??bg.set(k,[]).get(k)).push(b)}});
function inside(x,z){x*=10;z*=10;for(const b of bg.get(floor(x/400)+','+floor(z/400))??[]){const c=b[5];let q=false;for(let i=0,j=c.length-2;i<c.length;j=i,i+=2)if(c[i+1]>z!=c[j+1]>z&&x<(c[j]-c[i])*(z-c[i+1])/(c[j+1]-c[i+1])+c[i])q=!q;if(q)return true}return false}
/* ---------- cameras ---------- */""")
r("wk.x=clamp(wk.x+(sin(yaw)*f-cos(yaw)*r)*sp,-HX+5,HX-5);wk.z=clamp(wk.z+(cos(yaw)*f+sin(yaw)*r)*sp,-HZ+5,HZ-5);","const ox=wk.x,oz=wk.z,mx=(sin(yaw)*f-cos(yaw)*r),mz=(cos(yaw)*f+sin(yaw)*r),X=clamp(ox+mx*sp,-HX+5,HX-5),Z=clamp(oz+mz*sp,-HZ+5,HZ-5),nx=mx*.6,nz=mz*.6;if(inside(ox,oz)||!inside(X+nx,Z+nz)){wk.x=X;wk.z=Z}else if(!inside(X+nx,oz))wk.x=X;else if(!inside(ox,Z+nz))wk.z=Z;")
r("tick,wk,","tick,wk,inside,keys,")
open('app.html','w').write(s)
