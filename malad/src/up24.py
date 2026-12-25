# the buildings between the landmarks, one entry per footprint, read off the drive footage
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("BL.forEach((b,bi)=>{if(LMK.has(bi)||MALL","""const FR_=[
 /* east side, north to south */
 [11506,{e:1,h:17,st:'bal',c:'#c9bfa8',t:'#b3a58c',pc:'#bfb095',age:1}],
 [39264,{e:1,h:81,st:'grid',c:'#c9b9a0',t:'#eae4d8',g:9.5}],[39103,{e:1,h:88,st:'grid',c:'#c4ae92',t:'#ece7dc',g:9.5}],[39104,{e:1,h:96,st:'grid',c:'#c4ae92',t:'#ece7dc',g:9.5}],
 [39265,{e:1,h:12.5,st:'raw',c:'#a5a49e',fh:4.2,g:4.2,bw:5,net:'#2f8f78'}],[39266,{e:1,h:12.5,st:'raw',c:'#a5a49e',fh:4.2,g:4.2,bw:5,net:'#2f8f78'}],
 [11466,{e:1,h:18,st:'bal',c:'#d9cba9',t:'#c9b68c',pc:'#cfa878',age:1}],[11467,{e:1,h:20,st:'bay',c:'#d3bd98',t:'#c5ab82',pc:'#c9b08a',bw:3.8}],[11457,{e:1,h:23,st:'bal',c:'#dccdb0',t:'#c8b48f'}],
 [40566,{e:1,h:11,st:'old',c:'#d6c6b4',t:'#a8574a',rail:'#b9685a',fh:3.4}],[40567,{e:1,h:11,st:'old',c:'#e3d9c6',t:'#b5675a',rail:'#d8c4a8',fh:3.4}],[11445,{e:1,h:11.5,st:'rib',c:'#eae7dd',gl:'#59605f',fh:3.6}],
 [9288,{e:1,h:21,st:'flat',c:'#cdbfa8',t:'#a98f74',age:1}],[9291,{e:1,h:21,st:'bal',c:'#d6c8b0',t:'#c0ab8c',age:1}],
 [9293,{e:1,h:23,st:'flat',c:'#ece9e2',t:'#d5d0c6',stripe:'#d8653c',gl:'#3a5f7c',bw:3.6}],
 [9301,{e:1,h:29,st:'bal',c:'#d8c8a6',t:'#efeadb',pc:'#c4ae86',ph:1}],[9300,{e:1,h:25,st:'flat',c:'#e6d9b4',t:'#efe8d2',stripe:'#d9b64a',bw:3.4}],
 [10601,{e:1,h:25,st:'arc',c:'#e4ded0',t:'#f0ece2'}],[10604,{e:1,h:24,st:'arc',c:'#dcd8cc',t:'#efece4'}],[10606,{e:1,h:25,st:'bal',c:'#e3d8c2',t:'#efe9dc',pc:'#d2b896'}],
 [10580,{e:1,h:43,st:'bal',c:'#dfd3bf',t:'#efe9de',pc:'#cdb79a'}],[10583,{e:1,h:16,st:'flat',c:'#d9d0bd',t:'#c2b79f',age:1}],[10581,{e:1,h:22,st:'bal',c:'#e6dcc6',t:'#e9e2d2',pc:'#c4553a',ph:1,stripe:'#c65b3e'}],
 [10582,{e:1,h:24,st:'flat',c:'#d9c6a4',t:'#c7b28d',age:1}],[10575,{e:1,h:20,st:'rib',c:'#a86c42',gl:'#4c5a55',fh:3.6}],[10576,{e:1,h:27,st:'arc',c:'#d8b9a0',t:'#e2cbb6'}],
 [10578,{e:1,h:21,st:'bal',c:'#e6dca8',t:'#f2eed8',pc:'#ece6c4'}],[10569,{e:1,h:23,st:'bal',c:'#e8e4d9',t:'#f0ede4',pc:'#d9d2c0',ph:1}],[10570,{e:1,h:25,st:'bal',c:'#eceade',t:'#f3f1ea',pc:'#b98e74'}],[10565,{e:1,h:20,st:'flat',c:'#ddd3bd',t:'#c9bb9d',age:1}],
 [10573,{e:1,h:27,st:'bal',c:'#dcb99c',t:'#e8cdb4',pc:'#c79a7c',age:1}],
 /* west side, north to south */
 [11617,{h:22,st:'flat',c:'#a99c90',t:'#c5bbb0',age:1}],[38834,{h:28,st:'bal',c:'#e6e5df',t:'#d4d3cc',pc:'#eceae3',gl:'#2f3a40'}],[11587,{h:16,st:'arc',c:'#cdbf9f',t:'#a98a63',age:1}],[11586,{h:16,st:'arc',c:'#cdbf9f',t:'#a98a63',age:1}],
 [11589,{h:25,st:'bal',c:'#d3a78a',t:'#c08f72',pc:'#c99c80',age:1}],[39220,{h:12,st:'flat',c:'#e8d9ac',t:'#b5533f',band:'#b5533f'}],[11599,{h:16,st:'bal',c:'#e2d08f',t:'#efe6c4',pc:'#d8bd72'}],
 [11513,{h:23,st:'flat',c:'#bdb09c',t:'#a39581',age:1}],[11511,{h:19,st:'arc',c:'#eeefe9',t:'#a9c4a4'}],[11512,{h:25,st:'arc',c:'#eeefe9',t:'#a9c4a4'}],[11518,{h:18,st:'flat',c:'#d8cdb8',t:'#c0b193',age:1}],[11516,{h:22,st:'bal',c:'#dcd3bf',t:'#c9bb9e'}],[11517,{h:21,st:'bal',c:'#dcd3bf',t:'#c9bb9e',ph:1}],
 [11519,{h:28,st:'rib',c:'#cf9f63',gl:'#7a5b3c'}],[11526,{h:17,st:'flat',c:'#d8c7a6',t:'#bfa67c',age:1}],[11525,{h:22,st:'bal',c:'#7c4a72',t:'#e9e2e6',pc:'#8c5880'}],[11524,{h:22,st:'flat',c:'#e2d9c6',t:'#c5b693'}],[11532,{h:30,st:'grid',c:'#dcd9d0',t:'#eae7df',gl:'#343d41'}],
 [11530,{h:27,st:'grid',c:'#d6d4cb',t:'#eceae3',gl:'#2f383d',bw:3.6}],[11533,{h:21,st:'bal',c:'#cfc7b4',t:'#ded6c4',pc:'#b9ae97'}],[11534,{h:22,st:'bal',c:'#ddd2ba',t:'#eae1cc',pc:'#ece5d4'}],[11459,{h:30,g:15.5,st:'bal',c:'#dccaa6',t:'#e9dcc0',pc:'#cfb98e'}],
 [9254,{h:18,g:14,st:'flat',c:'#e3dfd2',t:'#d2cdbe',fh:3.4,bw:9}],
 [9316,{h:19,st:'grid',c:'#8a403c',t:'#dedad0',gl:'#2d3335',fh:3.6,bw:3.8,age:1}],[10586,{h:16,st:'raw',c:'#dcdad4',t:'#b5483d',gl:'#3a4246',age:1}],[9359,{h:22,st:'flat',c:'#d9c9ab',t:'#c5b189',age:1}],[10588,{h:31,st:'flat',c:'#a9cbe0',t:'#e8ecec',gl:'#1f2528',bw:3.6,age:1}]];
{const own=new Map(FR_);for(const[i,o]of own){const b=BL[i];if(LMK.has(i)){o.x=9;continue}b[1]=min(b[1],39);b[3]=0x8f8b82}}
BL.forEach((b,bi)=>{if(LMK.has(bi)||MALL""")
a=" /* compound walls where a plot"
r(a,open('fronts.js').read().replace("for(const[i,o]of FR_){const b=BL[i]","const LRR=RD.filter(LKD);for(const[i,o]of FR_){if(o.x)continue;const b=BL[i]").rstrip('\n')+r"""
 /* teal curved glass front and white blade below the flats at z -89 */
 {const F=E_(-672,-70),n=36;F.B('plain','#8b9090',0,n,0,15.5,-30,-.5);F.Q(u=>.4+2.4*sin(u/n*PI),0,n,4.6,15.3,18,'gl','#2f8f8a');for(let v=8;v<15;v+=3.4)F.B('metal','#cfe0dd',0,n,v,v+.14,-.4,.45);F.Q(()=>0,0,n,.3,4.2,18,'gl','#4c5c5c');F.B('plain','#b5533f',0,n,4.1,4.6,-.4,3);const g=new THREE.BoxGeometry(.7,15,7).rotateX(.1).translate(-.3,9,1.4);F.G('plain','#eceeec',g)}
 /* dark-glass column of windows on the blank west wall, z 432 */
 {const F=E_(-671.4,414);for(let v=3;v<17;v+=2.6)F.B('gl','#2b3336',2,3.6,v,v+1.4,-.2,.12)}
 /* Bharat Toyota: white canopy box, glass hall, red-and-white pylon */
 {const F=frame(-652,628,.12,-.99,ter(-652,600)),n=54;F.B('plain','#e9ebeb',0,n,0,9.8,-26,-.6);F.Q(()=>-.35,1,n-1,.3,5.4,26,'gl','#5d7076');F.B('plain','#f3f4f3',-.6,n+.6,5.4,7.6,-1,2.6);F.B('plain','#c8202c',-.6,n+.6,5.3,5.48,-1,2.64);sign(F,17,31,5.8,7.3,2.75,'#f3f4f3',['BHARAT TOYOTA','#c8202c',.62],false);for(let u=2;u<n;u+=8.6)F.B('metal','#d5d8d8',u,u+.35,0,5.4,1.9,2.25);const P=frame(-638.5,563,1,0,ter(-638,563));P.B('plain','#f1f2f1',0,2.6,0,12.5,-.5,0);P.B('plain','#c8202c',0,2.6,9.6,9.8,-.52,.03);for(const w of[.1])sign(P,.15,2.45,9.9,12.3,w,'#f1f2f1',(g,x,y,w,h,T)=>{g.strokeStyle='#c8202c';g.lineWidth=h*.06;for(const[a,b]of[[.36,.26],[.13,.26],[.36,.11]]){g.beginPath();g.ellipse(x+w*.5,y+h*(b==.11?.32:.42),w*a,h*b,0,0,7);g.stroke()}T('TOYOTA',.5,.86,.2,'#c8202c')},false)}
 /* roadside hoardings: the frames are where the footage shows them; the posters are left plain */
 for(const[x,z,w,h,v,k,c]of[[-617,-64,12,8,9,'#2f6b52','#eceae4'],[-615,337,10,7,10,'#2f6fb5','#dfe3e6'],[-489,1256,12,9,8,'#55595c','#dfe4ec']]){const F=frame(x+w/2,z,-1,0,ter(x,z));for(const u of[1.5,w-2])F.B('metal',k,u,u+.5,0,v,-.5,0);F.B('metal','#4c5054',-.15,w+.15,v-.15,v+h+.15,-.5,-.06);F.B('plain',c,0,w,v,v+h,-.06,0);for(let u=1;u<w;u+=2.4)rod(F,[u,v+h,-.1],[u,v+h+.5,1.1],.03,'#6a6e70')}
"""+a)
r("[1232,1370,'#c2a898']]","[1232,1370,'#c2a898']],WLW=[[330,560,'#d5c1b4'],[1060,1140,'#d9d7d0']]")
r("g=WL.find(q=>z>q[0]&&z<q[1]);","g=(E?WL:WLW).find(q=>z>q[0]&&z<q[1]);")
if 'const h01=' not in s: r("const FR_=[","const h01=n=>{const v=sin(n*12.9898+4.1)*43758.5453;return v-floor(v)};\nconst FR_=[")
open('app.html','w').write(s)
