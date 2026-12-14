import sys, os, importlib, subprocess, json
sys.path.insert(0, "/home/claude/pv")
import cairocffi as cairo
import scripts_text as S
from comp import build
from engine import Film, PAL
from timeline import write_srt
from render import render_video, mix_audio

VIDEOS = {
    "A": dict(long=S.A_LONG, mod="comp_a", short_idx=S.A_SHORT_IDX, name="Pipeleo_Same_1000_Prospects"),
    "B": dict(long=S.B_LONG, mod="comp_b", short_idx=S.B_SHORT_IDX, name="Pipeleo_Cold_Email_Deliverability"),
    "C": dict(long=S.C_LONG, mod="comp_c", short_idx=None, name="Pipeleo_Choosing_A_Lead_Gen_Agency"),
    "D": dict(long=S.D_LONG, mod="comp_d", short_idx=S.D_SHORT_IDX, name="Pipeleo_Cold_Email_Asks_Too_Much"),
    "E": dict(long=S.E_LONG, mod="comp_e", short_idx=S.E_SHORT_IDX, name="Pipeleo_Proof_Of_Fit"),
    "F": dict(long=S.F_LONG, mod="comp_f", short_idx=S.F_SHORT_IDX, name="Pipeleo_First_14_Days"),
    "G": dict(long=S.G_LONG, mod="comp_g", short_idx=S.G_SHORT_IDX, name="Pipeleo_SDR_vs_Outsourcing"),
    "H": dict(long=S.H_LONG, mod="comp_h", short_idx=S.H_SHORT_IDX, name="Pipeleo_CAC_vs_LTV"),
    "I": dict(long=S.I_LONG, mod="comp_i", short_idx=S.I_SHORT_IDX, name="Pipeleo_5_Buyers_MSP"),
    "J": dict(long=S.J_LONG, mod="comp_j", short_idx=S.J_SHORT_IDX, name="Pipeleo_What_We_Wont_Promise"),
}
LOGO = "/home/claude/pv/logo.png"

def load_logo():
    if os.path.exists(LOGO): return cairo.ImageSurface.create_from_png(LOGO)
    return None

def make_film(v, fmt):
    cfg = VIDEOS[v]; M = importlib.import_module(cfg["mod"])
    if fmt == "long":
        tl, E, order = build(cfg["long"], M.B)
    else:
        if v == "C":
            tl, E, order = build(M.SHORT_SCENES, M.BS)
        else:
            tl, E, order = build(cfg["long"], M.B, cfg["short_idx"])
    # end card starts at "Visit Pipeleo dot com"
    end_n = [n for n, s in enumerate(tl.sent) if s[1].startswith("Visit Pipeleo")][0]
    et = tl.st(end_n) - 0.2
    for e in E:
        nat = e.t1 if e.t1 is not None else tl.scene_end_of(e.t0)
        if nat > et and e.t0 < et: e.t1 = et
    caps = tl.short_caps() if fmt != "long" else None
    bg = tuple(json.load(open("/home/claude/pv/brand.json"))["bg"]) if os.path.exists("/home/claude/pv/brand.json") else None
    film = Film(tl, E, fmt, load_logo(), getattr(M, "TITLE_V", None) if fmt != "long" else None, caps, endcard_t=et, bg=bg)
    return film

if __name__ == "__main__":
    v, fmt, mode = sys.argv[1], sys.argv[2], sys.argv[3]
    film = make_film(v, fmt)
    out = f"/home/claude/pv/out/{v}_{fmt}"; os.makedirs(out, exist_ok=True)
    if mode == "stills":
        ts = [float(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else None
        if ts is None:
            ts = [b - 0.3 for (_, _, _, a, b) in film.tl.sent]
        for i, t in enumerate(ts):
            s = film.frame(t); s.write_to_png(f"{out}/still_{i:02d}.png")
        print("total", film.tl.total, "stills", len(ts))
    elif mode == "info":
        for n, (si, txt, p, a, b) in enumerate(film.tl.sent): print(f"{n:2d} {a:6.1f}-{b:6.1f} {txt[:70]}")
        print("total", film.tl.total)
    elif mode == "render":
        name = VIDEOS[v]["name"] + ("" if fmt == "long" else "_Short")
        vid = render_video(film, out, name)
        aud = mix_audio(film.tl, f"{out}/{name}_mix.wav")
        print("video", vid, "audio", aud, "total", film.tl.total)
