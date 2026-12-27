"""audtake.py 'C3 G3 C4 E4' HOLD_SECONDS Y : tool calls that select the sound at this row height (sk.py audition prints them) and play it once.
One sound per take: with several in one take a chord can go missing, and then nobody knows whose numbers are whose. aud.sh does this for a whole list."""
import json, sys
from chords import play
print(json.dumps(play(sys.argv[1], float(sys.argv[2]), [{"tool": "iphone_tap", "x": 900, "y": int(sys.argv[3])}, {"tool": "wait", "seconds": 1.8}], [{"tool": "wait", "seconds": 0.3}])))
