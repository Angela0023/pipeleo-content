"""Beat registry: each sentence (by long-script index) gets a function that adds elements."""
import math
from engine import El, shape_el, text_el, para_el, fn_el
from timeline import TL

class Beats:
    def __init__(self): self.reg = {}
    def __call__(self, i, clear=False):
        def deco(f): self.reg[i] = (f, clear); return f
        return deco

class Ctx:
    def __init__(self, E, a, b, tl):
        self.E = E; self.a = a; self.b = b; self.d = b - a; self.tl = tl
    def at(self, frac): return self.a + frac * self.d
    def add(self, el): self.E.append(el); return el
    def shape(self, sh, x, y, sc=1.0, delay=0.0, dur=0.8, **kw):
        return self.add(shape_el(self.a + delay, sh, x, y, sc, dur, **kw))
    def text(self, txt, x, y, size=64, c="chalk", delay=0.0, **kw):
        return self.add(text_el(self.a + delay, txt, x, y, size, c, **kw))
    def para(self, txt, x, y, size=46, maxw=700, c="chalk", delay=0.0, **kw):
        return self.add(para_el(self.a + delay, txt, x, y, size, maxw, c, **kw))
    def fn(self, f, delay=0.0, dur=1.0, **kw):
        return self.add(fn_el(self.a + delay, f, dur, **kw))
    def fly(self, sh, p0, p1, delay=0.0, dur=1.0, sc=1.0, arc=-120, vanish=True, z=2):
        """Shape travels p0->p1 along an arc; vanishes on arrival if vanish."""
        from engine import draw_shape, ease, ease_out
        def f(ctx, p, tl, a):
            k = min(1.0, tl / dur); e = ease(k)
            x = p0[0] + (p1[0] - p0[0]) * e; y = p0[1] + (p1[1] - p0[1]) * e + arc * 4 * e * (1 - e)
            al = a * min(1.0, tl / 0.15)
            if vanish: al *= 1 - ease((k - 0.85) / 0.15)
            if al <= 0: return
            ctx.save(); ctx.translate(x, y); s = sc * (1 - 0.25 * e if vanish else 1); ctx.scale(s, s); ctx.rotate(0.25 * math.sin(k * 3.1)); draw_shape(ctx, sh, 1.0, al); ctx.restore()
        t1 = self.a + delay + dur + 0.02 if vanish else None
        el = fn_el(self.a + delay, f, 0.01, t1=t1, z=z)
        if vanish: el.fade = 0.01
        return self.add(el)

def build(long_scenes, beats, idx_list=None, scene_gap=1.0, tail=7.0):
    """idx_list: long-script sentence indices to include (short). Groups consecutive same-scene runs."""
    flat = []
    for si, (name, ss) in enumerate(long_scenes):
        for s in ss: flat.append((si, s))
    if idx_list is None: idx_list = list(range(len(flat)))
    groups = []
    for i in idx_list:
        si = flat[i][0]
        if groups and groups[-1][0] == si and groups[-1][1][-1] == i - 1: groups[-1][1].append(i)
        else: groups.append((si, [i]))
    # endcard: merge final group if it's the long 'close' outro lines
    scenes = [(f"g{k}", [flat[i][1] for i in ids]) for k, (si, ids) in enumerate(groups)]
    tl = TL(scenes, scene_gap=scene_gap, tail=tail)
    E = []; k = 0
    order = [i for _, ids in groups for i in ids]
    for n, i in enumerate(order):
        _, _, _, a, b = tl.sent[n]
        f, clear = beats.reg.get(i, (None, False))
        if clear:
            send = tl.scene_end_of(a)
            for e in E:
                if e.t1 is None and tl.scene_end_of(e.t0) == send and e.t0 < a: e.t1 = a + 0.05
        if f: f(Ctx(E, a, b, tl))
    return tl, E, order
