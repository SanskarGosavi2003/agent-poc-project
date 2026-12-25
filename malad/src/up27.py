# shop boards carry the real logo artwork where the shop is a known chain or bank
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const [vatI,animI,crowdI,leafI,","const [vatI,logoI,animI,crowdI,leafI,");r("['vatlas.webp','animals.webp'","['vatlas.webp','logos.webp','animals.webp'")
r("function signBoard(g,X,Y,W,H,s){","""const LOGO="""+open('logos_map.json').read()+""".map(q=>[new RegExp(q[0],'i'),...q.slice(1)]),logoOf=n=>LOGO.find(q=>q[0].test(n)),drawLogo=(g,q,X,Y,W,H)=>{const[,bg,x,y,w,h,word,ink]=q;g.save();g.beginPath();g.rect(X,Y,W,H);g.clip();g.fillStyle=bg;g.fillRect(X,Y,W,H);const mh=H*.76;let k=min(mh/h,W*.9/w),t=0,z=H*.56;if(word){k=min(k,W*.34/w);g.font=`800 ${z}px "Hanken Grotesk",Arial`;t=g.measureText(word).width;const f=W*.92-w*k-H*.14;if(t>f){z*=f/t;t=f}}const tw=w*k+(word?t+H*.14:0),x0=X+(W-tw)/2;g.imageSmoothingQuality='high';g.drawImage(logoI,x,y,w,h,x0,Y+(H-h*k)/2,w*k,h*k);if(word){g.font=`800 ${z}px "Hanken Grotesk",Arial`;g.fillStyle=ink;g.textAlign='left';g.textBaseline='middle';g.fillText(word,x0+w*k+H*.14,Y+H*.53)}g.restore()};
function signBoard(g,X,Y,W,H,s){{const q=logoOf(s.n)||s.b&&logoOf(s.b);if(q){drawLogo(g,q,X,Y,W,H);g.strokeStyle='rgba(40,34,28,.55)';g.lineWidth=2;g.strokeRect(X+1,Y+1,W-2,H-2);return}}""")
r("typeof draw=='function'?draw(sx,x,y,wd,h,T):T(","const lq=typeof draw!='function'&&draw[0]&&logoOf(draw[0]);lq?drawLogo(sx,lq,x,y,wd,h):typeof draw=='function'?draw(sx,x,y,wd,h,T):T(")
open('app.html','w').write(s)
