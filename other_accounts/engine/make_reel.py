"""Turn a rendered carousel (01.png ... NN.png, 1080x1350) into a vertical Reel (1080x1920 mp4, H.264 + AAC)
with quick slide transitions and an original, royalty-free music loop generated in code.

Usage: python3 make_reel.py SLIDES_DIR OUT.mp4 [--seed N] [--bg R,G,B]
- Cover slide 2.4 s, other slides 3.2 s, last slide 3.6 s; 0.35 s slide transitions.
- Music: a soft lo-fi loop (chords + bass + light drums). --seed changes the chord progression/tempo
  so that consecutive reels do not all sound the same.
"""
import sys, os, glob, subprocess, argparse, wave, tempfile
import numpy as np

SR = 44100

def note(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)

PROGS = [
    [[60, 64, 67, 71], [57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 65]],  # Cmaj7 Am7 Fmaj7 G7
    [[62, 65, 69, 72], [55, 59, 62, 65], [60, 64, 67, 71], [57, 60, 64, 67]],  # Dm7 G7 Cmaj7 Am7
    [[57, 60, 64, 67], [53, 57, 60, 64], [60, 64, 67, 71], [55, 59, 62, 67]],  # Am7 Fmaj7 Cmaj7 G
    [[53, 57, 60, 64], [55, 59, 62, 65], [52, 55, 59, 62], [57, 60, 64, 67]],  # Fmaj7 G7 Em7 Am7
]

def env(n, a=0.01, r=0.3):
    e = np.ones(n); na = int(a * SR); nr = int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr and nr < n: e[-nr:] *= np.linspace(1, 0, nr)
    return e

def music(duration, seed=0):
    rng = np.random.default_rng(seed)
    prog = PROGS[seed % len(PROGS)]
    bpm = [84, 88, 92, 80][seed % 4]
    beat = 60 / bpm; bar = 4 * beat
    n = int(duration * SR) + SR
    out = np.zeros(n)
    t_bar = np.arange(int(bar * SR)) / SR
    k = 0; pos = 0
    while pos < n:
        ch = prog[k % 4]
        seg = np.zeros(len(t_bar))
        for m in ch:  # warm pad: sine + soft 2nd harmonic, slight detune
            f = note(m)
            seg += 0.10 * np.sin(2 * np.pi * f * t_bar) + 0.03 * np.sin(2 * np.pi * 2 * f * t_bar + 0.3)
            seg += 0.05 * np.sin(2 * np.pi * f * 1.003 * t_bar)
        seg *= env(len(t_bar), 0.25, 0.4)
        # bass on beats 1 and 3
        for b in (0, 2):
            s0 = int(b * beat * SR); L = int(beat * 1.6 * SR)
            tt = np.arange(L) / SR
            seg[s0:s0 + L] += (0.22 * np.sin(2 * np.pi * note(ch[0] - 24) * tt) * env(L, 0.005, 0.5))[:len(seg) - s0]
        # simple melody: 4 random chord tones per bar, soft bell
        for b in range(4):
            if rng.random() < 0.75:
                m = int(rng.choice(ch)) + 12
                s0 = int((b + rng.choice([0, 0.5])) * beat * SR); L = int(0.9 * beat * SR)
                tt = np.arange(L) / SR
                tone = (np.sin(2 * np.pi * note(m) * tt) + 0.3 * np.sin(2 * np.pi * 3 * note(m) * tt)) * np.exp(-tt * 4)
                seg[s0:s0 + L] += 0.07 * tone[:max(0, len(seg) - s0)]
        # drums: kick on 1 & 3, snare-ish noise on 2 & 4, hats on 8ths
        for b in range(4):
            s0 = int(b * beat * SR)
            if b in (0, 2):
                L = int(0.25 * SR); tt = np.arange(L) / SR
                kick = np.sin(2 * np.pi * (60 + 90 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14)
                seg[s0:s0 + L] += 0.35 * kick[:len(seg) - s0]
            else:
                L = int(0.18 * SR); tt = np.arange(L) / SR
                sn = rng.standard_normal(L) * np.exp(-tt * 22)
                seg[s0:s0 + L] += 0.06 * sn[:len(seg) - s0]
            for h in (0, 0.5):
                s1 = int((b + h) * beat * SR); L = int(0.05 * SR)
                hat = rng.standard_normal(L) * np.exp(-np.arange(L) / SR * 80)
                seg[s1:s1 + L] += 0.02 * hat[:len(seg) - s1]
        end = min(n, pos + len(seg)); out[pos:end] += seg[:end - pos]
        pos += len(seg); k += 1
    out = out[:int(duration * SR)]
    # gentle low-pass (lo-fi) and fades
    kern = np.ones(6) / 6; out = np.convolve(out, kern, mode="same")
    fade = int(1.2 * SR); out[:int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR)); out[-fade:] *= np.linspace(1, 0, fade)
    out = out / (np.max(np.abs(out)) + 1e-9) * 0.6
    return out

def write_wav(path, x):
    st = np.stack([x, x], axis=1)
    data = (st * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slides"); ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--bg", default="246,240,228")
    ap.add_argument("--slide-dur", type=float, default=3.2, help="seconds per content slide (math: 4.2, people need time to follow a calculation)")
    a = ap.parse_args()
    slides = sorted(glob.glob(os.path.join(a.slides, "[0-9][0-9].png")))
    if len(slides) < 2: raise SystemExit("need at least 2 slides")
    durs = [2.4] + [a.slide_dur] * (len(slides) - 2) + [max(3.6, a.slide_dur)]
    T = 0.35
    total = sum(durs) - T * (len(slides) - 1)
    r, g, b = [int(v) for v in a.bg.split(",")]
    bg = "0x%02X%02X%02X" % (r, g, b)
    tmp = tempfile.mkdtemp()
    wav = os.path.join(tmp, "m.wav"); write_wav(wav, music(total, a.seed))
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for s, d in zip(slides, durs):
        cmd += ["-loop", "1", "-t", f"{d}", "-framerate", "30", "-i", s]
    cmd += ["-i", wav]
    f = []
    for i in range(len(slides)):
        f.append(f"[{i}:v]scale=1080:1350,pad=1080:1920:0:285:color={bg},setsar=1,fps=30,format=yuv420p[v{i}]")
    prev = "v0"; off = 0.0
    for i in range(1, len(slides)):
        off += durs[i - 1] - T
        f.append(f"[{prev}][v{i}]xfade=transition=slideleft:duration={T}:offset={off:.3f}[x{i}]")
        prev = f"x{i}"
    cmd += ["-filter_complex", ";".join(f), "-map", f"[{prev}]", "-map", f"{len(slides)}:a",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", a.out]
    subprocess.run(cmd, check=True)
    print(a.out, f"{total:.1f}s")

if __name__ == "__main__":
    main()
