# up67: whole buildings along Khandwala Lane: backs, ends and roofs of the traced rows, outlines corrected against the overhead picture, the rear building of Khandwala Arcade, the red school roof, trees seen from above.
# Seen (overhead): outlines, roof colours, stair heads, tanks, the red roof, tree crowns. Estimated: back and end walls (window grid follows the fronts), height of the rear building and the school.
# Roofs of tall buildings lean about 2 m east and 3 to 4 m south in the overhead picture: outlines here are moved back by that.
f='app.html';t=open(f).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]);t=t.replace(a,b)
r("BL[21011][5]=[11770,","BL[45375][5]=[11455,-2590,11410,-2540,11430,-2500,11385,-2460,11430,-2405,11548,-2475,11497,-2555,11555,-2600,11508,-2690,11445,-2640];BL[45375][1]=220;BL[20780][5]=[11305,-1960,11405,-1975,11420,-2040,11400,-2095,11300,-2060];BL[20770][5]=[11565,-2015,11690,-2055,11645,-2150,11540,-2110];BL[21011][5]=[11770,")
import re
t,k=re.subn(r"BL\[20779\]\[5\]=\[[^\]]*\];","BL[20779][5]=[11289,-2649,11201,-2295,11300,-2275,11320,-2360,11285,-2395,11310,-2495,11385,-2500,11380,-2580,11330,-2575,11342,-2655];",t);assert k==1
r("  solid('plain','#cfcdc4',19,31,0,11,-22,-13);solid('plain','#4b4c50',18.4,31.6,11,11.25,-22.6,-12.2);for(let i=0;i<4;i++)solid('plain','#4a4038',20.5+i*2.8,21.9+i*2.8,8.6,9,-13.02,-12.97);","")
r("[1139.0,1146.0,-317.0,-303.0,\"W\"],","")
r("[20779,{h:25.6,st:'flat',c:'#e2e2de',t:'#8f838a',age:.6,gr:1}]];","[20779,{h:25.6,st:'flat',c:'#e2e2de',t:'#8f838a',pc:'#8f838a',age:.6,gr:1}],[45375,{h:22,st:'flat',c:'#d9d7cf',t:'#9a9088',pc:'#b5aba0',age:.8,gr:1}]];")
r("for(const p of LAND.plants)TR.push(p);","for(const p of LAND.plants)TR.push(p);for(let i=TR.length-1;i>=0;i--)if(TR[i][0]>11365&&TR[i][0]<12030&&TR[i][1]>-4080&&TR[i][1]<-3000)TR.splice(i,1);for(const[x,z,k]of[[1162,-297,5],[1159,-286,5],[1160,-278,5],[1158.5,-271,5],[1151,-233,5],[1141,-233,5],[1137,-218,5],[1124,-207,5],[1126,-199,5],[1176,-268,5],[1181,-265,5],[1163,-247,5],[1172,-233,3],[1181,-232,3],[1188,-234,5],[1088,-281,5],[1092,-277,5],[1083,-266,5],[1081,-261,5],[1068,-300,5],[1065,-297,5],[1070,-246,5],[1072,-238,5],[1066,-215,5],[1064,-206,5],[1086,-349,5],[1093,-346,5],[1100,-361,5],[1077,-359,5],[1075,-350,5],[1080,-346,5],[1056,-332,5],[1052,-322,3],[1104,-393,5],[1108,-398,5],[1090,-199,5],[1097,-193,5]])if(!inside(x,z))TR.push([x*10,z*10,k]);")
r("solid('conc','#8d6a5e',0,14.4,2.9,9.5,-11.5,-.03);solid('plain','#2a2623',.2,14.2,0,2.9,-11.4,-4.2);","solid('conc','#8d6a5e',0,14.4,2.9,9.5,-6.9,-.03);solid('plain','#2a2623',.2,14.2,0,2.9,-6.8,-4.2);")
row=r"""
 // ---- backs, ends and roofs of the traced rows
 let shell;{const dirt=(k,a)=>'#'+new THREE.Color(k).multiplyScalar(a).getHexString();shell=(a,b,up,o)=>{const ln=hypot(b[0]-a[0],b[1]-a[1]);let gy=-1e9;for(let k=0;k<=ln;k+=3)gy=max(gy,ter(a[0]+(b[0]-a[0])*k/ln,a[1]+(b[1]-a[1])*k/ln));const F=frame(a[0],a[1],(b[0]-a[0])/ln,(b[1]-a[1])/ln,gy+up),{u0,u1,w0,w1,y0,y1,fh,c,t:tr,roof}=o;let s=o.s??5;const n=()=>{s=s*16807%2147483647;return s/2147483647};
   const face=k=>{const L=k=='b'||k=='f'?u1-u0:w1-w0,N=Math.round((y1-y0)/fh),H=(y1-y0)/N;
     // p along the wall, d how far it stands out
     const B=(m,cl,p,q,a1,b1,d0,d1)=>k=='b'?F.B(m,cl,u0+p,u0+q,a1,b1,w0-d1,w0-d0):k=='f'?F.B(m,cl,u0+p,u0+q,a1,b1,w1+d0,w1+d1):k=='l'?F.B(m,cl,u0-d1,u0-d0,a1,b1,w0+p,w0+q):F.B(m,cl,u1+d0,u1+d1,a1,b1,w0+p,w0+q);
     B('conc',c,0,L,o.g??-.4,y1,0,.05);const bay=k=='b'?3.1:3.6,m=max(1,Math.floor(L/bay)),W=L/m;
     for(let i=0;i<=N;i++)B('conc',tr,0,L,y0+i*H-.14,y0+i*H+.03,.05,.12);
     for(let j=0;j<m;j++){const sm=k=='b'&&j%3==1,x=j*W+W/2;for(let i=0;i<N;i++){const y=y0+i*H,w=sm?.32:.72,b=sm?1.55:.95,e=2.15,q=n();
       B('plain','#cfcbc0',x-w-.07,x+w+.07,y+b-.07,y+e+.07,.05,.09);B(sm?'plain':'gl',sm?'#3c4245':['#39444a','#2f383d','#46525a'][q*3|0],x-w,x+w,y+b,y+e,.09,.1);if(!sm){B('metal','#c9c7c0',x-.025,x+.025,y+b,y+e,.1,.12);B('conc',tr,x-w-.2,x+w+.2,y+e+.12,y+e+.2,.05,.5);
        if(q<.6){for(let g=0;g<=6;g++)B('metal','#3b3835',x-w-.05+g*(w*2+.08)/6,x-w-.03+g*(w*2+.08)/6,y+b-.1,y+e+.08,.42,.44);for(const v of[b-.1,(b+e)/2,e+.06])B('metal','#3b3835',x-w-.05,x+w+.05,y+v,y+v+.02,.1,.44)}
        if(q>.35&&q<.5)for(let g=0;g<4;g++)B('leaf',['#a84848','#456da0','#d6d0c0','#bf9a3d','#5b8468'][n()*5|0],x-w+g*.36,x-w+.3+g*.36,y+b-.75,y+b-.05,.46,.47);
        if(q>.82){B('plain','#d5d5cf',x+w+.18,x+w+.95,y+.35,y+.9,.05,.42)}}}
      if(sm)for(const d of[-.62,-.48,.55]){B('metal',d>0?'#8d9195':'#6b655d',x+d,x+d+.09,o.g??0,y1+.4,.05,.15)}
      // rain stains below the slab lines
      for(let g=0;g<3;g++){const a=j*W+n()*(W-.5),y=y0+(n()*N|0)*H;B('conc',dirt(c,.72),a,a+.15+n()*.35,y-.4-n()*1.2,y-.12,.05,.054)}}};
   for(const k of o.f)face(k);
   if(roof){const Y=o.yr??y1;F.B('conc',roof,u0-.1,u1+.1,Y,Y+.12,w0-.1,w1+.1);for(const[a,b,d,e]of[[u0-.12,u1+.12,w0-.12,w0+.08],[u0-.12,u1+.12,w1-.08,w1+.12],[u0-.12,u0+.08,w0,w1],[u1-.08,u1+.12,w0,w1]]){F.B('conc',c,a,b,Y,Y+1.05,d,e);F.B('conc',tr,a-.04,b+.04,Y+1.05,Y+1.12,d-.04,e+.04)}
    for(const[u,w,a,b,h=2.6]of o.st??[]){F.B('conc',c,u-a/2,u+a/2,Y+.1,Y+h,w-b/2,w+b/2);F.B('conc',tr,u-a/2-.25,u+a/2+.25,Y+h,Y+h+.14,w-b/2-.25,w+b/2+.25);F.B('plain','#4a4038',u-.45,u+.45,Y+.12,Y+2.1,w+b/2,w+b/2+.05)}
    for(const[u,w]of o.tk??[]){F.B('conc','#8d877c',u-.75,u+.75,Y+.1,Y+.5,w-.75,w+.75);F.G('plain','#1f2226',new THREE.CylinderGeometry(.62,.66,1.35,14).translate(u,Y+1.17,w))}
    for(let i=0;i<6;i++){const u=lerp(u0+.8,u1-.8,n()),w=lerp(w0+.8,w1-.8,n());F.B('metal','#8d9195',u,u+.06,Y+.12,Y+.12+.5+n(),w,w+.06)}F.B('metal','#8d9195',u0+.6,u1-.6,Y+.2,Y+.26,w0+.5,w0+.56)}};
  // long white-roofed block south of the drive (New Liberty Footwear)
  shell([1109.3,-310.6],[1071.6,-313.1],.34,{f:'blr',u0:0,u1:37.7,w0:-11.5,w1:-.03,y0:3.2,y1:21,fh:2.97,c:'#b9a79f',t:'#8d8a84',yr:21.9,roof:'#d9d6cc',st:[[8,-6,4,4.6],[25,-7,4.4,4.2]],tk:[[13,-8.5],[15,-8.5],[30,-4],[34,-8]]});
  // cream block at the bend
  shell([1100.89,-282.56],[1104.9,-298.7],.52,{f:'blr',u0:1.95,u1:16.6,w0:-9,w1:-.1,y0:3.1,y1:16.6,fh:2.7,c:'#cdd09a',t:'#a5a194',yr:17.4,roof:'#dedbd2',st:[[5.2,-6.4,3.2,3.6]],tk:[[12.5,-6.8],[14.3,-6.8]]});
  shell([1098.21,-245.95],[1102.77,-274.09],.52,{f:'blr',u0:17.4,u1:28.5,w0:-11,w1:-1.7,y0:3.9,y1:14.6,fh:2.68,c:'#aaa595',t:'#8c877c',yr:15.4,roof:'#c6c2b6',st:[[22.5,-7.5,3.4,4]],tk:[[26.5,-8.8],[19,-4]],s:9});
  shell([1096.34,-234.3],[1098.21,-245.95],.5,{f:'blr',u0:0,u1:18.8,w0:-13,w1:-1.6,y0:3.3,y1:16.4,fh:2.62,c:'#b0a99a',t:'#9a9386',yr:17.2,roof:'#cfccc3',st:[[6,-8.5,3.6,4.4],[14.5,-4.5,2.6,3]],tk:[[10,-10],[12,-10]],s:13});
  // white three-storey house with a dark sheet roof behind the accountants' row
  solidBox(1139,1146,-317,-303,10);shell([1139,-317],[1139,-303],.1,{f:'fblr',u0:.1,u1:13.9,w0:-6.9,w1:-.1,y0:0,y1:9.6,fh:3.2,c:'#d6d4cb',t:'#aaa79d',s:17});{const F=frame(1139,-317,0,1,ter(1142,-310)+.1);F.B('conc','#d6d4cb',.1,13.9,-.3,9.6,-6.9,-.1);F.B('old','#4f4e4f',-.4,14.4,9.62,9.72,-7.5,.6)}
  // Khandwala Arcade: end walls, roof
  shell([1123.9,-268.38],[1118.52,-247.72],.6,{f:'l',u0:0,u1:21.3,w0:-5.5,w1:-1.3,y0:4.95,y1:25.6,fh:2.95,c:'#dfdfda',t:'#a89f95',s:19,yr:26.5,roof:'#dddbd4',tk:[[4,-3.6],[6,-3.6]]});
  shell([1118.52,-247.72],[1113.36,-227.87],.46,{f:'r',u0:0,u1:20.5,w0:-5.5,w1:-1.3,y0:4.95,y1:25.6,fh:2.95,c:'#dfdfda',t:'#a89f95',s:21,yr:26.5,roof:'#dddbd4',tk:[[15,-3.6]]});
  // Priti Apartment street block: courtyard side, ends, roof, stair tower at the back
  shell([1110.2,-310],[1113.8,-362],.44,{f:'blr',u0:8.5,u1:51.9,w0:-9.5,w1:-.1,y0:0,y1:16.5,fh:3.3,c:'#cdc9c0',t:'#8d5a4c',s:27,yr:16.6,roof:'#d6d3ca',st:[[24,-5,3.4,3.8],[38,-5.5,3,3.4]],tk:[[13,-6.5],[31,-7],[33,-7],[44,-3]]});
  shell([1110.2,-310],[1113.8,-362],.44,{f:'blr',u0:44.6,u1:47.8,w0:-12.3,w1:-9.55,y0:0,y1:18.4,fh:3.68,c:'#c6c2b8',t:'#8d877c',s:29,yr:18.4,roof:'#cfccc3'});
  shell([1090.6,-327.2],[1105,-326],.34,{f:'blr',u0:0,u1:14.4,w0:-6.9,w1:-.1,y0:2.9,y1:9.5,fh:3.3,c:'#b9a08f',t:'#7a4d43',g:-.3,s:31,yr:9.6,roof:'#d9d6cd',tk:[[3,-4.5]]});
  // school with the red sheet roof behind the concrete frame
  {const y=ter(1147,-287),F=frame(1141.5,-278.3,.984,.177,y);solidBox(1144.5,1152.5,-294,-278,4);F.B('conc','#cbb893',.2,9.6,-.3,3.3,-15.8,-.2);F.B('conc','#7a5a4a',.15,9.65,-.3,.8,-15.85,-.15);F.B('conc','#cbb893',-2.4,.2,-.3,2.9,-4.6,-.2);
   const G=new THREE.BoxGeometry(10.6,.04,17,60,1,8),p=G.attributes.position;for(let i=0;i<p.count;i++){const X=p.getX(i);p.setY(i,p.getY(i)+1.5*(1-Math.abs(X)/5.3)+.02*Math.sin(X*20))}G.computeVertexNormals();F.G('old','#a8584a',G.translate(4.9,3.35,-8));F.B('old','#9e5246',-2.9,.1,2.95,3.02,-5,.1);
   for(let i=0;i<5;i++){const w=-14.6+i*3;for(const u of[.14,9.6]){F.B('plain','#d8cfb8',u-.03,u+.06,1.05,2.4,w-.1,w+1.5);F.B('plain','#2a3136',u-.05,u+.08,1.12,2.32,w,w+1.4);for(let k=0;k<6;k++)F.B('metal','#6a3a34',u-.07,u+.1,1.1,2.34,w+.1+k*.24,w+.12+k*.24)}}F.B('plain','#5a3f33',3.4,5,.05,2.3,-.24,-.14)}
 }
"""
a="\n /* teal curved glass front and white blade below the flats at z -89 */"
assert t.count(a)==1;t=t.replace(a,row.rstrip('\n')+a)
open(f,'w').write(t)
