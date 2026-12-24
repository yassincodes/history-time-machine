# ui.sh W H files... : lay out dumps in parallel
W=$1;H=$2;shift 2;for f in "$@";do (python3 wp.py $W $H $f 2>&1 | tail -1)& done;wait
