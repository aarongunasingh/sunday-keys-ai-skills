"""solotake.py 'C3 G3 C4 E4' Y1 Y2 [Y3] : tool calls that play a chord with everything on, then each module alone.
Y = every module's slider position in order (sk.py state prints them). SAVE THE SNAPSHOT FIRST: the volumes are put back by tapping it.
Two modules take about 14 s; for pads that swell in slowly put HOLD=3 in front of both scripts (about 17 s). With three modules, use HOLD=1.5 (about 18 s).
ONLY='2' in front plays just module 2 alone, ONLY='all 1' everything and then module 1: for slow pads, give each its own take. Compare with: compare.py take.wav all piano pad
SNAP=4 in front when snapshot 4 is the one being measured: without it the take ends on snapshot 1."""
import json, os, sys
from chords import play
ys = [int(y) for y in sys.argv[2:]]; hold = float(os.environ.get("HOLD", 1.9)); calls = []; only = os.environ.get("ONLY", "all " + " ".join(str(i + 1) for i in range(len(ys)))).split()
if "all" in only: calls += play(sys.argv[1], hold, (), [{"tool": "wait", "seconds": 0.8}])
for m in range(len(ys)):
    if str(m + 1) not in only: continue
    mute = [{"tool": "iphone_swipe", "from_x": 398 + 172 * i, "from_y": y, "to_x": 398 + 172 * i, "to_y": 565, "seconds": 0.3} for i, y in enumerate(ys) if i != m]
    calls += play(sys.argv[1], hold, mute, [{"tool": "wait", "seconds": 0.5}, {"tool": "iphone_tap", "x": 372 + 126 * (int(os.environ.get("SNAP", 1)) - 1), "y": 607}])
print(json.dumps(calls))
