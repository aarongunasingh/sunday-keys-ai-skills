# sk.sh COMMAND ... : see sk.py. 110 s limit per call, so at most three effects at a time.
. "$(dirname "$0")/env.sh"; set -o pipefail
timeout 110 "$PY" "$D/sk.py" "$@" 2>&1 | grep -vE '^\[|INFO|^ +(\+|\|)|^Traceback'; r=${PIPESTATUS[0]}
[ $r = 124 ] && echo "FAILED: ran out of the 110 s limit; the screen is wherever it got to. Look with 'shot', then go on in smaller steps."
exit $r
