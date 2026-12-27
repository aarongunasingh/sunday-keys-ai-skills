# Choosing sounds

The factory library is large and changes with updates, so search it (`sk.sh find N "words"` prints names, `audition` lets you record them). Names below were seen in the app; the pairings for styles are ordinary keyboard practice, except where marked approved.

## Finding your way
- Categories: Acoustic Piano & Keys, Arps & Sequences, Bass, Bells/Glass/Toy Piano, Brass, Guitar, Leads, Organ, Pads, Percussion & Aux (the list goes on below).
- Pad types: Airy, Bright, Dark, Glitchy, Motion, Noisy, Organ, Retro.
- Many sounds come as `Name | Variant`. Variants usually change room and tone: Dry/Room/Studio = close, Hall/Ambient = reverb already in it, Comp/Smashed = compressed and forward, Dark/Soft/Lite = gentler.
- **A Hall or Ambient variant already has space.** Adding a big reverb doubles it: choose Room/Dry/Studio when you add PrimaVerb.
- Search matches words in names, so try the plain word ("felt", "warm", "shimmer", "strings"), then a type.

Grand pianos: Concert Grand Piano (Anthem, Comp, Hall, Lite, Room), Felt Grand Piano (Dark, Dry, Hall, Lite, Room), Model B Grand (Ambient, Crushed, Hall, Studio), Old Church Grand (Ambient, Hall, Room, Smashed), SK Grand v3 (Extra Soft, Hall, Soft), Stage Grand Piano (Ambient, Dark, Hall, Lite, Room, Smashed), Studio Grand Piano (Comp, Hall, …).

Measured (chord C3 G3 C4 E4, 2026-12-27):
- Felt Grand Piano Dark, Dry, Room have the same tone; they differ in tail (Dark rings, Dry stops dead, Room in between). Dry is 2 dB louder. The felt is very wide (more side than centre), so it loses body on a mono PA, and dark: 16 dB between body and presence. +3 dB at 3 kHz helped.
- Concert Grand Piano | Room is narrower and about 9 dB brighter in presence than the felt.
- OB | Airy Pad: swells in over 2–3 s, almost no low end (stays out of the piano's way), little air until its top is lifted (+4 dB at 3.5 and 7.5 kHz).
- Epic Verb Pad: Dark has real low end; Full adds 9 dB presence.
- Pipe Organ | Loud: the only pipe organ in Standard (the rest are B3 or synth). About 2 s of room already in it, little below 100 Hz.
- At the same slider height: Pipe Organ −23, Stage Grand | Room −27, Choral Ensemble | Stack −27, String Ensemble | Stack −30 dB.
- Choral Ensemble | Stack: a real choir, much brighter than the choir pads; keep its reverb short or it smears. Choir pads: Innovators | Hope brightest, Breathy darkest, Universe has bass.
- String Ensemble | Stack: about 1.5 s release, carries the low end.
- JX Trackpad | Warm: very dark from the factory; approved after opening its high cut to 4.8 kHz.

Orchestral sounds, measured 2026-12-27, each alone at its factory slider height. "Swell" = seconds until it is within 3 dB of its loudest.

| Strings (B2 F#3 B3 D#4 F#4) | Level | Swell | What stands out |
|---|---|---|---|
| SK Orchestra, Smooth | -29.7 dB | 0.56 s | loudest, brightest, rings on longest: chosen to carry a song. Not known whether it has winds or horns in it |
| SK Orchestra, Full | -31.8 | 0.3 s | more low end, darker |
| Mello, Orchestra | -32.5 | not measured | mono and dull |
| SK Orchestra, Strings | -33.6 | 0.9 s | wide, little low end, stops within a second |
| Chamber Orchestra, Stack | -40.1 | 0.2 s | same tone, but 10 dB too quiet to lead |

- Harps (B4 D#5 F#5 B5): **Gentle Harp** is the brightest, rings longest and survives mono. Folk Harp is more side than centre, so thin on a mono PA. CS Harp is quieter and shorter.
- Dark pads (B1 F#2 B2 D#3 F#3): **Brassed Organ Pad** swells in over 1.9 s with its weight at 200 to 500 Hz, like low brass. Its factory EQ hides the top (high cut 2.8 kHz, a dip at 1.2 kHz): with the high cut at 9 kHz, taking the dip out gave 3 dB more mids. Clean Dirt and Ocean Current are nearly pure rumble. Epic Verb Dark and Full start at once and are mostly bass, weak at 200 to 500 Hz. Brass Destruction Pad and Bright Brass Sec Pad are 6 dB quieter and start at once.
- At full slider, loudest moment: felt piano -15, SK Orchestra Smooth -20, Brassed Organ Pad -20, Gentle Harp -21 LUFS.

## Layers by style (starting points)
| Style | Carries | Fills | Colour | Feel |
|---|---|---|---|---|
| Modern worship, full band | Concert or Stage Grand, Room | warm pad, about 7 dB under (approved) | pluck or arp in 1/8 for choruses | clear mids, pad out of the bass |
| Worship ballad, small team | Felt or Soft grand | airy or warm pad, 4–6 dB under | Halo Shimmer on the pad for the bridge | soft top, more room |
| Prayer / ambient | pad leads | second, darker pad or strings | felt piano, sparse, delay | long reverb, slow changes |
| Grand hymn, choir and orchestra | Pipe Organ | piano 9–10 dB and strings 7–10 dB under the organ | choir 7–13 dB under, from the first chorus on | long hall, no delay, brightness grows |
| Film ballad with orchestra (built once, not approved yet) | strings | felt piano 7 to 10 dB under | dark pad 4 dB under at the peak, 10 dB or more in verses; harp from B3 up, 7 to 10 dB under | large hall on the strings, brightness grows, 7 dB from verse to peak, ending on the pad alone |
| Hymn, congregation | grand with little reverb | soft organ or strings | – | direct, rhythm clear |
| Gospel | bright grand or electric piano | B3 organ with Rotor | brass stabs | dry, forward, dynamic |
| Pop / upbeat | compressed or bright grand | short synth pad | pluck with 1/8d delay | tight, little tail |
| 80s | electric piano or bright synth | retro pad with chorus | bells an octave up | wide, chorus |
| Lo-fi / R&B | electric piano | dark pad, quiet | vinyl noise, low mix | rolled-off top, slow tremolo |
| Cinematic / Christmas | felt piano or strings | dark pad | bells, glass | big hall, low cut on the tails |

## Making layers fit
- With a bass player, low-cut everything except the piano at 100 Hz or higher, and keep the piano's left hand light: the bottom belongs to the bass.
- Two sounds in the same range fight. Separate them by octave (each sound has a layer range on the keyboard strip), by tone (cut one where the other lives) or by time (one swells, one strikes).
- Solo playing can take more low end, width and reverb than playing with a band.
- The Tonic Pad at the lower left of the screen is a drone in one key, with Brightness and Shimmer. It is a quick alternative to a pad layer when the song stays in one key. Not used or tested in this skill yet.
- Sunday Keys also has a Patch Library and a Patch Builder that makes a patch from a text prompt ("+" → Create with Patch Builder). Not tested here.
