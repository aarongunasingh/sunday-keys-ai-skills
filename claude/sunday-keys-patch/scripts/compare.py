"""compare.py take.wav NAME NAME ... : split an abtake.py recording at each chord and show every chord against the first one (dry).
dB change per tone band; width = side level against mid (dB, higher = wider); wobble = size and speed of regular volume movement;
tail = level 0.6 / 1.5 / 2.5 s after release against the chord (dB);
HOLD=seconds in the environment if the take used another hold than 1.9 (solotake.py reads the same HOLD). Needs only ffmpeg and plain Python."""
import array, math, os, re, subprocess, sys, wave
HOLD = float(os.environ.get('HOLD', 1.9))
BANDS = [("sub", 20, 60), ("low", 60, 200), ("mud", 200, 500), ("mid", 500, 2000), ("pres", 2000, 5000), ("air", 5000, 14000)]
db = lambda p: 10 * math.log10(p + 1e-12)
def onsets(lv, step):                                  # a chord starts where the level rises 12 dB over the quietest of the last 0.5 s and then gets loud, at once (piano) or within 2 s (a pad swelling in)
    out, n, top = [], round(0.5 / step), max(lv)
    for i in range(1, len(lv)):
        if lv[i] > top - 35 and lv[i] - min(lv[max(0, i - n):i]) > 12 and max(lv[i:i + round(2 / step)]) > top - 20 and (not out or (i - out[-1]) * step > 2.5): out.append(i)
    return out
def main(path, names):
    w = wave.open(path); r = w.getframerate(); a = array.array("h", w.readframes(w.getnframes())); L, R = a[::2], a[1::2]
    st = r // 50; lv = [db(sum((x / 32768) ** 2 for c in (L, R) for x in c[i:i + st]) / (2 * st)) for i in range(0, len(L) - st, st)]
    on = onsets(lv, 0.02); print(f"{len(on)} chords at", [round(i * 0.02, 1) for i in on])
    if len(on) != len(names): print(f"!! expected {len(names)}: names may be off"); 
    def vol(ss, t, f): return float(re.search(r"mean_volume: (\S+)", subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-ss", str(ss), "-t", str(t), "-i", path, "-af", f + ",volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr)[1])
    base = None; print(f"{'':16}{'all':>6}" + "".join(f"{b[0]:>6}" for b in BANDS) + f"{'width':>7}  wobble          tail")
    for k, i in enumerate(on):
        ss, e = i * 0.02, on[k + 1] if k + 1 < len(on) else len(lv)
        v = [vol(ss, HOLD, "anull")] + [vol(ss, HOLD, f"highpass=f={lo}:p=2,highpass=f={lo}:p=2,lowpass=f={hi}:p=2,lowpass=f={hi}:p=2") for _, lo, hi in BANDS]
        wide = vol(ss, HOLD, "pan=mono|c0=0.5*c0-0.5*c1") - vol(ss, HOLD, "pan=mono|c0=0.5*c0+0.5*c1")
        s = lv[i + 10:i + 95]; s = [x - sum(s[max(0, j - 20):j + 21]) / len(s[max(0, j - 20):j + 21]) for j, x in enumerate(s)]   # remove the slow decay
        amp = math.sqrt(sum(x * x for x in s) / len(s)); ac = [sum(s[j] * s[j + g] for j in range(len(s) - g)) / (amp * amp * (len(s) - g) + 1e-9) for g in range(4, 45)]
        g = max(range(1, len(ac) - 1), key=lambda j: ac[j] if ac[j] >= ac[j - 1] and ac[j] >= ac[j + 1] else -9)
        top = max(lv[i:i + 10]); rel = i + round((HOLD + 0.55) / 0.02); tail = " ".join(f"{max(-99, lv[rel + g2] - top):.0f}" if rel + g2 < min(e, len(lv)) - 3 else "-" for g2 in (30, 75, 125))
        d = v if base is None else [x - y for x, y in zip(v, base)]; base = base or v
        print(f"{names[k] if k < len(names) else '?':16}" + "".join(f"{x:6.1f}" if k == 0 else f"{x:+6.1f}" for x in d) + f"{wide:7.1f}  {amp:3.1f} dB" + (f" @{50 / (g + 4):4.1f}/s" if ac[g] > .45 and amp > .5 else "        ") + f"  {tail}")
if __name__ == "__main__":
    t = [-90.] * 30 + [-20 - .1 * j for j in range(100)] + [-60.] * 30 + [-20.] * 100; assert onsets(t, .02) == [30, 160]
    t = [-90.] * 50 + [-60 + .4 * j for j in range(100)] + [-20.] * 50; o = onsets(t, .02); assert len(o) == 1 and 50 <= o[0] <= 70
    main(sys.argv[1], sys.argv[2:])
