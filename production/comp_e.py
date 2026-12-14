import art as A
from comp import Beats
from cutil import head, checks, badges, row

B = Beats()
TITLE_V = ["The Test Every Company", "Must Pass First"]

@B(0)
def _(c):
    c.shape(A.building(), 620, 560, 1.0, pop=True)
    c.shape(A.qmark(150, "amber"), 900, 420, 1.0, delay=c.d * 0.4, pop=True)
    head(c, "ONE TEST", delay=c.d * 0.5)

@B(1)
def _(c):
    c.shape(A.magnifier(90), 1350, 540, 1.0, bob=6)
    c.text("PROOF IT'S WORTH CONTACTING", 1300, 780, 44, "chalk", delay=0.5)

@B(2)
def _(c):
    c.shape(A.cross(70), 760, 900, 1.0, delay=0.1)
    c.text("GUESS", 880, 900, 56, "red", delay=0.1, align="l")
    c.shape(A.check(70), 1160, 900, 1.0, delay=0.8)
    c.text("PROVE", 1250, 900, 56, "green", delay=0.8, align="l")

@B(3, clear=True)
def _(c):
    head(c, "STEP 1: BUYER RULES")
    c.shape(A.doc(260, 330, title="RULES", lines=6), 960, 560, 1.0, pop=True)

@B(4)
def _(c):
    badges(c, ["INDUSTRY", "SIZE", "LOCATION", "WHY THEY BUY"], x=1450, y0=380, step=120, colr="teal", w=300, size=34)
    c.shape(A.person("amber"), 480, 560, 1.0, pop=True)
    c.text("PLAIN ENGLISH", 480, 790, 44, "amber", delay=0.6)

@B(5)
def _(c):
    c.shape(A.signature(220), 960, 820, 1.0, delay=0.2)
    c.shape(A.check(70), 1110, 360, 1.0, delay=0.5)
    c.text("YOU APPROVE", 960, 930, 48, "green", delay=0.6)

@B(6, clear=True)
def _(c):
    head(c, "STEP 2: SEARCH LIVE SOURCES")
    row(c, [A.browser(), A.book(), A.mapsheet()], ["COMPANY SITES", "DIRECTORIES", "BUSINESS MAPS"], y=520, x0=460, step=500, sc=[0.9, 0.9, 0.85])
    c.shape(A.database(), 1500, 860, 0.45, delay=c.d * 0.7)
    c.shape(A.cross(60), 1500, 860, 1.0, delay=c.d * 0.8)

@B(7)
def _(c):
    c.shape(A.listdoc(), 960, 860, 0.35, delay=0.2)
    c.shape(A.cross(50), 1040, 820, 1.0, delay=c.d * 0.5)
    c.text("NOT JUST A LIST", 1250, 880, 40, "red", delay=c.d * 0.5, align="l")

@B(8, clear=True)
def _(c):
    head(c, "STEP 3: EVIDENCE")
    c.shape(A.browser(420, 300, url="their-site.com"), 600, 560, 1.0)
    c.shape(A.magnifier(70), 760, 600, 1.0, delay=c.d * 0.4, bob=6)

@B(9)
def _(c):
    badges(c, ["HIRING FOR THE ROLE", "NEW LOCATION", "THE EXACT PROBLEM"], x=1380, y0=380, step=130, colr="amber", w=420, size=34)

@B(10)
def _(c):
    c.shape(A.say('"quote"', 44, fill="teal", tc="bg"), 600, 900, 1.0, delay=0.2, pop=True)
    c.shape(A.chain(), 860, 900, 1.0, delay=c.d * 0.5)

@B(11)
def _(c):
    c.text("CLICK AND CHECK IT", 1380, 900, 52, "green", delay=0.3)

@B(12, clear=True)
def _(c):
    head(c, "BORDERLINE?")
    c.shape(A.building(fill="muted"), 700, 560, 0.9, pop=True)
    c.shape(A.qmark(120, "amber"), 860, 420, 1.0, delay=0.4, pop=True)

@B(13)
def _(c):
    c.shape(A.cross(60), 820, 300, 1.0, delay=0.1)
    c.text("NO HUNCHES", 900, 300, 44, "red", delay=0.1, align="l")
    c.shape(A.arrow(880, 600, 1150, 600, "amber", bend=0), 0, 0, 1.0, delay=c.d * 0.4)
    c.shape(A.person("teal"), 1300, 560, 1.0, delay=c.d * 0.45, pop=True)
    c.shape(A.say("Yes or no?", 36, fill="dim"), 1400, 380, 1.0, delay=c.d * 0.55, pop=True)

@B(14, clear=True)
def _(c):
    head(c, "STEP 4: THE RIGHT PERSON")
    c.shape(A.person("blue"), 520, 540, 1.1, pop=True)
    c.shape(A.envelope(), 820, 560, 1.0, delay=c.d * 0.4)
    c.shape(A.server(), 1100, 560, 0.9, delay=c.d * 0.5)
    c.shape(A.check(60), 1200, 420, 1.0, delay=c.d * 0.75)

@B(15)
def _(c):
    labs = [("PROVEN", "green"), ("LIKELY", "teal"), ("ACCEPT-ALL", "amber"), ("UNKNOWN", "muted"), ("BAD", "red")]
    sp = (c.d - 1.2) / 5
    for k, (t, cl) in enumerate(labs):
        c.shape(A.badge(t, w=250, c=cl, fill=cl, size=32, tc="bg"), 1560, 300 + k * 110, 1.0, delay=0.2 + k * sp, pop=True)
    c.shape(A.cross(50), 1720, 740, 1.0, delay=c.d * 0.85)

@B(16, clear=True)
def _(c):
    head(c, "WHY ALL THE TROUBLE?")

@B(17)
def _(c):
    row(c, [A.building(fill="green"), A.envelope(), A.say("Let's talk", 40, fill="green", tc="bg")], ["PROVEN FIT", "BETTER FIRST EMAIL", "REAL CONVERSATION"], y=520, x0=460, step=500, sc=[0.8, 1.1, 1.0])
    for x in (690, 1190):
        c.shape(A.arrow(x - 40, 520, x + 40, 520, "amber", bend=0), 0, 0, 1.0, delay=0.8)

@B(18)
def _(c):
    c.shape(A.trash(), 420, 880, 0.8, delay=0.2)
    c.text("EVERY REJECT = AN EMAIL THAT WOULD HAVE FAILED", 520, 900, 40, "red", delay=0.4, align="l")

@B(19, clear=True)
def _(c):
    c.text("YOUR PROSPECT LIST", 960, 260, 56, "chalk")
    c.shape(A.listdoc(), 960, 560, 0.9, delay=0.3)
    c.text("CAN YOU SHOW THE EVIDENCE?", 960, 820, 64, "amber", delay=c.d * 0.4, underline="amber")

@B(20)
def _(c):
    c.text("IF NOT, YOU'RE GUESSING.", 960, 950, 64, "red", delay=0.3)
