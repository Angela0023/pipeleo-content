import math, random
import numpy as np
import art as A
from engine import draw_shape, text, ease, col, Shape, line_pts, circle_pts
from comp import Beats

B = Beats()
TITLE_V = ["Why Your Best Prospect", "Ignores Your Cold Email"]

# ---------- hook ----------
@B(0)
def _(c):
    c.shape(A.person("amber", laptop=True), 560, 470, 1.0, pop=True)
    c.shape(A.person("teal"), 1300, 440, 1.25, delay=0.6, pop=True)
    c.text("YOUR BEST PROSPECT", 1300, 760, 44, "teal", delay=1.0)
    c.fly(A.envelope(), (640, 520), (1240, 470), delay=1.6, dur=1.4, sc=0.7)
    c.fly(A.envelope(), (640, 520), (1240, 470), delay=3.2, dur=1.4, sc=0.7)

@B(1)
def _(c):
    c.shape(A.person("red", laptop=True), 420, 250, 0.7, pop=True)
    c.shape(A.person("blue", laptop=True), 420, 760, 0.7, delay=1.2, pop=True)
    for k in range(4):
        c.fly(A.envelope(), (470, 300), (1240, 470), delay=0.4 + k * 0.7, dur=1.2, sc=0.55, arc=-60)
        c.fly(A.envelope(), (470, 800), (1240, 470), delay=1.5 + k * 0.6, dur=1.2, sc=0.55, arc=80)

@B(2)
def _(c):
    c.text("SAME LIST", 960, 120, 84, "amber", delay=c.d * 0.45, underline="amber")
    for i, (x, y, s) in enumerate(((640, 620, 0.32), (520, 330, 0.24), (520, 840, 0.24))):
        c.shape(A.listdoc(), x + 60, y - 120 if i == 0 else y - 40, s, delay=c.d * 0.5 + i * 0.25, pop=True)

# ---------- lists ----------
@B(3, clear=True)
def _(c):
    c.text("HOW MOST LISTS ARE BUILT", 960, 140, 70, "amber", underline="amber")

@B(4)
def _(c):
    c.shape(A.database(), 520, 560, 1.0)
    for i, lab in enumerate(("INDUSTRY", "COMPANY SIZE", "JOB TITLE")):
        c.shape(A.badge(lab, w=300, c="teal", fill="teal"), 960, 420 + i * 120, 1.0, delay=1.4 + i * 1.0, pop=True)
    c.shape(A.arrow(1140, 540, 1300, 540, "amber", bend=0.0), 0, 0, 1.0, delay=c.d * 0.82)
    c.shape(A.listdoc(), 1440, 560, 0.85, delay=c.d * 0.88)

@B(5)
def _(c):
    c.shape(A.clock(55), 1560, 300, 1.0, pop=True)
    c.text("5 MINUTES", 1560, 390, 40, "chalk", delay=0.3)
    c.shape(A.check(60), 1440, 790, 1.0, delay=c.d * 0.6)

@B(6, clear=True)
def _(c):
    c.shape(A.database(), 960, 580, 1.0)
    c.text("WHO ELSE HAS ACCESS?", 960, 150, 72, "amber", delay=c.d * 0.3, underline="amber")

@B(7)
def _(c):
    third = c.d / 3
    c.shape(A.crowd(2, ("red", "blue")), 480, 450, 0.9, pop=True)
    c.text("COMPETITORS", 480, 690, 42, "red", delay=0.3)
    c.shape(A.crowd(2, ("green", "amber")), 1440, 450, 0.9, delay=third, pop=True)
    c.text("AGENCIES", 1440, 690, 42, "green", delay=third + 0.3)
    c.shape(A.crowd(5, gap=80), 960, 860, 0.55, delay=2 * third, pop=True)
    c.text("THOUSANDS OF SALES TEAMS", 960, 1015, 40, "blue", delay=2 * third + 0.3)

@B(8, clear=True)
def _(c):
    c.shape(A.person("teal"), 960, 470, 1.3, pop=True)
    c.text("ON HUNDREDS OF LISTS", 960, 130, 72, "amber", delay=0.6, underline="amber")
    rng = random.Random(4)
    for k in range(14):
        ang = k / 14 * 2 * math.pi + 0.2
        x = 960 + 480 * math.cos(ang); y = 560 + 300 * math.sin(ang)
        c.shape(A.listdoc(), x, y, 0.26, delay=0.8 + k * (c.d - 1.2) / 14, pop=True, rot=rng.uniform(-0.3, 0.3))

# ---------- inbox ----------
@B(9, clear=True)
def _(c):
    c.shape(A.inbox(), 960, 600, 1.3, dur=1.0)

@B(10)
def _(c):
    n = int(c.d / 0.28)
    rng = random.Random(9)
    for k in range(n):
        sx = rng.choice([300, 1620]); sy = rng.uniform(120, 300)
        c.fly(A.envelope(), (sx, sy), (960 + rng.uniform(-80, 80), 640), delay=k * 0.28, dur=1.0, sc=0.5, arc=-80)
    c.text("EVERY WEEK", 960, 870, 50, "amber", delay=0.8)

@B(11)
def _(c):
    q = [("Quick question...", 560, 300), ("Saw your company is growing!", 1300, 250), ("Do you have 15 minutes?", 1330, 840)]
    for i, (t, x, y) in enumerate(q):
        c.shape(A.say(t, 36, tail="l" if x < 960 else "r"), x, y, 1.0, delay=i * c.d / 3, pop=True)

@B(12, clear=True)
def _(c):
    c.shape(A.person("teal", mood="flat"), 640, 480, 1.3, pop=True)
    rng = random.Random(2)
    for k in range(16):
        c.shape(A.envelope(), 1230 + rng.uniform(-150, 150), 700 - k * 22 + rng.uniform(-8, 8), 0.6, delay=0.2 + k * 0.08, pop=True, rot=rng.uniform(-0.25, 0.25))
    c.text("STOPS READING", 960, 140, 76, "red", delay=0.8, underline="red")
    c.text("IDENTICAL MESSAGES", 1230, 820, 42, "muted", delay=c.d * 0.6)

@B(13, clear=True)
def _(c):
    c.shape(A.database(), 760, 580, 1.0)
    c.shape(A.warning(150), 1180, 560, 1.0, delay=c.d * 0.5, pop=True)
    c.text("OUT OF DATE", 960, 150, 80, "amber", delay=c.d * 0.5, underline="amber")

@B(14, clear=True)
def _(c):
    c.shape(A.listdoc(rows=6), 620, 560, 1.1)
    for i, yy in enumerate((440, 552, 664)):
        if i == 1: continue
        c.shape(A.cross(46), 620, yy, 1.0, delay=0.6 + i * 0.6)
    c.text("JOB CHANGES", 620, 820, 42, "red", delay=0.8)
    c.shape(A.building(), 1260, 540, 1.1, delay=c.d * 0.5)
    c.shape(A.badge("NOT IN THE DATABASE", c="red", fill="red", tc="chalk", size=34), 1260, 820, 1.0, delay=c.d * 0.65, pop=True)

# ---------- pond ----------
@B(15, clear=True)
def _(c):
    c.shape(A.pond(), 600, 700, 0.9)
    for k, x in enumerate((420, 520, 620, 720, 800)):
        c.shape(A.rod(), x - 60, 640, 0.9, delay=0.4 + k * 0.25)
    c.shape(A.fish("muted", 0.8), 640, 720, 1.0, delay=1.0, bob=4)
    c.shape(A.pond(), 1340, 700, 0.9, delay=c.d * 0.45)
    for k, (x, y) in enumerate(((1200, 700), (1320, 730), (1450, 690), (1380, 660))):
        c.shape(A.fish("amber", 0.8), x, y, 1.0, delay=c.d * 0.55 + k * 0.2, bob=5, pop=True)
    c.shape(A.rod(), 1200, 610, 0.9, delay=c.d * 0.75)
    c.text("WIN WHERE NOBODY ELSE IS FISHING", 960, 150, 64, "amber", delay=c.d * 0.5, underline="amber")

@B(16)
def _(c):
    c.text("THE SAME LIST", 600, 900, 44, "muted")
    c.text("COMPANIES OTHERS NEVER SEE", 1340, 900, 44, "green", delay=c.d * 0.4)

@B(17, clear=True)
def _(c):
    c.text("WHERE GOOD-FIT COMPANIES SHOW UP", 960, 150, 62, "amber", underline="amber")
    third = c.d / 3.3
    for i, (sh, lab) in enumerate(((A.browser(), "THEIR WEBSITE"), (A.book(), "DIRECTORIES"), (A.mapsheet(), "BUSINESS MAPS"))):
        x = 520 + i * 440
        c.shape(sh, x, 520, 0.95, delay=0.8 + i * third)
        c.text(lab, x, 760, 42, "chalk", delay=1.1 + i * third)
    c.shape(A.mappin(70), 1360 + 40, 470, 1.0, delay=1.2 + 2 * third, pop=True)

@B(18, clear=True)
def _(c):
    c.shape(A.factory(), 600, 600, 1.1)
    c.text("LOCAL MANUFACTURER", 600, 820, 42, "chalk", delay=0.6)
    c.shape(A.badge("MISSED BY FILTERS", c="red", fill="red", tc="chalk", size=32), 600, 330, 1.0, delay=c.d * 0.45, pop=True)
    c.shape(A.browser(url="manufacturer.com"), 1300, 620, 1.05, delay=c.d * 0.6)
    c.shape(A.say('"3 shifts, 48 staff"', 38, fill="teal", tc="bg"), 1330, 360, 1.0, delay=c.d * 0.72, pop=True)
    c.shape(A.check(60), 1560, 330, 1.0, delay=c.d * 0.85)

@B(19, clear=True)
def _(c):
    c.shape(A.browser(), 760, 520, 1.0)
    c.shape(A.magnifier(), 800, 500, 1.1, delay=0.4, bob=10)
    c.shape(A.listdoc(), 1320, 520, 0.8, delay=0.8)
    c.text("RESEARCH", 760, 760, 48, "teal", delay=0.6)
    c.text("EXPORT", 1320, 760, 48, "muted", delay=1.0)
    c.text("SLOWER. THAT'S THE POINT.", 960, 150, 72, "amber", delay=c.d * 0.55, underline="amber")

@B(20, clear=True)
def _(c):
    c.shape(A.person("teal"), 620, 470, 1.3, pop=True)
    c.text("SAME PITCH x10", 1250, 380, 64, "muted", delay=0.6)
    c.shape(Shape().s(line_pts([1020, 395], [1480, 365]), 9, "red"), 0, 0, 1.0, delay=c.d * 0.35)
    c.fly(A.envelope(c="green"), (1600, 180), (720, 420), delay=c.d * 0.55, dur=1.3, sc=0.7)
    c.text("ONE RELEVANT EMAIL", 1250, 580, 56, "green", delay=c.d * 0.6)

# ---------- pipeleo ----------
@B(21, clear=True)
def _(c):
    c.text("HOW PIPELEO WORKS", 960, 150, 80, "amber", underline="amber")

def step(c, x, sh, lab, extra=None):
    c.shape(sh, x, 500, 0.85)
    if extra: extra()
    c.text(lab, x, 730, 38, "chalk", delay=0.5)

@B(22)
def _(c):
    step(c, 420, A.database(), "NO BOUGHT LISTS", lambda: c.shape(A.cross(140), 420, 500, 1.0, delay=0.8))

@B(23)
def _(c):
    step(c, 780, A.browser(), "LIVE RESEARCH", lambda: c.shape(A.magnifier(45), 820, 480, 1.0, delay=0.7, bob=8))
    c.shape(A.badge("RULES YOU APPROVE", c="teal", fill="teal", size=26), 780, 820, 1.0, delay=c.d * 0.7, pop=True)

@B(24)
def _(c):
    q = A.bubble(250, 100, fill="teal"); q.t('"quote"', 0, -2, 34, "bg")
    step(c, 1140, q, "PROOF OF FIT", lambda: c.shape(A.chain(), 1140, 610, 0.8, delay=0.9))

@B(25)
def _(c):
    step(c, 1500, A.envelope(), "VERIFIED + PACED", lambda: c.shape(A.check(50), 1560, 450, 1.0, delay=0.8))

@B(26, clear=True)
def _(c):
    c.shape(A.person("amber"), 560, 520, 1.2, pop=True)
    c.shape(A.say("Interested!", 40, fill="green", tc="bg"), 700, 260, 1.0, delay=0.5, pop=True)
    c.shape(A.arrow(760, 560, 1120, 560, "amber", bend=-0.15), 0, 0, 1.0, delay=c.d * 0.45)
    c.shape(A.crowd(3, ("teal", "blue", "green")), 1380, 500, 0.85, delay=c.d * 0.55, pop=True)
    c.text("YOUR TEAM", 1380, 740, 48, "teal", delay=c.d * 0.65)

# ---------- close ----------
@B(27, clear=True)
def _(c):
    c.text("BEFORE YOUR NEXT CAMPAIGN", 960, 300, 56, "chalk")
    c.text("WHO ELSE IS EMAILING", 960, 450, 92, "amber", delay=c.d * 0.45)
    c.text("THESE PEOPLE?", 960, 570, 92, "amber", delay=c.d * 0.6)

@B(28)
def _(c):
    c.text("EVERYONE? TIME FOR A DIFFERENT LIST.", 960, 760, 58, "green", delay=c.d * 0.3, underline="green")

ENDCARD_IDX = 29
