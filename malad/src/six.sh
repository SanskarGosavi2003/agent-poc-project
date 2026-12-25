# six.sh 'views1' 'views2' : v1..v6 in two browsers -> out/v.png
cd /tmp/claude-0/s/559722869345/scratchpad/malad; export NODE_PATH=$(npm root -g) BARE=1; rm -f v?.png
(timeout 115 node shotd.js "$1" 960x540 2>&1 | cut -c1-150 & timeout 115 node shotd.js "$2" 960x540 2>&1 | cut -c1-150 & wait); python3 -c "
from PIL import Image
import os
o=Image.new('RGB',(1920,1620))
for k in range(1,7):
  if os.path.exists(f'v{k}.png'):o.paste(Image.open(f'v{k}.png').convert('RGB'),((k-1)%2*960,(k-1)//2*540))
o.save('../out/v.png')"
