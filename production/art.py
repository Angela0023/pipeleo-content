"""Doodle library: each function returns a Shape centred on (0,0)."""
import math
import numpy as np
from engine import Shape, circle_pts, rrect_pts, line_pts

def person(c="teal", face=True, mood="smile", laptop=False):
    s = Shape()
    body = np.array([[-48, 150], [-40, 60], [-20, 40], [20, 40], [40, 60], [48, 150]])
    s.f(body, c, 0.9).s(body, 5, "chalk")
    s.f(circle_pts(0, 0, 34), "chalk", 0.95).s(circle_pts(0, 0, 34), 5, "chalk", closed=True)
    if face:
        s.s(line_pts([-12, -4], [-11, 2]), 6, "bg", amp=0).s(line_pts([12, -4], [13, 2]), 6, "bg", amp=0)
        if mood == "smile": s.s(circle_pts(0, 6, 13, 0.4, math.pi - 0.4), 4, "bg", amp=0)
        elif mood == "sad": s.s(circle_pts(0, 24, 12, math.pi + 0.5, 2 * math.pi - 0.5), 4, "bg", amp=0)
        else: s.s(line_pts([-9, 16], [9, 16]), 4, "bg", amp=0)
    if laptop:
        s.f(np.array([[-60, 95], [60, 95], [70, 130], [-70, 130]]), "muted", 1).s(np.array([[-60, 95], [60, 95], [70, 130], [-70, 130], [-60, 95]]), 4)
    return s

def crowd(n=3, colors=("teal", "amber", "blue", "red", "green"), gap=110, mood="smile"):
    s = Shape()
    for i in range(n):
        p = person(colors[i % len(colors)], mood=mood); dx = (i - (n - 1) / 2) * gap
        for F in p.fills: s.f(F.pts + [dx, 0], F.c, F.a)
        for S in p.strokes: s.s(S.pts + [dx, 0], S.w, S.c, amp=0)
    return s

def envelope(w=140, h=92, c="chalk", fill="dim"):
    s = Shape(); x, y = -w / 2, -h / 2
    box = rrect_pts(x, y, w, h, 8)
    s.f(box, fill, 1).s(box, 5, c, closed=False)
    s.s(line_pts([x + 6, y + 8], [0, y + h * 0.6], [x + w - 6, y + 8]), 5, c)
    return s

def inbox(w=360, h=250, label="INBOX", c="chalk"):
    s = Shape(); x, y = -w / 2, -h / 2
    s.f(rrect_pts(x, y, w, h, 18), "dim", 1).s(rrect_pts(x, y, w, h, 18), 6, c)
    s.s(line_pts([x, y + h * 0.55], [x + w * 0.3, y + h * 0.55], [x + w * 0.36, y + h * 0.72], [x + w * 0.64, y + h * 0.72], [x + w * 0.7, y + h * 0.55], [x + w, y + h * 0.55]), 5, c)
    if label: s.t(label, 0, y - 34, 40, "muted")
    return s

def listdoc(rows=7, w=230, h=300, c="chalk", names=True):
    s = Shape(); x, y = -w / 2, -h / 2
    s.f(rrect_pts(x, y, w, h, 10), "chalk", 0.08).s(rrect_pts(x, y, w, h, 10), 5, c)
    for i in range(rows):
        yy = y + 40 + i * (h - 60) / max(1, rows - 1)
        s.s(line_pts([x + 24, yy], [x + 44, yy]), 6, "amber")
        s.s(line_pts([x + 60, yy], [x + w - 30 - (i * 23) % 50, yy]), 4, c)
    return s

def database(w=200, h=230, c="chalk"):
    s = Shape(); rx = w / 2; ry = 26
    s.f(np.vstack([circle_pts(0, -h / 2, rx, math.pi, 2 * math.pi, ry=ry), circle_pts(0, h / 2, rx, 0, math.pi, ry=ry)]), "dim", 1)
    s.s(circle_pts(0, -h / 2, rx, 0, 2 * math.pi, ry=ry), 5, c)
    s.s(circle_pts(0, -h / 6, rx, 0, math.pi, ry=ry), 4, "muted").s(circle_pts(0, h / 6, rx, 0, math.pi, ry=ry), 4, "muted")
    s.s(line_pts([-rx, -h / 2], [-rx, h / 2]), 5, c).s(line_pts([rx, -h / 2], [rx, h / 2]), 5, c)
    s.s(circle_pts(0, h / 2, rx, 0, math.pi, ry=ry), 5, c)
    return s

def magnifier(r=60, c="chalk"):
    s = Shape()
    s.f(circle_pts(0, 0, r), "teal", 0.18).s(circle_pts(0, 0, r), 7, c, closed=True)
    s.s(line_pts([r * 0.72, r * 0.72], [r * 1.75, r * 1.75]), 14, "amber")
    s.s(circle_pts(0, 0, r * 0.65, math.pi * 1.1, math.pi * 1.5), 5, "chalk")
    return s

def check(sz=80, c="green"):
    return Shape().s(line_pts([-sz * 0.5, 0], [-sz * 0.12, sz * 0.38], [sz * 0.55, -sz * 0.45]), 12, c)

def cross(sz=70, c="red"):
    return Shape().s(line_pts([-sz / 2, -sz / 2], [sz / 2, sz / 2]), 12, c).s(line_pts([sz / 2, -sz / 2], [-sz / 2, sz / 2]), 12, c)

def shield(sz=120, c="chalk", fill="teal", mark=True):
    s = Shape(); w = sz; h = sz * 1.2
    P = np.array([[0, -h / 2], [w / 2, -h / 2 + 22], [w / 2 - 4, 0], [w * 0.28, h * 0.33], [0, h / 2], [-w * 0.28, h * 0.33], [-w / 2 + 4, 0], [-w / 2, -h / 2 + 22], [0, -h / 2]])
    s.f(P, fill, 0.85).s(P, 6, c)
    if mark: s.s(line_pts([-w * 0.2, 0], [-w * 0.04, h * 0.15], [w * 0.22, -h * 0.15]), 9, "chalk")
    return s

def server(w=150, h=190, c="chalk"):
    s = Shape(); x, y = -w / 2, -h / 2
    for i in range(3):
        yy = y + i * h / 3
        s.f(rrect_pts(x, yy + 4, w, h / 3 - 8, 8), "dim", 1).s(rrect_pts(x, yy + 4, w, h / 3 - 8, 8), 5, c)
        s.f(circle_pts(x + 24, yy + h / 6, 7), "green", 1)
        s.s(line_pts([x + 50, yy + h / 6], [x + w - 20, yy + h / 6]), 4, "muted")
    return s

def doc(w=170, h=220, c="chalk", lines=5, title=None):
    s = Shape(); x, y = -w / 2, -h / 2
    P = np.array([[x, y], [x + w - 40, y], [x + w, y + 40], [x + w, y + h], [x, y + h], [x, y]])
    s.f(P, "chalk", 0.08).s(P, 5, c).s(line_pts([x + w - 40, y], [x + w - 40, y + 40], [x + w, y + 40]), 4, c)
    for i in range(lines):
        yy = y + 70 + i * (h - 100) / max(1, lines - 1)
        s.s(line_pts([x + 22, yy], [x + w - 26 - (i * 17) % 40, yy]), 4, "muted")
    if title: s.t(title, 0, y + 40, 30, "amber")
    return s

def pen(c="amber"):
    s = Shape()
    P = np.array([[-70, 40], [40, -70], [62, -48], [-48, 62], [-78, 70], [-70, 40]])
    s.f(P, c, 0.9).s(P, 5, "chalk")
    return s

def signature(w=220, c="chalk"):
    x = np.linspace(-w / 2, w / 2, 60)
    y = 16 * np.sin(x / 14) * np.exp(-((x + 20) / 120) ** 2) - 6 * np.cos(x / 9)
    return Shape().s(np.stack([x, y], 1), 5, c)

def calendar(days=21, done=0, w=330, h=300, c="chalk", cols=7):
    s = Shape(); x, y = -w / 2, -h / 2
    s.f(rrect_pts(x, y, w, h, 14), "dim", 1).s(rrect_pts(x, y, w, h, 14), 5, c)
    s.f(rrect_pts(x, y, w, 54, 14), "red", 0.9)
    rows = math.ceil(days / cols); cw = (w - 30) / cols; ch = (h - 80) / rows
    for d in range(days):
        cx = x + 15 + (d % cols + 0.5) * cw; cy = y + 66 + (d // cols + 0.5) * ch
        s.s(circle_pts(cx, cy, 6), 4, "muted", closed=True, amp=0)
    return s, [(x + 15 + (d % cols + 0.5) * cw, y + 66 + (d // cols + 0.5) * ch) for d in range(days)]

def gauge(r=150, c="chalk"):
    s = Shape()
    s.s(circle_pts(0, 0, r, math.pi, 2 * math.pi), 8, c)
    for k, cc in ((0, "green"), (1, "amber"), (2, "red")):
        a0 = math.pi + k * math.pi / 3; s.s(circle_pts(0, 0, r - 22, a0 + 0.05, a0 + math.pi / 3 - 0.05), 14, cc, amp=0.6)
    s.f(circle_pts(0, 0, 12), "chalk", 1)
    return s

def browser(w=320, h=230, c="chalk", url="company.com"):
    s = Shape(); x, y = -w / 2, -h / 2
    s.f(rrect_pts(x, y, w, h, 14), "dim", 1).s(rrect_pts(x, y, w, h, 14), 5, c)
    s.s(line_pts([x, y + 44], [x + w, y + 44]), 4, c)
    for i, cc in enumerate(("red", "amber", "green")): s.f(circle_pts(x + 24 + i * 22, y + 22, 7), cc, 1)
    s.s(rrect_pts(x + 30, y + 70, w * 0.45, h * 0.42, 6), 4, "muted")
    for i in range(3): s.s(line_pts([x + w * 0.58, y + 84 + i * 30], [x + w - 26, y + 84 + i * 30]), 4, "muted")
    if url: s.t(url, x + 110, y + 22, 22, "muted", align="l", bold=False)
    return s

def book(w=200, h=240, c="chalk", label="DIRECTORY"):
    s = Shape(); x, y = -w / 2, -h / 2
    s.f(rrect_pts(x, y, w, h, 8), "blue", 0.8).s(rrect_pts(x, y, w, h, 8), 5, c)
    s.s(line_pts([x + 26, y], [x + 26, y + h]), 4, c)
    s.t(label, 12, -10, 26, "chalk")
    return s

def mappin(sz=70, c="red"):
    s = Shape(); r = sz * 0.5
    P = np.vstack([circle_pts(0, -sz * 0.4, r, math.pi * 0.8, math.pi * 2.2), [[0, sz * 0.6]]])
    s.f(P, c, 1).s(np.vstack([P, P[:1]]), 5, "chalk").f(circle_pts(0, -sz * 0.4, r * 0.38), "chalk", 1)
    return s

def mapsheet(w=330, h=240, c="chalk"):
    s = Shape(); x, y = -w / 2, -h / 2
    P = np.array([[x, y + 20], [x + w / 3, y], [x + 2 * w / 3, y + 20], [x + w, y], [x + w, y + h - 20], [x + 2 * w / 3, y + h], [x + w / 3, y + h - 20], [x, y + h], [x, y + 20]])
    s.f(P, "green", 0.25).s(P, 5, c).s(line_pts([x + w / 3, y], [x + w / 3, y + h - 20]), 3, "muted").s(line_pts([x + 2 * w / 3, y + 20], [x + 2 * w / 3, y + h]), 3, "muted")
    s.s(line_pts([x + 20, y + h * 0.7], [x + w * 0.4, y + h * 0.45], [x + w * 0.7, y + h * 0.6], [x + w - 20, y + h * 0.3]), 6, "amber")
    return s

def chain(c="teal"):
    s = Shape()
    s.s(rrect_pts(-70, -24, 80, 48, 24), 9, c).s(rrect_pts(-10, -24, 80, 48, 24), 9, "chalk")
    return s

def bubble(w=300, h=140, c="chalk", fill="dim", tail="l"):
    s = Shape(); x, y = -w / 2, -h / 2
    P = rrect_pts(x, y, w, h, 30)
    s.f(P, fill, 1).s(P, 5, c)
    tx = x + 50 if tail == "l" else x + w - 50
    s.f(np.array([[tx - 18, y + h - 3], [tx + (-30 if tail == "l" else 30), y + h + 40], [tx + 18, y + h - 3]]), fill, 1)
    s.s(line_pts([tx - 18, y + h], [tx + (-30 if tail == "l" else 30), y + h + 40], [tx + 18, y + h]), 5, c)
    return s

def fish(c="amber", sz=1.0):
    s = Shape()
    P = np.vstack([circle_pts(0, 0, 50 * sz, 0.4, 2 * math.pi - 0.4, ry=30 * sz)])
    T = np.array([[-44 * sz, -14 * sz], [-80 * sz, -32 * sz], [-80 * sz, 32 * sz], [-44 * sz, 14 * sz]])
    s.f(P, c, 0.95).f(T, c, 0.95).s(np.vstack([P, P[:1]]), 4, "chalk").s(T, 4, "chalk")
    s.f(circle_pts(24 * sz, -6 * sz, 5 * sz), "bg", 1)
    return s

def pond(rx=330, ry=110, c="blue"):
    s = Shape(); P = circle_pts(0, 0, rx, ry=ry)
    s.f(P, c, 0.35).s(P, 6, "chalk", closed=True)
    for dx in (-140, 60, 180): s.s(circle_pts(dx, 10, 40, math.pi * 1.15, math.pi * 1.85, ry=12), 4, "chalk")
    return s

def rod(c="chalk"):
    s = Shape()
    s.s(line_pts([0, 0], [150, -190]), 7, "amber").s(line_pts([150, -190], [190, 70]), 2, c, amp=0.5)
    return s

def arrow(x0, y0, x1, y1, c="amber", w=7, bend=0.25):
    s = Shape(); mx, my = (x0 + x1) / 2, (y0 + y1) / 2; dx, dy = x1 - x0, y1 - y0
    cx, cy = mx - dy * bend, my + dx * bend
    tt = np.linspace(0, 1, 40)[:, None]
    P = (1 - tt) ** 2 * np.array([x0, y0]) + 2 * (1 - tt) * tt * np.array([cx, cy]) + tt ** 2 * np.array([x1, y1])
    s.s(P, w, c)
    d = P[-1] - P[-4]; a = math.atan2(d[1], d[0]); L = 26
    s.s(line_pts([x1 - L * math.cos(a - 0.5), y1 - L * math.sin(a - 0.5)], [x1, y1], [x1 - L * math.cos(a + 0.5), y1 - L * math.sin(a + 0.5)]), w, c)
    return s

def clock(r=70, c="chalk"):
    s = Shape(); s.f(circle_pts(0, 0, r), "dim", 1).s(circle_pts(0, 0, r), 6, c, closed=True)
    s.s(line_pts([0, 0], [0, -r * 0.6]), 6, c).s(line_pts([0, 0], [r * 0.45, 0]), 6, "amber")
    return s

def warning(sz=140, c="amber"):
    s = Shape(); h = sz * 0.87
    P = np.array([[0, -h / 2], [sz / 2, h / 2], [-sz / 2, h / 2], [0, -h / 2]])
    s.f(P, c, 0.9).s(P, 6, "chalk").s(line_pts([0, -h * 0.18], [0, h * 0.18]), 10, "bg", amp=0).f(circle_pts(0, h * 0.33, 7), "bg", 1)
    return s

def flame(sz=1.0, c="amber"):
    s = Shape()
    t = np.linspace(0, 2 * math.pi, 60)
    x = 40 * sz * np.sin(t) * (1 - 0.3 * np.cos(t)); y = -55 * sz * np.cos(t) * 1.0 - 20 * sz * (np.cos(t) > 0) * np.cos(t)
    P = np.stack([x, y + 10 * sz], 1)
    s.f(P, c, 0.9).s(np.vstack([P, P[:1]]), 5, "chalk")
    s.f(np.stack([x * 0.45, y * 0.5 + 25 * sz], 1), "red", 0.9)
    return s

def trash(c="chalk"):
    s = Shape()
    P = np.array([[-60, -50], [60, -50], [48, 90], [-48, 90], [-60, -50]])
    s.f(P, "red", 0.35).s(P, 6, c).s(line_pts([-75, -60], [75, -60]), 7, c).s(line_pts([-20, -75], [20, -75]), 7, c)
    for dx in (-25, 0, 25): s.s(line_pts([dx, -25], [dx * 0.8, 65]), 4, c)
    return s

def badge(txt, w=None, h=64, c="amber", fill="amber", tc="bg", size=36):
    s = Shape(); w = w or (len(txt) * size * 0.62 + 50)
    P = rrect_pts(-w / 2, -h / 2, w, h, h / 2)
    s.f(P, fill, 1).s(P, 4, c).t(txt, 0, -2, size, tc)
    return s

def building(w=170, h=230, c="chalk", fill="blue"):
    s = Shape(); x, y = -w / 2, -h / 2
    s.f(rrect_pts(x, y, w, h, 6), fill, 0.6).s(rrect_pts(x, y, w, h, 6), 5, c)
    for r in range(4):
        for k in range(3):
            xx = x + 22 + k * (w - 44) / 2.4; yy = y + 26 + r * (h - 70) / 4
            s.s(rrect_pts(xx, yy, 28, 26, 3), 3, "chalk", amp=0.4)
    s.s(rrect_pts(-20, y + h - 50, 40, 50, 4), 4, c)
    return s

def factory(w=300, h=200, c="chalk"):
    s = Shape(); x, y = -w / 2, -h / 2
    P = np.array([[x, y + h], [x, y + 60], [x + w * 0.25, y + 20], [x + w * 0.25, y + 60], [x + w * 0.5, y + 20], [x + w * 0.5, y + 60], [x + w * 0.75, y + 20], [x + w * 0.75, y + 60], [x + w, y + 60], [x + w, y + h], [x, y + h]])
    s.f(P, "amber", 0.45).s(P, 5, c)
    s.f(rrect_pts(x + w - 60, y - 60, 34, 120, 4), "muted", 1).s(rrect_pts(x + w - 60, y - 60, 34, 120, 4), 4, c)
    for k in range(4): s.s(rrect_pts(x + 24 + k * 66, y + 110, 40, 40, 4), 4, c, amp=0.5)
    return s

def chart_up(w=300, h=180, c="chalk"):
    s = Shape(); x, y = -w / 2, -h / 2
    s.s(line_pts([x, y], [x, y + h], [x + w, y + h]), 5, c)
    s.s(line_pts([x + 10, y + h - 20], [x + w * 0.3, y + h * 0.65], [x + w * 0.55, y + h * 0.55], [x + w * 0.8, y + h * 0.3], [x + w - 10, y + 15]), 7, "green")
    return s

def qmark(sz=160, c="amber"):
    return Shape().t("?", 0, 0, sz, c)

def tray_spam(w=280, h=190):
    s = inbox(w, h, label=None, c="red")
    s.t("SPAM", 0, -h / 2 - 34, 44, "red")
    return s

def thermometer(h=260, c="chalk"):
    s = Shape()
    s.s(rrect_pts(-22, -h / 2, 44, h - 40, 22), 6, c).s(circle_pts(0, h / 2 - 30, 38), 6, c, closed=True)
    s.f(circle_pts(0, h / 2 - 30, 30), "red", 1)
    return s

def say(txt, size=36, fill="dim", tc="chalk", tail="l", h=None):
    w = len(txt) * size * 0.52 + 70; h = h or size * 2.6
    s = bubble(w, h, fill=fill, tail=tail); s.t(txt, 0, -2, size, tc)
    return s

def hill(w=260, h=150, c="chalk", fill="dim"):
    s = Shape()
    P = np.array([[-w / 2, h / 2], [-w * 0.2, -h / 2 + 10], [0, -h / 2], [w * 0.2, -h / 2 + 12], [w / 2, h / 2]])
    s.f(P, fill, 1).s(P, 5, c)
    return s

def coin(r=40, c="amber"):
    s = Shape(); s.f(circle_pts(0, 0, r), c, 0.95).s(circle_pts(0, 0, r), 4, "chalk", closed=True).t("$", 0, 2, r * 1.1, "bg")
    return s

def scale(c="chalk"):
    s = Shape()
    s.s(line_pts([0, -120], [0, 120]), 7, c).s(line_pts([-90, 120], [90, 120]), 7, c)
    s.s(line_pts([-170, -110], [170, -110]), 7, c)
    for x in (-170, 170):
        s.s(line_pts([x, -110], [x - 45, -20]), 3, c).s(line_pts([x, -110], [x + 45, -20]), 3, c)
        s.s(circle_pts(x, -20, 55, 0, math.pi, ry=22), 6, c)
    s.f(circle_pts(0, -120, 12), "amber", 1)
    return s

def jobpost(title="HIRING", c="chalk"):
    s = doc(210, 250, c=c, lines=4, title=title)
    return s

def workspace(w=420, h=280):
    s = browser(w, h, url="your workspace")
    return s

def cal(days=14, done=0, w=330, h=250, c="chalk", cols=7, fill="green"):
    s, pts = calendar(days, 0, w, h, c, cols)
    for (cx, cy) in pts[:done]:
        s.f(circle_pts(cx, cy, 11), fill, 1)
    return s
