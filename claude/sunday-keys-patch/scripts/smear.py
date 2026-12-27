"""smear.py take.wav B3 G4 F#4 [START END] : level in dB of single notes every 0.2 s, to see how long a note of the old chord hangs on under the next one.
Use it on a phrase.py take, with notes that are in only one of two neighbouring chords. 20 dB down within about 0.3 s is clean."""
import array, math, sys, wave
def freq(n): return 440 * 2 ** ((("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B").index(n[:-1]) - 9) / 12 + int(n[-1]) - 4)
def level(m, r, f, i, n):
    k = 2 * math.cos(2 * math.pi * f / r); s1 = s2 = 0
    for j in range(n): s1, s2 = m[i + j] * (0.5 - 0.5 * math.cos(2 * math.pi * j / n)) + k * s1 - s2, s1
    return 10 * math.log10(max(s1 * s1 + s2 * s2 - k * s1 * s2, 0) / (n / 4) ** 2 / 4 + 1e-12)
if __name__ == "__main__":
    t = [math.sin(2 * math.pi * 440 * i / 8000) for i in range(1600)]; assert abs(freq("A4") - 440) < 1e-9 and abs(freq("C4") - 261.63) < 0.01 and level(t, 8000, 440, 0, 1600) - level(t, 8000, 330, 0, 1600) > 30
    notes = [a for a in sys.argv[2:] if a[0].isalpha()]; lim = [float(a) for a in sys.argv[2:] if not a[0].isalpha()]
    w = wave.open(sys.argv[1]); r = w.getframerate(); a = array.array("h", w.readframes(w.getnframes())); m = [(x + y) / 65536 for x, y in zip(a[::2], a[1::2])]; n = int(r * 0.2)
    lo, hi = lim or (1.6, 7.8); ts = [x / 10 for x in range(round(lo * 10), round(min(hi, len(m) / r - 0.3) * 10), 2)]
    print("time ", " ".join(f"{x:5.1f}" for x in ts))
    for q in notes: print(f"{q:5}", " ".join(f"{level(m, r, freq(q), int(r * x), n):5.0f}" for x in ts))
