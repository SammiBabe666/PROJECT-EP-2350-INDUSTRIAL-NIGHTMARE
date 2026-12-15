# PROJECT EP-2350: INDUSTRIAL NIGHTMARE — by Nola Drift

Two performance FX packs for the **teenage engineering EP-2350 FX MIC**. Mechanical horror, abandoned factories, hydraulic machinery, metal resonance and failing transmissions. Playing them should feel like operating a haunted industrial machine.

| Pack | Idea | Character |
|---|---|---|
| **01 · FACTORY OF THE DAMNED** | An abandoned factory that has started running by itself. | Haunted, slow, cavernous. Rust, steam and echoing steel. |
| **02 · INDUSTRIAL WARFARE** | Heavy machinery, underground industrial clubs, brutalist concrete. | Pressurised, rhythmic, aggressive. Built to be played hard, ending in a climax. |

Each pack is a ready-to-copy `fx-mic-disk` folder: one `config.json` with **4 performance effects**, plus **4 samples** (white button).
The orange button's **no-effect position is always CLEAN**: your completely unaffected mic signal.

**All 8 sounds are original**, synthesized from scratch in D minor (`tools/make_samples.py`) and approved by Nola Drift. Nothing is sampled from anyone else's recordings. See the [Sample Inventory](Documentation/Sample-Inventory.md).

---

## Pack 01 · Factory of the Damned

| Orange | Effect | What it does | Handle | Shake |
|---|---|---|---|---|
| no effect | **CLEAN** | Unaffected mic | — | — |
| 1 | **FACTORY FLOOR** | Metallic, gritty industrial saturation | Drives the grit from gritty to crushed iron | Short metal-clang distortion burst |
| 2 | **HYDRAULIC VOICE** | Deep robotic voice, pushed through enormous machinery | Pitch sinks toward an octave down | Robot buzz bursts wide open |
| 3 | **RUST CATHEDRAL** | Huge metallic reverb in a steel hall | Expands the space and decay | Floods the sound with reverb |
| 4 | **BROKEN MACHINERY** | Rhythmic chopping and mechanical repeats | Faster, more intense stutter | Repeats jam into a chaotic malfunction |

| White | Sound | Mode |
|---|---|---|
| 1 | Machine Awakens: motor spin-up, relay clunk, ringing housing | one-shot |
| 2 | Hydraulic Press: hiss, slam, piston exhale | one-shot |
| 3 | Factory Ambience: hum, rumble, distant thuds, creaks, drips | start/stop loop |
| 4 | Malfunction: stalling motor, grinding gears, sparks | hold |

[Full pack guide →](Factory-of-the-Damned/Documentation/README.md)

## Pack 02 · Industrial Warfare

| Orange | Effect | What it does | Handle | Shake |
|---|---|---|---|---|
| no effect | **CLEAN** | Unaffected mic | — | — |
| 1 | **PRESSURE SYSTEM** | Compressed, pressurised, aggressive voice | Builds pressure and saturation | Steam-valve pressure release |
| 2 | **STEEL PULSE** | Metal pulsing in rhythm | Speeds up the pulse | Repeats pile up into a rapid escalation |
| 3 | **EMERGENCY TRANSMISSION** | Narrow, broken, distorted radio | Clarity → corruption | Alarm-tone interference burst |
| 4 | **COLLAPSE PROTOCOL** | Distortion, glitching repeats and feedback, for the climax | Feedback escalates toward runaway | Everything drops an octave: the final collapse |

| White | Sound | Mode |
|---|---|---|
| 1 | Steam Release: valve pop, steam jet, falling whistle | one-shot |
| 2 | Steel Impact: girder strike with a long ring | one-shot |
| 3 | Emergency Signal: two-tone alarm through broken radio | hold |
| 4 | War Machine Loop: 2 bars at 128 BPM | start/stop loop |

[Full pack guide →](Industrial-Warfare/Documentation/README.md)

---

## Install (quick version)

1. Remove the lower lid, connect USB-C, and press the handle to power on. The **fx-mic disk** drive appears.
2. Copy **everything inside** `Factory-of-the-Damned/fx-mic-disk/` (or `Industrial-Warfare/fx-mic-disk/`) to the root of the drive, replacing what's there.
3. **Eject.** The unit restarts with the new pack.

Full steps, testing without samples, and recovery: [Documentation/Installation.md](Documentation/Installation.md).

## Compatibility and honesty notes

- Built against the official guide, [teenage.engineering/guides/ep-2350](https://teenage.engineering/guides/ep-2350) (ver 1.1.2). Uses only documented effects and parameters: `SAMPLE`, `DIST`, `RING`, `HARMONY`, `DELAY`, `REVERB`, `LOWPASS`, `HIGHPASS`.
- The EP-2350 has no compressor, stutter, feedback or vocoder effect. Those sounds are built from the effects it does have; [Technical Specifications](Documentation/Technical-Specifications.md) explains each approximation and the few things to confirm on hardware.

## Repository

```
├── README.md · CHANGELOG.md · LICENSE
├── Factory-of-the-Damned/
│   ├── fx-mic-disk/      ← copy these files to the device
│   ├── Testing/          config.json only, plays the mic's built-in sounds
│   ├── FX/               one reference JSON per effect
│   ├── Samples/          the same 4 samples with descriptive names
│   └── Documentation/    pack guide
├── Industrial-Warfare/   (same layout)
├── Documentation/
│   ├── Installation.md
│   ├── Technical-Specifications.md
│   └── Sample-Inventory.md
└── tools/
    ├── build.py          builds every config from one definition
    ├── docs.py           regenerates the pack guides and parameter sheet
    ├── make_samples.py   synthesizes all 8 samples
    └── validate.py       checks configs and samples against the guide
```

## More from Nola Drift

- [Unofficial TE FX-MIC Hub](https://sammibabe666.github.io/unofficial-TE-FX-mic-hub/): every Nola Drift FX-MIC pack in one place.
- ☕ [Buy me a coffee](https://buymeacoffee.com/sammibabe666)

---

Unofficial fan project. EP-2350 and FX MIC are products of teenage engineering; these packs are not made, endorsed or supported by them.

## Compliance

Self-audited for intellectual property, licensing and trademark issues on 14 December 2026: see [COMPLIANCE_AUDIT.md](COMPLIANCE_AUDIT.md).
