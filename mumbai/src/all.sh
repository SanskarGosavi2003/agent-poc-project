# all.sh n c,r c,r … : builds squares, n at a time; one log each in work/log
cd "$(dirname "$0")"; mkdir -p ../work/log; n=$1; shift; printf '%s\n' "$@" | xargs -P $n -I{} sh -c '../work/venv/bin/python -u square.py {} > ../work/log/{}.log 2>&1; tail -n1 ../work/log/{}.log'
