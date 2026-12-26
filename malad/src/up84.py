# up84: the quick way to build accurately: shop fronts and upper floors from short lists of what a picture shows (sizes in metres, words, goods)
# K.shops(u0,[shop,...]): shops side by side from u0, left to right. shop={w:width, t:'open'|'ctr'|'glass'|'shut'|'fold'|'wall', y:head of the opening, d:depth, c:wall colour, pier:width,
#   b:[colour,top,bottom,[[words,x,y,size,colour,width,'d' for Devanagari],...],stands out by], goods:[[name,x0,x1,...],...] with x measured from the shop's left edge}
# K.floors(u0,u1,y0,[floor,...],w): floor={h:height, c:colour, b:[[kind,x0,x1,colour],...]} kind = win, shutters, door, grille, open, ac, balcony, pipe
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("F.B('plain','#2a2724',a,b,y0,y1,w-.3,w-.16)}};return k};","F.B('plain','#2a2724',a,b,y0,y1,w-.3,w-.16)}};"+r"""
  const X=m=>m*100,H=m=>630-m*100,tx=A.tx,box=A.box,words=(L,o)=>{for(const[s,x,y,z,c,W,d]of L)tx(s,X(o+x),H(y),z,c,{w:800,...(d?{}:{f:'Arial'}),...(W?{W:W*100}:{})})};
  const GD={
   hoses:(a,b,y=2,C=['#2a2c2e','#6fb83a','#3a8a5a','#8a9aa8','#d9cf3a','#2f7f7a'])=>{const n=Math.round((b-a)/.13);for(let i=0;i<n;i++){const R=.2+.07*q();F.G('plain',C[(i/3|0)%C.length],new THREE.TorusGeometry(R,.028,7,22).rotateY(qr(.25,.75)).translate(a+(i+.5)*.13,y-R,.1+.035*(i%4)))}},
   clothes:(a,b,y=2.2,C=['#8a3a4a','#3a4a7a','#c9a26a','#4a6a4a','#d9d0c4','#c98a94'])=>{rod(F,[a,y+.08,.05],[b,y+.08,.05],.014,'#a9adae');for(let x=a+.12;x<b-.1;x+=.2){const h=qr(.55,.95),S=new THREE.Shape([[-.2,-.08],[-.12,0],[.12,0],[.2,-.08],[.15,-.2],[.12,-h],[-.12,-h],[-.15,-.2]].map(p=>new THREE.Vector2(...p)));F.G('leaf',k.S(C),new THREE.ExtrudeGeometry(S,{depth:.02,bevelEnabled:false}).rotateY(qr(-.4,.4)).translate(x,y,.03).toNonIndexed())}},
   counter:(a,b,c='#c5c3b9',w0=-.5,w1=0,h=.95)=>{F.B('plain',c,a,b,.08,h,w0,w1);F.B('plain','#8a8d8f',a-.02,b+.02,h,h+.04,w0-.03,w1+.03)},
   showcase:(a,b,c='#c5c3b9',w0=-.5,w1=0)=>{F.B('plain',c,a,b,.08,.5,w0,w1);F.B('clear','#a9bcc4',a,b,.5,1.05,w0,w1);for(const y of[.52,.8]){F.B('plain','#a9b0b2',a+.02,b-.02,y-.02,y,w0+.03,w1-.05);for(const z of[w0+.08,(w0+w1)/2])for(let x=a+.05;x<b-.09;x+=qr(.07,.11))F.B('plain',S(['#cfc9ba','#8f6a5a','#6a7a92','#a8925a','#8d9298','#4a4845','#b5b0a2']),x,x+.065,y,y+qr(.05,.2),z,z+.12)};F.B('metal','#a9adae',a,b,1.05,1.08,w0,w1)},
   panel:(a,b,y0,y1,c,L=[],w=.06)=>{rect(c,X(a),X(b),H(y1),H(y0));words(L,a);lay(X(a),X(b),H(y1),H(y0),w);F.B('plain',c,a,b,y0,y1,w-.05,w-.004)},
   freezer:(a,b,w=.7,c='#b8303a',h=.92)=>{F.B('plain','#d5d8d6',a,b,.16,h,w-.6,w);F.B('plain',c,a+.02,b-.02,.2,h-.04,w,w+.008);F.B('clear','#a9bcc4',a+.03,b-.03,h,h+.03,w-.57,w-.03)},
   sacks:(a,b,w=.3,C=['#c9b99a','#d9d6cc','#b5a684'])=>{for(let x=a+.2;x<b;x+=.42)A.sack(x,.08,w+qr(-.1,.1),S(C),qr(.8,1.05))},
   pipes:(a,b,h=2.2,C=['#d9d9d4','#a9adae','#c9ccca'])=>{for(let x=a;x<b;x+=.07)rod(F,[x,.05,.2],[x+qr(-.08,.08),h*qr(.7,1),.03],.026,S(C))},
   awning:(a,b,y=2.5,D=.9,c='#a59a7e')=>A.roof(X(a),X(b),H(y),H(y-.24),0,D,c,.025),
   sheet:(a,b,y=3.5,D=1.1,c='#5a5852')=>k.tarp((a+b)/2,D/3,b-a,D,y,c,'#33312e',.35),
   can:(x,w,h,R,c)=>k.can(x,w,h,R,c,c,.05),lamp:(x,y=2.3,w=-.4)=>F.G('lit','#f4f2ea',new THREE.SphereGeometry(.055,10,8).translate(x,y,w))};
  k.shops=(u0,L)=>{let u=u0;for(const s of L){const a=u,b=u+s.w,y=s.y??2.45,d=s.d??2.4,p=s.pier??.14,c=s.c??'#b5b0a4',tp=s.b?s.b[1]:y+.6,W=s.goods??[];
    F.B('conc',c,a,a+p,0,tp,-.25,.02);F.B('conc',c,b-p,b,0,tp,-.25,.02);F.B('conc',c,a,b,y,tp,-.25,0);F.B('conc','#9a958a',a,b,-.4,.08,-d,.1);
    if(s.t!='wall'&&s.t!='shut'){F.B('old',s.in??'#3f3932',a,a+.06,.08,tp,-d,-.2);F.B('old',s.in??'#3f3932',b-.06,b,.08,tp,-d,-.2);F.B('old','#2a2622',a,b,y+.02,y+.08,-d,-.2)}
    const x0=a+p,x1=b-p;
    if(s.t=='wall')F.B('conc',c,a,b,0,y,-.25,-.02);
    else if(s.t=='shut'){A.shut(X(x0),X(x1),H(y),H(.08),s.sc??'#8a8f92');lay(X(x0),X(x1),H(y),H(.08),-.1)}
    else{ // the inside is painted only above the counter's top: the counter itself is solid
     const lo=s.t=='fold'?.08:s.t=='open'||s.t=='glass'?.12:.95;
     if(s.t=='fold'){A.fold(X(x0),X(x1),H(y),H(.08),s.sc??'#7d8f9c','#1b1a19');lay(X(x0),X(x1),H(y),H(.08),-.12)}
     else{rect(s.in??'#241f1b',X(x0),X(x1),H(y),H(lo));const e=s.gap??0;if(!s.bare){const z=s.sz??22;k.shelf(X(x0)+3,X(x0+(x1-x0)*(e?.5-e/2:1))-3,H(lo+.1),H(y-.05),z,s.sw??9,s.C??['#d9d4c4','#b8392e','#2f5fa8','#c9a22e','#8d9298','#3a7a4a']);if(e)k.shelf(X(x0+(x1-x0)*(.5+e/2))+3,X(x1)-3,H(lo+.1),H(y-.05),z,s.sw??9,s.C??['#d9d4c4','#b8392e','#2f5fa8','#c9a22e','#8d9298'])}lay(X(x0),X(x1),H(y),H(lo),-d+.05);F.B('plain',s.in??'#241f1b',x0,x1,0,lo,-d,-d+.04)}
     if(s.t=='ctr')GD.showcase(x0+(s.cx?.[0]??0),s.cx?x0+s.cx[1]:x1,s.cc);
     if(s.t=='glass'){F.B('clear','#9fb0b2',x0,x1,.1,y,-.1,-.085);for(const m of s.mull??[0,.5,1]){const x=x0+(x1-x0-.05)*m;F.B('metal','#a9adae',x,x+.05,.1,y,-.13,-.06)}F.B('metal','#a9adae',x0,x1,y-.05,y,-.13,-.06)}}
    if(s.b){const[bc,h1,h0,T=[],o=.22]=s.b;rect(bc,X(a+.03),X(b-.03),H(h1),H(h0));if(s.art)s.art(m=>X(a+m),H,g);words(T,a);box(X(a+.03),X(b-.03),H(h1),H(h0),o,.08,'#8a867c')}
    for(const[n,g0,g1,...r]of W)(GD[n]??(()=>{throw Error('goods '+n)}))(a+g0,n=='can'||n=='lamp'?g1:a+g1,...r);
    u=b}return u};
  k.floors=(a,b,y,L,w=0)=>{for(const f of L){F.B('conc',f.c,a,b,y,y+f.h,w-.3,w);F.B('conc',f.band??'#a9a59a',a,b,y+f.h-.12,y+f.h,w,w+.08);for(const[n,p,e,c='#8a8272']of f.b){const x0=a+p,x1=a+e,s=y+.95,t=y+f.h-.55;
     if(n=='pipe')F.G('metal',c,new THREE.CylinderGeometry(.045,.045,f.h,8).translate(x0,y+f.h/2,w+.08));
     else if(n=='ac'){F.B('plain','#d5d4cc',x0,x0+.8,t-.5,t+.05,w,w+.3);F.G('plain','#3a3d40',new THREE.CylinderGeometry(.2,.2,.02,20).rotateX(PI/2).translate(x0+.31,t-.22,w+.305))}
     else if(n=='balcony'){F.B('conc',c,x0,x1,y,y+.12,w,w+.95);F.B('conc',c,x0,x1,y+.12,y+.95,w+.85,w+.95);for(const x of[x0,x1-.1])F.B('conc',c,x,x+.1,y+.12,y+.95,w,w+.9)}
     else{const lo=n=='door'||n=='open'?y+.12:s;F.B('plain','#1f2224',x0,x1,lo,t,w-.02,w+.004);F.B('conc','#bdb9ae',x0-.08,x1+.08,t,t+.08,w,w+.3);if(n!='open'){for(const x of[x0-.05,x1])F.B('plain',c,x,x+.05,lo,t,w,w+.05);F.B('plain',c,x0,x1,t-.05,t,w,w+.05);F.B('conc','#bdb9ae',x0-.08,x1+.08,lo-.06,lo,w,w+.1)}
      if(n=='win'||n=='grille'){const m=(x0+x1)/2;F.B('plain',c,m-.025,m+.025,lo,t,w,w+.04)}if(n=='grille')k.bars(x0-.04,x1+.04,lo,t,w,w+.3,'#4a4a48',.12,4);
      if(n=='door'){F.B('plain',c,x0+.02,x1-.02,lo,t-.45,w,w+.03);F.B('plain','#4a4640',x0+.15,x1-.15,lo+1,t-.6,w+.03,w+.036)}
      if(n=='shutters'){const h=(x1-x0)/2;for(const j of[0,1]){const G=new THREE.BoxGeometry(h,t-lo,.035).translate(j?-h/2:h/2,0,0);F.G('plain',c,G.translate(j?x1:x0,(t+lo)/2,w+.03));for(let i=0;i<9;i++)F.B('plain','#5a5548',(j?x1-h:x0)+.06,(j?x1:x0+h)-.06,lo+.12+i*(t-lo-.2)/9,lo+.14+i*(t-lo-.2)/9,w+.047,w+.052)}}}}y+=f.h}return y};
  return k};""")
open(f,'w').write(t)
