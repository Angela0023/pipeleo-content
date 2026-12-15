import math, random
import art as A
from engine import Shape, line_pts, text, draw_shape, ease, col
from comp import Beats

B = Beats()
TITLE_V = ["The Daily Cold Email Limit", "That Keeps You Out of Spam"]

def head(c, t, colr="amber", size=72, delay=0.0):
    c.text(t, 960, 130, size, colr, delay=delay, underline=colr)

# ---------- hook ----------
@B(0)
def _(c):
    e = A.envelope(); e.t("PERFECT EMAIL", 0, 90, 34, "amber")
    c.shape(e, 520, 520, 1.2, pop=True)
    c.shape(A.person("teal"), 1380, 440, 1.25, delay=c.d * 0.35, pop=True)
    c.text("PERFECT PROSPECT", 1380, 760, 42, "teal", delay=c.d * 0.4)
    c.shape(A.say("...", 50), 1530, 260, 1.0, delay=c.d * 0.8, pop=True)

@B(1)
def _(c):
    head(c, "THEY NEVER SAW IT", delay=c.d * 0.4)

@B(2, clear=True)
def _(c):
    c.shape(A.tray_spam(), 960, 620, 1.4, dur=0.6)
    c.fly(A.envelope(), (420, 260), (960, 640), delay=0.2, dur=1.0, sc=0.8)
    head(c, "IT LANDED IN SPAM", "red", delay=0.3)

# ---------- why ----------
@B(3, clear=True)
def _(c):
    head(c, "WHO DECIDES WHERE EMAIL GOES?")
    c.shape(A.envelope(), 420, 580, 1.0)
    c.shape(A.arrow(520, 580, 760, 580, "amber", bend=0), 0, 0, 1.0, delay=0.8)
    c.shape(A.server(), 960, 580, 1.0, delay=1.0)
    c.text("EMAIL PROVIDERS", 960, 760, 40, "chalk", delay=1.4)
    c.shape(A.arrow(1060, 540, 1300, 400, "green", bend=0.1), 0, 0, 1.0, delay=c.d * 0.6)
    c.shape(A.arrow(1060, 620, 1300, 760, "red", bend=-0.1), 0, 0, 1.0, delay=c.d * 0.65)
    c.shape(A.inbox(200, 140, label=None), 1440, 380, 1.0, delay=c.d * 0.7)
    c.text("INBOX", 1440, 270, 38, "green", delay=c.d * 0.72)
    c.shape(A.tray_spam(200, 140), 1440, 790, 1.0, delay=c.d * 0.78)

@B(4, clear=True)
def _(c):
    c.shape(A.envelope(), 600, 560, 1.4)
    c.shape(A.magnifier(70), 650, 520, 1.0, delay=0.3, bob=8)
    head(c, "WHAT PROVIDERS CHECK")
    items = ["WHO IS SENDING IT?", "CAN THEY BE TRUSTED?", "HOW DO PEOPLE REACT?"]
    for i, t in enumerate(items):
        c.shape(A.check(44, "teal"), 1020, 400 + i * 150, 1.0, delay=0.5 + i * c.d / 3.4)
        c.text(t, 1070, 400 + i * 150, 46, "chalk", delay=0.6 + i * c.d / 3.4, align="l")

@B(5, clear=True)
def _(c):
    c.shape(A.person("amber", laptop=True), 520, 480, 1.1, pop=True)
    c.shape(A.badge("BRAND NEW DOMAIN", c="teal", fill="teal", size=32), 520, 790, 1.0, delay=0.4, pop=True)
    rng = random.Random(5)
    for k in range(18):
        c.fly(A.envelope(), (600, 520), (1250 + rng.uniform(-60, 60), 480 + rng.uniform(-200, 200)), delay=0.6 + k * 0.18, dur=0.9, sc=0.45, arc=rng.uniform(-90, 90))
    c.shape(A.warning(170), 1380, 500, 1.0, delay=c.d * 0.6, pop=True)
    c.text("LOOKS LIKE SPAM", 1380, 700, 52, "red", delay=c.d * 0.65)

@B(6, clear=True)
def _(c):
    g = A.gauge()
    c.shape(g, 640, 620, 1.1)
    def needle(ctx, p, tl, a):
        ang = math.pi + math.pi * (0.2 + 0.65 * ease(tl / 1.5))
        ctx.set_source_rgba(*col("chalk", a)); ctx.set_line_width(8)
        ctx.move_to(640, 620); ctx.line_to(640 + 140 * math.cos(ang), 620 + 140 * math.sin(ang)); ctx.stroke()
    c.fn(needle, delay=0.4, dur=0.1, z=3)
    c.text("REPUTATION", 640, 720, 44, "chalk", delay=0.5)
    cal, cells = A.calendar(28)
    c.shape(cal, 1320, 560, 1.0, delay=c.d * 0.4)
    for k, (x, y) in enumerate(cells):
        c.shape(A.cross(18, "red"), 1320 + x, 560 + y, 1.0, delay=c.d * 0.5 + k * 0.08, dur=0.2)
    c.text("WEEKS TO RECOVER", 1320, 800, 48, "red", delay=c.d * 0.55)

# ---------- authentication ----------
@B(7, clear=True)
def _(c):
    head(c, "BEFORE THE FIRST EMAIL")
    c.shape(A.clock(110), 960, 560, 1.0, pop=True)

@B(8, clear=True)
def _(c):
    head(c, "1. AUTHENTICATION")
    for i, t in enumerate(("SPF", "DKIM", "DMARC")):
        c.shape(A.badge(t, w=220, size=44), 520 + i * 440, 320, 1.0, delay=c.d * 0.45 + i * 0.4, pop=True)

@B(9)
def _(c):
    c.shape(A.server(), 520, 590, 0.9)
    c.text("WHO MAY SEND", 520, 790, 40, "chalk", delay=0.6)

@B(10)
def _(c):
    c.shape(A.envelope(), 960, 560, 1.0)
    c.shape(A.signature(160, "amber"), 975, 640, 0.8, delay=0.8)
    c.text("DIGITAL SIGNATURE", 960, 790, 40, "chalk", delay=0.7)

@B(11)
def _(c):
    c.shape(A.doc(150, 190, title="POLICY"), 1400, 590, 1.0)
    c.text("IF A CHECK FAILS", 1400, 790, 40, "chalk", delay=0.6)

@B(12, clear=True)
def _(c):
    c.shape(A.envelope(), 760, 560, 1.4)
    c.shape(A.qmark(150, "red"), 900, 420, 1.0, delay=0.4, pop=True)
    c.shape(A.warning(150), 1250, 560, 1.0, delay=0.8, pop=True)
    head(c, "WITHOUT THEM: SUSPICIOUS", "red", delay=0.3)

# ---------- warm-up ----------
@B(13, clear=True)
def _(c):
    head(c, "2. WARM-UP")
    c.shape(A.flame(1.6), 960, 560, 1.0, pop=True)

@B(14)
def _(c):
    c.shape(A.person("blue"), 600, 470, 1.2, pop=True)
    c.text("NEW EMPLOYEE", 600, 760, 44, "chalk", delay=0.4)
    c.shape(A.inbox(260, 180, label=None), 1320, 540, 1.0, delay=c.d * 0.35)
    c.text("NEW INBOX", 1320, 760, 44, "chalk", delay=c.d * 0.4)
    c.text("TRUST FIRST", 960, 900, 52, "amber", delay=c.d * 0.6)

@B(15, clear=True)
def _(c):
    head(c, "21 DAYS")
    cal, cells = A.calendar(21)
    c.shape(cal, 600, 560, 1.0)
    for k, (x, y) in enumerate(cells):
        c.shape(A.check(22, "green"), 600 + x, 560 + y, 1.0, delay=0.6 + k * (c.d - 1.2) / 21, dur=0.2)
    c.shape(A.chart_up(), 1320, 560, 1.1, delay=0.6, dur=c.d - 1.0)
    c.text("SENDING GROWS SLOWLY", 1320, 760, 42, "chalk", delay=1.0)

@B(16)
def _(c):
    c.shape(A.badge("REAL OUTREACH BEGINS", c="green", fill="green", size=40), 960, 900, 1.0, delay=0.3, pop=True)

# ---------- volume ----------
@B(17, clear=True)
def _(c):
    head(c, "3. VOLUME")

@B(18)
def _(c):
    c.shape(A.gauge(), 960, 660, 1.2)
    def needle(ctx, p, tl, a):
        ang = math.pi + math.pi * (0.05 + 0.2 * ease(tl / 1.2))
        ctx.set_source_rgba(*col("chalk", a)); ctx.set_line_width(9)
        ctx.move_to(960, 660); ctx.line_to(960 + 160 * math.cos(ang), 660 + 160 * math.sin(ang)); ctx.stroke()
    c.fn(needle, delay=0.5, dur=0.1, z=3)
    c.text("FIFTEEN EMAILS A DAY PER INBOX", 960, 820, 60, "amber", delay=0.8)

@B(19, clear=True)
def _(c):
    c.shape(A.inbox(300, 210, label=None), 600, 620, 1.0)
    c.text("A FEW", 600, 360, 100, "green", delay=c.d * 0.3)
    c.text("REACH THE INBOX", 600, 790, 42, "green", delay=c.d * 0.35)
    c.shape(A.tray_spam(300, 210), 1320, 620, 1.0, delay=c.d * 0.5)
    c.text("HUNDREDS", 1320, 360, 100, "red", delay=c.d * 0.6)
    c.text("LAND IN SPAM", 1320, 790, 42, "red", delay=c.d * 0.65)
    c.text(">", 960, 560, 140, "amber", delay=c.d * 0.8)

@B(20)
def _(c):
    c.shape(A.shield(110), 960, 200, 1.0, pop=True)
    c.text("PROTECTS YOUR DOMAIN AND BRAND", 960, 930, 50, "teal", delay=0.6)

# ---------- clean data ----------
@B(21, clear=True)
def _(c):
    head(c, "4. CLEAN DATA")

@B(22)
def _(c):
    c.shape(A.person("amber", laptop=True), 440, 520, 1.0, pop=True)
    e = A.say("guess@company.com", 32, tail="r")
    c.shape(e, 1340, 380, 1.0, delay=0.3, pop=True)
    c.fly(A.envelope(), (520, 560), (1320, 560), delay=0.6, dur=1.0, sc=0.7, arc=-60)
    c.fly(A.envelope(c="red"), (1320, 560), (560, 600), delay=1.6, dur=1.0, sc=0.7, arc=60)
    c.text("BOUNCE", 960, 760, 64, "red", delay=2.0)
    c.text("PROVIDERS NOTICE", 960, 860, 44, "chalk", delay=c.d * 0.6)

@B(23, clear=True)
def _(c):
    head(c, "VERIFIED, NOT GUESSED", "green")
    c.shape(A.listdoc(rows=5), 560, 580, 1.0)
    c.shape(A.arrow(700, 580, 860, 580, "amber", bend=0), 0, 0, 1.0, delay=0.8)
    c.shape(A.server(), 1000, 580, 0.9, delay=1.0)
    c.text("MAIL SERVER", 1000, 780, 40, "chalk", delay=1.3)
    for i in range(5):
        c.shape(A.check(36), 1300, 450 + i * 65, 1.0, delay=c.d * 0.5 + i * 0.25, dur=0.3)

@B(24, clear=True)
def _(c):
    c.shape(A.person("blue"), 620, 480, 1.2, pop=True)
    c.shape(A.say("Please don't contact me", 34), 820, 250, 1.0, delay=0.4, pop=True)
    c.shape(A.badge("STOPPED IMMEDIATELY", c="red", fill="red", tc="chalk", size=40), 1320, 560, 1.0, delay=c.d * 0.55, pop=True)

# ---------- close ----------
@B(25, clear=True)
def _(c):
    d = A.doc(220, 270, title="REPORT", lines=0); c.shape(d, 600, 560, 1.0)
    c.shape(A.chart_up(150, 100), 600, 600, 1.0, delay=0.5)
    c.text("CAMPAIGN REPORT", 600, 780, 42, "chalk", delay=0.6)
    head(c, "WHAT REALLY DECIDES IT", delay=c.d * 0.5)
    for i, t in enumerate(("AUTHENTICATION", "WARM-UP", "VOLUME", "CLEAN DATA")):
        c.shape(A.badge(t, w=360, c="teal", fill="teal", size=34), 1320, 380 + i * 115, 1.0, delay=c.d * 0.55 + i * 0.3, pop=True)

@B(26, clear=True)
def _(c):
    head(c, "BUILT INTO EVERY PIPELEO CAMPAIGN", size=64)
    cal, _ = A.calendar(21)
    env = A.envelope()
    items = [(A.shield(110), "AUTHENTICATED"), (cal, "21-DAY WARM-UP"), (A.gauge(110), "FIFTEEN A DAY\nPER INBOX"), (env, "VERIFIED EMAILS")]
    for i, (sh, lab) in enumerate(items):
        x = 420 + i * 360
        c.shape(sh, x, 520, 0.7 if i == 1 else 1.0, delay=0.8 + i * (c.d - 1.4) / 4)
        for j, ln in enumerate(lab.split("\n")):
            c.text(ln, x, 720 + j * 46, 38, "chalk", delay=1.0 + i * (c.d - 1.4) / 4)
    c.shape(A.check(40), 1560, 460, 1.0, delay=c.d * 0.9)

@B(27, clear=True)
def _(c):
    c.shape(A.person("amber", laptop=True), 560, 520, 1.2, pop=True)
    c.text("A PERSON READS EVERY REPLY", 960, 140, 60, "amber", underline="amber")
    c.shape(A.say("Interested!", 40, fill="green", tc="bg"), 720, 270, 1.0, delay=0.6, pop=True)
    c.shape(A.arrow(760, 560, 1120, 560, "amber", bend=-0.15), 0, 0, 1.0, delay=c.d * 0.5)
    c.shape(A.crowd(3, ("teal", "blue", "green")), 1380, 500, 0.85, delay=c.d * 0.6, pop=True)
    c.text("YOUR TEAM", 1380, 740, 48, "teal", delay=c.d * 0.7)
