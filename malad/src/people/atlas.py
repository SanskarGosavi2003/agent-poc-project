import glob,numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor as E
A='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/*/';C=open('cast.txt').read().split()
DK=dict(zip(C,[.62,.6,.62,.64,.7,.62,.72,.62,.62,.6,.66,.66,.85,.6,.66,.62]))
def one(k):
    c=C[k];o={}
    for t,s in(('body',512),('head',256),('opacity',256)):
        f=glob.glob(f'{A}{c}/Textures/*{t}_color.tga')
        if not f:o[t]=None;print(c,'no',t);continue
        im=Image.open(f[0]).convert('RGBA').resize((s,s),Image.LANCZOS);a=np.asarray(im).astype(float)
        if t!='opacity':a[...,3]=255
        r,g,b=a[...,0],a[...,1],a[...,2];mx=a[...,:3].max(2);mn=a[...,:3].min(2);sat=(mx-mn)/(mx+1);hue=(g-b)/(mx-mn+1)
        sk=((r>=g)&(g>=b-4)&(sat>.17)&(sat<.72)&(hue>.12)&(hue<.75)&(mx>95)).astype(float)
        if t=='head':sk=np.maximum(sk,((r>b)&(mx>80)&(sat>.1))*.9)
        d=DK[c];a[...,:3]*=1-sk[...,None]*(1-np.array([d*1.06,d*.96,d*.86]));o[t]=np.clip(a,0,255).astype('uint8')
    return o
if __name__=='__main__':
    W=np.zeros((3072,2048,4),'uint8')
    with E(4) as ex:
        for k,o in enumerate(ex.map(one,range(16))):
            for t,(x,y,s) in dict(body=(k%4*512,k//4*512,512),head=(k%8*256,2048+k//8*256,256),opacity=(k%8*256,2560+k//8*256,256)).items():
                if o[t] is not None:W[y:y+s,x:x+s]=o[t]
    im=Image.fromarray(W,'RGBA');im.save('/home/user/agent-poc-project/malad/crowd.webp',quality=80,alpha_quality=70,method=4);bg=Image.new('RGBA',im.size,(255,0,255,255));bg.alpha_composite(im);bg.convert('RGB').resize((800,1200)).save('atlas.png')
