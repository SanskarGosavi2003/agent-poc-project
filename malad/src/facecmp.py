# facecmp.py out folder name ... : street view on the left (local reference, never published), render on the right
import sys
from PIL import Image
n=sys.argv[3:];o=Image.new('RGB',(1600,470*len(n)))
for i,k in enumerate(n):
    for j,f in enumerate((f'{sys.argv[2]}/{k}.jpg',f'm_{k}.png')):o.paste(Image.open(f).convert('RGB').resize((797,465)),(j*801,i*470))
o.save(sys.argv[1])
