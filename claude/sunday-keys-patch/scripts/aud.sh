# aud.sh 'CHORD' HOLD NAME=ROW_HEIGHT ... : with the browser open (sk.sh audition), record each sound in a take of its own (about 16 s each, 5 at most), then measure them all together -> NAME.wav
# HOLD: 2 for piano, pluck and harp, 3 for strings, 4 for pads. Other modules sound too: use an empty patch or pull their sliders down first.
. "$(dirname "$0")/env.sh"; chord="$1"; hold="$2"; shift 2; names=()
for s in "$@"; do n="${s%=*}"; bash "$D/rec.sh" "$n" "$(awk "BEGIN{print int($hold + 8)}")" "$("$PY" "$D/audtake.py" "$chord" "$hold" "${s#*=}")" && names+=("$n"); done
for n in "${names[@]}"; do (HOLD=$hold "$PY" "$D/compare.py" "$n.wav" "$n" > "$n.txt" 2>&1; "$PY" "$D/swell.py" "$n.wav" >> "$n.txt" 2>&1) & done; wait
for n in "${names[@]}"; do grep -q "^1 chords" "$n.txt" && sed -n 2,9p "$n.txt" || { echo "!! $n: no clear chord in this take, record it again"; cat "$n.txt"; }; rm -f "$n.txt"; done | awk '!seen[$0]++'
