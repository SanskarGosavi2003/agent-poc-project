# finds ground with no building, road, water or tree near it and reads what the satellite photo shows there
import json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
O='/home/user/agent-poc-project/malad/';HX,HZ=3866,2056;S=2.0
W,H=int(2*HX/S),int(2*HZ/S)
def px(c,k=10):return[((c[i]/k+HX)/S,(c[i+1]/k+HZ)/S) for i in range(0,len(c)-1,2)]
def mask():return Image.new('L',(W,H),0)
bl=mask();d=ImageDraw.Draw(bl)
B=json.load(open(O+'buildings.json'))
for b in B:
    if len(b[5])>5:d.polygon(px(b[5]),fill=1,outline=1)
rd=mask();d=ImageDraw.Draw(rd);R=json.load(open(O+'roads.json'));R=R if isinstance(R,list) else R['roads']
WD=[17,14,12,9,6.5,5,2.5,2.5]
for r in R:
    w=(r[7]/10 if len(r)>7 and r[7] else WD[r[2]]);d.line(px(r[5]),fill=1,width=max(1,round((w+(22 if r[2]<=1 or isinstance(r[6],list) and max(r[6])>0 else 2))/S)))
base=json.load(open(O+'base.json'));wt=mask();d=ImageDraw.Draw(wt)
for w in base['water']:
    if len(w)>5:d.polygon(px(w),fill=1)
for r in base['rails2']+[ [0,0,q[-1]] for q in base['rails']]:
    c=next((x for x in r if isinstance(x,list)),None)
    if c:d.line(px(c),fill=1,width=6)
im=np.array(Image.open(O+'ground.jpg').convert('RGB').resize((W,H),Image.BICUBIC)).astype(float)/255
bl,rd,wt=[np.array(m)>0 for m in(bl,rd,wt)]
sm=np.stack([nd.uniform_filter(im[...,c],7) for c in range(3)],-1);r,g,b=sm[...,0],sm[...,1],sm[...,2];v=sm.mean(-1)
gl=im.mean(-1);tex=np.sqrt(np.maximum(nd.uniform_filter(gl**2,7)-nd.uniform_filter(gl,7)**2,0))
cls=np.zeros((H,W),np.uint8)              # 0 unknown/other
green=(g>r*1.04)&(g>b*1.12)
cls[green]=1                              # trees / scrub
tan=(r>b*1.35)&(r>g*1.12)&(v>.3)
cls[tan]=2                                # bare earth
grey=~green&~tan&(v>.27)&(tex>.03)
cls[grey]=3                               # built up
cls[(v<.13)&~green]=4                     # water / dark
free=~nd.binary_dilation(bl|rd|wt,iterations=2)
np.savez_compressed('empty.npz',cls=cls,free=free,bl=bl,rd=rd,wt=wt)
if __name__=='__main__':
    print('free share',free.mean(),{n:round(float((free&(cls==i)).sum()*S*S/1e4),1) for i,n in enumerate(['other','green','tan','built','dark'])},'ha')
    far=nd.distance_transform_edt(~(bl|rd|wt))*S
    print('built cells >8 m from anything',((cls==3)&(far>8)).sum()*S*S/1e4,'ha')
    o=(im*110).astype(np.uint8);o[bl]=(150,150,150);o[rd]=(70,70,90)
    for i,c in((0,(90,60,140)),(1,(0,120,0)),(2,(230,170,60)),(3,(255,40,40))):o[free&(cls==i)&(far>5)]=c
    Image.fromarray(o).resize((1900,1010)).save('empty.png')
