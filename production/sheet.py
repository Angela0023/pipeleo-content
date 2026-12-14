import sys, glob
from PIL import Image
d = sys.argv[1]; w, h = (640, 360) if 'long' in d else (270, 480); cols = 3 if 'long' in d else 6
fs = sorted(glob.glob(f'{d}/still_*.png'))
per = cols * 4
for k in range(0, len(fs), per):
    ims = [Image.open(f).resize((w, h)) for f in fs[k:k + per]]
    S = Image.new('RGB', (w * cols, h * 4), 'black')
    for i, im in enumerate(ims): S.paste(im, ((i % cols) * w, (i // cols) * h))
    S.save(f'{d}/sheet_{k // per}.png')
