"""swell.py take.wav ... : how a held chord starts and ends: seconds until it is within 3 dB of its loudest, and how long after the release until it is 20 and 40 dB down.
For one chord per take. A strings or pad sound that needs over a second is late on fast chords."""
import array, math, sys, wave
def swell(lv, step):                                  # lv = level in dB every `step` seconds
    s = next(i for i, x in enumerate(lv) if x > -75); sm = [sum(lv[max(0, i - 3):i + 4]) / len(lv[max(0, i - 3):i + 4]) for i in range(len(lv))]; top = max(sm)
    up = next(i for i in range(s, len(sm)) if sm[i] > top - 3); last = max(i for i, x in enumerate(sm) if x > top - 3)
    gone = lambda d: next((round((i - last) * step, 1) for i in range(last, len(sm)) if sm[i] < top - d), None)
    return round(top, 1), round((up - s) * step, 2), gone(20), gone(40)
def main(path):
    w = wave.open(path); r = w.getframerate(); a = array.array("h", w.readframes(w.getnframes())); n = r // 25 * 2
    top, up, d20, d40 = swell([10 * math.log10(sum(x * x for x in a[i:i + n]) / n / 32768 ** 2 + 1e-10) for i in range(0, len(a) - n, n)], 0.04)
    say = lambda d: f"{d} s" if d is not None else "longer than the take"
    print(f"{path.removesuffix('.wav')[:16]:16}  loudest {top} dB, there after {up} s; after the release 20 dB down: {say(d20)}, 40 dB down: {say(d40)}")
if __name__ == "__main__":
    t = [-100.] * 10 + [-60 + 2 * i for i in range(20)] + [-20.] * 60 + [-20 - 2. * i for i in range(30)]; top, up, d20, d40 = swell(t, 0.04)
    assert top == -20 and 0.6 < up < 0.9 and 0.3 < d20 < 0.6 and 0.7 < d40 < 1
    for p in sys.argv[1:]: main(p)
