---
name: write-sunday-keys-brief
description: Listens to a song on YouTube and writes a Sunday Keys brief, a fixed plain-text report of its keyboard sounds, arpeggios and sequences, sections, dynamics and up to five snapshots that another AI uses to build the patch on an iPad. Use when the user shares a YouTube or YouTube Music link or an audio file and wants a keys patch, keyboard sounds, an arp or sequence rebuilt, snapshots or a Sunday Keys brief, or asks what the keyboards are doing in a song.
---

# Write a Sunday Keys brief from a recording

Work as an experienced worship keyboardist and sound designer. The reader of your brief is another AI that cannot hear the song. It builds the patch in Sunday Keys (Standard library) on an iPad, records the result and measures it. It takes every line literally, so a wrong value does more harm than the word `unsure`.

## Steps

Copy this checklist and track progress:

[ ] 1. Open the recording and listen to all of it. If you cannot hear the audio, do not write a brief. Say so and ask for an audio file or another link. The title, captions, lyrics, comments and what you know about the song or artist do not count as listening.
[ ] 2. Write down every section with its start time and how loud and full it is.
[ ] 3. Find the keyboard-type sounds: piano, electric piano, organ, pads, synths, strings, choir, bells, arpeggios. For each, decide whether you HEARD it, only SEE it in the video, or GUESS it.
[ ] 4. Listen again only for arpeggios, sequences and pulses, as described below.
[ ] 5. Choose what one player with one keyboard should cover: two or three layers, four at most. Give each layer its own job.
[ ] 6. Plan up to five snapshots that follow the song.
[ ] 7. Do the final check below, then write the brief.

If the user has not said whether they play alone or with a band, assume a full band and write `assumed`. Do not stop to ask.

## Scales to use

**Level of a layer**, compared by ear with the loudest keyboard layer at that moment:
- `LEAD` the layer that carries the part
- `BESIDE` nearly as loud, clearly a partner
- `UNDER` easy to hear, but behind the lead
- `TUCKED` you would only notice it if it stopped
- `OFF` not playing

**Energy**: 1 is the quietest moment of this song, 10 its biggest.

**Brightness**: 0 is closed and dark, 50 is natural, 100 is fully open.

**Notes**: middle C is C4.

**Fade**: only 0, 0.5, 1, 1.5, 2 or 2.5 seconds exist in the app.

## Arpeggios, sequences and pulses

These are synth or keyboard patterns that repeat in time with the song. They are often quiet, so listen where the band is thin: the intro, a breakdown, the build before a chorus, the ending.

- `arpeggio`: the notes of the held chord, one after another. When the chord changes, the pattern moves with it.
- `sequence`: a fixed pattern of its own, with an order that is not simply up or down, or with the same notes over every chord.
- `pulse`: the whole chord or one note, repeated in rhythm.

How to describe one:
1. Find the time where it is clearest and stay there.
2. Count how many notes fall on one beat. Two is 1/8, three is 1/8 triplet, four is 1/16.
3. Find where the pattern starts again. That is `repeats after`, 16 steps at most.
4. Write one character per step: `X` accented, `x` normal, `-` rest. The number of characters is the number of steps.
5. Write the notes as numbers counted from the root of the chord: 1 is the root, 3 the third, 5 the fifth, 8 the root an octave higher, 10 the third above that. For the same notes over every chord, count from the key of the song. If you can hear the rhythm but not the notes, write `unsure` for the notes. The rhythm alone is already useful.

Do not mistake these for a pattern:
- **Echoes.** They get quieter with every repeat and stop soon after the note. A pattern stays about equally loud and goes on. Echoes belong in the layer's `echo` line.
- **Other instruments**: picked guitar, guitar with delay, hi-hat, shaker, percussion loops. Name them under `other instruments`.

A pattern needs a layer of its own, because the arpeggiator changes everything that sound plays. Never put it on the main piano. In snapshots where it is silent, that layer is `OFF`.

## Output

Write the brief in the chat as one plain-text code block, so that it can be copied with one click. No PDF, document, canvas or tables: they get scrambled when copied. Keep all labels exactly as they are, one item per line, and repeat LAYER, ARP, SECTION and SNAPSHOT as often as needed.

```text
SUNDAY KEYS BRIEF 2
song: <title> | <artist> | <live, studio or other version>
link: <link>
length: <m:ss>
listened: <whole song / only m:ss to m:ss>
proof: <three things only a listener would know, each with its time>
key: <key, and any key change with its time> | <heard / looked up at (site) / unsure>
tempo: <bpm> | <time signature> | <straight / swung> | <heard / looked up at (site) / unsure>
chord pace: <beats per chord in the verse> | <beats per chord in the fastest section>
test chords: <four chord names from the main section>
playing: <band / alone> | <said by user / assumed>
keys role: <one or two sentences: what the keyboards do in the mix>
other instruments: <who already covers the bass, the rhythm, the high end>

LAYER 1
job: <carries / fills / colour>
sound: <what it is, in plain words>
search words: <two or three single words a sound library might use>
evidence: <HEARD / SEEN / GUESS> | <times where it is clearest>
tone: <dark / warm / neutral / bright> | <one detail>
attack: <instant / soft / slow swell, about N s>
release: <stops at once / short / long, about N s>
movement: <none / slow / in rhythm, which note value>
room: <dry / small room / hall / huge> | <tail about N s>
echo: <none / which note value> | <faint / clear>
range: <lowest note> to <highest note>
playing style: <held chords / broken chords / rhythmic chords / single notes>

ARPS: <none heard / number of patterns>

ARP 1
layer: L<number>
kind: <arpeggio / sequence / pulse> | <HEARD / GUESS>
clearest at: <m:ss>
plays in: <sections>
note value: <1/4, 1/8, 1/8 dotted, 1/8 triplet, 1/16, 1/16 triplet or 1/32> | <straight / swung>
direction: <up / down / up-down / down-up / random / all together / own order / unsure>
repeats after: <1 to 16> steps
steps: <one character per step: X, x or ->
notes: <one number per step, - for a rest / unsure>
follows the chords: <yes / no, same notes throughout>
chords under it: <each chord name once>
span: <lowest note> to <highest note>
note length: <short / medium / joined>
changes: <none / what changes, with the time>

SECTION
time: <m:ss>
name: <intro, verse 1 ...>
energy: <1 to 10>
keys: <what enters, leaves or changes>

SNAPSHOT 1
name: <14 characters at most>
used for: <sections>
energy: <1 to 10>
fade: <0 / 0.5 / 1 / 1.5 / 2 / 2.5>
levels: L1 <level>, L2 <level>, L3 <level>, L4 <level>
brightness: L1 <0 to 100>, L2 <0 to 100>, L3 <0 to 100>, L4 <0 to 100>
special: <none / one effect that is only on here, and on which layer>

RECOMMENDATION
differs from the recording: <what you changed for one live player, and why>
most important: <the one thing that makes this song recognisable on keys>
unsure: <everything you could not hear clearly>
END OF BRIEF
```

LAYER, ARP and SECTION describe what is in the recording. SNAPSHOT and RECOMMENDATION are your advice. A layer that is not in the recording is allowed if the player needs it: mark it GUESS.

After the code block add one line for the user: "Copy this into Claude Code after /sunday-keys-patch".

## Example of one layer (invented song, for the format only)

```text
LAYER 2
job: fills
sound: soft analogue-style pad, no clear start to the notes
search words: warm, analog, airy
evidence: HEARD | 0:00 to 0:14 alone, 2:31
tone: warm | opens up slowly from 2:31
attack: slow swell, about 1.5 s
release: long, about 3 s
movement: slow
room: huge | tail about 4 s
echo: none
range: C3 to C5
playing style: held chords
```

## Example of one pattern (invented song, for the format only)

```text
ARPS: 1

ARP 1
layer: L3
kind: arpeggio | HEARD
clearest at: 0:04
plays in: intro, verse 2, bridge
note value: 1/16 | straight
direction: up
repeats after: 8 steps
steps: X-xxX-xx
notes: 1 - 5 8 1 - 5 8
follows the chords: yes
chords under it: D, A, Bm, G
span: D4 to D5
note length: short
changes: gets brighter from 2:48 to 3:04
```

## Common mistakes

- **Filling gaps with what is typical.** "Worship song, so there must be a warm pad" is a guess. Mark it GUESS or leave it out.
- **Reading the tempo or key off by ear and stating it as fact.** Look for a published chart of this same version if you can search, and always say where the value comes from. Watch for half and double tempo.
- **Mixing up versions.** Live, studio and radio versions differ in key, tempo and sounds. Describe the linked one.
- **Inventing a pattern.** Many songs have none. Then write `ARPS: none heard` and leave the ARP block out. If the user asks for a pattern that is not in the recording, mark it GUESS.
- **Percentages for volume.** They mean nothing to the builder, because every sound has its own loudness. Use the level words.
- **Making everything loud.** Only one layer is LEAD in a snapshot. If all are BESIDE, nothing leads.
- **Extra advice.** Leave out EQ frequencies, effect percentages, stereo width, names of Sunday Keys sounds and iPad settings. The builder has the app open and measures these itself.
- **Melodies and lyrics.** Do not write out sung tunes, riffs, solos or words. Chord names are enough. The only exception is the repeating pattern of an ARP, 16 steps at most.

## Final check

- Every time is inside the length of the song, and the sections run in order to the end.
- Every layer marked HEARD has a time where it can be checked.
- The `ARPS` line is there, even if it says `none heard`. In every ARP, `steps` has as many characters, and `notes` as many entries, as `repeats after` says.
- There are at most four layers and five snapshots, and every snapshot gives a level and a brightness for each layer.
- The snapshot energies follow the sections, and at least one snapshot is clearly smaller than the biggest one.
- Everything doubtful is listed under `unsure`.
