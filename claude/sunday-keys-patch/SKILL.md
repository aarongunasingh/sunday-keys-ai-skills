---
name: sunday-keys-patch
description: Builds, mixes and improves patches inside the Sunday Keys app on the user's iPad from a plain description, by controlling the iPad from this PC, recording its sound, measuring it, adjusting and re-recording. Use this whenever the user describes a sound, song, style or mood to play on keys ("make me a patch for Goodness of God", "warm pad with soft piano", "something ambient for the bridge", "80s synth lead", "organ for a gospel song"), or asks to change, mix, EQ, balance or add effects to a patch ("pad is too loud", "too muddy", "add shimmer", "make the chorus bigger"), or mentions Sunday Keys, Sunday Sounds, worship keys, setlist patches, snapshots or the iPad rig, even without the word "patch", or pastes a text that starts with SUNDAY KEYS BRIEF (from Gemini). Also use it for questions about which Sunday Keys sound or MIDI/audio effect to use and when. Not for Ableton Live projects or for songs that need no keyboard sound.
---

# Build a Sunday Keys patch from a description

The user plays a MIDI keyboard into an iPad running Sunday Keys (Standard), usually through an audio interface. The user describes a sound; you build it on the iPad, listen by recording and measuring, improve it, and offer versions to choose from. Assume a musician, not a programmer: talk about sound, not scripts.

You can't hear. You can measure loudness, tone balance, width and reverb tails, which finds real faults (muddy, too dark, buried, washed out) but can't tell you whether it is beautiful. So measure to get rid of faults, then let the user's ears choose. Say so when it matters, and never claim that something "sounds" good.

## Before you start
```bash
S="$HOME/.claude/skills/sunday-keys-patch/scripts"; W="<scratchpad>/patch"; mkdir -p "$W"; cd "$W"; bash "$S/check.sh"
```
Files land in the current folder, so start every command with `cd "$W"`. If the check reports a problem, read `references/setup.md`. Read `references/sounds.md` before choosing sounds and `references/effects.md` before choosing effects.

There is one iPad: run iPad commands one after another, never in parallel calls.

**Protect the user's work.** Build in the setlist "Claude Test" as a new patch, unless told another place. If that setlist doesn't exist, ask the user to create it. Don't change a patch that the user made or approved unless asked for that patch by name. `confirm` can't be undone. Deleting patches or setlists is the user's decision.

Recording captures what the iPad plays, not its microphone. Playing your own test chords is fine; say so before recording the user's own playing.

## 1. Understand the request
Turn the description into a short brief: feel, tempo, key, where in the song it is used, band or solo, which layers. If a song is named, look up its tempo, key and the recording's keyboard sounds rather than trusting memory. If you keep memory notes, check them for the user's sound preferences. Choose sensible defaults for what is left out and say what you assumed; ask only when two readings would give very different patches.

If the user pastes a `SUNDAY KEYS BRIEF`, that is the brief: read `references/gemini-brief.md` for how to check and translate it. If the user only has a YouTube link, you can't hear it: suggest running the Gemini skill `write-sunday-keys-brief` on it first.

Two or three layers is nearly always enough: one that carries the notes, one that fills behind it, perhaps one for colour. Each needs its own job and its own range.

## 2. Choose sounds by comparing, not by name
```bash
bash "$S/sk.sh" setlist "Claude Test" new "Patch name" tempo 72        # tempo is locked to the patch
bash "$S/sk.sh" audition 1 "felt"                                       # prints sounds with their row heights
bash "$S/aud.sh" 'C3 G3 C4 E4' 2 nameA=219 nameB=264 nameC=309           # one take per sound, then all numbers; hold 2 s for piano and plucks, 3 strings, 4 pads
bash "$S/sk.sh" pick 1 "Exact Sound Name"                               # or: cancel
```
(`. "$S/env.sh"` first, for `$PY`.) For a second layer, first mute the others (`vol 1 539`), or they play too. A search takes 20–50 s, so pick the words well and compare several sounds from one list. Candidates that differ only by a dB or so are the same choice: decide on tail, width and low end. For strings and pads also compare how fast they swell in with the song's chord pace. A name says little: pads called "dark" were nearly pure rumble, and the best brass-like pad was called an organ. If you already know the sound, `sound 1 "Exact Name"` adds it directly. Use chords in the song's key and in the range the user would play.

## 3. Build
One job per command, chained in a single call; it stops at the first failure and shows a screenshot. Run `"$PY" "$S/sk.py"` without arguments for all commands.
```bash
bash "$S/sk.sh" fx 1 3 PrimaVerb set "Wet 20; Low Cut 150" confirm power 1 3 on
bash "$S/sk.sh" eq 2 bands "1 200; 5 400 -3; 8 6000" confirm            # band freq gain width, "-" leaves alone
bash "$S/sk.sh" vol 2 472 save state
```
- At most about three effects per call (110 s limit).
- **`save` after changing volumes or on/off switches**; otherwise they are lost when another patch is opened.
- `presets` makes a picture of an effect's factory presets (read it), `preset "Name"` loads one. A preset plus one or two changes beats building from zero.
- Read before you change: `eq N` and `open N slot` print the factory settings. Sounds arrive already EQ'd, often with a tuned reverb switched on, and undoing a good factory choice by accident (say, a reverb's 486 Hz low cut) makes things worse.
- Volume slider: 443 = top, 460 ≈ −3.6 dB, 475 ≈ −7 dB, 495 ≈ −14 dB, 539 = silent.

## 4. Record and measure
```bash
bash "$S/sk.sh" save state                                              # solotake needs a saved snapshot and the slider positions
bash "$S/rec.sh" v1 15 "$("$PY" "$S/solotake.py" 'C3 G3 C4 E4' 443 472)" && "$PY" "$S/compare.py" v1.wav all piano pad
bash "$S/rec.sh" v1song 16 "$("$PY" "$S/chords.py" 3 'C2 C3 G3 E4' 'G2 B2 G3 D4' 'A2 C3 A3 E4')" && bash "$S/measure.sh" v1song.wav
bash "$S/rec.sh" fx 14 "$("$PY" "$S/abtake.py" 1 'C3 G3 C4 E4' '1 2')" && "$PY" "$S/compare.py" fx.wav dry reverb delay   # slots must be off first
```
Slow pads need time to swell: record each layer on its own with a longer hold, `HOLD=5 ONLY=2` in front of both scripts (`ONLY="all 1"` for the rest). Measuring another snapshot than the first: `SNAP=4` in front of `solotake.py`.

A piano or harp fades while strings and pads hold, so its average makes it look too quiet and its loudest moment too loud. Read both (`measure.sh`: I and Loudest) and set the level about halfway.

With three or four modules, muting inside the take eats the time. Mute first (`vol 1 539 vol 3 539 vol 4 539`), then record one layer with `HOLD=3 chords.py 3 '...'`, once per layer. Tapping a saved snapshot puts the volumes back.

A take is at most 18 s. `compare.py` prints the first chord in dB and the others as the difference from it. If it finds the wrong number of chords, don't use the numbers.

What to look for (guides from one approved mix, not rules):
| Reading | Likely problem | First move |
|---|---|---|
| Peak above −3 dB | may clip on loud playing | all sliders down |
| pad less than ~5 dB under the piano | piano buried | pad slider down; approved mix has about 7 dB (4–5 dB can suit a ballad) |
| mud (200–500 Hz) level with or above low, and pad strong there | muddy | dip 250–400 Hz on the pad first, then the piano |
| pad's presence more than ~35 dB under its mid | too dark, only felt as rumble | open the pad's high cut |
| two layers strong in the same band | masking | cut the one that fills, not the one that carries |
| level falls 3 dB or more at every chord change | strings or pad swell in too slowly | their reverb wetter (31 to 41 % took 1 to 2 dB off the holes; a longer release did nothing) |
| tail above −25 dB at 1.5 s on a rhythmic part | smears | less wet, smaller size |
| width falls sharply when layers are combined | they partly cancel in mono | less chorus on one of them |

## 5. Iterate
Each round: name the biggest fault, make one or two changes for it, record the **same chords** again, compare. Keep the change only if the number it was meant to move did move and nothing else got worse. Usually two or three rounds; stop when changes get smaller than about 1 dB. While a panel is open the keys still play, so test there and `discard` if it is worse.

Keep the first complete version's recording: it is the "before".

If the song has sections, set up snapshots once the full sound is right: `snap 1`, set volumes and switches, `save`; then `snap 2` and so on. Snapshots hold volumes, effect on/off, the Live Control and the mod wheel; EQ and effect settings are shared by all.
- **Switch every effect on before saving the first snapshot, or re-save them all**: selecting an old snapshot brings back its old switches. Check with `state` in each.
- Name them and set the fades: `snapname 2 "Verse 1" fade 2 1.5`. Each of these takes about 30 s, so three per call at most.
- Brightness that grows through the song: link a Tone frequency and an EQ shelf to the sound's Live Control (setup.md), then `live 1 35` per snapshot (it reads the bar back and lands within 5 %).
- Check the arc by recording the same line in every snapshot: `phrase.py 1.2 1.6 'G2 B3 D4 G4' ...` plays joined-up chords at song speed. Verse to climax +4 to +5 dB measured well for a hymn (not yet judged by ear). Quicker first look: `snaptake.py 'G2 G3 D4 B4' 1 2 3` plays one chord on each snapshot.
- An arp or sequence in the song: `references/gemini-brief.md`, section Arps. `steps.py take.wav BPM 1/16 'C4 E4 G4'` checks which note plays on each step.
- Chords change fast? `smear.py take.wav B3 F#4` shows how long old notes hang on under the next chord.

If the user brings a guide or chart, follow it, but set levels by measured loudness, not by its percentages: sounds differ by 7 dB at the same slider height. List what you did differently and why.

## 6. Hand over
```bash
bash "$S/match.sh" "$HOME/Sunday Keys/patches/<Patch name>" v1song.wav v3song.wav      # equal loudness, or the louder one always wins
```
Give the user the MP3s. Explain in plain words: what is in the patch and why, where it is on the iPad, what to listen for between the versions, what you couldn't check (soft and loud playing, how it feels under the fingers and with the band). Then ask which version the user prefers or what to change.

Write what you built into `patches/<Patch name>/recipe.md` (sounds, EQ, effects, volumes, tempo, snapshots, the user's verdict), so that "make the pad from last week softer" is easy later. When the user approves or rejects something, note it in memory (`sound-preferences`): that is how the next patch starts closer to the user's taste.

When the user comes back with a change, load the patch, check `state` against the recipe (it may have been changed by hand), and go straight to step 4.

| The user says | Try |
|---|---|
| too muddy / boomy | low cut and 250–400 Hz dip on the pad, then the piano |
| too thin | less low cut, +2 dB at 100–200 Hz, or Octave Up off |
| too dark / dull | open the high cut, +2 dB at 3–5 kHz |
| too bright / harsh | high shelf −2 to −3 dB, high cut 8–10 kHz |
| too washy | reverb wet down by a third, smaller size, more dry |
| too dry / small | PrimaVerb wet up 5–10%, or Lush Hall |
| pad too loud / soft | slider in steps of about 3 dB |
| boring / static | gentle movement on the pad only |
| chorus needs to lift | a snapshot: pad up, Octave Up on |
