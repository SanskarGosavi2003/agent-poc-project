"""Turns the Malad page (malad/work/app.html, after its patches) into city.html: the same engine for any square, without what was modelled for Malad alone."""
import os,re,subprocess,sys
H=os.path.dirname(os.path.abspath(__file__));W=H+'/../../malad/work/';O=os.path.abspath(H+'/../work/page')+'/';os.makedirs(O,exist_ok=True)
t=open(W+'app.html').read();L=t.split('\n');V='-v' in sys.argv
def ln(s,start=0,n=1):
    k=[i for i,l in enumerate(L) if s in l and i>=start];assert len(k)==n,(len(k),s[:80]);return k[0]
def r(i,a,b,n=1):assert L[i].count(a)==n,(L[i].count(a),a[:90]);L[i]=L[i].replace(a,b)
def cut(i,j,new=''): # lines i..j inclusive
    L[i:j+1]=[new]
# 1. malls, Link Road, Khandwala Lane, Daftary Road: one block
a=ln('/* ---------- the two malls, modelled one by one');b=ln('/* people keep to the streets around the camera */');cut(a,b-1,'const ROWF=[];')
# 2. edits of single Malad buildings
a=ln('{const f=(x,z)=>x>1840&&x<2032&&z>1352');b=ln("LMK.add(i)});for(const i of LMK)BL[i].length=6}");cut(a,b,'const MALL=new Set,LMK=new Set;')
a=ln('const FR_=[');b=next(i for i in range(a,a+60) if L[i].startswith('];') or L[i].rstrip().endswith('];'));cut(a,b,'const FR_=[];')
i=ln("const ONR={n:0}");L[i],n=re.subn(r"if\(i==\d+\)r\[5\]=\[[^\]]*\];","",L[i]);assert n==4,n
# 3. metro: line and stations from the map, one pillar row under each pair of tracks
i=ln('const ML=[[');L[i]='const ML=[];'
a=ln('const Gd=GIRD.find(p=>p[0]>1000)');b=ln('MCOL.at=at;MCOL.L0=');cut(a,b)
i=ln("const MST=[['Bangur Nagar'");L[i]=''
i=ln('const PORT=[],MPR=[],MDK=new Set');L[i]="""const MST=[];{const M=base.rails2.filter(q=>q[0]=='m'&&q[1]),nr=(x,z)=>{let m=1e9;for(const[,,c]of M)for(let i=0;i<c.length-2;i+=2){const a=c[i]/10,b=c[i+1]/10,X=c[i+2]/10-a,Z=c[i+3]/10-b,t=clamp(((x-a)*X+(z-b)*Z)/(X*X+Z*Z||1),0,1);m=min(m,hypot(a+X*t-x,b+Z*t-z))}return m};
for(const[k,n,x,z]of base.stations)if(k=='subway_station'&&n&&abs(x)<HX-110&&abs(z)<HZ-110&&!MST.some(q=>hypot(q[1]-x,q[2]-z)<220)&&nr(x,z)<45)MST.push([n.replace(/ metro station$/i,''),x,z])}
"""+L[i]
S4='[[-725,1880],[-605,1490],[-647,126],[-851,-1154],[1734,1916],[1695,779],[1726,-53],[1971,-1272]]';n=sum(l.count(S4) for l in L);assert n==2,n;L=[l.replace(S4,'MST.map(q=>[q[1],q[2]])') for l in L]
# 4. the station platforms and boards of Malad
a=ln('{const TK=tracks.filter(T=>!T.met),xs=z=>');b=ln("if(NB)qN.mesh(std({map:tex(384,256");
while b+1<len(L) and not L[b].rstrip().endswith('}'):b+=1
if V:print('station block',a,b,L[b][-60:],'| next:',L[b+1][:80])
S='\n'.join(L[a:b+1])
def q(x,y,n=1):
    global S
    assert S.count(x)==n,(S.count(x),x[:80]);S=S.replace(x,y)
q("{const TK=tracks.filter(T=>!T.met),","""const terW=ter,insW=(...a)=>inside(...a),matW=mat;function stn(NM,X0,ZC,ang){const ca=cos(ang),sa=sin(ang),wo=(x,z)=>[X0+x*ca+z*sa,ZC-x*sa+z*ca],ter=(x,z)=>terW(...wo(x,z)),inside=(x,z)=>insW(...wo(x,z)),mat=(x,y,z,a,b,c,ry=0)=>{const[X,Z]=wo(x,z);matW(X,y,Z,a,b,c,ry+ang)},turn=q=>{const p=q.p;for(let i=0;i<p.length;i+=3){const[X,Z]=wo(p[i],p[i+2]);p[i]=X;p[i+2]=Z}return q},TK=tracks.filter(T=>!T.met).map(T=>({q:T.q.map(([x,z])=>[(x-X0)*ca-(z-ZC)*sa,(x-X0)*sa+(z-ZC)*ca]).filter(q=>abs(q[0])<140&&abs(q[1])<260)})).filter(T=>T.q.length>1),""")
q("x>680&&x<790","abs(x)<58");q("const N0=PL(-20).length;let NB=0;","const N0=PL(0).length;if(!N0)return;let NB=0;")
S,k=re.subn(r"\b(q[TSCFYRN])\.mesh\(",r"turn(\1).mesh(",S);assert k==7,k
q("G.fillText('मालाड',w/2,h/2+3)","G.fillText(NM[1]||NM[0],w/2,h/2+3,w-50)");q("G.fillText('मालाड',w/2,42)","NM[1]&&G.fillText(NM[1],w/2,42,126)");q("G.fillText('MALAD',w/2,h-40)","G.fillText(NM[0].toUpperCase(),w/2,h-40,w-50)");q("G.fillRect(w/2-80,h-64,160,46)","{const W=min(w-40,NM[0].length*32+20);G.fillRect(w/2-W/2,h-64,W,46)}")
q("rk","rk",0) if 0 else None
S+="""
for(const[n,m,x,z]of base.rst??[]){let b=null,d=70;for(const T of tracks)if(!T.met)for(let i=1;i<T.q.length;i++){const e=hypot(T.q[i][0]-x,T.q[i][1]-z);if(e<d){d=e;b=[T,i]}}if(!b||abs(x)>HX-190||abs(z)>HZ-190)continue;const[T,i]=b,A=T.q[max(0,i-3)],B=T.q[min(T.q.length-1,i+3)];let h=Math.atan2(B[0]-A[0],B[1]-A[1]);if(cos(h)<0)h+=PI;stn([n,m],T.q[i][0],T.q[i][1],h)}"""
cut(a,b,S)
i=ln("IDX.unshift(['Malad railway station'");L[i]=L[i].replace(";IDX.unshift(['Malad railway station','Station',700,-16])",";for(const[n,,x,z]of base.rst??[])IDX.unshift([n+' railway station','Station',x,z])").replace("n+' metro station'","n+' metro'")
i=ln('const SUBC=(x,z)=>');L[i]=re.sub(r'const SUBC=\(x,z\)=>\{.*?\};','const SUBC=()=>1e9;',L[i],count=1) if L[i].count('};')else 'const SUBC=()=>1e9;'
i=ln('function cutOut(p,dt){');r(i,'function cutOut(p,dt){','function cutOut(p,dt){return;')
i=ln('const DONE=[[');L[i],n=re.subn(r'const DONE=\[\[.*?\]\],isDone=\(x,z,m=0\)=>.*?;return hypot\([^;]*\}\);','const isDone=()=>false,DONE=[];',L[i]);assert n==1
L[i],n=re.subn(r'for\(const\[x,z\]of\[\[1137,-187\].*?\]\]\)LAMPS\.push\(\[x,ter\(x,z\),z,x,z,1,0\]\);','',L[i]);assert n==1
i=ln('for(const[x,z,k]of[[1162,-297,5]');L[i]='for(const p of LAND.plants)TR.push(p);'
i=ln('for(let z=134;z<204;z+=9.4)');r(i,'for(let z=134;z<204;z+=9.4)TR.push([-6334,z*10,3]);','')
i=ln('LKD=r=>r.opp&&r[2]==1&&r.p[0]<0');r(i,'LKD=r=>r.opp&&r[2]==1&&r.p[0]<0','LKD=r=>false')
# 5. every other "inside this box of Malad" test is off
P=re.compile(r"(?<![\w.$])((?:t2\.|p\.|pc\.|h\.|r\.|s\.|q\.|P\.)?[xXzZ]|A\[[01]\]|q\[[01]\]|C\[[02]\]|q\[0\]\[0\]|p\[0\]|T\[2\]\[0\]|TR\[i\]\[[01]\])(>=?|<=?)-?\d{3,5}(?:\.\d+)?(?![\d.]|;)");n=0
for i,l in enumerate(L):
    m=P.findall(l)
    if m:
        if V:print(i+1,len(m),' ## '.join(l[max(0,q.start()-30):q.start()+50] for q in list(P.finditer(l))[:3]))
        L[i]=P.sub('false',l);n+=len(m)
t='\n'.join(L);print('box tests off',n)
for a in('Khandwala Road','Daftary Road','Datta Mandir Road','Malad Underpass'):t=t.replace(f"=='{a}'",f"=='~{a}'").replace(f"!='{a}'",f"!='~{a}'")
t=re.sub(r"r\.ix([!=]=)\d{4}",r"r.ix\1-1",t);t=re.sub(r"/\^Shivaji road/i\.test\(r\[4\]\)","false",t)
def g(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
g("{const h=PK.filter(p=>!(","{const rG=new Map;for(const T of tracks)if(!T.met)for(let i=1;i<T.q.length;i++){const[a,b]=T.q[i-1],[c,d]=T.q[i],n=Math.ceil(hypot(c-a,d-b)/3)||1;for(let k=0;k<=n;k++){const x=lerp(a,c,k/n),z=lerp(b,d,k/n),q=floor(x/6)+','+floor(z/6);(rG.get(q)??rG.set(q,[]).get(q)).push(x,z)}}const onRail=(x,z)=>{for(let u=-1;u<2;u++)for(let v=-1;v<2;v++){const q=rG.get((floor(x/6)+u)+','+(floor(z/6)+v));if(q)for(let k=0;k<q.length;k+=2)if(hypot(q[k]-x,q[k+1]-z)<4)return 1}return 0};const h=PK.filter(p=>!onRail(p.x,p.z)&&!(")
# 6. data of the square asked for in the address; shared pictures and models beside the page
g("SQP='';","SQP='s/'+SQ.join('_')+'/';");g("async function load(f){const r=await fetch(f)","const OWN=new Set(['base.json','buildings.json','roads.json','trees.json','places.json','site.json','land.json','extra.json','match.json','ground.jpg','land.png']);async function load(f){const r=await fetch((OWN.has(f)?SQP:'')+f)")
g("i.src=f})","i.src=(OWN.has(f)?SQP:'')+f})");g("load('ground.jpg')","load(SQP+'ground.jpg')");g("fetch('boards.json')","fetch(SQP+'boards.json')")
t=re.sub(r"fetch\('survey\.json'\)","fetch(SQP+'survey.json')",t)
# 7. words, opening views, starting place
t=re.sub(r'<title>.*?</title>','<title>Mumbai in 3D</title>',t);t=re.sub(r'<meta name="claude:search"[^>]*>','',t)
g('<b>Malad</b><p id="msg">Loading 49,000 buildings</p>','<b>Mumbai</b><p id="msg">Loading streets and buildings</p>');g('Malad could not start','Mumbai could not start');g('aria-label="Map of Malad"','aria-label="Map"')
i=t.index('const SHOTS=[');j=t.index(';\n',i);t=t[:i]+"""const HOME=(()=>{let b=null,m=1e9;for(const r of RD)if(r[2]>1&&r[2]<4&&!r[6]&&r.L>50){const k=(r.p.length/6|0)*3,d=hypot(r.p[k],r.p[k+2])*(r[2]==2?.6:1);if(d<m){m=d;b=[r.p[k],r.p[k+2],r.p[k+3]-r.p[k],r.p[k+5]-r.p[k+2]]}}return b??[0,0,1,0]})(),MAINR=RD.filter(r=>r[2]<4&&r[2]>0&&!r[6]&&r.L>90&&r[4]).sort((a,b)=>hypot(a.p[0],a.p[2])-hypot(b.p[0],b.p[2])),SHOTS=(MAINR.length?[0,.12,.3,.5,.7]:[]).map((q,i)=>{const r=MAINR[floor(q*(MAINR.length-1))],p=r.p,n=p.length-3,l=hypot(p[n]-p[0],p[n+2]-p[2])||1,ux=(p[n]-p[0])/l,uz=(p[n+2]-p[2])/l,h=[90,48,60,130,70][i];return[G3(p[0]-ux*170-uz*60,p[2]-uz*170+ux*60,h),G3(p[0]-ux*70-uz*30,p[2]-uz*70+ux*30,h*.8),v3(p[0]+ux*120,ter(p[0],p[2]),p[2]+uz*120),v3(p[0]+ux*260,ter(p[0],p[2]),p[2]+uz*260),16]});if(!SHOTS.length)SHOTS.push([G3(0,300,200),G3(200,100,160),v3(0,0,0),v3(0,0,-100),18])"""+t[j:]
g("was=='tour'?v3(-640,0,560)","was=='tour'?v3(HOME[0],0,HOME[1])");g("mode=='tour'?v3(520,0,40)","mode=='tour'?v3(HOME[0],0,HOME[1])")
W2=O+'build/';os.makedirs(W2,exist_ok=True);open(W2+'app.html','w').write(t)
b=open(W+'build.py').read();M=os.path.abspath(W+'..')+'/'
b=re.sub(r"open\('[^']*?/app\.html'\)",f"open('{W2}app.html')",b);b=b.replace("open(O+'index.html','w')",f"open('{O}city.html','w')")
open(W2+'build.py','w').write(b);p=subprocess.run([sys.executable,W2+'build.py'],capture_output=True,text=True);print(p.stdout,p.stderr[-600:])
s=open(O+'city.html').read();open(W2+'chk.mjs','w').write(s[s.index('<script type="module">')+22:s.rindex('</script>')]);print(subprocess.run(['node','--check',W2+'chk.mjs'],capture_output=True,text=True).stderr[:900] or 'syntax ok')
