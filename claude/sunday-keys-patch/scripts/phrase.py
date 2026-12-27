"""phrase.py SECONDS_PER_CHORD LAST_HOLD 'G2 B3 D4 G4' 'D2 A3 F#4 A4' ... : tool calls that play chords joined up at song speed, changing the pedal on each chord (chords.py leaves about a second between them).
Needs at least about 0.9 s per chord. Expects sustain OFF at the start and leaves it OFF."""
import json, sys
from chords import key, PEDAL
def phrase(sec, last, chords):
    out = []
    for i, c in enumerate(chords):
        out.append(["iphone_batch", {"one_gesture": True, "steps": [*([PEDAL] if i else []), PEDAL, *map(key, c.split())]}])
        out.append(["iphone_batch", {"steps": [{"tool": "wait", "seconds": last if i == len(chords) - 1 else max(0.05, round(sec - 0.75, 2))}]}])
    return out + [["iphone_tap", PEDAL and {"x": PEDAL["x"], "y": PEDAL["y"]}]]
if __name__ == "__main__": print(json.dumps(phrase(float(sys.argv[1]), float(sys.argv[2]), sys.argv[3:])))
