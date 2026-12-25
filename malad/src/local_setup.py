# Sets up a working folder on any computer: python3 malad/src/local_setup.py  -> malad/work/ (not committed), then: bash malad/work/chk.sh
import sys,os,shutil,subprocess,glob
S=os.path.dirname(os.path.abspath(__file__));M=os.path.dirname(S);W=os.path.join(M,'work');os.makedirs(W,exist_ok=True);os.makedirs(os.path.join(M,'out'),exist_ok=True)
OLD='/tmp/claude-0/s/559722869345/scratchpad/malad';REPO=os.path.dirname(M)
# macOS has no timeout; pictures need the local environment (python -m venv work/venv; pip install pillow numpy; npm i playwright three@0.170.0 in work/)
MAC='export PATH='+W+'/venv/bin:$PATH; command -v timeout >/dev/null || timeout(){ shift; "$@"; }\n'
for f in glob.glob(S+'/*'):
    if not os.path.isfile(f):continue
    d=os.path.join(W,os.path.basename(f))
    if f.endswith(('.py','.js','.sh')):
        t=open(f,encoding='utf8').read().replace(OLD,W).replace('/tmp/claude-0/s/559722869345/scratchpad',M).replace('/home/user/agent-poc-project',REPO).replace('/../city/node_modules/three/','/node_modules/three/')
        if sys.platform=='darwin':t=t.replace("'--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'","'--use-angle=metal'")
        if f.endswith('.sh'):t=t.replace('python up','python3 up').replace('python build','python3 build').replace('$(npm root -g)',W+'/node_modules')
        if f.endswith('.sh'):t=MAC+t
        open(d,'w',encoding='utf8').write(t)
    else:shutil.copy(f,d)
print('ready:',W)
