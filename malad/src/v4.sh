cd /tmp/claude-0/s/559722869345/scratchpad/malad; bash chk.sh > chk.out 2>&1; if grep -q Error chk.out; then cat chk.out; exit 1; fi; rm -f [a-h].png
export BARE=1 NODE_PATH=$(npm root -g); (timeout 100 node shot.js "$1" 1280x720 & timeout 100 node shot.js "$2" 1280x720 & wait) | cut -c1-700 | grep -v "GPU stall"
