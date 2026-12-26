# up104: nothing guessed in front of a landmark: no roadside trees on its paving, no stalls on it or by its doors, no shop boards of map buildings it replaces
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
r("let TG;const STL=[];{","if(FLT.length){const pl=new Set((LMD.palm??[]).map(q=>Math.round(q[0]*10)+','+Math.round(q[1]*10)));for(let i=TR.length-1;i>=0;i--){const q=TR[i];if(onFl(q[0]/10,q[1]/10)&&!pl.has(q[0]+','+q[1]))TR.splice(i,1)}}\nlet TG;const STL=[];{")
r("&&Z>-181-(X-1135)*.31&&Z<-160)continue;","&&Z>-181-(X-1135)*.31&&Z<-160||LMD&&(onFl(X,Z)||LMD.hide.some(q=>X>q[0]-14&&Z>q[1]-14&&X<q[2]+14&&Z<q[3]+14)))continue;")
r("for(const q of XTR.names){const s=q[7]=='shop',y=","for(const q of XTR.names){if(LMK.has(q[5]))continue;const s=q[7]=='shop',y=")
open(f,'w').write(t)
