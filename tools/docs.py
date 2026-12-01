#!/usr/bin/env python3
"""
Writes the per-pack guides and the parameter sheet from the built configs,
so the documentation always matches fx-mic-disk/config.json.

Usage: python3 tools/build.py && python3 tools/docs.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PACKS = {
    "Factory-of-the-Damned": {
        "title": "PACK 01 · FACTORY OF THE DAMNED",
        "idea": "An abandoned factory that has started running by itself. Rust, steam, worn gears and a voice that echoes off steel. "
                "The four effects move through the building: the shop floor, the hydraulic presses, the cathedral-sized main hall, "
                "and the machine on the line that keeps jamming.",
        "fx": [
            dict(sound="Gritty, mechanical saturation with a metallic ring grinding underneath.",
                 handle="Drives the saturation harder: from gritty to fully crushed iron.",
                 shake="Slams the metal ring into the distortion for a short, clanging burst.",
                 lfo="Random chatter on the ring frequency, like worn gear teeth.",
                 use="Verses that need bite, spoken word over industrial beats, aggressive hooks.",
                 why="RING at a low mix adds inharmonic metal partials; DIST after it saturates them, so the metal and the grit are welded together instead of sitting side by side."),
            dict(sound="The voice pitched down and buzzing, like it's being pushed through an enormous machine.",
                 handle="Sinks the pitch from a few semitones down to a full octave down.",
                 shake="Opens the low robot buzz wide: the voice turns fully mechanical for a moment.",
                 lfo="Slow sawtooth on the filter: a hydraulic piston pumping.",
                 use="Monster and machine voices, drops, call-and-response with your clean voice.",
                 why="HARMONY does the pitch drop. RING at 55 Hz gives the robotic buzz (the classic 'robot' sound is low-frequency ring modulation). A dark LOWPASS keeps it heavy."),
            dict(sound="A huge, metallic space: steel-girder slapback into a long reverb with a spring's metal ring.",
                 handle="Stretches the reverb decay from a big hall toward an endless steel cavern.",
                 shake="Floods the sound with reverb, a wall of wash that settles back.",
                 lfo="Very slow drift on a faint high ring shimmer, like metal creaking in the cold.",
                 use="Intros, outros, long held notes, ghostly lines between sections.",
                 why="The REVERB's spring-mix gives the metallic colour. A cross-fed DELAY in front acts as pre-delay plus distant wall reflections, so it sounds enormous before the tail even starts."),
            dict(sound="A machine catching on itself: the voice is chopped by a square-wave filter and thrown into short repeats.",
                 handle="Speeds up the chopping, from a slow clank to a fast mechanical stutter.",
                 shake="Jams the repeat time short: the echoes compress into a buzzing, chaotic malfunction.",
                 lfo="Square wave on the lowpass cutoff. This is the stutter itself.",
                 use="Breakdowns, glitch transitions, rhythmic vocal chops.",
                 why="There is no stutter or buffer effect, so a square LFO snaps the LOWPASS between nearly closed and wide open (a rhythmic gate), and a short DELAY repeats the pieces."),
        ],
        "samples": [
            ("Machine Awakens", "A motor spins up with a gear whine, a relay clunks, and the metal housing rings out.", "3.6 s"),
            ("Hydraulic Press", "Hiss builds, a deep slam with a metal clang, then the piston breathes out.", "2.6 s"),
            ("Factory Ambience", "Seamless loop: a hum on D, low rumble, distant thuds, creaking metal and drips.", "5.0 s"),
            ("Malfunction", "A stalling, stuttering motor with grinding gears, clicks, sparks and a jammed knock. Plays while held, so you can chop it.", "3.0 s"),
        ],
    },
    "Industrial-Warfare": {
        "title": "PACK 02 · INDUSTRIAL WARFARE",
        "idea": "Heavy machinery and underground industrial clubs. Brutalist concrete, metal impacts, failing comms. Where Factory of the "
                "Damned is haunted and slow, this pack is pressurised, rhythmic and built to be played hard, ending in a climax effect.",
        "fx": [
            dict(sound="Dense, squashed, pressurised. The voice pushed right up against the walls.",
                 handle="Builds pressure: drive rises from tight compression-like clipping to full saturation.",
                 shake="Pressure release: the low end blows out and the voice vents thin and hissy, like a steam valve, then snaps back.",
                 lfo="None. Kept steady so it sits under a mix like a compressor would.",
                 use="Aggressive vocals, shouted lines, making a voice cut through loud beats.",
                 why="There's no compressor, but DIST at a low amount and high mix soft-clips the peaks, which flattens the dynamics much like heavy compression. Filters either side keep it tight."),
            dict(sound="Ring-mod metal pulsing on and off in rhythm, with short repeats following each pulse.",
                 handle="Speeds up the pulse, from a slow march to a fast industrial tremolo.",
                 shake="Rapid escalation: the repeats pile up and roll into each other like a machine gun.",
                 lfo="Square wave on the ring mix. This is the pulse.",
                 use="Rhythmic vocal hooks, chants, layering over a beat.",
                 why="A square LFO on RING mix switches the metal on and off. A 125 ms DELAY doubles each pulse; shake raises its feedback so the rhythm multiplies."),
            dict(sound="A narrow, broken radio. Thin, crackling bandwidth, ready to fall apart.",
                 handle="Clarity to corruption: from a clean narrow radio to fully distorted, shredded signal.",
                 shake="Emergency interference: an alarm-like ring tone cuts across the signal.",
                 lfo="Random jumps in the bandwidth, like crackle and dropouts.",
                 use="Announcements, spoken word, 'voice from the bunker' interludes.",
                 why="HIGHPASS + LOWPASS make the narrow band. The handle raises DIST mix so the signal degrades smoothly. RING at 1100 Hz and zero mix waits silently until shake brings it in."),
            dict(sound="Everything at once: distortion, a low ring growl, warping feedback repeats and a reverb behind it.",
                 handle="Escalation: the delay feedback climbs toward runaway, so the repeats build into a wall.",
                 shake="The final collapse: the whole structure drops an octave.",
                 lfo="Random wobble on the delay time, so the repeats warp and glitch in pitch.",
                 use="The climax of a set, final choruses, the last line before silence.",
                 why="There is no feedback effect, so high DELAY echo with a random LFO on its time gives the unstable, self-feeding sound. HARMONY at the front sits at unison until shake drops it."),
        ],
        "samples": [
            ("Steam Release", "A valve pops and a bright steam jet slowly dulls, with a falling pipe whistle.", "2.3 s"),
            ("Steel Impact", "A heavy girder strike with a long, beating ring and a sub thump.", "2.0 s"),
            ("Emergency Signal", "A two-tone alarm through distorted radio, static and dropouts. Plays while held.", "4.2 s"),
            ("War Machine Loop", "Seamless 2-bar beat at 128 BPM: distorted kick, metal-clang snare, hats, steam hits, pulsing D sub.", "3.75 s"),
        ],
    },
}

SHORT = {
    "FACTORY FLOOR": ("Saturation drive", "Metal clang burst", "Gear chatter"),
    "HYDRAULIC VOICE": ("Pitch sinks to −1 octave", "Robot buzz bursts open", "Piston pump on the filter"),
    "RUST CATHEDRAL": ("Longer decay", "Reverb flood", "Metal creak shimmer"),
    "BROKEN MACHINERY": ("Faster chop", "Jammed, buzzing repeats", "Square chop (the stutter)"),
    "PRESSURE SYSTEM": ("Pressure + drive", "Steam-valve release", "—"),
    "STEEL PULSE": ("Faster pulse", "Repeats pile up", "Square metal pulse"),
    "EMERGENCY TRANSMISSION": ("Clarity → corruption", "Alarm-tone interference", "Crackle and dropouts"),
    "COLLAPSE PROTOCOL": ("Feedback toward runaway", "Everything drops an octave", "Warping repeats"),
}

FILES = {
    "Factory-of-the-Damned": ["1-machine-awakens.wav", "2-hydraulic-press.wav", "3-factory-ambience.wav", "4-malfunction.wav"],
    "Industrial-Warfare": ["1-steam-release.wav", "2-steel-impact.wav", "3-emergency-signal.wav", "4-war-machine-loop.wav"],
}

MODE = {"oneshot": "one-shot", "hold": "hold", "startstop": "start/stop loop"}


def fmt(v):
    return f"{v:g}"


def mod_text(p, kind):
    m = p.get(kind)
    if not m:
        return "—"
    if m.get("target") == "lfo":
        base = p["lfo"]["speed"]
        return f"LFO speed {fmt(base)} → {fmt(base + m['depth'])}"
    e = p["list"][m["row"]]
    base = e[m["param"]]
    return f"{e['effect']} {m['param']} {fmt(base)} → {fmt(base + m['depth'])}"


def lfo_text(p):
    l = p.get("lfo")
    if not l:
        return "—"
    e = p["list"][l["row"]]
    return f"{l['shape']}, speed {fmt(l['speed'])}, {e['effect']} {l['param']} ±{fmt(l['depth'])}"


def settings(e):
    return ", ".join(f"{k} {fmt(v)}" for k, v in e.items() if k != "effect") or "(defaults)"


def param_sheet(p):
    out = [f"`{' → '.join(e['effect'] for e in p['list'])}`", "",
           "| Row | Effect | Settings |", "|---|---|---|"]
    out += [f"| {i} | `{e['effect']}` | {settings(e)} |" for i, e in enumerate(p["list"])]
    out += ["", f"- **Handle:** {mod_text(p, 'handle')}",
            f"- **Shake:** {mod_text(p, 'shake')}",
            f"- **LFO:** {lfo_text(p)}"]
    return out


def title(n):
    return n.title()


all_sheets = []
for folder, info in PACKS.items():
    cfg = json.load(open(os.path.join(ROOT, folder, "fx-mic-disk", "config.json")))
    presets = sorted(cfg["presets"], key=lambda p: p["pos"])
    modes = {s["pos"]: s["playmode"] for s in cfg["samples"]}
    L = [f"# {info['title']}", "", info["idea"], "",
         "**Install:** copy the five files in `../fx-mic-disk/` (`config.json` and `1.wav`–`4.wav`) to the root of the **fx-mic disk** drive, then eject. See [Installation](../../Documentation/Installation.md).", "",
         "## At a glance", "",
         "| Orange | Effect | Handle | Shake | LFO |", "|---|---|---|---|---|",
         "| no effect | **CLEAN** | — | — | — |"]
    for p, d in zip(presets, info["fx"]):
        h, sh, lf = SHORT[p["name"]]
        L.append(f"| {p['pos']+1} | **{title(p['name'])}** | {h} | {sh} | {lf} |")
    L += ["", "## Effects", ""]
    for p, d in zip(presets, info["fx"]):
        L += [f"### {p['pos']+1} · {title(p['name'])}", "",
              d["sound"], "",
              f"- **Handle:** {d['handle']} ({mod_text(p, 'handle')})",
              f"- **Shake:** {d['shake']} ({mod_text(p, 'shake')})",
              f"- **LFO:** {d['lfo']}" + (f" ({lfo_text(p)})" if p.get("lfo") else ""),
              f"- **Use it for:** {d['use']}",
              f"- **How it works:** {d['why']}",
              f"- **Its sound:** white button {p['pos']+1}, *{info['samples'][p['pos']][0]}*.", "",
              "<details><summary>All parameter values</summary>", ""] + param_sheet(p) + ["", "</details>", ""]
    L += ["## Samples (white button)", "",
          "Press the **white button** to pick a sound, then the **grey button** to play it. All four are original, synthesized from scratch "
          "(`tools/make_samples.py`), approved by Nola Drift: mono, 16-bit, 22.05 kHz. See the [Sample Inventory](../../Documentation/Sample-Inventory.md).", "",
          "| White | File | Sound | What it is | Length | Mode | Made for |", "|---|---|---|---|---|---|---|"]
    for i, (n, desc, ln) in enumerate(info["samples"]):
        L.append(f"| {i+1} | `Samples/{FILES[folder][i]}` | **{n}** | {desc} | {ln} | {MODE[modes[i]]} | {title(presets[i]['name'])} |")
    L += ["", "Every chain starts with `SAMPLE`, so each sound runs through whichever effect is active. Mix and match.", ""]
    os.makedirs(os.path.join(ROOT, folder, "Documentation"), exist_ok=True)
    open(os.path.join(ROOT, folder, "Documentation", "README.md"), "w").write("\n".join(L))

    all_sheets += [f"### {info['title']} (`{folder}/fx-mic-disk/config.json`)", ""]
    for p in presets:
        all_sheets += [f"**FX{p['pos']+1} {p['name']}**", ""] + param_sheet(p) + [""]

spec = os.path.join(ROOT, "Documentation", "Technical-Specifications.md")
text = open(spec).read()
start, end = "<!-- PARAMS -->", "<!-- /PARAMS -->"
head, rest = text.split(start, 1)
tail = rest.split(end, 1)[1]
open(spec, "w").write(head + start + "\n" + "\n".join(all_sheets) + "\n" + end + tail)
print("docs written")
