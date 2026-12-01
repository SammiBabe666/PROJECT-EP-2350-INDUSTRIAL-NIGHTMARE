# Sample Inventory

⏳ **Status: awaiting approval. No audio has been added.**

Every sound in this collection comes from Nola Drift. Nothing is invented, generated or substituted without her approval. Each pack needs four WAVs, one per white-button slot, each made for the effect with the same number.

The descriptions, lengths and play modes below are the **proposed brief**. If a supplied sound suits a different mode or length, the config is changed to fit the sound, not the other way round.

## Technical requirements (from the official guide)

- WAV, mono or stereo, 8/16/24-bit or 32-bit float, up to 96 kHz.
- About **1 MB total** for all four files in a pack.
- Recommended for these packs: **mono, 16-bit, 22.05 kHz** (about 44 KB per second, so roughly 20 seconds per pack in total).
- Loops (`startstop`) should be cut on a zero crossing so they don't click.
- Leave a little headroom (peaks around −1 dBFS) and no long silence at the start.

`tools/validate.py` checks all of this once the files are in.

## Pack 01 · Factory of the Damned

| White | File | Proposed sound | What it should be | Length | Mode | Made for | Approved |
|---|---|---|---|---|---|---|---|
| 1 | `1.wav` | **Machine Awakens** | A large machine powering up: motor whine rising, a relay clunk, metal settling. | 2–4 s | oneshot | Factory Floor | ☐ |
| 2 | `2.wav` | **Hydraulic Press** | A heavy press: hiss, slam, and a piston exhaling. | 1.5–3 s | oneshot | Hydraulic Voice | ☐ |
| 3 | `3.wav` | **Factory Ambience** | Seamless loop of a dead factory: distant machinery hum, drips, metal creaks. Press to start, again to stop. | 4–6 s | startstop | Rust Cathedral | ☐ |
| 4 | `4.wav` | **Malfunction** | Stuttering gears, sparks and grinding. Plays only while held, so you can chop it. | 2–4 s | hold | Broken Machinery | ☐ |

## Pack 02 · Industrial Warfare

| White | File | Proposed sound | What it should be | Length | Mode | Made for | Approved |
|---|---|---|---|---|---|---|---|
| 1 | `1.wav` | **Steam Release** | A sudden blast of pressurised steam venting. | 1.5–3 s | oneshot | Pressure System | ☐ |
| 2 | `2.wav` | **Steel Impact** | A heavy metal strike (girder, anvil, shipping container) with a long ring. | 1–2 s | oneshot | Steel Pulse | ☐ |
| 3 | `3.wav` | **Emergency Signal** | An alarm or siren tone through radio static. Plays while held. | 3–5 s | hold | Emergency Transmission | ☐ |
| 4 | `4.wav` | **War Machine Loop** | A seamless 2-bar industrial beat loop, about 120–140 BPM. | 3–4 s | startstop | Collapse Protocol | ☐ |

## Approval process

1. Nola Drift supplies the source recordings.
2. Each one is trimmed and converted to the format above, and a preview is sent back for listening.
3. Only after a yes is the file added to `<pack>/Samples/` (descriptive name) and `<pack>/fx-mic-disk/` (`1.wav`–`4.wav`), and its box above ticked.
