# several views in two browsers: ph3.sh out.png 'json1' 'json2'
export NODE_PATH=$(npm root -g) BARE=1; O=$1; shift; for j in "$@"; do timeout 56 node shot.js "$j" 960x540 2>&1 | grep -v ready | cut -c1-160 & done; wait
python3 - "$O" "$@" <<'P'
import sys,json
from PIL import Image
n=[q[0] for a in sys.argv[2:] for q in json.loads(a)];o=Image.new('RGB',(1280,360*((len(n)+1)//2)))
for i,k in enumerate(n):
    try:o.paste(Image.open(k+'.png').convert('RGB').resize((640,360)),(i%2*640,i//2*360))
    except Exception as e:print(e)
o.save(sys.argv[1])
P
