"""Shared helpers for beat compositions."""
import art as A

def head(c, t, colr="amber", size=70, delay=0.0, y=130):
    c.text(t, 960, y, size, colr, delay=delay, underline=colr)

def checks(c, items, x=560, y0=320, step=120, size=48, colr="green", spread=None, start=0.2, align="l"):
    """Check-marked lines appearing one after another across the beat."""
    n = len(items); spread = spread if spread is not None else max(0.4, (c.d - 0.8) / max(1, n))
    for k, t in enumerate(items):
        dl = start + k * spread
        c.shape(A.check(40, colr), x, y0 + k * step, 1.0, delay=dl, dur=0.3)
        c.text(t, x + 50, y0 + k * step, size, "chalk", delay=dl + 0.1, align="l")

def badges(c, items, x=1300, y0=360, step=120, colr="teal", w=None, size=34, start=0.3, spread=None, tc="bg"):
    n = len(items); spread = spread if spread is not None else max(0.3, (c.d - 0.8) / max(1, n))
    for k, t in enumerate(items):
        c.shape(A.badge(t, w=w, c=colr, fill=colr, size=size, tc=tc), x, y0 + k * step, 1.0, delay=start + k * spread, pop=True)

def row(c, shapes, labels, y=540, x0=420, step=360, ly=None, start=0.4, spread=None, sc=None, lc="chalk", lsize=38):
    n = len(shapes); spread = spread if spread is not None else max(0.3, (c.d - 0.8) / max(1, n))
    ly = ly if ly is not None else y + 200
    for k, sh in enumerate(shapes):
        x = x0 + k * step
        c.shape(sh, x, y, (sc[k] if sc else 1.0), delay=start + k * spread)
        if labels and labels[k]: c.text(labels[k], x, ly, lsize, lc, delay=start + k * spread + 0.3)
