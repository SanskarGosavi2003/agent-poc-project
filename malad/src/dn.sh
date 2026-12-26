cd "$(dirname "$0")"; bash ../src/bld.sh || exit 1; sed -i '' -E 's/,80$/,51.8/' views_dn.txt; rm -f m_n12*.png; bash ref/pairs.sh df kl/p.png $(cat views_dn.txt); cd ref; ../venv/bin/python -c "
from PIL import Image
o=Image.open('kl/p.png');o.crop((0,0,1600,1868)).save('kl/p1.png');o.crop((0,1868,1600,4203)).save('kl/p2.png')"
