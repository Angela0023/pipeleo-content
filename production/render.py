import os, subprocess, math, sys
import numpy as np, soundfile as sf
import cairocffi as cairo
from engine import Film, FPS

def render_segment(film, t0, t1, path):
    Wd, Hd = film.size
    n = int(round((t1 - t0) * FPS))
    tmp = path[:-4] + ".part.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{Wd}x{Hd}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, Wd, Hd)
    for i in range(n):
        film.frame(t0 + i / FPS, surf); surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    if p.wait() != 0: raise RuntimeError("ffmpeg failed " + path)
    os.replace(tmp, path)

def render_video(film, outdir, name, segs=None):
    os.makedirs(outdir, exist_ok=True)
    tl = film.tl
    if segs is None:
        segs = []
        for a, b in tl.scene_rng: segs.append((a, b))
    # frame-exact boundaries
    bounds = sorted(set([round(a * FPS) for a, _ in segs] + [round(tl.total * FPS)]))
    files = []
    for k in range(len(bounds) - 1):
        f = f"{outdir}/{name}_seg{k:02d}.mp4"
        render_segment(film, bounds[k] / FPS, bounds[k + 1] / FPS, f); files.append(f)
    lst = f"{outdir}/{name}_list.txt"
    with open(lst, "w") as fh:
        for f in files: fh.write(f"file '{os.path.abspath(f)}'\n")
    out = f"{outdir}/{name}_video.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)
    return out

# ---------------- music ----------------
def music(dur, sr=48000, seed=3):
    rng = np.random.default_rng(seed)
    t = np.arange(int(dur * sr)) / sr
    bpm = 84; beat = 60 / bpm; bar = 4 * beat
    # Am - F - C - G (MIDI)
    prog = [[57, 60, 64, 69], [53, 57, 60, 65], [48, 55, 60, 64], [55, 59, 62, 67]]
    def hz(m): return 440 * 2 ** ((m - 69) / 12)
    out = np.zeros_like(t)
    nb = int(dur / bar) + 2
    for b in range(nb):
        ch = prog[b % 4]; s0 = b * bar; i0 = int(s0 * sr); i1 = min(len(t), int((s0 + bar + 1.2) * sr))
        if i0 >= len(t): break
        tt = t[i0:i1] - s0
        env = np.minimum(1, tt / 0.9) * np.exp(-np.maximum(0, tt - bar) / 0.5)
        pad = np.zeros_like(tt)
        for m in ch:
            f = hz(m)
            pad += 0.5 * np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(2 * np.pi * f * 1.003 * tt) + 0.12 * np.sin(2 * np.pi * f * 2 * tt)
        out[i0:i1] += 0.05 * pad * env
        # bass
        fb = hz(ch[0] - 12); envb = np.minimum(1, tt / 0.05) * np.exp(-tt / 1.6)
        out[i0:i1] += 0.10 * np.sin(2 * np.pi * fb * tt) * envb
        # soft pluck arpeggio
        for k in range(8):
            if rng.random() < 0.25: continue
            st = s0 + k * beat / 2; j0 = int(st * sr); j1 = min(len(t), j0 + int(1.2 * sr))
            if j0 >= len(t): break
            ttt = t[j0:j1] - st; m = ch[[0, 2, 1, 3, 2, 1, 3, 2][k]] + 12
            f = hz(m)
            out[j0:j1] += 0.035 * (np.sin(2 * np.pi * f * ttt) + 0.3 * np.sin(4 * np.pi * f * ttt)) * np.exp(-ttt / 0.35) * np.minimum(1, ttt / 0.005)
    # gentle lowpass
    a = 0.25; y = np.empty_like(out); acc = 0.0
    y = np.convolve(out, np.ones(4) / 4, mode="same")
    fade_in = np.minimum(1, t / 1.5); fade_out = np.minimum(1, (dur - t) / 3.0)
    y *= fade_in * np.clip(fade_out, 0, 1)
    return y / (np.max(np.abs(y)) + 1e-9) * 0.5, sr

def mix_audio(tl, path):
    v, vsr = tl.voice_track()
    vf = path[:-4] + "_voice.wav"; mf = path[:-4] + "_music.wav"
    sf.write(vf, v, vsr)
    m, msr = music(tl.total); sf.write(mf, m, msr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vf, "-i", mf, "-filter_complex",
        "[0:a]aresample=48000,asplit=2[v1][v2];[1:a]volume=0.32[m];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=500[md];"
        "[v1][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=9[out]", "-map", "[out]", "-ar", "48000", path], check=True)
    return path
