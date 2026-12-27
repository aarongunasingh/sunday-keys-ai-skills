# rec.sh NAME SECONDS '<calls json>' : record the iPad's sound (max 18 s) while the calls run -> NAME.wav
. "$(dirname "$0")/env.sh"; rm -f "$1.rtp" "$1.wav" rec.log
(timeout 50 "$PM" -u "$D/rec_wifi.py" "$1.rtp" "$2" > rec.log 2>&1; echo "rec exit $?" >> rec.log) &
for i in $(seq 1 60); do grep -qE "stream started|rec exit" rec.log 2>/dev/null && break; sleep 0.5; done
grep -q "stream started" rec.log || { wait; grep -v "^rec exit" rec.log | tail -1 | cut -c1-200; echo "FAILED: the recording did not start, nothing was played. The Wi-Fi link drops now and then: run it again"; exit 1; }
[ -n "$3" ] && timeout 40 "$PY" "$D/ipad.py" "$3" 300 2>&1 | grep -E "ERROR|rror:"
wait; grep -E "rec exit [1-9]|rror" rec.log | cut -c1-200
[ -s "$1.rtp" ] && "$PM" "$D/decode.py" "$1.rtp" "$1.wav" && rm -f "$1.rtp" || { echo "FAILED: nothing recorded, see rec.log"; exit 1; }
