# reb.sh: builds the landmarks, both pages and the site folder; stops at the first step that fails
cd "$(dirname "$0")"; set -e -o pipefail; node ../../mumbai/src/lm/build.cjs | tail -1; bash bld.sh; (cd ../../mumbai/src && python3 engine.py | tail -1); python3 host.py
