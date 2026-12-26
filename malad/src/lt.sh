# lt.sh variants(comma) : builds, renders views_df.txt under the light settings of lv.json, compares; stops if the build failed
cd "$(dirname "$0")"; bash bld.sh || exit 1; cd ../work; rm -f ref/kl/li.png; NODE_PATH=node_modules node lightcmp.js lv.json $(cat views_df.txt) && venv/bin/python lightcmp.py df ref/kl/li.png $1 $(cut -d: -f1 views_df.txt | paste -sd, -)
