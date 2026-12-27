"""prove.py oldGen: opens every area that changed in a real browser (src/ramp.cjs: errors, streets, railway, 150 s of traffic) and holds it against ci/limits.json. An area that fails goes back to its last good version (oldGen; without one: no generated things). Ends with 1 if it is still at fault after that, for then the fault is not the generators'."""
import json,os,sys,subprocess,filecmp,shutil
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..');N=R+'/mumbai/work/gen/';O=sys.argv[1]+'/';names=[k for k in json.load(open(R+'/mumbai/src/names.json')) if k!='0_0']
strip=lambda p:{L:(o['set'],o['items']) for L,o in json.load(open(p)).items()} if os.path.exists(p) else {}
ch=[k for k in names if strip(N+k+'.json')!=strip(O+k+'.json')];print('changed areas',len(ch),*ch,flush=True)
def site():
    subprocess.run([sys.executable,H+'/apply.py'],check=True,cwd=R)
    for c in(['node','mumbai/src/lm/build.cjs'],[sys.executable,'malad/src/host.py']):subprocess.run(c,check=True,cwd=R,stdout=subprocess.DEVNULL)
def judge(ks):
    out=R+'/mumbai/work/prove';A=out+'.audit.json'
    if os.path.exists(A):os.remove(A)
    subprocess.run(['node','mumbai/src/ramp.cjs','malad/site/city.html',*ks],cwd=R,env={**os.environ,'TRAFFIC':'1','SITE':'malad/site','OUT':out},check=True)
    t=subprocess.run([sys.executable,'ci/gate.py',A],cwd=R,capture_output=True,text=True).stdout.split('\n');return {k:[l for l in t if l.startswith(k+': ')] for k in ks if any(l.startswith(k+': ') for l in t)}
if ch:
    site();bad=judge(ch);print('failed',bad,flush=True)
    if bad:bad=judge(list(bad))          # traffic has its luck: twice at fault counts
    if bad:
        for k in bad:
            if os.path.exists(O+k+'.json'):shutil.copy(O+k+'.json',N)
            else:json.dump({},open(N+k+'.json','w'))
        open(N+'STATUS.md','a').write('\n## Put back after the browser check\n\n'+'\n'.join(f'- {k}: '+'; '.join(v)[:300] for k,v in bad.items())+'\n');site();still=judge(list(bad))
        if still:print('at fault without the new things too:',still);sys.exit(1)
print('proven')
