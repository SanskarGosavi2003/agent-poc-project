# all.sh n c,r[:step] … : builds squares, n at a time (from a later step if given); one log each in work/log
cd "$(dirname "$0")"; mkdir -p ../work/log; n=$1; shift; printf '%s\n' "$@" | xargs -P $n -I{} sh -c 'a={}; k=${a%%:*}; s=cut; case $a in *:*) s=${a#*:};; esac; ../work/venv/bin/python -u square.py $k $s > ../work/log/$k.log 2>&1; tail -n1 ../work/log/$k.log'
