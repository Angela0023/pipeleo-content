import re
import numpy as np, soundfile as sf
from tts import synth

class TL:
    """Sentence timing. scenes: list of (name, [sentences]). Gaps between sentences and scenes."""
    def __init__(self, scenes, lead=0.7, gap=0.45, scene_gap=1.0, tail=6.5):
        self.scenes = scenes
        self.sent = []  # (scene_idx, text, wav, start, end)
        t = lead; self.scene_rng = []
        for si, (name, ss) in enumerate(scenes):
            s0 = t - (lead if si == 0 else scene_gap * 0.5)
            for k, s in enumerate(ss):
                p, d = synth(s)
                self.sent.append((si, s, p, t, t + d)); t += d + gap
            t += scene_gap - gap
            self.scene_rng.append([max(0, s0), None])
        for si in range(len(scenes)):
            nxt = self.scene_rng[si + 1][0] if si + 1 < len(scenes) else None
            last_end = max(e for (sj, _, _, _, e) in self.sent if sj == si)
            self.scene_rng[si][1] = nxt if nxt is not None else last_end + tail
        self.total = self.scene_rng[-1][1]

    def st(self, i): return self.sent[i][3]
    def en(self, i): return self.sent[i][4]
    def scene_end_of(self, t):
        for a, b in self.scene_rng:
            if a <= t < b: return b
        return self.total

    def voice_track(self, sr=24000):
        out = np.zeros(int(self.total * sr) + sr, np.float32)
        for (_, _, p, a, b) in self.sent:
            x, r = sf.read(p, dtype="float32"); i = int(a * sr); out[i:i + len(x)] += x
        return out[: int(self.total * sr)], sr

    def srt_cues(self, maxlen=84):
        cues = []
        for (_, txt, _, a, b) in self.sent:
            parts = re.split(r"(?<=[.?!])\s+", txt)
            merged = []
            for p in parts:
                if merged and len(merged[-1]) + len(p) + 1 <= maxlen: merged[-1] += " " + p
                else: merged.append(p)
            out = []
            for p in merged:
                if len(p) <= maxlen: out.append(p); continue
                words = p.split(" ")
                i = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(p) / 2) - (12 if words[i - 1].endswith(",") else 0))
                out += [" ".join(words[:i]), " ".join(words[i:])]
            t0 = a; tot = sum(len(o) + 1 for o in out)
            for o in out:
                t1 = t0 + (b - a) * (len(o) + 1) / tot
                cues.append((t0, t1, o.replace("Pipeleo dot com", "pipeleo.com"))); t0 = t1
        return cues

    def short_caps(self, maxwords=4):
        """Short chunks for vertical captions, timed by character share."""
        caps = []
        for (_, txt, _, a, b) in self.sent:
            txt = txt.replace("Pipeleo dot com", "pipeleo.com")
            words = txt.split(); chunks = []; cur = []
            for w in words:
                cur.append(w)
                if len(cur) >= maxwords or re.search(r"[.?!,]$", w):
                    chunks.append(" ".join(cur)); cur = []
            if cur: chunks.append(" ".join(cur))
            tot = sum(len(c) + 2 for c in chunks); t0 = a
            for c in chunks:
                t1 = t0 + (b - a) * (len(c) + 2) / tot; caps.append((t0, t1 + 0.05, c)); t0 = t1
        return caps

def fmt_ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}"

def write_srt(cues, path):
    with open(path, "w") as f:
        for i, (a, b, t) in enumerate(cues, 1):
            f.write(f"{i}\n{fmt_ts(a)} --> {fmt_ts(b)}\n{t}\n\n")
