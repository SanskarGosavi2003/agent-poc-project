rm -f /tmp/claude-0/s/559722869345/scratchpad/malad/[a-h].png
bash /tmp/claude-0/s/559722869345/scratchpad/malad/chk.sh | tee /tmp/claude-0/s/559722869345/scratchpad/malad/chk.out; grep -q Error /tmp/claude-0/s/559722869345/scratchpad/malad/chk.out && exit 1
cd /tmp/claude-0/s/559722869345/scratchpad/malad; NODE_PATH=$(npm root -g) timeout 90 node shot.js "$1" "${2:-1280x720}"
