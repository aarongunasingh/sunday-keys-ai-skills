# Setup, screen layout and known traps

## Getting the iPad ready
Needed: iPad unlocked with Sunday Keys installed; PC and iPad on the same Wi-Fi (or a cable); the Apple Devices app open on the PC; the iphone-control daemon running.

1. Apple Devices app: PowerShell `Start-Process "shell:AppsFolder\AppleInc.AppleDevices_nzyj5cx40ttqa!App"`.
2. Daemon: check first with `"$LOCALAPPDATA/Programs/iphone-control/iphone-control.exe" status`. If it isn't running, start it as a **background task** (run_in_background), PowerShell: `$env:IPHONE_CONTROL_LANG='en'; & "$env:LOCALAPPDATA\Programs\iphone-control\iphone-control.exe" daemon`. One is enough; a second one breaks things. Wait for `State Ready`.
3. `sk.sh launch`, then `check.sh` again. The app must be in landscape, 1180x820.

"Phone not connected": ask the user to wake and unlock the iPad (the passcode is theirs to enter) or to plug it in. Developer Mode must be on (Settings → Privacy & Security).

Programs (tested versions): [iphone-control](https://github.com/Derrors/iphone-control) 0.5.5, pymobiledevice3 11.84.0 (`uv tool install pymobiledevice3`), the Python package `mcp` (`uv tool install mcp`), ffmpeg. If one is missing, ask before installing.

Own settings go in `scripts/local.env`, which stays on this PC:
```
SK_UDID=<the iPad's id, shown by "iphone-control status" in the line Phone>
SK_PY="<only if mcp is installed in another Python: full path to its python.exe, with forward slashes>"
```

## Raw tool calls
For anything `sk.py` can't do: `"$PY" "$S/ipad.py" '[["iphone_tap",{"x":500,"y":60,"then":"screenshot"}],["iphone_list_elements",{"filter":"Sound/power"}]]'`. `'[]'` lists all tools. Raw screenshots are sideways: `ffmpeg -i in.png -vf transpose=2 out.png`, or use `sk.sh shot`.

## Screen layout (Sunday Keys 2.6.2)
- Modules 1–5: centre x = 398, 570, 742, 914, 1086. More modules may exist beyond them; not tried.
- Effect slots: y = 180 MIDI, 237, 289, 341. Power button x = centre − 49, name x = centre + 24. Sound settings button (centre + 59, 122): tabs FX A Equalizer, FX B Compressor, Settings; also Remove Sound, Export to Library.
- Volume slider handle, measured: y 443 top, 460 −3.6 dB, 475 −7 dB, 495 −14 dB, 515 below −20 dB, 539 silent. The "0 dB" or "−3 dB" printed beside a slider belongs to the sound and doesn't move with the slider.
- Tempo (339,60), its Patch Lock (489,60). Setlists (281,118). "+" (155,337): new patch, library, Patch Builder.
- Snapshots y 607, x = 372 + 126 per step; save button (966,606). Sustain (1030,606), layer ranges (1086,606), 88 keys (1140,606). Keys at y 776 (white) and 746 (black); `chords.py` needs the 88-key view.

## Traps, all met in practice
- **Reading the screen as text is slow** (1–5 s, worst with a panel open), pictures are fast. Hence the 110 s limit per call.
- **The tempo lock stores the tempo of the moment it is closed.** Changing the tempo afterwards is forgotten; `tempo` handles this. A patch without the lock keeps whatever tempo was last set.
- **A drag shorter than about 10 points counts as a tap** and opens a "Link to Live Control" pop-up that blocks everything. The scripts always add 40 points sideways. If it opens, `discard` closes it (and the panel).
- **Live Control** (bar under slot 3, each sound has one): open the effect, long-press the knob, switch on "Link to Live Control", drag Min and Max, tap beside the pop-up, confirm. Several settings can share it. `live N %` moves it. A real wheel or pedal can be linked with MIDI Learn. Tested on Tone and Equalizer.
- **Linking Tone, by position**: `fx N 1 Tone`, power (852,104), long-press the handle (692,328), switch (384,340), drag Min from (104,304), tap (600,430), `confirm`. Min dropped at x 221 gave 1.4 kHz (good for strings and harp), at x 190 0.46 kHz (dark pad).
- **A plain sideways swipe on a Live Control bar scrolls the module strip** instead, and then every column number is wrong. `live` holds the bar first, closes the pop-up this opens, and scrolls back if needed. If a sound shows up in the wrong column, that is why: nothing is lost.
- **Envelope**: strings, pads and harp have a tab ADSR in the sound's settings, the felt piano doesn't. Tap (centre + 59, 122), then (277,135); `set "Release 2800"` works there.
- **Mod Filter** (tab in the sound's settings): on Pipe Organ and Choral Ensemble the on-screen wheel changed nothing we could measure, whatever the range. Not tested with a real wheel. Use the Live Control instead.
- Sound settings, tab Settings: Block Sustain (ignore the pedal), transpose, voice count, pan, and Volume Fader Range (that is the "−3 dB" beside a slider: its top).
- **Note names**: the app's range editor calls middle C C3; our scripts call it C4. Ranges: button at (1086,606), scroll down, drag the round handles (20 points per white key), same button at (1085,72) closes it.
- Snapshots glide for 2 s by default; a slider touched before that jumps back.
- If a command hits the time limit, a panel may still be open and the next settings would land on the wrong sound. `eq` and `open` now refuse in that case: look with `shot` first.
- If the iPad shows a lock or Touch ID screen, somebody is using it: don't touch it, wait until check.sh finds Sunday Keys again.
- A search in the sound browser takes 20–50 s. The piano under the browser opens only after a sound is selected; `audition` does this.
- New sounds arrive with an empty MIDI slot and three effects, of which a reverb is often **already on**.
- Taps while a panel is opening or closing are lost. `confirm` and `discard` wait for the panel to go.
- `tempo` right after `new` once stopped with "no tempo box on show". The tempo was right but not locked: run `tempo` again.
- Range handles can land one key beside the target: check the note names in the row afterwards.
- Gains move in steps of 0.5 dB, frequencies in rounded steps; the scripts accept 4% off for frequencies, 1 for percent, 0.3 for dB.
- Upright sliders in Hz (Delay's Filter) aren't supported by `set`: use a preset or drag by hand.
- In the sound browser don't tap right of x 1040: that gives star ratings.
- After tapping a text field wait for the keyboard before typing. Typing goes through the clipboard.
- `iphone_terminate_app` can't close Sunday Keys. To test whether something was saved, open another patch and come back.
- **Recording needs the daemon running**: the iPad allows one Wi-Fi heartbeat per computer and the recorder relies on the daemon's. A second one kills the stream after 10 s. Streams end after about 18 s.
- Always check that `rec.sh` reports 0 lost packets, and that no dialog was open during the take.
- On-screen keys can't play softer or louder, so dynamics and the feel of the touch need the user.
- Not known: whether recording works, or mutes the sound, while an audio interface is connected to the iPad; whether the iPad's volume changes the recorded level.
