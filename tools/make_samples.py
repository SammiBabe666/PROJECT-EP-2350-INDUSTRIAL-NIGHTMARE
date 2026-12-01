#!/usr/bin/env python3
"""
Synthesizes the eight Industrial Nightmare samples from scratch (no recordings).
Mono, 16-bit, 22.05 kHz. Deterministic: the same seed gives the same files.

Usage: python3 tools/make_samples.py OUT_DIR
Writes OUT_DIR/<Pack>/<n>-<name>.wav
"""
import os, sys, wave
import numpy as np
from scipy import signal

SR = 22050
rng = np.random.default_rng(2350)
D1, D2, A2, D3 = 36.71, 73.42, 110.0, 146.83   # D minor roots


def t_(dur):
    return np.arange(int(dur * SR)) / SR


def noise(n):
    return rng.standard_normal(n)


def bp(x, lo, hi, order=2):
    sos = signal.butter(order, [lo, hi], btype="band", fs=SR, output="sos")
    return signal.sosfilt(sos, x)


def lp(x, f, order=2):
    return signal.sosfilt(signal.butter(order, f, btype="low", fs=SR, output="sos"), x)


def hp(x, f, order=2):
    return signal.sosfilt(signal.butter(order, f, btype="high", fs=SR, output="sos"), x)


def sweep_lp(x, f0, f1):
    """Time-varying one-pole lowpass, cutoff moving exponentially f0 -> f1."""
    f = np.geomspace(f0, f1, len(x))
    a = np.exp(-2 * np.pi * f / SR)
    y = np.zeros_like(x); z = 0.0
    for i in range(len(x)):
        z = (1 - a[i]) * x[i] + a[i] * z
        y[i] = z
    return y


def env(n, a, d, sus_end=None):
    """Attack a seconds, exponential decay with time constant d seconds."""
    tt = np.arange(n) / SR
    e = np.minimum(1, tt / max(a, 1e-4)) * np.exp(-np.maximum(0, tt - a) / d)
    return e


def place(buf, x, at, gain=1.0, wrap=False):
    i = int(at * SR)
    if wrap:
        idx = (np.arange(len(x)) + i) % len(buf)
        np.add.at(buf, idx, x * gain)
    else:
        j = min(len(buf), i + len(x))
        buf[i:j] += x[: j - i] * gain


def osc_phase(freq):
    return 2 * np.pi * np.cumsum(freq) / SR


def metal(dur, f0, ratios=(1, 2.76, 5.40, 8.93, 13.34), decay=1.2, bright=1.0):
    """Struck-metal modes (free-free bar ratios) with slight detune beating."""
    tt = t_(dur); y = np.zeros_like(tt)
    for k, r in enumerate(ratios):
        f = f0 * r
        if f > SR / 2.2: break
        amp = bright ** k / (k + 1) ** 0.6
        dk = decay / (1 + 0.6 * k)
        y += amp * (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.004 * tt)) * np.exp(-tt / dk)
    return y


def thump(dur, f0, f1, d):
    tt = t_(dur)
    f = f1 + (f0 - f1) * np.exp(-tt / 0.04)
    return np.sin(osc_phase(f)) * np.exp(-tt / d)


def soft(x, drive):
    return np.tanh(drive * x) / np.tanh(drive)


def fade(x, fin=0.003, fout=0.05):
    n = len(x); a = int(fin * SR); b = int(fout * SR)
    x = x.copy()
    if a: x[:a] *= np.linspace(0, 1, a)
    if b: x[-b:] *= np.linspace(1, 0, b) ** 2
    return x


def finish(x, peak_db=-1.0, fin=0.003, fout=0.05):
    x = x - np.mean(x)
    x = hp(x, 25)
    x = fade(x, fin, fout) if fout else x
    return x / np.max(np.abs(x)) * 10 ** (peak_db / 20)


def make_loop(x, xf):
    """Crossfade the tail (beyond the loop) into the head so it loops seamlessly."""
    n = int(xf * SR)
    body, tail = x[:-n].copy(), x[-n:]
    r = np.linspace(0, 1, n)
    body[:n] = body[:n] * np.sqrt(r) + tail * np.sqrt(1 - r)
    return body


def loop_finish(x, peak_db=-1.0):
    x = x - np.mean(x)
    x = x / np.max(np.abs(x)) * 10 ** (peak_db / 20)
    # nudge the seam to a zero crossing match
    return x


def write(path, x):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(data.tobytes())


# ---------------------------------------------------------------- PACK 01

def machine_awakens():
    dur = 3.6; tt = t_(dur); n = len(tt)
    # motor spins up 18 Hz -> 150 Hz (ends near D3), rough saw with harmonics
    spin = np.clip(tt / 2.5, 0, 1)
    f = 18 + (D3 - 18) * (1 - (1 - spin) ** 2.2)
    ph = osc_phase(f)
    motor = sum(np.sin(k * ph) / k for k in range(1, 14))
    motor = lp(motor, 1800) * (0.25 + 0.75 * spin)
    # gear whine: inharmonic, 11.3x the shaft rate
    whine = np.sin(11.3 * ph) * 0.18 * spin ** 2
    # brush noise rising with speed
    brush = bp(noise(n), 900, 4000) * 0.12 * spin
    # rattling: amplitude bumps at shaft rotation
    rattle = (0.5 + 0.5 * np.sign(np.sin(ph * 0.5))) * hp(noise(n), 2000) * 0.05 * spin
    y = soft((motor + whine) * 0.6, 1.8) + brush + rattle
    # power cuts slightly: a relay clunk at 2.7 s and the motor sags
    y *= np.where(tt < 2.7, 1.0, 0.55 + 0.45 * np.exp(-(tt - 2.7) / 0.3))
    clunk = thump(0.4, 160, 55, 0.08) * 0.9 + lp(noise(int(0.4 * SR)), 2500) * env(int(0.4 * SR), 0.001, 0.02) * 0.6
    place(y, clunk, 2.7)
    # metal settling: housing rings after the clunk, plus two small ticks
    place(y, metal(0.9, 310, decay=0.5, bright=0.8) * 0.35, 2.71)
    for at, f0 in [(3.05, 1250), (3.3, 980)]:
        place(y, metal(0.3, f0, decay=0.08) * 0.12, at)
    return finish(y, fout=0.25)


def hydraulic_press():
    dur = 2.6; n = int(dur * SR); y = np.zeros(n)
    # pressure builds: hiss rising in level and brightness
    b = int(0.85 * SR)
    hiss = sweep_lp(hp(noise(b), 1500), 1500, 9000) * np.linspace(0, 1, b) ** 1.5 * 0.35
    place(y, hiss, 0.0)
    # the slam at 0.85 s: deep thump + crack + metal frame
    place(y, thump(1.2, 120, D1, 0.25) * 1.0, 0.85)
    crack = lp(noise(int(0.15 * SR)), 5000) * env(int(0.15 * SR), 0.0005, 0.012)
    place(y, crack * 1.1, 0.85)
    place(y, metal(1.4, 92, decay=0.7, bright=0.85) * 0.45, 0.85)
    # piston exhale: dark noise breath falling, from 1.05 s
    e = int(1.5 * SR)
    ex = sweep_lp(noise(e), 3500, 300) * env(e, 0.08, 0.45) * 0.4
    place(y, ex, 1.05)
    y = soft(y, 1.4)
    return finish(y, fout=0.2)


def factory_ambience():
    L, xf = 5.0, 0.8
    dur = L + xf; tt = t_(dur); n = len(tt)
    # electrical hum on D2 with odd harmonics, slowly beating
    hum = sum(np.sin(2 * np.pi * D2 * k * tt + k) / k ** 1.3 for k in (1, 2, 3, 5, 7)) * 0.22
    hum *= 1 + 0.15 * np.sin(2 * np.pi * 0.2 * tt)
    # distant machinery rumble: low filtered noise, slow swell
    rumble = lp(noise(n), 180, 4) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.4 * tt + 1)) * 0.9
    # far-off rhythmic machine thuds every 1.25 s, reverberant
    thuds = np.zeros(n)
    for at in np.arange(0.3, dur, 1.25):
        place(thuds, lp(thump(0.6, 90, 45, 0.15), 300), at)
    # large-space tail on the thuds (cheap reverb: decaying noise convolution)
    ir = noise(int(1.2 * SR)) * np.exp(-t_(1.2) / 0.35)
    thuds = signal.fftconvolve(thuds, lp(ir, 1200))[:n] * 0.04 + thuds * 0.3
    # metal creaks: slow, rough FM screech, quiet
    creak = np.zeros(n)
    for at, f0 in [(1.0, 420), (3.4, 360)]:
        m = int(0.7 * SR); tc = t_(0.7)
        fr = f0 + 60 * np.sin(2 * np.pi * 1.3 * tc) + 25 * noise(m)
        c = np.sin(osc_phase(fr)) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 23 * tc)))
        place(creak, bp(c, 300, 2500) * np.sin(np.pi * tc / 0.7) ** 2 * 0.08, at)
    # drips: tiny resonant plinks into the space
    drips = np.zeros(n)
    for at, f0 in [(0.7, 1900), (2.2, 1650), (4.1, 2100)]:
        place(drips, np.sin(2 * np.pi * np.linspace(f0 * 0.8, f0, int(0.12 * SR)) * t_(0.12)) * env(int(0.12 * SR), 0.001, 0.03) * 0.12, at)
    drips = drips + lp(signal.fftconvolve(drips, ir * 0.06)[:n], 2500)
    y = hum + rumble + thuds + creak + drips
    y = make_loop(y, xf)
    return loop_finish(y, -1.5)


def malfunction():
    dur = 3.0; n = int(dur * SR); tt = t_(dur); y = np.zeros(n)
    # motor trying to run, stalling: pitch lurches
    f = 95 + 35 * np.sin(2 * np.pi * 0.7 * tt) - 40 * (tt > 1.6) * np.minimum(1, (tt - 1.6) / 0.4)
    f = np.maximum(f, 30) * (1 + 0.04 * np.sign(np.sin(2 * np.pi * 9 * tt)))
    ph = osc_phase(f)
    motor = soft(sum(np.sin(k * ph) / k for k in range(1, 9)), 3) * 0.3
    # gate the motor into stutters (catching gear)
    gate = (np.sin(2 * np.pi * 6.5 * tt + 2 * np.sin(2 * np.pi * 0.9 * tt)) > -0.2).astype(float)
    gate = lp(gate, 120)
    y += lp(motor, 2200) * gate
    # gear-tooth clicks, irregular
    at = 0.0
    while at < dur - 0.05:
        click = hp(noise(int(0.012 * SR)), 1500) * env(int(0.012 * SR), 0.0003, 0.002)
        place(y, click * rng.uniform(0.3, 0.8), at)
        at += rng.choice([0.055, 0.055, 0.11, 0.035, 0.2])
    # grinding: noise through a comb at the gear rate
    g = noise(n); d = int(SR / 180)
    grind = g.copy(); grind[d:] += 0.85 * g[:-d]
    grind = bp(grind, 600, 3500) * (0.12 + 0.12 * (tt > 1.2)) * gate
    y += grind
    # sparks: short bright crackles in clusters
    for c in [0.45, 1.3, 2.1, 2.55]:
        for _ in range(rng.integers(4, 9)):
            m = int(rng.uniform(0.002, 0.01) * SR)
            place(y, hp(noise(m), 4000) * rng.uniform(0.3, 0.7), c + rng.uniform(0, 0.12))
    # final jam: a hard metal knock
    place(y, metal(0.6, 480, decay=0.25) * 0.5 + thump(0.6, 140, 60, 0.07) * 0.6, 2.62)
    return finish(lp(soft(y, 1.3), 6500), fout=0.15)


# ---------------------------------------------------------------- PACK 02

def steam_release():
    dur = 2.3; n = int(dur * SR); tt = t_(dur)
    # valve pops open: hard transient
    pop = lp(noise(int(0.05 * SR)), 6000) * env(int(0.05 * SR), 0.0003, 0.008) * 1.3
    # steam jet: very bright broadband hiss, closing filter + falling level
    jet = hp(noise(n), 700)
    jet = sweep_lp(sweep_lp(jet, 10000, 1200), 10000, 1200) * env(n, 0.012, 0.8) * 0.8
    # turbulence: slow random amplitude flutter
    flutter = 1 + 0.25 * lp(noise(n), 18) * 20
    jet *= np.clip(flutter, 0.5, 1.6)
    # whistle tone from the pipe, falling D5 -> A4
    wf = np.geomspace(587.3, 440, n)
    whistle = np.sin(osc_phase(wf)) * bp(noise(n), 300, 900) * 0.6 * env(n, 0.05, 0.5) * 0.4
    y = jet + whistle
    place(y, pop, 0.0)
    # pipe resonance underneath
    place(y, metal(1.2, 140, decay=0.4, bright=0.6) * 0.15, 0.0)
    return finish(y, fout=0.3)


def steel_impact():
    dur = 2.0
    y = metal(dur, A2 * 1.0, decay=1.4, bright=0.9) * 0.8
    y += metal(dur, A2 * 1.53, ratios=(1, 2.32, 4.25, 6.63), decay=0.9, bright=0.8) * 0.35
    n = len(y)
    y += thump(dur, 110, D1, 0.18) * 0.9
    y += lp(noise(n), 7000) * env(n, 0.0003, 0.01) * 1.2
    y += bp(noise(n), 2500, 8000) * env(n, 0.0005, 0.06) * 0.25
    return finish(soft(y, 1.2), fin=0.0005, fout=0.3)


def emergency_signal():
    dur = 4.2; n = int(dur * SR); tt = t_(dur)
    # two-tone alarm A4 / D5, 2 changes per second, square-ish through a horn
    step = (np.floor(tt * 2.5) % 2)
    f = np.where(step == 0, 440.0, 587.33)
    f = lp(f, 40)            # glide between tones
    ph = osc_phase(f)
    tone = signal.square(ph, 0.5) * 0.6 + np.sin(ph) * 0.4
    tone = bp(soft(tone, 2.5), 350, 2800)
    # radio: band-limit, distortion, signal fading in and out
    fades = 0.65 + 0.35 * np.clip(lp(noise(n), 3) * 60, -1, 1)
    radio = soft(tone * fades * 1.6, 2.2)
    radio = bp(radio, 400, 3000, 3)
    static = bp(noise(n), 500, 5000) * (0.06 + 0.05 * (np.abs(lp(noise(n), 8)) * 30 > 0.6))
    crackle = (rng.random(n) > 0.9975) * rng.uniform(-1, 1, n)
    y = radio * 1.0 + static + crackle * 0.35
    # brief dropouts
    for at in (1.35, 2.9):
        i, j = int(at * SR), int((at + 0.09) * SR)
        y[i:j] *= 0.15
    return finish(y, fin=0.005, fout=0.12)


def war_machine_loop():
    bpm = 128; beat = 60 / bpm; L = 8 * beat     # 2 bars of 4/4 = 3.75 s
    n = int(round(L * SR)); y = np.zeros(n)
    kick = soft(thump(0.5, 160, 45, 0.16) * 1.2 + lp(noise(int(0.5 * SR)), 3000) * env(int(0.5 * SR), 0.0003, 0.006) * 0.5, 2.5)
    clang = metal(0.6, 260, decay=0.22, bright=0.9) * 0.5 + hp(noise(int(0.6 * SR)), 1200) * env(int(0.6 * SR), 0.0005, 0.07) * 0.6
    clang += thump(0.6, 220, 160, 0.05) * 0.4
    hat = hp(noise(int(0.08 * SR)), 6000) * env(int(0.08 * SR), 0.0003, 0.015)
    steam = hp(noise(int(0.3 * SR)), 3000) * env(int(0.3 * SR), 0.003, 0.08)
    kicks = [0, 1, 2, 2.75, 3, 4, 5, 6, 6.5, 7]
    for b in kicks:
        place(y, kick, b * beat, 0.9, wrap=True)
    for b in (1, 3, 5, 7):
        place(y, clang, b * beat, 0.75, wrap=True)
    for s in range(32):
        place(y, hat, s * beat / 4, 0.25 if s % 2 else 0.12, wrap=True)
    place(y, steam, 3.5 * beat, 0.35, wrap=True)
    place(y, steam, 7.5 * beat, 0.45, wrap=True)
    # 16th-note sub pulse on D1 / D2, sidechained by the kick pattern
    tt = np.arange(n) / SR
    sub = np.sin(2 * np.pi * D2 * tt) * 0.6 + np.sin(2 * np.pi * D1 * tt) * 0.4
    pulse = (np.sin(2 * np.pi * (4 / beat) * tt) > 0).astype(float)
    pulse = lp(np.concatenate([pulse, pulse]), 200)[n:]      # filtered, loop-safe
    duck = np.ones(n)
    for b in kicks:
        i = int(b * beat * SR); m = int(0.12 * SR)
        duck[np.arange(i, i + m) % n] = np.minimum(duck[np.arange(i, i + m) % n], np.linspace(0, 1, m))
    y += sub * pulse * duck * 0.35
    y = soft(y, 1.6)
    y = hp(np.tile(y, 2), 25)[n:]
    y = np.roll(y, int(0.008 * SR))
    return loop_finish(y, -1.0)


SAMPLES = {
    "Factory-of-the-Damned": [("1-machine-awakens", machine_awakens), ("2-hydraulic-press", hydraulic_press),
                              ("3-factory-ambience", factory_ambience), ("4-malfunction", malfunction)],
    "Industrial-Warfare": [("1-steam-release", steam_release), ("2-steel-impact", steel_impact),
                           ("3-emergency-signal", emergency_signal), ("4-war-machine-loop", war_machine_loop)],
}

if __name__ == "__main__":
    out = sys.argv[1]
    for pack, items in SAMPLES.items():
        for name, fn in items:
            x = fn()
            p = os.path.join(out, pack, name + ".wav")
            write(p, x)
            print(f"{p}  {len(x)/SR:.2f}s  {os.path.getsize(p):,} B")
