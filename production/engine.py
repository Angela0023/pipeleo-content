"""Hand-drawn doodle animation engine (cairocffi) for the Pipeleo videos."""
import math, random, os
import numpy as np
import cairocffi as cairo

W, H = 1920, 1080
FPS = 30

PAL = dict(
    bg=(0x13, 0x21, 0x2F), chalk=(0xF3, 0xEF, 0xE6), amber=(0xF5, 0xB8, 0x41), teal=(0x4F, 0xC3, 0xB5),
    red=(0xEF, 0x6F, 0x5E), green=(0x7B, 0xD3, 0x89), muted=(0x8A, 0x9B, 0xB0), dim=(0x2A, 0x3C, 0x50),
    blue=(0x6C, 0xA8, 0xF0), brand=(0xE5, 0x50, 0x33),
)

try:
    import json as _j
    PAL["bg"] = tuple(_j.load(open("/home/claude/pv/brand.json"))["bg"])
    PAL["dim"] = (0x28, 0x2D, 0x35); PAL["muted"] = (0x8E, 0x96, 0xA3)
except Exception:
    pass

def col(c, a=1.0):
    if isinstance(c, str): c = PAL[c]
    return (c[0] / 255, c[1] / 255, c[2] / 255, a)

HAND = "Kalam"
TITLE = "Kalam"

def ease(x):  # smooth in-out
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)

def ease_out(x):
    x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3

def back_out(x):
    x = min(1.0, max(0.0, x)); c = 1.6; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

# ---------------- sketchy geometry ----------------
def resample(pts, step=5.0, closed=False):
    pts = np.asarray(pts, dtype=float)
    if closed: pts = np.vstack([pts, pts[:1]])
    seg = np.diff(pts, axis=0); L = np.hypot(seg[:, 0], seg[:, 1])
    cum = np.concatenate([[0], np.cumsum(L)])
    if cum[-1] < 1e-6: return pts
    n = max(2, int(cum[-1] / step) + 1)
    s = np.linspace(0, cum[-1], n)
    x = np.interp(s, cum, pts[:, 0]); y = np.interp(s, cum, pts[:, 1])
    return np.stack([x, y], 1)

def wobble(pts, seed, amp=1.6):
    rng = random.Random(seed)
    p = np.asarray(pts, float)
    if len(p) < 3: return p
    d = np.gradient(p, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1)
    n /= (np.hypot(n[:, 0], n[:, 1])[:, None] + 1e-9)
    s = np.arange(len(p), dtype=float)
    off = np.zeros(len(p))
    for k in range(3):
        f = rng.uniform(0.02, 0.09); ph = rng.uniform(0, 6.28)
        off += math.sin(0) + np.sin(s * f + ph) * amp / (k + 1)
    return p + n * off[:, None]

def circle_pts(cx, cy, r, a0=0.0, a1=2 * math.pi, n=None, rx=None, ry=None):
    rx = rx or r; ry = ry or r
    n = n or max(16, int(abs(a1 - a0) * max(rx, ry) / 5))
    a = np.linspace(a0, a1, n)
    return np.stack([cx + rx * np.cos(a), cy + ry * np.sin(a)], 1)

def rrect_pts(x, y, w, h, r=10):
    r = min(r, w / 2, h / 2)
    P = []
    for (cx, cy, a0) in ((x + w - r, y + r, -math.pi / 2), (x + w - r, y + h - r, 0), (x + r, y + h - r, math.pi / 2), (x + r, y + r, math.pi)):
        P.append(circle_pts(cx, cy, r, a0, a0 + math.pi / 2, n=8))
    P = np.vstack(P); return np.vstack([P, P[:1]])

def line_pts(*pts): return np.asarray(pts, float)

class Stroke:
    __slots__ = ("pts", "w", "c", "cum")
    def __init__(self, pts, w=5, c="chalk", seed=0, closed=False, amp=1.6, step=5.0):
        p = resample(pts, step, closed)
        p = wobble(p, seed, amp) if amp > 0 else p
        self.pts = p; self.w = w; self.c = c
        seg = np.diff(p, axis=0)
        self.cum = np.concatenate([[0], np.cumsum(np.hypot(seg[:, 0], seg[:, 1]))])

class Fill:
    __slots__ = ("pts", "c", "a")
    def __init__(self, pts, c, a=1.0): self.pts = np.asarray(pts, float); self.c = c; self.a = a

class Shape:
    """A drawing made of fills (fade in) and strokes (drawn on in order)."""
    def __init__(self): self.strokes = []; self.fills = []; self.texts = []; self._seed = random.randint(0, 10 ** 6)
    def s(self, pts, w=5, c="chalk", closed=False, amp=1.6):
        self._seed += 1; self.strokes.append(Stroke(pts, w, c, self._seed, closed, amp)); return self
    def f(self, pts, c, a=1.0): self.fills.append(Fill(pts, c, a)); return self
    def t(self, txt, x, y, size, c="chalk", font=HAND, bold=True, align="c"):
        self.texts.append((txt, x, y, size, c, font, bold, align)); return self
    def total(self): return sum(s.cum[-1] for s in self.strokes) or 1.0

def poly_path(ctx, pts):
    ctx.move_to(*pts[0])
    for x, y in pts[1:]: ctx.line_to(x, y)

def draw_shape(ctx, sh, p, alpha=1.0):
    """p in [0,1] draw-on progress."""
    if sh.fills:
        fa = ease((p - 0.35) / 0.5)
        for F in sh.fills:
            if fa <= 0: break
            ctx.set_source_rgba(*col(F.c, F.a * fa * alpha)); poly_path(ctx, F.pts); ctx.close_path(); ctx.fill()
    tot = sh.total(); L = p * tot
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for S in sh.strokes:
        if L <= 0: break
        n = S.cum[-1]
        ctx.set_source_rgba(*col(S.c, alpha)); ctx.set_line_width(S.w)
        if L >= n:
            poly_path(ctx, S.pts); ctx.stroke()
        else:
            k = int(np.searchsorted(S.cum, L)); k = max(1, k)
            poly_path(ctx, S.pts[:k]); ctx.stroke()
        L -= n
    if sh.texts:
        ta = ease((p - 0.5) / 0.4)
        for (txt, x, y, size, c, font, bold, align) in sh.texts:
            if ta > 0: text(ctx, txt, x, y, size, c, font, bold, align, alpha * ta)

def text_extent(ctx, txt, size, font=HAND, bold=True):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    e = ctx.text_extents(txt); return e[4], e[3]

def text(ctx, txt, x, y, size, c="chalk", font=HAND, bold=True, align="c", alpha=1.0, reveal=1.0):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    xb, yb, w, h, xa, ya = ctx.text_extents(txt)
    fx = x - (xa / 2 if align == "c" else (xa if align == "r" else 0))
    fy = y + size * 0.35
    if reveal < 1.0:
        ctx.save(); ctx.rectangle(fx - 10, y - size * 1.2, (xa + 20) * reveal, size * 2.4); ctx.clip()
    ctx.set_source_rgba(*col(c, alpha)); ctx.move_to(fx, fy); ctx.show_text(txt)
    if reveal < 1.0: ctx.restore()
    return xa

def wrap_lines(ctx, txt, size, maxw, font=HAND, bold=True):
    words = txt.split(); lines = []; cur = ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_extent(ctx, t, size, font, bold)[0] <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

# ---------------- elements ----------------
class El:
    """Timed element. draw(ctx, p, tl, alpha) where p = draw-on progress, tl = seconds since start."""
    def __init__(self, t0, fn, dur=0.8, t1=None, fade=0.35, z=0):
        self.t0 = t0; self.fn = fn; self.dur = dur; self.t1 = t1; self.fade = fade; self.z = z

def shape_el(t0, sh, x=0, y=0, sc=1.0, dur=0.8, t1=None, pop=False, move=None, bob=0, rot=0.0, z=0):
    """move: (dx, dy, mdur) slides in from offset."""
    def fn(ctx, p, tl, a):
        ctx.save()
        xx, yy = x, y
        if move:
            k = ease_out(tl / move[2]); xx += move[0] * (1 - k); yy += move[1] * (1 - k)
        if bob: yy += math.sin(tl * 2.2) * bob
        ctx.translate(xx, yy)
        s = sc * (0.6 + 0.4 * back_out(tl / 0.45)) if pop else sc
        ctx.scale(s, s)
        if rot: ctx.rotate(rot)
        draw_shape(ctx, sh, 1.0 if pop else p, a * (ease(tl / 0.25) if pop else 1.0))
        ctx.restore()
    return El(t0, fn, dur, t1, z=z)

def text_el(t0, txt, x, y, size=64, c="chalk", dur=None, t1=None, align="c", font=HAND, bold=True, z=1, underline=None):
    dur = dur if dur is not None else min(1.0, 0.25 + 0.03 * len(txt))
    def fn(ctx, p, tl, a):
        w = text(ctx, txt, x, y, size, c, font, bold, align, a, reveal=ease(p))
        if underline and p > 0.6:
            k = ease((p - 0.6) / 0.4)
            x0 = x - (w / 2 if align == "c" else (w if align == "r" else 0))
            ctx.set_source_rgba(*col(underline, a)); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(x0, y + size * 0.62); ctx.curve_to(x0 + w * 0.3 * k, y + size * 0.68, x0 + w * 0.7 * k, y + size * 0.56, x0 + w * k, y + size * 0.64); ctx.stroke()
    return El(t0, fn, dur, t1, z=z)

def para_el(t0, txt, x, y, size=46, maxw=700, c="chalk", align="c", t1=None, lh=1.25, z=1):
    holder = {}
    def fn(ctx, p, tl, a):
        if "lines" not in holder: holder["lines"] = wrap_lines(ctx, txt, size, maxw)
        lines = holder["lines"]; n = len(lines)
        for i, ln in enumerate(lines):
            k = ease(p * n - i)
            if k <= 0: break
            text(ctx, ln, x, y + i * size * lh, size, c, HAND, True, align, a, reveal=k)
    return El(t0, fn, 0.5 + 0.02 * len(txt), t1, z=z)

def fn_el(t0, f, dur=1.0, t1=None, z=0):
    return El(t0, f, dur, t1, z=z)

# ---------------- render ----------------
class Film:
    def __init__(self, tl, els, fmt="long", logo=None, title_lines=None, captions=None, endcard_t=None, end_t=None, bg=None):
        self.tl = tl; self.els = sorted(els, key=lambda e: e.z); self.fmt = fmt; self.logo = logo
        self.title_lines = title_lines; self.captions = captions or []; self.endcard_t = endcard_t; self.end_t = end_t
        self.bg = bg or PAL["bg"]
        if fmt == "long": self.size = (W, H)
        else: self.size = (1080, 1920)

    def scene_alpha(self, e, t):
        t1 = e.t1 if e.t1 is not None else self.tl.scene_end_of(e.t0)
        if t >= t1: return 0.0
        return ease((t1 - t) / e.fade)

    def draw_world(self, ctx, t):
        for e in self.els:
            if t < e.t0: continue
            a = self.scene_alpha(e, t)
            if a <= 0: continue
            tl = t - e.t0; p = min(1.0, tl / e.dur) if e.dur > 0 else 1.0
            e.fn(ctx, p, tl, a)

    def frame(self, t, surf=None):
        Wd, Hd = self.size
        surf = surf or cairo.ImageSurface(cairo.FORMAT_RGB24, Wd, Hd)
        ctx = cairo.Context(surf)
        ctx.set_source_rgb(*[c / 255 for c in self.bg]); ctx.paint()
        ctx.set_antialias(cairo.ANTIALIAS_GOOD)
        if self.fmt == "long":
            self.draw_world(ctx, t)
        else:
            ctx.save(); sc = 0.75; ctx.translate(540 - 960 * sc, 1000 - 540 * sc); ctx.scale(sc, sc)
            ctx.rectangle(960 - 540 / sc, -200, 1080 / sc, 1480); ctx.clip()
            self.draw_world(ctx, t); ctx.restore()
            self.draw_vertical_chrome(ctx, t)
        self.draw_logo(ctx, t)
        return surf

    # vertical: title at top, big captions under the scene band
    def draw_vertical_chrome(self, ctx, t):
        ea = 1.0
        if self.endcard_t and t > self.endcard_t: ea = 1 - ease((t - self.endcard_t) / 0.5)
        if self.title_lines and ea > 0:
            y = 330 - (len(self.title_lines) - 1) * 50
            for i, ln in enumerate(self.title_lines):
                text(ctx, ln, 540, y + i * 100, 84, "amber" if i == len(self.title_lines) - 1 else "chalk", TITLE, True, "c", ea)
        for (a, b, txt) in self.captions:
            if a <= t < b:
                fa = min(ease((t - a) / 0.08), ease((b - t) / 0.08))
                lines = wrap_lines(ctx, txt, 72, 940)
                y0 = 1440 - (len(lines) - 1) * 45
                for i, ln in enumerate(lines):
                    ctx.select_font_face(HAND, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(72)
                    xa = ctx.text_extents(ln)[4]; fx = 540 - xa / 2; fy = y0 + i * 92 + 25
                    ctx.move_to(fx, fy); ctx.text_path(ln)
                    ctx.set_source_rgba(0.04, 0.07, 0.1, 0.9 * fa); ctx.set_line_width(14); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
                    ctx.set_source_rgba(*col("chalk", fa)); ctx.fill()
                break

    def draw_logo(self, ctx, t):
        Wd, Hd = self.size
        small_w = 0.07 * Wd if self.fmt == "long" else 0.12 * Wd
        x0, y0 = 0.03 * Wd, 0.03 * Wd
        k = 0.0
        if self.endcard_t is not None and t > self.endcard_t: k = ease((t - self.endcard_t - 0.4) / 1.4)
        big_w = (0.20 if self.fmt == "long" else 0.42) * Wd
        cx_end, cy_end = Wd / 2, Hd * (0.40 if self.fmt == "long" else 0.40)
        w = small_w + (big_w - small_w) * k
        cx = (x0 + small_w / 2) * (1 - k) + cx_end * k
        cy = (y0 + small_w / 2 * self.logo_aspect()) * (1 - k) + cy_end * k
        alpha = 0.88 + 0.12 * k
        if self.logo is not None:
            img = self.logo; iw, ih = img.get_width(), img.get_height()
            s = w / iw
            ctx.save(); ctx.translate(cx - w / 2, cy - ih * s / 2); ctx.scale(s, s)
            ctx.set_source_surface(img, 0, 0); ctx.get_source().set_filter(cairo.FILTER_GOOD); ctx.paint_with_alpha(alpha); ctx.restore()
        else:  # placeholder until the real logo file arrives
            text(ctx, "PIPELEO", cx, cy, w * 0.22, "chalk", "Montserrat", True, "c", alpha)
        if k > 0:
            ka = ease((t - self.endcard_t - 1.4) / 0.8)
            fs = 1.0 if self.fmt == "long" else 1.15
            yy = cy + w * self.logo_aspect() / 2 + 90 * fs
            text(ctx, "PIPELEO.COM", Wd / 2, yy, 70 * fs, "brand", "Montserrat", True, "c", ka)
            kb = ease((t - self.endcard_t - 2.4) / 0.8)
            if self.fmt == "long":
                text(ctx, "We find your buyers. You take the warm calls.", Wd / 2, yy + 100, 54, "chalk", HAND, True, "c", kb)
            else:
                text(ctx, "We find your buyers.", Wd / 2, yy + 120, 62, "chalk", HAND, True, "c", kb)
                text(ctx, "You take the warm calls.", Wd / 2, yy + 200, 62, "chalk", HAND, True, "c", kb)

    def logo_aspect(self):
        if self.logo is None: return 0.3
        return self.logo.get_height() / self.logo.get_width()
