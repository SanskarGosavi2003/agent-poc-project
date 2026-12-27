# ci/build.sh dataFolder : builds the whole site into malad/site on any Linux machine. dataFolder: a checkout of branch site-data. ALT= (empty) for a test address
set -euo pipefail; cd "$(dirname "$0")/.."; D=$(realpath "$1")
mkdir -p malad/work mumbai/work/page/s mumbai/work/base mumbai/work/gen
python3 -c "import numpy,shapely,PIL" 2>/dev/null || python3 -m pip install -q --break-system-packages numpy shapely pillow   # margin.py
[ -d malad/work/node_modules/three ] || npm i --prefix malad/work --no-audit --no-fund --ignore-scripts three@0.170.0
cp "$D"/s/*.json mumbai/work/base/; find "$D/g" -name "*_*.json" -exec cp {} mumbai/work/gen/ \; 2>/dev/null || true   # none before the first run of the generators
python3 mumbai/gen/apply.py
python3 - <<'P'
import json,os
n={k for k in json.load(open('mumbai/src/names.json')) if k!='0_0'};h={f[:-5] for f in os.listdir('mumbai/work/page/s')}
assert n<=h,('areas without data',sorted(n-h))
P
node mumbai/src/lm/build.cjs
bash malad/src/bld.sh
git diff --exit-code --stat -- malad/index.html || { echo "malad/index.html is not what its sources build: run malad/src/bld.sh and commit"; exit 1; }
(cd mumbai/src; python3 engine.py | tee /tmp/engine.log; grep -q "syntax ok" /tmp/engine.log; python3 maps.py)
python3 malad/src/host.py
