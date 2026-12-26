# view.py c_r top name,x,z,metres … | look name,x,z …   (up to 4 at a time; reference only, stays in malad/work/ref/see; same single queue and STOP rule as see.py)
import sys,os,subprocess,fcntl,time
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H+'/../../malad/work/ref');sys.path.insert(0,'.')
from geo import ll
c,r=map(int,sys.argv[1].split('_'));A=[a.split(',') for a in sys.argv[3:7]];X,Z=c*7732,-r*4112
if os.path.exists('STOP'):sys.exit('STOP: the map service asked us to stop')
V=[]
for a in A:
    la,lo=ll(X+float(a[1]),Z+float(a[2]));V.append(f'{la:.6f},{lo:.6f},'+(a[3]+',' if sys.argv[2]=='top' else '')+f'm_{a[0]}')
with open('.lock' if os.path.exists('.lock') else LK if (LK:=next((l.split("open('")[1].split("'")[0] for l in open(H+'/../../malad/src/see.py') if 'flock' not in l and "open('" in l and 'lock' in l.lower()),None)) else '.lock','a') as L:
    fcntl.flock(L,fcntl.LOCK_EX);o=subprocess.run(['./mk','see',sys.argv[2]]+V,capture_output=True,text=True).stdout
    if 'THROTTLED' in o:open('STOP','w').write(time.ctime());sys.exit('THROTTLED: stopped for everybody')
    time.sleep(3)
print(o[-600:])
