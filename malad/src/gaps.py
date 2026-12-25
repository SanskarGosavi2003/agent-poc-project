import json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
O='/home/user/agent-poc-project/malad/';HX,HZ=3866,2056;S=.5   # 2 m cells
W,H=int(HX*2*S),int(HZ*2*S)
def mask(fn):
    im=Image.new('L',(W,H));d=ImageDraw.Draw(im);fn(d);return np.array(im)>0
pt=lambda c:[((c[i]/10+HX)*S,(c[i+1]/10+HZ)*S) for i in range(0,len(c)-1,2)]
B=json.load(open(O+'buildings.json'));R=json.load(open(O+'roads.json'));A=json.load(open(O+'site.json'));base=json.load(open(O+'base.json'));T=json.load(open(O+'trees.json'))
WD=[13,10.5,9.5,8,6,3.6,3.6,1.8]
bld=mask(lambda d:[d.polygon(pt(b[5]),fill=1) for b in B if len(b[5])>5])
road=mask(lambda d:[d.line(pt(r[5]),fill=1,width=max(1,int(WD[min(r[2],7)]*S+1))) for r in R])
area=mask(lambda d:[d.polygon(pt(a[2]),fill=1) for a in A['areas'] if len(a[2])>5])
water=mask(lambda d:[d.polygon(pt(w),fill=1) for w in base['water']])
g=Image.open(O+'ground.jpg').convert('RGB').resize((W,H),Image.BILINEAR);G=np.array(g).astype(float)
green=(G[...,1]-(G[...,0]+G[...,2])/2);br=G.mean(2)
print('green pct',np.percentile(green,[5,25,50,75,95]),'bright',np.percentile(br,[5,25,50,75,95]))
print('sat under buildings: green',np.percentile(green[bld],[5,25,50,75,95]),'bright',np.percentile(br[bld],[5,25,50,75,95]))
free=~(bld|road|area|water);D=nd.distance_transform_edt(free)/S
urban=(green<np.percentile(green[bld],80))&(br>np.percentile(br[bld],8))
hole=free&(D>7)&urban;lab,n=nd.label(nd.binary_dilation(nd.binary_opening(hole,iterations=2),iterations=3)&free&urban);sz=nd.sum(np.ones_like(lab),lab,range(1,n+1))/S/S
big=[(int(s),i+1) for i,s in enumerate(sz) if s>250];big.sort(reverse=True);cm=nd.center_of_mass(lab>0,lab,[i for _,i in big])
print(len(big),'holes >250 m2, total ha',sum(s for s,_ in big)/1e4)
for (s,i),c in list(zip(big,cm))[:40]:print(s,round(c[1]/S-HX),round(c[0]/S-HZ),end=' ; ')
v=G.copy();v[bld]=[255,255,255];v[road]=[70,70,70];v[area]=v[area]*.5+[0,60,0]
keep=np.isin(lab,[i for _,i in big]);v[keep]=v[keep]*.3+np.array([200,0,0])
Image.fromarray(v.clip(0,255).astype('uint8')).save('gaps.png');np.save('hole.npy',keep)
