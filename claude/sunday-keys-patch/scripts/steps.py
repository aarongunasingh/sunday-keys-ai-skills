"""steps.py take.wav BPM 1/16 'C4 E4 G4 C5' [STEPS] : which of these notes is struck on each step of an arp or sequence, to compare with the wanted pattern.
Give every note the held chord can produce. Works on plucks and short sounds; on slow pads nothing is "struck". 1/8t = triplet, 1/8d = dotted."""
import array, math, sys, wave
from smear import freq, level
def length(bpm, v): return 240 / bpm * (1 / int(v.rstrip("td")[2:])) * {"t": 2 / 3, "d": 1.5}.get(v[-1], 1)
def struck(m, r, bpm, v, notes, count):
    d = length(bpm, v); w = min(0.8 * d, 0.12); n = int(r * w); f = int(r * 0.005)
    env = [max(map(abs, m[i:i + f])) for i in range(0, len(m) - f, f)]; t0 = next(i for i, e in enumerate(env) if e > max(env) / 30) * 0.005
    at = lambda q, t: level(m, r, freq(q), max(0, int(r * t)), n)
    rows = []
    for k in range(count):
        t = t0 + k * d
        if t + w > len(m) / r: break
        rows.append([(q, at(q, t), at(q, t) - (at(q, t - w - 0.005) if t - w > 0 else -120)) for q in notes])
    top = max(l for row in rows for _, l, _ in row)
    return t0, [[(q, l) for q, l, up in row if up > 6 and l > top - 25 and l > max(x[1] for x in row) - 15] for row in rows], top
if __name__ == "__main__":
    a = sys.argv
    if a[1] == "selftest":
        r = 8000; pat = ["C4", None, "G4", "C5", "E4", None, "G4", "C5"]; d = length(100, "1/16"); m = [0.0] * int(r * 3)
        for k in range(16):
            if pat[k % 8]:
                for i in range(int(r * 0.4)):
                    j = int(r * (0.3 + k * d)) + i
                    if j < len(m): m[j] += 0.2 * math.exp(-i / r / 0.05) * math.sin(2 * math.pi * freq(pat[k % 8]) * i / r)
        _, s, _ = struck(m, r, 100, "1/16", ["C4", "E4", "G4", "C5"], 16)
        assert [x[0][0] if x else None for x in s] == pat * 2, s; assert abs(length(120, "1/8d") - 0.375) < 1e-9 and abs(length(120, "1/8t") - 1 / 6) < 1e-9; print("ok"); sys.exit()
    w = wave.open(a[1]); r = w.getframerate(); x = array.array("h", w.readframes(w.getnframes())); m = [(p + q) / 65536 for p, q in zip(x[::2], x[1::2])]
    t0, s, top = struck(m, r, float(a[2]), a[3], a[4].split(), int(a[5]) if len(a) > 5 else 16)
    print(f"first note at {t0:.2f} s, one step = {length(float(a[2]), a[3]):.3f} s"); print(" ".join("+".join(q for q, _ in row) or "-" for row in s)); print("level under the loudest:", " ".join(f"{max(l for _, l in row) - top:.0f}" if row else "-" for row in s))
