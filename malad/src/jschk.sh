# jschk.sh upNN.py : syntax check of the drawing code inside a patch, before a build
cd "$(dirname "$0")"; o=$(mktemp -d)/r.js; python3 - $1 $o <<'P'
import sys
s=open(sys.argv[1]).read();h=open('up82.py').read();H=h[h.index('H="""')+5:];H=H[:H.index('"""')];a=s.index('row=r"""')+8;b=s.index('"""',a)
open(sys.argv[2],'w').write('(()=>{'+s[a:b].replace('@@',H).replace("  cyl=(x,w","  const cyl=(x,w")+'})')
P
node --check $o
