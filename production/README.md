# Pipeleo video engine

Hand-drawn doodle explainer videos (long 16:9 + vertical Short) with narration, music and captions. Rules for content and style are in `../docs/CONTENT_PLAYBOOK.md`.

## Setup (Linux)

```bash
pip install cairocffi numpy pillow kokoro-onnx==0.6.1 onnxruntime
# ffmpeg with libass (for burned-in subtitles)
# Kalam font (Regular + Bold) from github.com/google/fonts (ofl/kalam) into ~/.fonts, then fc-cache -f
# Kokoro model files (kokoro-onnx model-files-v1.0 release) saved as:
#   /home/claude/tts/kokoro.onnx  and  /home/claude/tts/voices.bin
```

The code expects to live in `/home/claude/pv` (paths in `make.py`, `tts.py`, `package.py`). Copy this folder there, or change those paths.

## Make a video

```bash
python3 make.py X long info        # sentence timings
python3 make.py X long stills      # one still per sentence -> out/X_long/
python3 sheet.py out/X_long        # contact sheets to check
python3 make.py X short stills && python3 sheet.py out/X_short
./queue.sh X                       # render long + Short and package into final/
```

Outputs in `final/`: `Name.mp4`, `Name_subtitled.mp4`, `Name.en.srt`, `Name_Short_vertical.mp4`.

## Files

- `scripts_text.py` scripts (`X_LONG`, `X_SHORT_IDX`)
- `comp_x.py` animation per video, `make.py` registry (`VIDEOS`)
- `art.py` doodles, `cutil.py` layout helpers, `engine.py` drawing + logo/end card, `comp.py` beats, `timeline.py` timing
- `tts.py` narration (voice am_michael, speed 0.9), `render.py` rendering + music mix, `package.py` final files
- `batch2_meta.py` titles, descriptions, chapters and the `fit_tags()` helper for 480 to 499 character tags
- `logo.png` official logo, `brand.json` background colour taken from the logo

Videos so far: A Same 1,000 Prospects, B Cold Email Deliverability, C Choosing a Lead Gen Agency, D Cold Email Asks Too Much, E Proof of Fit, F First 14 Days, G SDR vs Outsourcing, H CAC vs LTV, I 5 Buyers: MSP, J What We Won't Promise.
