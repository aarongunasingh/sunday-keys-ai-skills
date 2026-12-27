"""audtake.py 'C3 G3 C4 E4' Y Y Y : tool calls that select the sounds at these row heights one by one (sk.py audition prints them) and play each.
Up to 3 fit an 18 s recording. Other modules sound too: use an empty patch or pull their sliders down first."""
import json, sys
from chords import play
print(json.dumps([c for y in sys.argv[2:] for c in play(sys.argv[1], 1.8, [{"tool": "iphone_tap", "x": 900, "y": int(y)}, {"tool": "wait", "seconds": 1.6}], [{"tool": "wait", "seconds": 0.7}])]))
