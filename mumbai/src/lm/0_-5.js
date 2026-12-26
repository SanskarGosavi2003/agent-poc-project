/* Haji Ali Dargah: ground plan from the map (compound, tomb, hall, gate building); white marble, dome over the tomb and the 85 ft minaret as published; where exactly the minaret stands and the smaller parts are from general knowledge */
name('Haji Ali Dargah');hide(-3802,1908,-3732,2000);
{const f=FR(-3755,1947,.196),W='#e9e6dc',T='#f4f2ea',G='#3f7a5c',o={step:3,w:1.5,g:'#3a4146'};
 // the islet's platform with its white wall
 f.put('box',-10,-2,4,58,3.1,84,'#a79f90');f.put('box',-10,1.1,4,57,.12,83,'#d9d4c8');
 for(const[u,v,a,b]of[[-10,45.6,58,.5],[-10,-37.6,58,.5],[18.8,4,.5,83],[-38.8,4,.5,83]])f.put('box',u,1.1,v,a,1.2,b,W);
 for(let v=-36;v<46;v+=6)for(const u of[-38.8,18.8]){f.put('box',u,1.1,v,.8,1.7,.8,T);f.put('onion',u,2.8,v,.35,.6,.35,T)}
 // tomb
 f.block(-8,8,-9,9,1.2,8.6,2,W,T,o);for(const[u,v]of[[-8,9],[8,9],[-8,-9],[8,-9]])f.turret(u,v,.95,1.2,11.5,'onion',2.4,W,T,T,{win:0});
 f.put('oct',0,9.8,0,6.6,2.6,6.6,W);f.put('oct',0,12.3,0,6.9,.35,6.9,T);for(let i=0;i<8;i++){const a=i*Math.PI/4+Math.PI/8;f.row(sin(a)*6.2,cos(a)*6.2,a,3.4,10.1,.8,1.7,2,T,{g:'#3a4146'})}
 f.put('onion',0,12.6,0,6.3,8.4,6.3,T);f.put('cyl',0,20.8,0,.12,2.6,.12,'#c9a64a');f.put('hemi',0,21.6,0,.35,.4,.35,'#c9a64a');
 for(let u=-6;u<=6;u+=3)for(const v of[-9.1,9.1])f.put('onion',u,10.7,v,.45,.8,.45,T);
 // hall of the mosque along the seaward side, arcaded
 f.block(-27,-15,-22,20,1.2,7.4,2,W,T,{...o,step:3.4,w:1.9});for(const v of[-15,-1,13]){f.put('oct',-21,8.6,v,2.7,1.2,2.7,W);f.put('onion',-21,9.8,v,2.6,3.4,2.6,T);f.put('cyl',-21,13,v,.07,1.2,.07,'#c9a64a')}
 f.cols(-14,-14,20,1.2,4.6,.3,1,T);for(let v=-21;v<=20;v+=3.4)f.put('cyl',-13.2,1.2,v,.22,3.9,.22,T);f.put('box',-13.8,5,-1,2.6,.3,43,T);
 // gate building at the head of the causeway, and shaded rows
 f.block(-9,5,-28,-14,1.2,6.6,2,W,T,o);
 f.put('rpar',-24,1.1,46,5,7.6,1.4,T);f.put('parch',-24,1.1,47.3,5,7.6,1,'#35372f');for(const u of[-28.4,-19.6])f.turret(u,46,1,1.1,9.5,'onion',2,W,T,T,{win:0});f.put('box',-24,8.6,46,9.4,1.3,1.8,W);
 for(const[u,v]of[[6,28],[-6,34]]){f.put('box',u,3.9,v,14,.14,5,G);for(const a of[-6.5,0,6.5])for(const b of[-2,2])f.put('cyl',u+a,1.1,v+b,.06,2.9,.06,'#8b8f8c')}
 // the minaret, 85 ft
 f.put('box',12.5,1.1,16,4.2,4,4.2,W);f.put('oct',12.5,5,16,1.55,15.5,1.55,W);for(const y of[10,15.2,20.2]){f.put('oct',12.5,y,16,2.25,.35,2.25,T);f.put('oct',12.5,y+.35,16,2.15,.7,2.15,W)}
 for(let i=0;i<8;i++)f.put('cyl',12.5+sin(i*PI/4)*1.1,21,16+cos(i*PI/4)*1.1,.12,2.2,.12,T);f.put('oct',12.5,23.1,16,1.6,.3,1.6,T);f.put('onion',12.5,23.4,16,1.35,2.6,1.35,T);f.put('cyl',12.5,25.8,16,.06,1.4,.06,'#c9a64a')}
