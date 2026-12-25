# shots.sh out name:camera... : renders the views and puts them on one sheet, two per row
cd "$(dirname "$0")/.."; o=$1; shift; NODE_PATH=node_modules node facecmp.js "$@" 2>&1 | grep -i error | cut -c1-500; cd ref; ../venv/bin/python - $o "$@" <<'P'
import sys
from PIL import Image
n=[a.split(':')[0] for a in sys.argv[2:]];o=Image.new('RGB',(1800,525*((len(n)+1)//2)))
for k,a in enumerate(n):o.paste(Image.open(f'../m_{a}.png').convert('RGB').resize((900,525)),(k%2*900,k//2*525))
o.save(sys.argv[1])
P
