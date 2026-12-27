# Effects in Sunday Keys: what each does, when to add it, where to start

Contents: how the chain works · which effect for which wish · MIDI effects · space (reverb, delay, shimmer) · movement (chorus, flanger, tremolo, rotor) · tone and level (EQ, tone, compressor, gain) · dirt (overdrive, bitcrusher) · pitch shifter · chains that work · snapshots

Where each statement comes from:
- **(M)** measured on one iPad (A16) in December 2026: Concert Grand Piano | Room, chord C3 G3 C4 E4, effect at default unless a preset is named. Numbers are the change against the same chord without the effect. One sound and one chord, so treat them as direction, not law.
- **(S)** from Sunday Sounds' manual and blog.
- No mark: ordinary keyboard and mixing practice. Test it by recording before and after.

## How the chain works
- Every sound (module) has 1 MIDI slot and 3 audio slots, run top to bottom, after the sound's own EQ (FX A) and compressor (FX B) (S). Five modules can be loaded in one patch view.
- Order matters. Usual order: tone/dirt → movement → delay → reverb. Reverb goes last so everything sits in the same room; overdrive after a reverb turns the tail to mush.
- New modules arrive with effects already in the slots. Most are off (leave those), but a reverb is often on with settings tuned for that sound: read it before changing it.
- **An effect on the wrong sound costs more than a missing effect.** Start dry, add one thing for one reason, and keep it only if the recording shows the reason was met.
- Confirm can't be undone (S). The keys still play while a panel is open, so record before pressing Confirm, then Discard if it got worse.
- Delay, Tremolo, Arpeggiator and Sequencer follow the patch tempo. Set the tempo first (`sk.sh tempo`), otherwise they are judged at the wrong speed.

## Which effect for which wish
| The user says | Reach for | Not |
|---|---|---|
| "more space", "bigger", "in a church" | PrimaVerb on the piano | more pad volume |
| "dreamy", "washy", "ambient", "swell" | SolaVerb on the pad, wet up | reverb on everything |
| "heavenly", "shimmery", "glow" | Halo Shimmer on the pad only | shimmer on piano |
| "fuller piano", "brighter for the chorus" | Octave Up in the MIDI slot, blend 40–60% | EQ boost up top |
| "movement", "less static pad" | Chorus or slow Tremolo autopan on the pad | flanger |
| "warmer", "less harsh" | the sound's own EQ: high shelf or high cut | Tone on top of an EQ |
| "muddy", "boomy with the band" | the sound's own EQ: low cut, dip 200–400 Hz | turning it down |
| "cuts through more" | EQ +2 dB at 2–4 kHz, then light compressor | volume alone |
| "even", "too jumpy" | Compressor, preset Gentle | Gain |
| "rhythmic", "pulse", "driving" | Delay dotted 1/8, Tremolo Subtle Eighth, or an arp sound | loud arps under vocals |
| "organ" | Rotor (it already is most of the organ's character) | big reverb on top |
| "lo-fi", "retro" | Chorus "Lofi Warble", Bitcrusher "Vinyl Noise" at low mix | full-mix bitcrusher |
| "simple to play", "one finger" | Easy Chord or Sequencer | |

## MIDI effects (one per sound; they change the notes, not the tone)
**Octave Up** – adds the note an octave above every note; Blend sets how hard that upper note is played (S). When: lift a chorus, thicken a thin right hand, sparkle on soft piano, pads that need air. Skip: already playing octaves or busy high parts, bass sounds. Start: Blend 40–60%. Presets: Full, Moderate, Subtle. (M, Blend 100%): +0.9 dB, mid +1.5, presence +1.2, air +1.7, bass unchanged.

**Arpeggiator** – turns held notes into a repeating pattern: up to 16 steps, each with its own velocity and on/off; subdivision follows the tempo; style up, down, up-down, down-up, random, chord (S). When: intros, builds, a synth layer under a held piano. Skip: on the main piano, or without a fixed tempo or click, because it will drift from the band. Start: a soft pluck or bell, 1/8, style Up, that module 8–12 dB under the piano, delay after it. Presets: Angelic Melody, Bass Eighths, Building Up, Chill Velo Chords, Fantastical Chords, Four Triples, Frantic Downward Pause, Get Down Fast, Megafun Arp, One Two Melodic (list may go on). (M, default): the chord becomes separate notes at the set speed, overall level about the same.

**Easy Chord** – one programmed key plays up to 8 notes; up to 99 chords; **keys that aren't programmed are silent** (S). When: beginners, or freeing a hand. Starts empty, so choose a preset or program it for the song's key. Follows Play In / Hear In when transposed (S). Presets: High Right Chords, Mostly Fifths, No Human, Simple Pad Chords 1, Smooth Like.

**Sequencer** – one programmed key triggers a melody or rhythm in tempo; unprogrammed keys are silent (S). When: a signature synth line the player can't also play. Starts empty. Presets: Acidic Octaves, Busy Dulci, Coastal Sequence, Dirt Bass Octaves, Four Octaves, Gentle Now Sequence, Lion Like, New Life, Octave Interest, One Two Fifths (list goes on).

Controls and presets of Easy Chord and Sequencer were looked at, not recorded.

## Space
**PrimaVerb** – realistic rooms and halls, light on the iPad's processor (S). When: acoustic piano, strings, plucks and arps in a small room, a touch on organ (S). Start: Medium Hall, wet 15–25%, dry 80–100%, low cut 100–200 Hz to keep the tail out of the bass. Approved by the user on piano: Medium Hall, 21% wet. Fast songs: smaller size and less wet, or chords run together. Reflectivity near maximum becomes an endless cloud (S). Leave Quality alone while playing (S). Presets: Bright Room, Cathedral, Dark Hall, Dark Room, Lush Hall (Ambient Hall, predelay 15%, reflectivity 52%, low cut 188 Hz, tone 15 kHz, chorus 33%, dry 100%, wet 36%). (M, default 40% wet): −2.5 dB, wider by 2 dB, tail −52 dB at 0.6 s, then gone.

**SolaVerb** – lush, ambient, changes the sound rather than placing it in a room (S). When: pads, covering chord changes (S). Turn any sound into a pad: wet 100, dry 0, low chorus, pitch mod up, tone down, size and reflectivity up (S). Start on a pad: size 60–70%, wet 35–45%, low cut 150–250 Hz. Approved by the user on a warm pad: size 70%, wet 44%. Skip on a rhythmic piano: (M, default) the tail is still at −25 dB after 1.5 s and −30 dB after 2.5 s, so quick chord changes smear. Don't change Size live (S). Presets: Bright Reflections, Deep Cavern, Pad Mod Verb, Small Space, Warm Lush.

**Delay** – echoes in tempo: 1/4, dotted 1/8, 1/8, 1/16, 1/32; ping-pong moves them left and right; a lower Filter makes echoes darker (S). When: plucks, lead lines, sparse piano, arps; dotted 1/8 is the modern-worship guitar rhythm. Start: 1/8d or 1/4, feedback 20–35%, mix 10–20%, filter around 1–2 kHz so echoes stay behind. Skip: dense chords, wrong tempo. The default 50% mix is loud. Presets: Dark Quarter, Dark Surface, Free Waker, Near Infinite, Olaf Sync, Quick Slapback, Stereo Edge, Straight Eighth. (M, default): −0.6 dB, tail −25/−42/−54 dB at 0.6/1.5/2.5 s.

**Halo Shimmer** – reverb whose tail climbs an octave. When: pads and sustained sounds, quiet bridges, endings; Sunday Sounds advises against it on pianos (S, said of the older version). Start: preset Subtle Shimmer, or wet 10–20%, tone 50–66%. Skip: when the high pad already fills the top, or under bright cymbals. (M, default): the chord itself is unchanged but it keeps ringing at about −30 dB 2.5 s after release, so it builds up over chord changes. Presets: Angelic, Momentary Layers, Shadow Glimmer, Subtle Shimmer.

## Movement
**Chorus** – slow doubling, wider and richer. When: electric piano, pads, clean synths, a thin sound that needs width. Skip: acoustic piano (sounds out of tune), bass. Start: Depth 20–30%, Mix 30–50% (default mix is 100%). Presets: Be Three See One, Dimension (gentle and wide), Fast Feedback, Lofi Warble, Pad Chorus 1. (M, default): +1.3 dB, wider by 2 dB.

**Flanger** – a sweeping jet-like swirl. When: a special moment on a synth pad or lead. Rarely right in a worship set. Presets: Carousel, Everglower, Inverted Swirl, Pleasing, Psycho Slow, Retro Unison Flange, Spaceship, Strange Reso, Underwater. Start: Pleasing, mix 20–30%. (M, default): −1.8 dB, low end −3.6 dB, wider by 1.7 dB, slow movement.

**Tremolo** – volume pulse in tempo, or left-right panning with stereo on. When: electric piano, pads that should breathe with the song, a pulse without extra notes. Skip: main piano. Start: Subtle Eighth, or Pad AutoPan / Slow Autopan for width that moves. Default depth 80% chops hard. Presets: Eighth Ebb, EP Not Vibrato, Intense Sixteenth, Mono Quarter, Pad AutoPan, Slow Autopan, Stereo Lush, Subtle Eighth, The Chopper, Wide Wider. (M, default): −3.9 dB, level swings by about 5 dB, so raise the slider or lower the depth.

**Rotor** – rotating organ speaker with slow/brake/fast. When: B3-type organs; slow for verses, fast to lift. Skip: anything else, unless a dark, woozy keyboard is wanted. Presets: Fast Cheese, Record Scratcher, Slow and Wide, Subtle Slow. (M, slow, on piano): −2.3 dB, mid and presence −7 dB, air −12 dB, narrower: much darker, so check the organ isn't buried.

## Tone and level
**The sound's own Equalizer (FX A)** – use this first; it is free and doesn't take a slot. Look at the factory settings before adding: pads often already have strong EQ. Bands: 1 low cut, 2 low shelf, 3–6 peaks, 7 high shelf, 8 high cut. Starting moves: low cut 30–45 Hz on piano, 150–250 Hz on a pad under a piano; −2 to −3 dB around 250–400 Hz for mud; +2 dB at 2.5–4 kHz for clarity; high cut 5–12 kHz to push a layer back. Cut before boosting, 2–3 dB at a time. Measure a sound alone before judging it: a factory pad here looked fine on paper and was far too dark.

**Equalizer (audio slot)** – same eight bands, flat at the start. When: a second EQ after dirt or reverb, or a tone change to switch on in one snapshot (the sound's own EQ can't change per snapshot). Presets: Boosted Lows, Brighten Up, Clean Up Mud, Hollow.

**Tone** – one high-cut knob, 20 Hz–20 kHz; at the default 20 kHz it does nothing (M). When: a quick "darker in the verse" that a snapshot can switch, or a knob to link to a live control for filter sweeps. Start: 2–6 kHz. No factory presets.

**Compressor** (slot, or FX B in each sound) – evens out loud and soft. **Default Dry/Wet is 0%, so switching it on does nothing until a preset or the slider raises it (M).** When: piano that must stay audible under a band, electric piano, bass. Skip: pads (already even), quiet expressive solo piano. Presets: Gentle, Moderate (4:1, −25 dB, 20/61 ms, 100% wet, +1.5 dB out), Smashed. (M, Moderate): −2.5 dB on a loud chord. On-screen keys can't vary touch, so its real job, soft against loud, needs the user's own playing to judge.

**Gain** – level only, −∞ to +6 dB; above 0 may clip (S). When: matching loudness after an effect, or a quieter version of a sound in one snapshot. Presets: Less, More Less, Way Less.

## Dirt
**Overdrive** – warmth to grit. When: electric piano, organ, synth bass, leads. Start: Saturator, or drive 20–40%, mix 20–40%. Skip: clean acoustic piano, reverbed pads. The default drive is 96%. Presets: Full Driven, Fuzzy Wuzzy, Saturator, Under Cover. (M, default): −2.7 dB, mud −4, presence unchanged, so thinner and more forward.

**Bitcrusher** – digital crunch; lower bit depth and sample rate = more (S). When: lo-fi intros, special effects. Start: Vinyl Noise, mix 10–25%. Default mix is 100%. Presets: Its a Me, Ring Modder, Total Crush, Vinyl Noise. (M, default): only the air band rises, +9 dB: fizz.

## Pitch
**Pitch Shifter** – adds a copy shifted by −24 to +24 semitones; Amount sets how much. When: a faint octave above for sparkle, or an octave below for weight on a pad. Fifths clash with some chords. Unlike Octave Up it shifts the audio, so it sounds more artificial but also works on tails and arps. Start: +12 at 10–20%. Presets: Chaos Delay, Fifth Up, Harpsi Octave, Star Glitch, Temple Echo, Whale Noise, Zimmer Glimmer. (M, +12 at 20%): about −0.4 dB, air +1: subtle.

## Chains that work as starting points
| Sound | Slot 1 | Slot 2 | Slot 3 |
|---|---|---|---|
| Worship piano | – | Delay 1/4 or 1/8d, mix 10% (optional, slow songs) | PrimaVerb Medium Hall 20% |
| Felt or ballad piano | – | – | PrimaVerb Lush Hall, wet 20–30% |
| Warm pad under piano | Chorus Pad Chorus 1 (optional) | – | SolaVerb size 70%, wet 45% |
| Bridge or intro pad | Tremolo Pad AutoPan | Halo Shimmer subtle | SolaVerb |
| Electric piano | Overdrive Saturator, low mix | Tremolo or Chorus | PrimaVerb small room |
| Pipe organ (hymn) | Tone, on the Live Control | Equalizer shelf 4 kHz, on the same Live Control | PrimaVerb Lush Hall 31%, chorus 0; never Rotor |
| Strings under an organ | – | – | SolaVerb 35%, chorus and pitch mod 0, low cut 250 Hz |
| Strings carrying a song | Tone, on the Live Control | – | PrimaVerb Lush Hall 41%, chorus 0 |
| Choir with quick chords | – | Halo Shimmer Subtle, last chorus only | SolaVerb size 30, reflectivity 25, wet 30 |
| B3 organ | Rotor slow | Overdrive, light | PrimaVerb small room, 10% |
| Pluck or arp | Tone 4–8 kHz | Delay 1/8d | PrimaVerb small room |

The piano and pad reverb settings are approved by the user; the rest are untested starting points.

## Snapshots: arranging a song
Up to 5 per patch. Each stores **only** volume sliders, effect on/off, mod wheel and Live Control position (S, Live Control tested); effect settings and EQ are shared by all. So plan effects as things to switch: load a big reverb in slot 3 and turn it on only in the bridge snapshot. Audio effects can fade between snapshots, MIDI effects jump (S). Volume and on/off changes are lost on leaving the patch unless the snapshot is saved (tested), and confirming an effect change updates the snapshots that exist (S).
