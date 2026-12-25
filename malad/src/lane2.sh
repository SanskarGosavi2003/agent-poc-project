# renders the pairs of the second stretch, in two browsers at once
export NODE_PATH=node_modules
node facecmp.js s322:1120.8,2.6,-329.3,1131,2.6,-322,51.8,9.5 s306:1120.8,2.6,-329.3,1131,2.6,-306,51.8,9.5 e300:1121,2.6,-300,1130,2.6,-300,51.8,9.5 & node facecmp.js e290:1119.4,2.6,-290,1128.4,2.6,-290,51.8,9.5 w356:1121,3.4,-356.4,1113.4,3.4,-356.4,48,9.5 w344:1120.3,3.4,-344.3,1112.6,3.4,-344.3,48,9.5 & wait
venv/bin/python facecmp.py ref/kl/cmp.png ref/kl s322 s306 e300; venv/bin/python facecmp.py ref/kl/cmp2.png ref/kl e290 w356 w344
