import sys, os, subprocess
sys.path.insert(0, "/home/claude/pv")
from make import make_film, VIDEOS
from timeline import write_srt

FINAL = "/home/claude/pv/final"; os.makedirs(FINAL, exist_ok=True)
STYLE = "FontName=Kalam,Bold=1,FontSize=17,PrimaryColour=&H00E6EFF3,OutlineColour=&H00201510,BorderStyle=1,Outline=2.2,Shadow=0,MarginV=14"

def run(cmd): subprocess.run(cmd, check=True)

for v in sys.argv[1:]:
    cfg = VIDEOS[v]; name = cfg["name"]
    # long
    film = make_film(v, "long"); d = f"/home/claude/pv/out/{v}_long"
    srt = f"{FINAL}/{name}.en.srt"; write_srt(film.tl.srt_cues(), srt)
    vid = f"{d}/{name}_video.mp4"; aud = f"{d}/{name}_mix.wav"
    master = f"{FINAL}/{name}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", aud, "-i", srt, "-map", "0:v", "-map", "1:a", "-map", "2:s", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "192k", "-c:s", "mov_text", "-metadata:s:s:0", "language=eng", "-t", f"{film.tl.total:.3f}", "-movflags", "+faststart", master])
    run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", aud, "-map", "0:v", "-map", "1:a",
         "-vf", f"subtitles={srt}:fontsdir=/root/.fonts:force_style='{STYLE}'", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"{FINAL}/{name}_subtitled.mp4"])
    # short (captions already drawn in)
    sd = f"/home/claude/pv/out/{v}_short"; sn = name + "_Short"
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{sd}/{sn}_video.mp4", "-i", f"{sd}/{sn}_mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"{FINAL}/{sn}_vertical.mp4"])
    print("done", v)
