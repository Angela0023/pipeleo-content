import os, sys, json, hashlib, re
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

VOICE = "am_michael"
SPEED = 0.9
OUT = "/home/claude/pv/vo"
os.makedirs(OUT, exist_ok=True)

SAY = [(r"\bPipeleo\b", "Pipe-Leo"), (r"\bDKIM\b", "Dee-Kim"), (r"\bDMARC\b", "Dee-Mark"), (r"\bSPF\b", "S P F")]

def spoken(t):
    for a, b in SAY: t = re.sub(a, b, t)
    return t

_k = None
def synth(text):
    global _k
    h = hashlib.md5((VOICE + str(SPEED) + text).encode()).hexdigest()[:12]
    path = f"{OUT}/{h}.wav"
    if not os.path.exists(path):
        if _k is None: _k = Kokoro("/home/claude/tts/kokoro.onnx", "/home/claude/tts/voices.bin")
        s, sr = _k.create(spoken(text), voice=VOICE, speed=SPEED, lang="en-us")
        s = np.asarray(s, dtype=np.float32)
        thr = 0.01; nz = np.where(np.abs(s) > thr)[0]
        if len(nz): s = s[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.08 * sr)]
        sf.write(path, s, sr)
    d = sf.info(path).duration
    return path, d

if __name__ == "__main__":
    sys.path.insert(0, "/home/claude/pv")
    import scripts_text as S
    allt = []
    for L in (S.A_LONG, S.B_LONG, S.C_LONG):
        allt += [s for _, ss in L for s in ss]
    allt += S.C_SHORT
    tot = 0
    for t in dict.fromkeys(allt):
        p, d = synth(t); tot += d
        print(f"{d:5.2f}s  {len(t.split())/d*60:5.0f} wpm  {t[:60]}")
    print("total", tot)
