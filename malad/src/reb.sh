# reb.sh: builds both pages and the site folder
cd "$(dirname "$0")"; bash bld.sh && (cd ../../mumbai/src && python3 engine.py | tail -1) && python3 host.py
