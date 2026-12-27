"""chords.py HOLD_SECONDS 'C2 C3 G3 E4' 'F2 ...' : print tool calls that play chords on Sunday Keys' on-screen 88 keys.
Expects sustain OFF at the start and leaves it OFF. Notes: C4, F#3, Bb2 ... A0 to C8."""
import json, sys
def key(n):
    """centre of a key on the 88-key view: A0 is the first white key, 52 white keys across 1055 points; black keys sit on the line between two"""
    w = "CDEFGAB".index(n[0]) + 7 * int(n[-1]) - 5; mark = n[1:-1]
    if mark and mark not in "#b" or n[0] + mark in ("E#", "B#", "Cb", "Fb"): raise SystemExit(f"write {n} as a plain or black key")
    return {"tool": "iphone_tap", "x": round(101 + 1055 / 52 * (w + {"": 0.5, "#": 1, "b": 0}[mark]), 1), "y": 746 if mark else 776}
assert abs(key("C4")["x"] - 577.8) < 1 and key("Bb0") == key("A#0") and abs(key("C#1")["x"] - 162) < 1
PEDAL = {"tool": "iphone_tap", "x": 1030, "y": 606}
def play(chord, hold, before=(), after=()):
    return [["iphone_batch", {"steps": [*before, PEDAL]}], ["iphone_batch", {"one_gesture": True, "steps": [key(n) for n in chord.split()]}],
            ["iphone_batch", {"steps": [{"tool": "wait", "seconds": hold}, PEDAL, *after]}]]
if __name__ == "__main__": print(json.dumps([c for ch in sys.argv[2:] for c in play(ch, float(sys.argv[1]))]))
