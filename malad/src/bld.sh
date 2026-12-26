# bld.sh : copies src to work and builds; stops with an error unless the page was really written
cd "$(dirname "$0")"; python3 local_setup.py >/dev/null; cd ../work; cp ../src/{lightcmp.js,lightcmp.py} .; o=$(bash chk.sh 2>&1 | tail -1); echo "${o:0:400}"; [[ $o =~ ^[0-9]+$ ]]
