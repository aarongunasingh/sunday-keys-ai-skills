"""Sunday Keys building steps, run one after another in one go:
  sk.py new "Patch name"            new empty patch in the loaded setlist
        sound 1 "Exact Sound Name"  add a sound to module 1-5 (module must be empty)
        find 2 "warm pad"           search the sound library from an EMPTY module; adds nothing
        audition 2 "warm pad"       same, but leaves the browser open with the piano showing, to hear sounds before adding
        pick 2 "Exact Sound Name"   add one of them            cancel   close the browser, add nothing
        tempo 72                    set the song's tempo and lock it to the patch
        fx 1 midi|1|2|3 "Effect"    put an effect in that slot of module 1-5 and leave its panel OPEN (values printed)
        open 1 midi|1|2|3           open the effect already in that slot (values printed)
        eq 1                        open module 1's equalizer (values printed)
        power 1 midi|1|2|3 on|off   switch an effect on or off
        confirm | discard           close the open panel. Confirm can't be undone.
        presets                     picture of the open effect's preset list
        preset "Name"               load one of them into the open effect
        set "Reflectivity 40; Wet 25"        turn knobs and sliders of the open effect panel, by label, to these readings
        bands "1 40; 5 310 -2.5; 8 12000"    same for the open equalizer: BAND FREQ [GAIN [WIDTH]], "-" leaves one alone
                                    bands: 1 low cut, 2 low shelf, 3-6 peaks, 7 high shelf, 8 high cut
        vol 2 472                   volume slider of a module: 443 = top, 460 = -3.6 dB, 475 = -7, 495 = -14, 539 = silent
        live 1 35                   move a module's Live Control to this %. Link a setting to it first (long-press the knob, see setup.md). Snapshots save it.
        launch                      bring Sunday Keys to the front
        save                        save the snapshot. Volumes and effect on/off are LOST on patch change without this.
        snap 2                      select snapshot 1-5 (1 is called Default); selecting one also puts back its saved volumes and effect on/off
        snapname 2 "Verse 1"        name a SAVED snapshot
        fade 2 1.5                  how long it takes to fade in: 0, 0.5, 1, 1.5, 2 or 2.5 s (the app's default is 2)
        setlist "Name"              load a setlist
        patch "Name"                switch to another patch in the loaded setlist
        state                       list what is loaded: sounds, volumes, effects on/off
        shot                        screenshot"""
import asyncio, base64, math, os, re, subprocess, sys, time
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
EXE = os.path.expandvars(r"%LOCALAPPDATA%\Programs\iphone-control\iphone-control.exe")
HERE = os.getcwd()                                            # pictures land in the current folder
COL = lambda n: 398 + 172 * (int(n) - 1)                      # centre of module n (1-5)
ROW = {"midi": 180, "1": 237, "2": 289, "3": 341}             # effect slots, top to bottom = signal order
EL = re.compile(r'^(\w+) "((?:[^"\\]|\n)*)"(?: value="[^"]*")? @\((\d+),(\d+)\)', re.M)
S = None

async def call(name, **a):
    r = await S.call_tool(name, a)
    for c in r.content:
        if c.type == "image":
            p = os.path.join(HERE, f"shot-{int(time.time())}.png"); open(p, "wb").write(base64.b64decode(c.data))
            up = p[:-4] + "-up.png"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-vf", "transpose=2", up]); os.remove(p); print("screenshot:", up)
    t = "\n".join(c.text for c in r.content if c.type == "text")
    if r.isError: raise SystemExit(f"FAILED {name} {a}: {t[:300]}")
    return t
async def els(f=""): return [(k, l.replace("\n", " "), int(x), int(y)) for k, l, x, y in EL.findall(await call("iphone_list_elements", limit=300, **({"filter": f} if f else {})))]
async def tap(x, y): await call("iphone_tap", x=x, y=y)
async def wait(text, state="appeared", t=9):
    """poll the element list (about 1 s a look; the tool's own wait takes 4-5 s) until text shows or is gone; returns the match"""
    end = time.time() + t
    while True:
        m = [i for i in await els(text)]
        if bool(m) == (state == "appeared"): return m
        if time.time() > end: raise SystemExit(f"FAILED: {text!r} not {state} after {t} s")
        await asyncio.sleep(0.2)
async def press(text):
    m = [i for i in await wait(text) if i[1] == text and i[0] == "Button"]
    if not m: raise SystemExit(f"FAILED: no button {text!r}")
    await tap(m[0][2], m[0][3])
async def type_in(x, y, text, **how):
    await tap(x, y); await wait("space"); await asyncio.sleep(0.5); await call("iphone_type_text", text=text, **how)
async def panel(title=""):
    """values inside the open panel: label lines followed by their reading"""
    e = [i for i in await els() if 240 < i[2] < 1000 and 30 < i[3] < 500 and i[0] in ("StaticText", "Button", "Switch") and not re.search(r"^(Sound/|Header/|Setlist/|Common/|Panic|Master|Effects, Notes|Audio 0|Midi, |Live Control|Add Sound|120|-?\d+ dB$|Patch Lock)", i[1]) or (290 < i[2] < 900 and 200 < i[3] < 500 and re.search(r"\d", i[1]) and i[0] == "StaticText")]
    if title and not any(l == title and y < 160 for _, l, x, y in e): raise SystemExit(f"FAILED: the open panel is not {title}: {e[:6]}")
    print("  panel:", " | ".join(f"{l} ({x},{y})" for _, l, x, y in sorted(e, key=lambda i: (i[3] // 12, i[2]))))

async def new(name):
    if not await els("Create a New Patch"): await tap(155, 337); await wait("Create a New Patch")
    await press("Create a New Patch")
    await wait("New Patch name"); f = [i for i in await els() if i[0] == "TextField"]
    await type_in(540, f[0][3] if f else 431, name)
    if not await els(name): raise SystemExit("patch name did not go in")
    await press("Save"); await wait("Add Sound"); print("new patch:", name)
async def browser(n, words):
    if not await els(f"Add Sound to Module {n}"): await tap(COL(n), 330); await wait(f"Add Sound to Module {n}")
    if words: await type_in(1000, 78, words, replace=True); await tap(1105, 767); await asyncio.sleep(1)          # replace: the box keeps the words of the last search
async def rows(): return [(l, y) for k, l, x, y in await els() if k == "Button" and abs(x - 972) < 4 and 200 < y < 760]
async def add(n):
    """add the sound that is selected in the open browser"""
    m = [i for i in await els("Add Sound") if abs(i[2] - 1080) < 4 and i[3] > 400]; await tap(1080, m[0][3])
    await wait(f"Add Sound to Module {n}", "gone"); await asyncio.sleep(1.5)
    e = await els(); print(f"module {n}:", [l for _, l, x, y in e if abs(x - COL(n)) < 60 and 105 < y < 360 and not l.startswith("Sound/")])
async def sound(n, name): await browser(n, " ".join(name.replace("|", " ").split())); await press(name); await add(n)
async def audition(n, words):
    """open the browser on a search with the piano showing, so sounds can be played before adding one; prints each row's y"""
    await browser(n, words); r = await rows()
    if not r: raise SystemExit(f"no sounds found for {words!r}")
    piano = lambda e: any(abs(i[2] - 1080) < 4 and 500 < i[3] < 560 for i in e)
    if not piano(await els("Add Sound")):
        await tap(900, r[0][1]); await asyncio.sleep(1); await tap(62, 754); await asyncio.sleep(1.2)      # the piano button is dead until a sound is selected
        if not piano(await els("Add Sound")): raise SystemExit("the piano didn't open under the sound browser")
        r = await rows()
    print("rows:", " ; ".join(f"{l} (y={y})" for l, y in r if y < 480), "\nstill open: record them with aud.sh, then: pick N \"Name\", or cancel")
async def pick(n, name): await press(name); await add(n)
async def cancel(): await press("Cancel"); await wait("Add Sound to Module", "gone"); print("nothing added")
async def find(n, words):
    """search the sound library from empty module n, print matches, add nothing"""
    await browser(n, words); seen = []
    for i in range(3):
        new_ = [l for l, y in await rows() if l not in seen]; seen += new_
        if len(new_) < 6: break
        await call("iphone_swipe", from_x=920, from_y=470, to_x=920, to_y=240, seconds=0.5); await asyncio.sleep(1)
    print(f"{len(seen)} sounds for {words!r}:", " ; ".join(seen)); await press("Cancel"); await wait(f"Add Sound to Module {n}", "gone")
async def locked(): return not any("Lock" in l for _, l, x, y in await els("Patch") if abs(x - 490) < 6 and y < 80)
async def tempo(bpm):
    """set the tempo (delays, arps and sequences follow it) and lock it to this patch. The lock stores the tempo of the moment it is closed, so: open, set, close."""
    if not await els("TAP TEMPO"):
        if await locked(): await tap(489, 60); await asyncio.sleep(0.8)
        await tap(339, 60); await wait("TAP TEMPO")
    for _ in range(12):                                               # its number box can't be overwritten from here, so step to the value
        v = next((float(l) for k, l, x, y in await els("TextField") if k == "TextField" and re.fullmatch(r"[\d.]+", l)), None)
        if v is None: raise SystemExit("FAILED: no tempo box on show")
        d = round((float(bpm) - v) * 2)                               # one tap is half a beat
        if d == 0: break
        await call("iphone_batch", steps=[{"tool": "iphone_tap", "x": 499 if d > 0 else 339, "y": 298}] * min(20, abs(d))); await asyncio.sleep(0.5)
    await tap(620, 700); await wait("TAP TEMPO", "gone"); await tap(489, 60); await asyncio.sleep(0.8)
    now = [l for _, l, x, y in await els("/4") if y < 80]; ok = await locked(); print("tempo now:", now, "locked to the patch" if ok else "NOT LOCKED")
    if not ok or not now or float(now[0].split(",")[0]) != float(bpm): raise SystemExit(f"FAILED: tempo {bpm} not set and locked")
async def ready():
    """a panel left open (say, by a run that hit the time limit) would swallow the taps, and its sound would get the next sound's settings"""
    if await els("Discard Changes"): raise SystemExit("another panel is still open: look with 'shot', then confirm or discard it first")
async def open_(n, slot): await ready(); await tap(COL(n) + 24, ROW[slot]); await asyncio.sleep(1.2)
async def open_fx(n, slot): await open_(n, slot); await panel()
async def fx(n, slot, name):
    # fixed positions, because one look at the screen takes 2-5 s while a panel is open; the title check at the end catches a miss
    midi = {"Arpeggiator": (414, 314), "Octave Up": (590, 314), "Easy Chord": (414, 386), "Sequencer": (590, 386)}
    names = ["Bitcrusher", "Equalizer", "Overdrive", "SolaVerb", "Chorus", "Flanger", "Pitch Shifter", "Tone", "Compressor", "Gain", "PrimaVerb", "Tremolo", "Delay", "Halo Shimmer", "Rotor"]
    spot = midi if slot == "midi" else {m: (326 + 176 * (i % 4), 242 + 72 * (i // 4)) for i, m in enumerate(names)}
    if name not in spot: raise SystemExit(f"FAILED: {name!r} is not one of {list(spot)}")
    was = " ".join(l for _, l, x, y in await els("Midi" if slot == "midi" else "Audio 0") if abs(x - COL(n) - 24) < 8 and abs(y - ROW[slot]) < 8)
    async def listed(): return any(i[1] == "Select Effect" for i in await els("Select Effect"))          # exact: an empty slot's own label also contains these words
    await open_(n, slot)
    if not await listed():                                                           # an empty slot opens the list by itself
        if slot == "midi": await press("Replace Effect")                             # MIDI panels differ in size, so look for it
        else: await tap(277 if "Rotor" in was else 378, 99)                          # audio panels: always here, except Rotor's wider one
        end = time.time() + 9
        while not await listed():
            if time.time() > end: raise SystemExit("the effect list didn't open")
    await tap(*spot[name]); await asyncio.sleep(1.5)
    print(f"module {n} slot {slot}: {name}"); await panel(name)
async def eq(n): await ready(); await tap(COL(n) + 59, 122); await wait("FX A"); await press("FX A: , Equalizer"); await wait("Bandwidth"); await panel()
async def power(n, slot, want):
    x = COL(n) - 49; now = next(l for _, l, a, b in await els("Sound/power") if abs(a - x) < 8 and abs(b - ROW[slot]) < 8).split()[-1]
    if now != want: await tap(x, ROW[slot])
    print(f"module {n} slot {slot}: {now} -> {want}")
async def close(b):
    for t in (3, 6):                      # with a menu open the first tap only closes that menu
        await press(b)
        try: await wait("Discard Changes", "gone", t); return print(b)
        except SystemExit:
            if t == 6: raise
async def confirm(): await close("Confirm")
async def discard(): await close("Discard Changes")
async def menu():                      # open the Presets menu, return its centre x and a reader for the rows on show
    p = next(i for i in await els("Presets") if i[1] == "Presets"); await tap(p[2], p[3]); await asyncio.sleep(1)
    async def rows(): return [(l, y) for k, l, x, y in sorted(await els(), key=lambda i: i[3]) if abs(x - p[2] - 92) < 3 and p[3] + 15 < y < p[3] + 325 and k in ("Button", "StaticText") and l not in ("FACTORY PRESETS", "Save Preset as") and not re.fullmatch(r"-?[\d.,]+ ?(%|Hz|dB|kHz|ms)?", l)]
    async def scroll(): await call("iphone_swipe", from_x=p[2] + 92, from_y=p[3] + 280, to_x=p[2] + 92, to_y=p[3] + 90, seconds=0.4); await asyncio.sleep(0.8)
    return p, rows, scroll
async def presets():
    """one picture: the top of the preset list, then the rest. Reading the names as text takes 20-40 s on a busy panel"""
    p = next(i for i in await els("Presets") if i[1] == "Presets"); await tap(p[2], p[3]); await asyncio.sleep(1); x = p[2] + 92
    pics = [await photo()]
    for _ in range(2): await call("iphone_swipe", from_x=x, from_y=p[3] + 280, to_x=x, to_y=p[3] + 60, seconds=0.3); await asyncio.sleep(0.9); pics.append(await photo())
    out = os.path.join(HERE, f"presets-{int(time.time())}.png"); crop = f"transpose=2,crop=330:420:{x - 180}:{max(0, p[3] - 60)}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *[v for q in pics for v in ("-i", q)], "-filter_complex", "".join(f"[{i}]{crop}[v{i}];" for i in range(3)) + "[v0][v1][v2]hstack=3", out], check=True); [os.remove(q) for q in pics]
    print("  presets (look at this picture):", out); await tap(p[2], p[3]); await asyncio.sleep(0.8)
async def preset(name):
    p, rows, scroll = await menu(); at = dict(await rows())
    for _ in range(5):
        if name in at: break
        await scroll(); at = dict(await rows())
    if name not in at: raise SystemExit(f"no preset {name!r} here, only {list(at)}")
    await tap(p[2] + 92, at[name]); await asyncio.sleep(1); 
    if await els("Apply"): await press("Apply"); await asyncio.sleep(1)
    print("preset:", name); await panel()
# --- turning knobs and sliders: look once, adjust everything that is off, look again ---
FULL = re.compile(r'^StaticText "((?:[^"\\]|\n)*)" @\((\d+),(\d+)\) (\d+)x\d+', re.M)
BAND = [246, 345, 443, 541, 639, 738, 836, 934]              # columns of a sound's own equalizer
def num(t):
    """'4,786 Hz' -> (4786.0, 'Hz'); None if the text isn't a reading"""
    m = re.fullmatch(r"([-+]?[\d,]*\.?\d+) ?(%|k?Hz|dB|ms|:1)?", t.replace("\u2212", "-").strip())
    return (float(m[1].replace(",", "")) * (1000 if m[2] == "kHz" else 1), "Hz" if m[2] == "kHz" else m[2] or "") if m else None
def near(e, x, y, dx=25, dy=8):
    m = [num(l) for l, a, b, w in e if abs(a - x) < dx and abs(b - y) < dy and num(l)]
    if not m: raise SystemExit(f"no reading at ({x},{y})")
    return m[0]
def locate(e, label):
    """find a control by its label -> (kind, value, unit, where)"""
    m = [i for i in e if i[0] == label and 240 < i[1] < 1000 and i[2] < 560]
    if len(m) != 1: raise SystemExit(f"{len(m)} controls called {label!r}; labels here: {sorted({l for l, x, y, w in e if 240 < x < 1000 and y < 560 and not num(l)})}")
    _, x, y, w = m[0]; v = [(num(l), a, b, c) for l, a, b, c in e if num(l)]; left = x - w / 2
    for n, a, b, c in v:                                      # label and reading to the right of their knob
        if 12 < b - y < 30 and abs(a - c / 2 - left) < 12: return ("knob", *n, (left - 27, (y + b) / 2))
    for n, a, b, c in v:                                      # reading at the right end of the label's line, a sideways slider below with its limits written at both ends
        ends = sorted((i for i in v if 20 < i[2] - y < 45 and (i[1] < x + 30 or abs(i[1] - a) < 80)), key=lambda i: i[1])
        if abs(b - y) < 5 and a > x + 60 and len(ends) >= 2: return ("across", *n, (ends[0][1] + ends[0][3] / 2 + 22, ends[-1][1] - ends[-1][3] / 2 - 24, ends[0][2], ends[0][0][0], ends[-1][0][0]))
    for n, a, b, c in sorted(v, key=lambda i: i[2]):          # reading below: a knob in between, or far below: an upright slider
        if abs(a - x) < 14 and b > y + 40: return ("upright", *n, (x, y + 36, b - 39)) if b - y > 150 else ("knob", *n, (x, (y + b) / 2))
    raise SystemExit(f"can't tell how {label!r} is laid out: take a shot and drag it with ipad.py")
def spot(kind, v, at):                                        # where a slider's handle is at value v
    if kind == "upright": return at[1] + (100 - v) / 100 * (at[2] - at[1])
    lo, hi, _, a, b = at; f = math.log2 if a > 0 and b / a >= 100 else float
    return lo + (f(max(v, a)) - f(a)) / (f(b) - f(a)) * (hi - lo)
def close_enough(v, goal, unit): return abs(v - goal) <= {"%": 1, "dB": 0.3}.get(unit, max(abs(goal) * 0.04, 0.02))
def points(gap, slope):                                       # how far to drag a knob; the first ~7 points of a drag are swallowed
    n = max(-100, min(100, gap / slope)); up = n - 40
    return n, n / (1 - 7 / math.hypot(40, up)) - 40
async def settle(want):
    """want = {name: (goal, function that finds the control in the element list)}"""
    seen, slope, off = {}, {}, {}
    for turn in range(8):
        t0 = time.time(); t = await call("iphone_list_elements", filter="StaticText", limit=300); e = [(l.replace("\n", " "), int(x), int(y), int(w)) for l, x, y, w in FULL.findall(t)]
        if "Link to Live" in t: raise SystemExit("the 'Link to Live Control' pop-up opened; close it and try again")
        now = {k: (goal, *find(e)) for k, (goal, find) in want.items()}
        todo = {k: v for k, v in now.items() if not close_enough(v[2], v[0], v[3])}; print(f"  look {turn + 1} ({time.time() - t0:.0f}s):", " | ".join(f"{k} {v[2]:g}->{v[0]:g}" for k, v in todo.items()) or "all right", flush=True)
        if not todo: print("  set:", " | ".join(f"{k} {v[2]:g} {v[3]}".strip() for k, v in now.items())); return
        drags = []
        for k, (goal, kind, v, unit, at) in todo.items():
            if kind == "knob":                                # full range = 180 points of right + up. A drag under ~10 points is a tap and opens a pop-up, so always go 40 right
                f = math.log2 if unit == "Hz" and min(v, goal) >= 15 else float
                if k in seen:
                    old, n = seen[k]
                    if abs(n) > 12 and (f(v) - f(old)) / n > 0: slope[k] = (f(v) - f(old)) / n
                    elif (f(goal) - f(old)) * (f(goal) - f(v)) < 0: slope[k] *= 1.6       # a short drag overshot: turn less, or it swings around the goal for ever
                s = slope.setdefault(k, 10 / 180 if f is math.log2 else {"%": 100, "dB": 36}.get(unit, max(abs(goal - v) * 4, 0.1)) / 180)
                n, up = points(f(goal) - f(v), s); seen[k] = (v, n); x, y = at
                drags.append((x, y, x + 40, y - up))
            else:
                if kind == "upright" and unit != "%": raise SystemExit(f"{k} is an upright slider in {unit}, only % ones are supported: load a preset, or take a shot and drag it with ipad.py")
                here, there = spot(kind, v, at), spot(kind, goal, at)
                if k in seen: off[k] = off.get(k, 0) + there - here
                seen[k] = (v, 0); aim = there + off.get(k, 0); p = (at[0], here, at[0] + 40, aim) if kind == "upright" else (here, at[2], aim, at[2] + 40)   # the 40 sideways is ignored but keeps a small drag from counting as a tap
                drags.append(p)
        await call("iphone_batch", steps=[{"tool": "iphone_swipe", **dict(zip(("from_x", "from_y", "to_x", "to_y"), (round(q, 1) for q in p))), "seconds": 0.5} for p in drags]); await asyncio.sleep(0.3)
    raise SystemExit("still off: " + " | ".join(f"{k} {v[2]:g} (wanted {v[0]:g})" for k, v in todo.items()))
async def set_(text):
    want = {}
    for part in text.split(";"): label, v = part.strip().rsplit(" ", 1); want[label] = (float(v), lambda e, label=label: locate(e, label))
    await settle(want)
async def bands(text):
    want = {}
    for part in text.split(";"):
        i, *v = part.split(); x = BAND[int(i) - 1]
        for what, goal, ky, ry in zip(("freq", "gain", "width"), v, (260, 352, 440), (298, 386, 472)):
            if goal != "-": want[f"band {i} {what}"] = (float(goal), lambda e, x=x, ky=ky, ry=ry: ("knob", *near(e, x, ry), (x, ky)))
    await settle(want)
async def vol(n, y):
    """slider handle height, measured: 443 = top, 460 = -3.6 dB, 475 = -7, 495 = -14, 539 = silent"""
    goal = aim = int(y); old = None
    for _ in range(8):
        now = next(b for _, l, a, b in await els("VSlider/bottom") if abs(a - COL(n)) < 14)
        if abs(now - goal) <= 1: return print(f"module {n}: slider y={now}")
        if now == old:                                        # a small move is swallowed: pull the slider away, then come back from there
            await call("iphone_swipe", from_x=COL(n), from_y=now, to_x=COL(n), to_y=505 if now < 480 else 455, seconds=0.5); old, aim = None, goal; continue
        if old is not None: aim += goal - now
        old = now; await call("iphone_swipe", from_x=COL(n), from_y=now, to_x=COL(n) + 40, to_y=aim, seconds=0.6)
    raise SystemExit(f"slider of module {n} is at {now}, wanted {goal}")
def bars(d):
    """from the pixels of an upright 1180x820 picture: how full each Live Control bar is (%), and whether the module strip stands at its left end"""
    px = lambda x, y: d[3 * (y * 1180 + x):3 * (y * 1180 + x) + 3]; lit = lambda p: max(p) - min(p) > 70          # the filled part has the module's colour, the rest is grey
    return [round(sum(lit(px(x, 379)) for x in range(COL(n) - 70, COL(n) + 68)) / 1.38) for n in range(1, 6)], min(px(340, 569)) > 100      # (340,569): the scroll line under the modules
async def look():
    p = await photo(); d = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", "transpose=2", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout; os.remove(p); return bars(d)
async def live(n, pct):
    """a plain swipe on the bar scrolls the module strip instead, so hold 0.8 s first. That also opens a pop-up, closed by a tap beside it. Moves under about 5 % are swallowed"""
    n = int(n); x = COL(n) - 73
    for _ in range(6):
        now, home = await look()
        if not home: print("  module strip was scrolled, going back"); await call("iphone_batch", steps=[{"tool": "iphone_swipe", "from_x": 420, "from_y": 552, "to_x": 1100, "to_y": 552, "seconds": 0.4}, {"tool": "wait", "seconds": 0.9}]); continue
        d = float(pct) - now[n - 1]
        if now[n - 1] == 0 and any(l == "Live Control" and abs(a - COL(n) + 26) < 14 for _, l, a, b in await els("Live Control")): raise SystemExit(f"nothing is linked to module {n}'s Live Control yet, see setup.md")
        if abs(d) <= 5: return print(f"module {n}: live control {now[n - 1]} %")
        a = x + (18 if d > 0 else 126)
        await call("iphone_batch", steps=[{"tool": "iphone_swipe", "from_x": a, "from_y": 394, "to_x": round(a + 1.44 * d, 1), "to_y": 394, "seconds": 0.6, "hold": 0.8}, {"tool": "wait", "seconds": 0.4}, {"tool": "iphone_tap", "x": 640, "y": 572}, {"tool": "wait", "seconds": 0.6}])
    raise SystemExit(f"live control of module {n} is at {now[n - 1]} %, wanted {pct}" if home else "the module strip doesn't scroll back")
async def setlist(name):
    """load a setlist"""
    if not await els("Load Setlist"): await tap(281, 118); await wait("Load Setlist")
    m = [i for i in await els(name) if i[1] == name and i[3] > 440 and i[2] < 400]
    if not m: raise SystemExit(f"no setlist {name!r} on show")
    await tap(m[0][2], m[0][3]); await asyncio.sleep(0.8); await tap(1080, 754); await wait("Load Setlist", "gone"); await asyncio.sleep(2); print("setlist:", name)
async def snap(n): await tap(372 + 126 * (int(n) - 1), 607); await asyncio.sleep(2.8); print("snapshot", n, "selected")        # by default the sliders glide for 2 s; touching one before that is undone
async def snapbutton(n):                                      # its text is "Name, Default" or "Name, 1.5 s"
    return next(i[1] for i in await els() if i[0] == "Button" and abs(i[2] - 372 - 126 * (int(n) - 1)) < 9 and abs(i[3] - 607) < 4)
async def snapmenu(n, item): await call("iphone_long_press", x=372 + 126 * (int(n) - 1), y=607, seconds=1.2); await press(item)
async def snapname(n, name):
    await snapmenu(n, "Rename"); await wait("Rename Snapshot"); await type_in(762, 431, name)          # the x empties the box and opens the keyboard
    await press("Save"); await wait("Rename Snapshot", "gone"); b = await snapbutton(n); print("snapshot", n, "is now:", b)
    if not b.startswith(name): raise SystemExit(f"FAILED: wanted {name!r}")
async def fade(n, sec):
    y = {0: 401, 0.5: 453, 1: 505, 1.5: 557, 2: 609, 2.5: 661}[float(sec)]; own = not (await snapbutton(n)).endswith(", Default")
    await snapmenu(n, "Customize"); await wait("Use Custom Settings")
    if not own: await tap(812, 159); await asyncio.sleep(0.7)
    await tap(762, 352); await asyncio.sleep(0.8); await tap(640, y); await asyncio.sleep(0.6); await tap(862, 62); await asyncio.sleep(0.8)
    if await els("Use Custom Settings"): await tap(862, 62); await wait("Use Custom Settings", "gone")          # choosing the length it already had leaves the list open, and the first tap only closes that
    b = await snapbutton(n); print("snapshot", n, "is now:", b)
    if float(sec) and not b.endswith(f", {float(sec):g} s"): raise SystemExit(f"FAILED: wanted a fade of {sec} s")
async def launch(): await call("iphone_launch_app", app="com.sundaysounds.sundaykeys"); await wait("Header/Logo", t=20); print("Sunday Keys is in front")
async def save(): await tap(966, 606); await asyncio.sleep(1); print("snapshot saved (volumes and effect on/off)")
async def patch(name):
    """switch to another patch in the loaded setlist"""
    m = [i for i in await els(name) if i[2] < 300 and 140 < i[3] < 320]
    if not m: raise SystemExit(f"no patch {name!r} on show in the list at the left")
    await tap(40, m[0][3]); await asyncio.sleep(2.5); print("patch:", name)
async def state():
    """what is loaded: sounds, volumes, effects and whether each is on"""
    e = await els()
    for n in range(1, 6):
        near = lambda dx, lo, hi: [l for _, l, x, y in e if abs(x - COL(n) - dx) < 14 and lo < y < hi]
        if any(l == "Add Sound" for l in near(0, 320, 340)): continue
        fx = [(near(24, y - 8, y + 8) + ["empty"])[0].split(", ")[-1] + ("" if any("on" in l.split()[-1:] for l in near(-49, y - 8, y + 8)) else " (off)") for y in ROW.values()]
        print(f"module {n}: {(near(-24, 108, 135) + ['?'])[0]} | slider y={next((y for _, l, x, y in e if l == 'Common/VSlider/bottom' and abs(x - COL(n)) < 14), '?')} | " + " | ".join(fx))
async def photo():
    r = await S.call_tool("iphone_screenshot", {}); p = os.path.join(HERE, f"raw-{time.time_ns()}.png")
    open(p, "wb").write(base64.b64decode(next(c.data for c in r.content if c.type == "image"))); return p
async def shot(): await call("iphone_screenshot")
CMDS = {"new": (new, 1), "sound": (sound, 2), "fx": (fx, 3), "find": (find, 2), "audition": (audition, 2), "pick": (pick, 2), "cancel": (cancel, 0), "tempo": (tempo, 1), "open": (open_fx, 2), "eq": (eq, 1), "power": (power, 3), "confirm": (confirm, 0), "discard": (discard, 0), "presets": (presets, 0), "preset": (preset, 1), "set": (set_, 1), "bands": (bands, 1), "vol": (vol, 2), "live": (live, 2), "launch": (launch, 0), "setlist": (setlist, 1), "snap": (snap, 1), "snapname": (snapname, 2), "fade": (fade, 2), "save": (save, 0), "patch": (patch, 1), "state": (state, 0), "shot": (shot, 0)}

async def main(a):
    global S
    todo = []
    while a: f, k = CMDS[a[0]]; todo.append((f, a[1:1 + k])); assert len(a) > k, f"{a[0]} needs {k} values"; a = a[1 + k:]
    async with stdio_client(StdioServerParameters(command=EXE, args=["mcp"], env={**os.environ, "IPHONE_CONTROL_LANG": "en"})) as (r, w):
        async with ClientSession(r, w) as S:
            await S.initialize()
            for f, args in todo:
                t = time.time()
                try: await f(*args)
                except (SystemExit, Exception) as e:                       # say what broke and leave the screen as it is
                    print(f"FAILED at {f.__name__} {args}: {e}", flush=True); await shot(); sys.stdout.flush(); os._exit(1)
                print(f"  [{time.time() - t:.0f}s]", flush=True)
if __name__ == "__main__":
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    if sys.argv[1] == "selftest":
        e = [("Reflectivity", 392, 338, 55), ("30 %", 380, 358, 31), ("Wet", 835, 206, 22), ("40 %", 835, 468, 31), ("Attack", 476, 222, 35), ("20 ms", 476, 316, 35)]; o = [("Blend", 434, 218, 30), ("100 %", 740, 218, 34), ("0 %", 403, 248, 20), ("100 %", 784, 248, 32)]
        assert num("4,786 Hz") == (4786, "Hz") and num("2:1") == (2, ":1") and num("Medium Hall") is None and num("20 kHz") == (20000, "Hz")
        assert locate(e, "Reflectivity")[:3] == ("knob", 30, "%") and abs(locate(e, "Reflectivity")[3][0] - 337.5) < 1
        k, v, u, at = locate(e, "Wet"); assert k == "upright" and abs(spot(k, 40, at) - 355) < 3
        assert locate(e, "Attack") == ("knob", 20, "ms", (476, 269)); k, v, u, at = locate(o, "Blend"); assert k == "across" and v == 100 and abs(spot(k, 100, at) - 744) < 3
        d = bytearray(b"\x50" * 1180 * 820 * 3)
        for a in range(COL(2) - 70, COL(2) - 1): d[3 * (379 * 1180 + a):3 * (379 * 1180 + a) + 3] = b"\x20\xd0\x60"
        assert bars(d) == ([0, 50, 0, 0, 0], False); d[3 * (569 * 1180 + 340):3 * (569 * 1180 + 340) + 3] = b"\x9e" * 3; assert bars(d)[1]
        raise SystemExit(print("ok"))
    asyncio.run(main(sys.argv[1:]))
