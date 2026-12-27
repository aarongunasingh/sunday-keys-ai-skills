# check.sh : is everything ready to work on the iPad? Says what to do about each problem.
. "$(dirname "$0")/env.sh"
for f in "$PY" "$PM" "$IC"; do [ -x "$f" ] && echo "ok   $(basename "$(dirname "$(dirname "$f")")")/$(basename "$f")" || echo "MISSING $f (references/setup.md)"; done
[ -n "$SK_UDID" ] && echo "ok   iPad id is set" || echo "MISSING SK_UDID in scripts/local.env, needed for recording (references/setup.md)"
command -v ffmpeg >/dev/null && echo "ok   ffmpeg" || echo "MISSING ffmpeg"
s=$(timeout 20 "$IC" status 2>&1 | head -4); echo "$s" | sed 's/^/     /'
echo "$s" | grep -q "Ready" || { echo "NOT READY: iPad unlocked? Apple Devices app open? Daemon running? (references/setup.md)"; exit 1; }
timeout 25 "$PY" "$D/ipad.py" '[["iphone_list_elements",{"filter":"Header/Logo"}]]' 300 2>/dev/null | grep -q '^Image "Header/Logo"' && echo "ok   Sunday Keys is on screen" || { echo "Sunday Keys is not in front (or a panel covers it): sk.sh launch"; exit 1; }
