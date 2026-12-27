# Sunday Keys AI skills

Turn a song into a playable [Sunday Keys](https://sundaysounds.com) patch with two AI skills:

- **Gemini listens.** It hears the song on YouTube and writes down what the keyboards do.
- **Claude builds.** It makes the patch on your iPad, plays it, records it, measures it and improves it.

You choose the song, and your ears make the final decision.

```mermaid
flowchart TD
    A["You: a YouTube link"] --> B["Gemini skill<br/>listens to the song"]
    B --> C["Sunday Keys brief<br/>sounds, sections, levels, snapshots"]
    C --> D["You: copy and paste"]
    D --> E["Claude skill<br/>builds the patch on the iPad"]
    G["You: describe a sound<br/>in your own words"] --> E
    E --> F["Finished patch, MP3s and a recipe"]
    F --> H{"Happy with it?"}
    H -- "No: say what to change" --> E
    H -- Yes --> I["Play it"]
```

You can skip Gemini. "Soft felt piano with a warm pad, 72 bpm" is enough for Claude to start.

> Unofficial project, not connected to Sunday Sounds, Google, Anthropic or Apple. It works on one tested setup (see [Limits](#limits)), so expect to adjust things on yours.

## What is in here

| Folder | For | What it does |
|---|---|---|
| [`gemini/write-sunday-keys-brief`](gemini/write-sunday-keys-brief/SKILL.md) | Gemini | Listens to a song and writes a brief in a fixed format |
| [`claude/sunday-keys-patch`](claude/sunday-keys-patch/SKILL.md) | Claude Code | Builds, records, measures and improves the patch |

## How Claude builds a patch

Claude can't hear. It records the iPad and measures loudness, tone balance, stereo width and how long the reverb rings. That finds real faults, such as a muddy pad or a buried piano. It can't tell whether a patch is beautiful, so it gives you recordings to judge.

```mermaid
flowchart TD
    A["Understand the request<br/>song, key, tempo, layers"] --> B["Compare a few sounds<br/>and pick one per layer"]
    B --> C["Build: EQ, effects, volumes"]
    C --> D["Play test chords and record them"]
    D --> E["Measure"]
    E --> F{"Clear fault?"}
    F -- "Yes: change one or two things" --> C
    F -- No --> G["Set up and check the snapshots"]
    G --> H["MP3s and recipe for you"]
```

This is how the PC and the iPad work together:

```mermaid
flowchart TD
    A["Claude Code<br/>with the skill"] --> B["iphone-control<br/>on the PC"]
    B -- "taps, knobs, test chords" --> C["Sunday Keys<br/>on the iPad"]
    C -- "sound over Wi-Fi" --> D["Recorder<br/>on the PC"]
    D --> E["Measuring<br/>on the PC"]
    E -- "loudness, tone, reverb" --> A
```

## What you need

- An iPad with Sunday Keys. Tested on an iPad (A16) with iPadOS 27.3 and Sunday Keys 2.6.2, Standard edition.
- A Windows 11 PC on the same Wi-Fi, with [Claude Code](https://code.claude.com/docs) and [Git for Windows](https://git-scm.com/download/win). The scripts are written for Windows only.
- [iphone-control](https://github.com/Derrors/iphone-control), which lets the PC tap the iPad's screen. Windows support is experimental and needs Apple's free Apple Devices app.
- [uv](https://docs.astral.sh/uv/) and [ffmpeg](https://ffmpeg.org).
- For the listening part: a Gemini account with [Skills](https://support.google.com/gemini/answer/17094296).

## Setup

### 1. Gemini skill

1. Download [`SKILL.md`](gemini/write-sunday-keys-brief/SKILL.md) (open it, then use the download button).
2. On a computer, open [gemini.google.com](https://gemini.google.com) and go to **Customize**, then **Skills**. If you don't see Customize, click **More** first.
3. Choose **Create**, then **Upload**, pick the file, and finish with **Create**.

### 2. iPad control

1. Install iphone-control by following [its own instructions](https://github.com/Derrors/iphone-control#readme). Connect the iPad by cable for this, and turn on Developer Mode when it asks.
2. While the cable is still connected, allow Wi-Fi control. You can unplug afterwards.

   ```powershell
   iphone-control wifi on
   ```
3. Check that it says `Ready`. The long code in the `Phone` line is your iPad's ID, which you need in step 3.

   ```powershell
   iphone-control status
   ```

### 3. Claude skill

Download this repository and copy the skill to where Claude Code looks for it:

```powershell
git clone https://github.com/aarongunasingh/sunday-keys-ai-skills.git
```
```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null; Copy-Item -Recurse sunday-keys-ai-skills\claude\sunday-keys-patch "$HOME\.claude\skills\"
```

Install the helper tools:

```powershell
uv tool install mcp
```
```powershell
uv tool install pymobiledevice3
```

Save your iPad's ID, which the recorder needs. It stays on your PC:

```powershell
Set-Content "$HOME\.claude\skills\sunday-keys-patch\scripts\local.env" "SK_UDID=PASTE-YOUR-ID-HERE"
```

### 4. First check

In Sunday Keys, create an empty setlist called **Claude Test**. New patches are built there, away from your own. Then open Claude Code and ask:

> Check whether my iPad is ready for the sunday-keys-patch skill.

## How to use it

Before each session, unlock the iPad, open Sunday Keys in landscape, and open the Apple Devices app on the PC. Leave the iPad alone while Claude is working, because you share one screen.

### From a song

1. In Gemini, type `/` (or `@`), choose **write-sunday-keys-brief**, and paste the YouTube link. Say whether you play alone or with a band.
2. Check the three `proof` moments in the answer. If they don't match the song, Gemini didn't really listen.
3. Copy the whole block of text.
4. In Claude Code, type `/sunday-keys-patch` and paste it after that.

### From a description

> /sunday-keys-patch slow ballad, felt piano and airy pad, 72 bpm, with verse and chorus snapshots

### Changing a patch

Say what you hear. You don't need technical words:

- "The pad is too loud in the verse."
- "It's muddy when I play low."
- "Make the last chorus bigger."

## The brief

The brief is plain text, so nothing gets lost when you copy it. It covers the key, tempo, chord speed, each layer, any arps or sequences, each section and up to five snapshots. Everything in it is marked as heard, seen or guessed.

Levels are words instead of percentages, because every sound in Sunday Keys has its own loudness. Claude turns the words into measured differences:

| Word | Meaning | Loudness under the lead |
|---|---|---|
| LEAD | carries the part | – |
| BESIDE | nearly as loud | 3–5 dB |
| UNDER | easy to hear, but behind | 6–9 dB |
| TUCKED | you'd notice it only if it stopped | 10–13 dB |
| OFF | silent | – |

## Example

A hymn patch with pipe organ, grand piano, strings and choir, built with the Claude skill:

| Snapshot | Fade | What happens | Measured loudness |
|---|---|---|---|
| Organ Fanfare | 0.5 s | organ alone | −23.3 LUFS |
| Verse 1 Royal | 1.5 s | softer organ, piano and strings join | −24.9 LUFS |
| Chorus 1 Adore | 1.5 s | brighter, choir comes in | −23.4 LUFS |
| Descant V2 | 1 s | more strings and choir | −22.1 LUFS |
| Final Climax | 1 s | everything up, light shimmer on the choir | −20.0 LUFS |

## Limits

- **One tested setup.** The scripts tap fixed positions on an 1180 × 820 screen. Another iPad size or a new version of the app can break them.
- **The Gemini skill is new.** Its format was checked, but it hasn't been run in Gemini yet (December 2026).
- **Gemini's hearing.** Google's documentation says it listens in mono at reduced quality. Claude therefore looks up key and tempo separately and doesn't rely on Gemini for stereo width or fine treble.
- **Arps and sequences.** Gemini describes the pattern step by step, and Claude rebuilds it with the Arpeggiator or Sequencer in Sunday Keys. This part is new and hasn't been tried on an iPad yet. Expect the rhythm to be more accurate than the exact notes.
- **Short recordings.** One recording lasts 18 seconds at most.
- **No touch.** On-screen keys always play equally loud, so soft and loud playing needs your hands.
- **Not tested:** recording while an audio interface is connected to the iPad.

## Safety

- iphone-control gives an AI full control of your iPad. Use it only with your own device, keep Claude's permission prompts on, and read its [security notes](https://github.com/Derrors/iphone-control/blob/main/SECURITY.md).
- To turn off Wi-Fi control, run `iphone-control wifi off`.
- The skill tells Claude to work in the "Claude Test" setlist and to leave your own patches alone. Still, don't try it for the first time right before a service.
- The recorder captures what the iPad plays, not its microphone.
- `local.env` holds your iPad's ID. Git ignores it, so it isn't uploaded.

## If something goes wrong

| Problem | Try |
|---|---|
| "Phone not connected" | Wake and unlock the iPad, open the Apple Devices app, or plug in the cable |
| `status` says the daemon isn't running | Run `iphone-control daemon` in a PowerShell window and leave it open |
| "Sunday Keys is not in front" | Open the app on the iPad and close any open panel |
| The recording doesn't start | Run it again: the Wi-Fi link drops now and then. Check that `local.env` has the right ID |
| A setting landed in the wrong place | Ask Claude to take a screenshot and check the patch |
| Taps miss their target | The screen size or app version differs from the tested one |

Details for Claude, and for the curious, are in [setup.md](claude/sunday-keys-patch/references/setup.md), [sounds.md](claude/sunday-keys-patch/references/sounds.md) and [effects.md](claude/sunday-keys-patch/references/effects.md).

## License

[MIT](LICENSE): you may use, change and share this, as long as you keep the license text. The tools it relies on, such as iphone-control and pymobiledevice3, are installed separately and have their own licenses.
