# usage: wl.py name url  -> downloads the page's photos (reference only) and a contact sheet
import sys,re,subprocess,os,time
from PIL import Image
n,u=sys.argv[1:3];d='/tmp/claude-0/s/559722869345/scratchpad/wl/'+n;os.makedirs(d,exist_ok=True)
g=lambda u,o:subprocess.run(['curl','-s','-m','40','-A','city-model-reference/1.0','-o',o,'-w','%{http_code}',u],capture_output=True,text=True).stdout
print(n,g(u,d+'/p.html'));s=open(d+'/p.html',errors='ignore').read()
K=[]
for m in re.findall(r'"imageKeys":\[([^\]]*)\]',s)[:1]:K+=re.findall(r'"([A-Za-z0-9]{20,})"',m)
K=list(dict.fromkeys(K))[:24];L=[]
for i,k in enumerate(K):
    f=f'{d}/{i}.jpg'
    if not os.path.exists(f):c=g('https://itin-dev.wanderlogstatic.com/freeImageMedium/'+k,f);time.sleep(.4)
    try:L.append(Image.open(f).convert('RGB'))
    except Exception as e:print(i,c,e)
print(len(K),'photos',len(L),'ok')
if L:
    W=Image.new('RGB',(1600,300*((len(L)+4)//5)))
    for i,m in enumerate(L):m.thumbnail((318,298));W.paste(m,(320*(i%5),300*(i//5)))
    W.save(d+'/sheet.png')
