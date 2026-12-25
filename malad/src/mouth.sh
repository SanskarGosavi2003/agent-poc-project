# south mouth of Khandwala Lane on Daftary Road beside the pictures; camera spots solved from the shop edges
NODE_PATH=node_modules node facecmp.js warm:1123.5,2.6,-182.3,1114.1,2.6,-185.9,51.8,11 k192:1123.5,2.6,-182.3,1114.1,2.6,-185.9,51.8,11 k200:1128,2.6,-187.5,1118.5,2.6,-190.8,51.8,11 zf:1115,2.4,-177,1113,2.4,-188,60,11 zk:1123.5,2.2,-183,1122,2.2,-190,60,11 zt:1112,30,-155,1111,0,-192,51.8,11 zm:1095,2.4,-176,1097,3,-196,60,11 && venv/bin/python facecmp.py ref/kl/cmpm.png ref/kl k192 k200
venv/bin/python -c "
from PIL import Image
o=Image.new('RGB',(1800,1050))
for k,n in enumerate(['zf','zk','zt','zm']):o.paste(Image.open(f'm_{n}.png').convert('RGB').resize((900,525)),((k%2)*900,k//2*525))
o.save('ref/kl/z7.png')"
