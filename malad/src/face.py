# face.py folder name:x,z ... : Apple street view facing each point (metres), four at a time; reference only, never copied into the page
import sys,subprocess
from geo import ll
A=[]
for a in sys.argv[2:]:
    n,p=a.split(':');x,z=map(float,p.split(','));A.append('%.6f,%.6f,%s'%(*ll(x,z),n))
for k in range(0,len(A),4):
    r=subprocess.run(['./mk',sys.argv[1],'look']+A[k:k+4],capture_output=True,text=True).stdout;print(r)
    if 'THROTTLED' in r:break
