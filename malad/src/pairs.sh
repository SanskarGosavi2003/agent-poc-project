# pairs.sh folder out name:camera... : renders the views in two halves at once and puts each beside the reference picture of the same name (ref/folder/name.jpg)
cd "$(dirname "$0")/.."; d=$1; o=$2; shift 2; n=$(( ($#+1)/2 ))
bash ref/shots.sh kl/_1.png "${@:1:$n}" & [ $# -gt $n ] && bash ref/shots.sh kl/_2.png "${@:$((n+1))}" & wait
cd ref; ../venv/bin/python - $d $o "$@" <<'P'
import sys,os
from PIL import Image
n=[a.split(':')[0] for a in sys.argv[3:]];o=Image.new('RGB',(1600,467*len(n)))
for k,a in enumerate(n):
    f=f'{sys.argv[1]}/{a}.jpg'
    if os.path.exists(f):o.paste(Image.open(f).convert('RGB').resize((800,467)),(0,467*k))
    o.paste(Image.open(f'../m_{a}.png').convert('RGB').resize((800,467)),(800,467*k))
o.save(sys.argv[2])
P
