"""abtake.py MODULE 'C3 G3 C4 E4' [slots, default "1 2 3"] [hold 1.9] [gap 0.8] : tool calls that play the same chord dry, then with each effect slot switched on alone.
All listed slots must be OFF at the start; they are OFF again at the end. Three slots fill one 18 s recording;
for reverb and delay use two slots with hold 1 gap 3, so the tails can be heard."""
import json, sys
from chords import play
px = 349 + 172 * (int(sys.argv[1]) - 1); row = {"midi": 180, "1": 237, "2": 289, "3": 341}
hold, gap = [float(v) for v in (sys.argv[4:6] + ['1.9', '0.8'][len(sys.argv[4:6]):])]
calls = []
for s in [None] + (sys.argv[3].split() if len(sys.argv) > 3 else ["1", "2", "3"]):
    on = [{"tool": "iphone_tap", "x": px, "y": row[s]}] if s else []
    calls += play(sys.argv[2], hold, on, [{"tool": "wait", "seconds": gap}, *on])
print(json.dumps(calls))
