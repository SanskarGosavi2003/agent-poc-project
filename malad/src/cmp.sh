# cmp.sh out.png : the six fixed photo positions, real next to model
cd /tmp/claude-0/s/559722869345/scratchpad/malad; export NODE_PATH=$(npm root -g) BARE=1; pkill -STOP -f "det.py "; rm -f c?.png
(timeout 100 node shotc.js "$(cat ../s1.json)" 960x720 2>&1 | cut -c1-50 & timeout 100 node shotc.js "$(cat ../s2.json)" 960x720 2>&1 | cut -c1-50 & wait); pkill -CONT -f "det.py "
python3 -c "
import json,os,sys
from PIL import Image
o=Image.new('RGB',(2164,1218))
for k,c in enumerate(json.load(open('../cmp.json'))):
    X=k%2*1084;Y=k//2*406;a=Image.open(f'../mly/im/{c[0]}.jpg').convert('RGB');a=a.resize((536,round(536*a.height/a.width)));o.paste(a,(X,Y))
    if os.path.exists(f'c{k}.png'):o.paste(Image.open(f'c{k}.png').convert('RGB').resize((536,402)),(X+540,Y))
o.save(sys.argv[1])" $1
