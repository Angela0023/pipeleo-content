import math, random
import art as A
from engine import Shape, line_pts, col, ease
from comp import Beats

B = Beats()
BS = Beats()
TITLE_V = ["Ask Any Lead Gen Agency", "This Before You Sign"]

def head(c, t, colr="amber", size=72, delay=0.0, y=130):
    c.text(t, 960, y, size, colr, delay=delay, underline=colr)

def question(c, num, q, size=60):
    c.shape(A.badge(f"QUESTION {num}", w=300, size=38), 960, 110, 1.0, pop=True)
    c.text(q, 960, 240, size, "amber", delay=0.3)

class Vis:
    """Elements to end early while the question header stays."""
    def __init__(self): self.els = []
    def keep(self, el): self.els.append(el); return el
    def end(self, c):
        for e in self.els:
            if e.t1 is None: e.t1 = min(c.a, c.tl.scene_end_of(e.t0))
        self.els = []
V = Vis()

# ---------- hook ----------
@B(0)
def _(c):
    head(c, "HIRING AN AGENCY")
    c.shape(A.chart_up(), 620, 560, 1.1, delay=0.6)
    c.text("BEST DECISION", 620, 760, 48, "green", delay=0.8)
    c.shape(A.flame(1.3), 1300, 560, 1.0, delay=c.d * 0.6, pop=True)
    c.text("$", 1300, 580, 70, "bg", delay=c.d * 0.65)
    c.text("MOST EXPENSIVE", 1300, 760, 48, "red", delay=c.d * 0.65)

@B(1, clear=True)
def _(c):
    head(c, "THEY ALL SOUND THE SAME")
    lines = ["More leads!", "More meetings!", "More revenue!"]
    for i in range(3):
        x = 520 + i * 440
        c.shape(A.building(140, 200), x, 640, 1.0, delay=0.3 + i * 0.2)
        c.text("AGENCY", x, 790, 36, "muted", delay=0.5 + i * 0.2)
        c.shape(A.say(lines[i], 36, tail="l"), x + 40, 420, 1.0, delay=c.d * (0.45 + 0.17 * i), pop=True)

@B(2, clear=True)
def _(c):
    c.text("7 QUESTIONS", 960, 450, 150, "amber", underline="amber")
    c.text("TO ASK BEFORE YOU SIGN", 960, 640, 64, "chalk", delay=0.8)

# ---------- q1 ----------
@B(3, clear=True)
def _(c):
    question(c, "1", "WHERE DO YOUR LISTS COME FROM?")
    V.keep(c.shape(A.database(), 760, 620, 1.0, delay=0.8))

@B(4)
def _(c):
    V.keep(c.text("DATABASE EXPORT", 760, 830, 42, "chalk"))
    V.keep(c.shape(A.arrow(880, 600, 1160, 600, "amber", bend=0), 0, 0, 1.0, delay=c.d * 0.35))
    V.keep(c.shape(A.crowd(3, ("red", "blue", "green"), gap=95), 1360, 560, 0.75, delay=c.d * 0.45, pop=True))
    V.keep(c.text("SAME PITCH, MANY SENDERS", 1360, 760, 40, "red", delay=c.d * 0.55))

@B(5)
def _(c):
    V.end(c)
    c.shape(A.browser(), 760, 600, 1.0)
    c.shape(A.magnifier(50), 800, 580, 1.0, delay=0.4, bob=8)
    c.shape(A.check(80), 1220, 560, 1.0, delay=c.d * 0.5)
    c.text("RESEARCHED, AND EXPLAINED", 960, 830, 52, "green", delay=c.d * 0.55)

# ---------- q2 ----------
@B(6, clear=True)
def _(c):
    question(c, "2", "HOW DO YOU DECIDE A COMPANY FITS?")
    c.shape(A.building(), 700, 620, 1.0, delay=0.8)
    c.shape(A.qmark(120), 860, 470, 1.0, delay=1.2, pop=True)

@B(7)
def _(c):
    c.shape(A.badge("INDUSTRY", w=240, c="teal", fill="teal", size=34), 700, 840, 1.0, pop=True)
    c.shape(A.badge("SIZE", w=150, c="teal", fill="teal", size=34), 930, 840, 1.0, delay=0.3, pop=True)
    c.shape(A.say('"evidence"', 40, fill="teal", tc="bg"), 1340, 520, 1.0, delay=c.d * 0.45, pop=True)
    c.shape(A.chain(), 1340, 660, 0.9, delay=c.d * 0.55)
    c.text("PROOF FOR EACH COMPANY", 1340, 800, 40, "green", delay=c.d * 0.6)

# ---------- q3 ----------
@B(8, clear=True)
def _(c):
    question(c, "3", "WHO APPROVES THE TARGETING?")
    c.shape(A.doc(190, 240, title="RULES"), 960, 620, 1.0, delay=0.8)

@B(9)
def _(c):
    c.shape(A.person("amber"), 500, 540, 1.1, pop=True)
    c.text("YOU", 500, 800, 46, "amber", delay=0.3)
    c.shape(A.arrow(600, 600, 840, 600, "amber", bend=0), 0, 0, 1.0, delay=c.d * 0.3)
    c.shape(A.check(60), 1020, 520, 1.0, delay=c.d * 0.45)
    c.shape(A.building(140, 200), 1420, 620, 1.0, delay=c.d * 0.5)
    c.shape(A.arrow(1340, 600, 1090, 600, "teal", bend=0), 0, 0, 1.0, delay=c.d * 0.55)
    c.text("AGREED BEFORE SEARCHING", 960, 880, 48, "green", delay=c.d * 0.6)

# ---------- q4 ----------
@B(10, clear=True)
def _(c):
    question(c, "4", "HOW DO YOU PROTECT DELIVERABILITY?", 56)
    V.keep(c.shape(A.shield(150), 960, 560, 1.0, delay=0.8))

@B(11)
def _(c):
    for i, t in enumerate(("AUTHENTICATION", "WARM-UP", "DAILY LIMITS")):
        V.keep(c.shape(A.badge(t, w=330, c="teal", fill="teal", size=34), 520 + i * 440, 820, 1.0, delay=0.3 + i * c.d / 3.5, pop=True))

@B(12)
def _(c):
    V.end(c)
    c.shape(A.building(140, 200), 520, 620, 1.0)
    rng = random.Random(12)
    for k in range(16):
        c.fly(A.envelope(), (580, 600), (1300 + rng.uniform(-40, 40), 640 + rng.uniform(-30, 30)), delay=0.3 + k * 0.2, dur=0.9, sc=0.45, arc=-120)
    c.shape(A.tray_spam(260, 180), 1320, 650, 1.0, delay=0.5)
    c.shape(A.badge("REPUTATION DAMAGED IN A WEEK", c="red", fill="red", tc="chalk", size=36), 960, 900, 1.0, delay=c.d * 0.6, pop=True)

# ---------- q5 ----------
@B(13, clear=True)
def _(c):
    question(c, "5", "HOW ARE EMAIL ADDRESSES VERIFIED?", 56)
    V.keep(c.shape(A.envelope(200, 130), 960, 580, 1.0, delay=0.8))
    V.keep(c.text("@", 960, 590, 80, "amber", delay=1.2))

@B(14)
def _(c):
    V.end(c)
    c.shape(A.say("guessed@company.com", 32, tail="r"), 1300, 420, 1.0, delay=0.2, pop=True)
    c.fly(A.envelope(), (500, 600), (1260, 600), delay=0.3, dur=0.9, sc=0.7, arc=-60)
    c.fly(A.envelope(c="red"), (1260, 600), (540, 640), delay=1.2, dur=0.9, sc=0.7, arc=60)
    c.text("BOUNCE", 900, 700, 60, "red", delay=1.5)
    c.shape(A.gauge(120), 1300, 760, 1.0, delay=c.d * 0.5)
    def needle(ctx, p, tl, a):
        ang = math.pi + math.pi * (0.3 + 0.5 * ease(tl / 1.5))
        ctx.set_source_rgba(*col("chalk", a)); ctx.set_line_width(7)
        ctx.move_to(1300, 760); ctx.line_to(1300 + 110 * math.cos(ang), 760 + 110 * math.sin(ang)); ctx.stroke()
    c.fn(needle, delay=c.d * 0.55, dur=0.1, z=3)
    c.text("PROVIDER TRUST", 1300, 850, 38, "chalk", delay=c.d * 0.6)

# ---------- q6 ----------
@B(15, clear=True)
def _(c):
    question(c, "6", "WHO READS THE REPLIES?")
    c.text("AND WHAT HAPPENS NEXT?", 960, 330, 52, "chalk", delay=c.d * 0.5)
    c.shape(A.person("teal", laptop=True), 560, 560, 1.1, delay=0.8, pop=True)
    c.shape(A.say("Sounds interesting", 34, fill="green", tc="bg"), 640, 440, 1.0, delay=1.4, pop=True)

@B(16)
def _(c):
    for i, t in enumerate(("A PERSON REVIEWS IT", "FAST HANDOVER", "OPT-OUTS RESPECTED")):
        c.shape(A.check(40, "green"), 1010, 560 + i * 120, 1.0, delay=c.d * (0.3 + 0.2 * i))
        c.text(t, 1060, 560 + i * 120, 46, "chalk", delay=c.d * (0.3 + 0.2 * i) + 0.1, align="l")

# ---------- q7 ----------
@B(17, clear=True)
def _(c):
    question(c, "7", "WHAT EXACTLY ARE YOU PROMISING?")
    V.keep(c.shape(A.doc(190, 240, title="CONTRACT"), 960, 620, 1.0, delay=0.8))

@B(18)
def _(c):
    V.end(c)
    c.shape(A.badge("GUARANTEED MEETINGS!", c="amber", fill="amber", size=40), 620, 520, 1.0, pop=True)
    c.shape(A.warning(110), 620, 700, 1.0, delay=0.5, pop=True)
    c.shape(A.building(130, 180), 1320, 560, 1.0, delay=c.d * 0.5)
    c.shape(A.cross(110), 1320, 560, 1.0, delay=c.d * 0.65)
    c.text("WRONG COMPANY = NO WIN", 1320, 760, 44, "red", delay=c.d * 0.7)

@B(19, clear=True)
def _(c):
    head(c, "A BETTER PROMISE: TRANSPARENCY", "green", 64)
    c.shape(A.browser(420, 300, url="your workspace"), 700, 600, 1.0)
    for i, t in enumerate(("EVERY COMPANY", "EVERY MESSAGE", "EVERY RESULT")):
        c.shape(A.check(40, "green"), 1050, 480 + i * 120, 1.0, delay=c.d * (0.4 + 0.18 * i))
        c.text(t, 1100, 480 + i * 120, 48, "chalk", delay=c.d * (0.4 + 0.18 * i) + 0.1, align="l")

# ---------- close ----------
@B(20, clear=True)
def _(c):
    for k in range(7):
        c.shape(A.check(60), 480 + k * 160, 420, 1.0, delay=0.3 + k * 0.25, dur=0.35)
    c.text("CLEAR ANSWERS? GOOD POSITION.", 960, 640, 60, "green", delay=c.d * 0.3)
    c.text("NO ANSWERS? KEEP LOOKING.", 960, 780, 60, "red", delay=c.d * 0.7)

@B(21, clear=True)
def _(c):
    head(c, "HOW PIPELEO ANSWERS")

@B(22)
def _(c):
    items = ["BUYER RULES AGREED WITH YOU", "LIVE RESEARCH + PROOF OF FIT", "EVERY EMAIL VERIFIED", "EVERY INBOX WARMED UP", "EVERY REPLY REVIEWED"]
    for i, t in enumerate(items):
        dl = 0.2 + i * (c.d - 0.8) / 5
        c.shape(A.check(40, "green"), 560, 300 + i * 125, 1.0, delay=dl)
        c.text(t, 610, 300 + i * 125, 52, "chalk", delay=dl + 0.1, align="l")

@B(23, clear=True)
def _(c):
    c.shape(A.browser(520, 360, url="your private workspace"), 960, 560, 1.0)
    c.shape(A.chart_up(180, 100), 1050, 600, 0.8, delay=0.6)
    c.text("FOLLOW EVERYTHING IN YOUR WORKSPACE", 960, 860, 50, "amber", delay=0.6)

# ---------- short version (3 questions) ----------
SHORT_SCENES = [
    ("s0", ["Hiring a lead generation agency can be one of the best decisions you make. Or one of the most expensive."]),
    ("s1", ["Before you sign, ask three questions."]),
    ("s2", ["One. Where do your lists come from?",
            "If the answer is a database export, your prospects are probably hearing the same pitch from many other companies."]),
    ("s3", ["Two. How do you protect deliverability?",
            "An agency that sends thousands of emails a day from a fresh domain can damage your reputation in a week."]),
    ("s4", ["Three. What exactly are you promising?",
            "Be careful with guaranteed meeting numbers. A meeting with the wrong company is not a win.",
            "A better promise is transparency. You see every company, every message, and every result."]),
    ("s5", ["Visit Pipeleo dot com and book a call.", "We find your buyers. You take the warm calls."]),
]

BS(0)(B.reg[0][0])

@BS(1)
def _(c):
    c.text("BEFORE YOU SIGN", 960, 420, 80, "chalk")
    c.text("ASK 3 QUESTIONS", 960, 580, 120, "amber", delay=0.6, underline="amber")

@BS(2)
def _(c):
    question(c, "1", "WHERE DO YOUR LISTS COME FROM?")
    c.shape(A.database(), 760, 620, 1.0, delay=0.8)

BS(3)(B.reg[4][0])

@BS(4)
def _(c):
    question(c, "2", "HOW DO YOU PROTECT DELIVERABILITY?", 56)

BS(5)(B.reg[12][0])

@BS(6)
def _(c):
    question(c, "3", "WHAT EXACTLY ARE YOU PROMISING?")

@BS(7)
def _(c):
    c.shape(A.badge("GUARANTEED MEETINGS!", c="amber", fill="amber", size=40), 620, 520, 1.0, pop=True)
    c.shape(A.warning(110), 620, 700, 1.0, delay=0.5, pop=True)
    c.shape(A.building(130, 180), 1320, 560, 1.0, delay=c.d * 0.5)
    c.shape(A.cross(110), 1320, 560, 1.0, delay=c.d * 0.65)
    c.text("WRONG COMPANY = NO WIN", 1320, 760, 44, "red", delay=c.d * 0.7)

BS.reg[8] = (B.reg[19][0], True)
