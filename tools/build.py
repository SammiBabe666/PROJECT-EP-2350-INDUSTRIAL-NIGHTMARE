#!/usr/bin/env python3
"""
Builds both packs from the definitions below.

For each pack it writes:
  <pack>/fx-mic-disk/config.json   the file you copy to the mic (expects 1.wav-4.wav)
  <pack>/Testing/config.json       same effects, no samples block (uses the mic's
                                   built-in sounds) so you can try the FX before
                                   the samples are ready
  <pack>/FX/NN-name.json           one reference copy per effect

Usage: python3 tools/build.py
"""
import copy, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

S = {"effect": "SAMPLE"}


def lfo(row, param, depth, shape, speed):
    return {"row": row, "param": param, "depth": depth, "shape": shape, "speed": speed, "phase": 0}


PACKS = {
    "Factory-of-the-Damned": {
        "name": "NOLA DRIFT - FACTORY OF THE DAMNED",
        # Proposed play modes. Final files come from Nola Drift and need her approval.
        "samples": ["oneshot", "oneshot", "startstop", "hold"],
        "presets": [
            {
                "pos": 0,
                "name": "FACTORY FLOOR",
                "comment": "Metallic ring grind into saturation. Handle drives the grit, shake slams the metal ring into the distortion, random LFO chatters like worn gears.",
                "list": [
                    S,
                    {"effect": "HIGHPASS", "cutoff": 0.06},
                    {"effect": "RING", "frequency": 440.0, "mix": 0.12},
                    {"effect": "DIST", "amount": 8.0, "lowpass-cutoff": 0.7, "highpass-cutoff": 0.1, "mix": 0.55},
                    {"effect": "LOWPASS", "cutoff": 0.8},
                ],
                "handle": {"row": 3, "param": "amount", "depth": 24.0},
                "shake": {"row": 2, "param": "mix", "depth": 0.6},
                "lfo": lfo(2, "frequency", 120.0, "random", 8.0),
                "trigger": {"row": 0},
            },
            {
                "pos": 1,
                "name": "HYDRAULIC VOICE",
                "comment": "Pitched-down robot voice through a low ring buzz. Handle sinks the pitch toward an octave down, shake blows the robot buzz wide open, saw LFO pumps the filter like a piston.",
                "list": [
                    S,
                    {"effect": "HARMONY", "pitch": 0.84, "dry-level": 0.12},
                    {"effect": "RING", "frequency": 55.0, "mix": 0.25},
                    {"effect": "DIST", "amount": 3.0, "lowpass-cutoff": 0.5, "highpass-cutoff": 0.0, "mix": 0.25},
                    {"effect": "LOWPASS", "cutoff": 0.6},
                ],
                "handle": {"row": 1, "param": "pitch", "depth": -0.34},
                "shake": {"row": 2, "param": "mix", "depth": 0.6},
                "lfo": lfo(4, "cutoff", 0.1, "sawtooth", 0.6),
                "trigger": {"row": 0},
            },
            {
                "pos": 2,
                "name": "RUST CATHEDRAL",
                "comment": "Steel-girder slapback into a long spring-coloured reverb. Handle stretches the decay, shake floods the reverb, slow LFO creaks the metal shimmer.",
                "list": [
                    S,
                    {"effect": "HIGHPASS", "cutoff": 0.05},
                    {"effect": "RING", "frequency": 2600.0, "mix": 0.08},
                    {"effect": "DELAY", "time": 0.32, "echo": 0.3, "lowpass-cutoff": 0.4,
                     "highpass-cutoff": 0.2, "wet-level": 0.22, "dry-level": 1.0, "cross-feed": 0.4, "balance": 0.5},
                    {"effect": "REVERB", "time": 0.6, "wet-level": 0.4, "dry-level": 0.85,
                     "spring-mix": 0.55, "highpass-cutoff": 0.15},
                ],
                "handle": {"row": 4, "param": "time", "depth": 0.38},
                "shake": {"row": 4, "param": "wet-level", "depth": 0.6},
                "lfo": lfo(2, "frequency", 60.0, "sine", 0.15),
                "trigger": {"row": 0},
            },
            {
                "pos": 3,
                "name": "BROKEN MACHINERY",
                "comment": "Square-wave filter chop and short repeats, a machine catching on itself. Handle speeds up the chop, shake jams the repeat time into a buzzing malfunction.",
                "list": [
                    S,
                    {"effect": "HIGHPASS", "cutoff": 0.08},
                    {"effect": "DIST", "amount": 6.0, "lowpass-cutoff": 0.7, "highpass-cutoff": 0.1, "mix": 0.3},
                    {"effect": "DELAY", "time": 0.14, "echo": 0.55, "lowpass-cutoff": 0.6,
                     "highpass-cutoff": 0.15, "wet-level": 0.45, "dry-level": 0.9, "cross-feed": 0.0, "balance": 0.5},
                    {"effect": "LOWPASS", "cutoff": 0.5},
                ],
                "lfo": lfo(4, "cutoff", 0.45, "square", 3.0),
                "handle": {"target": "lfo", "param": "speed", "depth": 12.0},
                "shake": {"row": 3, "param": "time", "depth": -0.1},
                "trigger": {"row": 0},
            },
        ],
    },
    "Industrial-Warfare": {
        "name": "NOLA DRIFT - INDUSTRIAL WARFARE",
        "samples": ["oneshot", "oneshot", "hold", "startstop"],
        "presets": [
            {
                "pos": 0,
                "name": "PRESSURE SYSTEM",
                "comment": "Dense, clipped, pressurised voice (soft-clip compression). Handle builds pressure and drive, shake vents it: the low end blows out like a steam valve.",
                "list": [
                    S,
                    {"effect": "HIGHPASS", "cutoff": 0.1},
                    {"effect": "DIST", "amount": 6.0, "lowpass-cutoff": 0.65, "highpass-cutoff": 0.12, "mix": 0.85},
                    {"effect": "LOWPASS", "cutoff": 0.75},
                ],
                "handle": {"row": 2, "param": "amount", "depth": 26.0},
                "shake": {"row": 1, "param": "cutoff", "depth": 0.7},
                "trigger": {"row": 0},
            },
            {
                "pos": 1,
                "name": "STEEL PULSE",
                "comment": "Ring-mod metal gated on and off by a square LFO, with 1/8-style repeats. Handle speeds up the pulse, shake piles up the repeats into a rolling escalation.",
                "list": [
                    S,
                    {"effect": "HIGHPASS", "cutoff": 0.05},
                    {"effect": "RING", "frequency": 320.0, "mix": 0.45},
                    {"effect": "DELAY", "time": 0.125, "echo": 0.2, "lowpass-cutoff": 0.7,
                     "highpass-cutoff": 0.2, "wet-level": 0.35, "dry-level": 1.0, "cross-feed": 0.3, "balance": 0.5},
                    {"effect": "LOWPASS", "cutoff": 0.85},
                ],
                "lfo": lfo(2, "mix", 0.4, "square", 4.0),
                "handle": {"target": "lfo", "param": "speed", "depth": 12.0},
                "shake": {"row": 3, "param": "echo", "depth": 0.6},
                "trigger": {"row": 0},
            },
            {
                "pos": 2,
                "name": "EMERGENCY TRANSMISSION",
                "comment": "Narrow-band distorted radio with crackling bandwidth. Handle turns clarity into corruption, shake cuts in an alarm-tone interference burst.",
                "list": [
                    S,
                    {"effect": "HIGHPASS", "cutoff": 0.38},
                    {"effect": "DIST", "amount": 18.0, "lowpass-cutoff": 0.6, "highpass-cutoff": 0.3, "mix": 0.15},
                    {"effect": "RING", "frequency": 1100.0, "mix": 0.0},
                    {"effect": "LOWPASS", "cutoff": 0.5},
                ],
                "handle": {"row": 2, "param": "mix", "depth": 0.8},
                "shake": {"row": 3, "param": "mix", "depth": 0.75},
                "lfo": lfo(4, "cutoff", 0.12, "random", 7.0),
                "trigger": {"row": 0},
            },
            {
                "pos": 3,
                "name": "COLLAPSE PROTOCOL",
                "comment": "Distortion, low ring growl and warping feedback repeats into a reverb. Handle escalates the feedback toward runaway, shake drops the whole structure an octave.",
                "list": [
                    S,
                    {"effect": "HARMONY", "pitch": 1.0, "dry-level": 0.0},
                    {"effect": "DIST", "amount": 14.0, "lowpass-cutoff": 0.6, "highpass-cutoff": 0.05, "mix": 0.6},
                    {"effect": "RING", "frequency": 90.0, "mix": 0.3},
                    {"effect": "DELAY", "time": 0.18, "echo": 0.3, "lowpass-cutoff": 0.55,
                     "highpass-cutoff": 0.1, "wet-level": 0.45, "dry-level": 0.9, "cross-feed": 0.5, "balance": 0.5},
                    {"effect": "REVERB", "time": 0.7, "wet-level": 0.3, "dry-level": 1.0,
                     "spring-mix": 0.3, "highpass-cutoff": 0.1},
                    {"effect": "LOWPASS", "cutoff": 0.9},
                ],
                "handle": {"row": 4, "param": "echo", "depth": 0.62},
                "shake": {"row": 1, "param": "pitch", "depth": -0.5},
                "lfo": lfo(4, "time", 0.06, "random", 5.0),
                "trigger": {"row": 0},
            },
        ],
    },
}

KEY_ORDER = ["pos", "name", "comment", "list", "handle", "shake", "lfo", "trigger"]


def ordered(p):
    return {k: p[k] for k in KEY_ORDER if k in p}


def dump(obj, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(obj, f, indent=2)
        f.write("\n")
    print(os.path.relpath(path, ROOT))


for folder, pack in PACKS.items():
    presets = [ordered(p) for p in pack["presets"]]
    samples = [{"pos": i, "file": f"{i+1}.wav", "playmode": m} for i, m in enumerate(pack["samples"])]
    dump({"name": pack["name"], "samples": samples, "presets": presets},
         os.path.join(ROOT, folder, "fx-mic-disk", "config.json"))
    dump({"name": pack["name"] + " (TEST)", "presets": copy.deepcopy(presets)},
         os.path.join(ROOT, folder, "Testing", "config.json"))
    fxdir = os.path.join(ROOT, folder, "FX")
    os.makedirs(fxdir, exist_ok=True)
    for f in os.listdir(fxdir):
        if f.endswith(".json"):
            os.remove(os.path.join(fxdir, f))
    for p in presets:
        slug = re.sub(r"[^a-z0-9]+", "-", p["name"].lower()).strip("-")
        dump(p, os.path.join(fxdir, f"{p['pos']+1:02d}-{slug}.json"))
