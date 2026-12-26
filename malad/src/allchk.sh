export PATH=/Users/sanskargosavi/Desktop/agent-poc-project/malad/work/venv/bin:$PATH; command -v timeout >/dev/null || timeout(){ shift; "$@"; }
# every check, in four groups at once; results in c1..c7
export NODE_PATH=node_modules
# does the page load at all? stop here if not
timeout_out=$(node ray.js 1106,-222 2>&1); case "$timeout_out" in *PAGEERR*|*Timeout*) echo "PAGE DOES NOT LOAD: $timeout_out"; exit 1;; esac
(node bump.js >c1 2>&1; node pil.js >c2 2>&1) & (node jam.js static 0 1 >c3 2>&1; node jam.js dyn 1 14 >c4 2>&1) & (node jam.js park 3 14 >c5 2>&1) & (node move.js >c6 2>&1; node crash.js >c7 2>&1) & wait
grep "join gaps" c1; head -c 200 c2; echo; for i in 3 4 5;do grep -o '"n":[0-9]*} .*' c$i; done; grep "^\[" c3 | head -3; cat c6; cat c7
# a check that ran out of time before covering every stretch is not a pass
for i in 4 5;do python3 -c "import re,sys;s=open('c$i').read();m=re.search(r'\"edges\":(\d+),\"done\":(\d+)',s);print('INCOMPLETE c$i',m.groups() if m else 'no result') if not m or int(m[2])<int(m[1]) else None";done
grep -lE "Timeout|PAGEERR" c[1-7] | sed 's/^/ERROR IN /'
