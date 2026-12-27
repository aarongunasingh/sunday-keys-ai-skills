"""snaptake.py 'G2 G3 D4 G4 B4' 1 2 3 : tool calls that select these snapshots one by one and play the same chord on each.
Three fit a 17.5 s recording. Then: HOLD=2.2 compare.py take.wav verse chorus climax"""
import json, sys
from chords import play
print(json.dumps([c for n in sys.argv[2:] for c in play(sys.argv[1], 2.2, [{"tool": "iphone_tap", "x": 372 + 126 * (int(n) - 1), "y": 607}, {"tool": "wait", "seconds": 1.7}], [{"tool": "wait", "seconds": 0.3}])]))
