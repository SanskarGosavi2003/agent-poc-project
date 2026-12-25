# the lane's south end beside the pictures
NODE_PATH=node_modules node facecmp.js warm:1104.2,2.6,-241.4,1097.3,2.6,-240.2,51.8,11 d238:1104.2,2.6,-241.4,1097.3,2.6,-240.2,51.8,11 d232:1102.6,2.6,-229.9,1093.3,2.6,-231.5,51.8,11 d224:1098.6,2.6,-224.5,1090,2.6,-218,51.8,11 g222:1101.9,2.6,-225.7,1112,2.6,-218.8,51.8,11 && venv/bin/python facecmp.py ref/kl/cmps.png ref/kl d238 d232 d224 g222
