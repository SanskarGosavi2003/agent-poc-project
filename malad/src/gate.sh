# renders the views in through the Priti gate beside the pictures
NODE_PATH=node_modules node facecmp.js warm:1118,2.6,-320.3,1100,2.6,-324,51.8,10 i324:1118,2.6,-320.3,1100,2.6,-324,51.8,10 i328:1118,2.6,-315.5,1105,2.6,-310.5,51.8,10 w320:1118,2.6,-320.3,1108,2.6,-319.6,51.8,10 && venv/bin/python facecmp.py ref/kl/cmp.png ref/kl i324 i328 w320
