import art as A
from comp import Beats
from cutil import head, checks, badges, row

B = Beats()
TITLE_V = ["What Happens in Your", "First 14 Days of Outbound"]

def cal(c, done, label, delay=0.0):
    c.shape(A.cal(14, done, w=300, h=230, cols=7), 470, 560, 1.0, delay=delay)
    c.text(label, 470, 760, 52, "amber", delay=delay + 0.2)

@B(0)
def _(c):
    c.shape(A.person("teal", mood="flat"), 760, 540, 1.2, pop=True)
    c.shape(A.clock(80), 1150, 420, 1.0, delay=c.d * 0.4)
    c.text("WAITING...", 1150, 560, 52, "muted", delay=c.d * 0.6)

@B(1)
def _(c):
    c.shape(A.qmark(150, "red"), 1450, 480, 1.0, pop=True)
    c.text("NOBODY KNOWS WHY", 960, 880, 56, "red", delay=0.5)

@B(2, clear=True)
def _(c):
    c.text("THE FIRST 14 DAYS", 960, 380, 110, "amber", underline="amber")
    c.text("DAY BY DAY", 960, 560, 64, "chalk", delay=c.d * 0.5)

@B(3, clear=True)
def _(c):
    cal(c, 1, "DAY 1")
    head(c, "ONE SHORT CALL", "chalk")
    c.shape(A.person("amber"), 880, 560, 1.0, delay=0.4, pop=True)
    c.shape(A.person("teal"), 1130, 560, 1.0, delay=0.6, pop=True)
    c.shape(A.say("Who do you sell to?", 34, fill="dim"), 1010, 340, 1.0, delay=c.d * 0.5, pop=True)

@B(4)
def _(c):
    c.shape(A.doc(200, 250, title="RULES", lines=5), 1420, 560, 1.0, delay=0.3, pop=True)

@B(5)
def _(c):
    c.shape(A.check(80), 1420, 800, 1.0, delay=0.2)
    c.text("APPROVED", 1420, 900, 44, "green", delay=0.4)

@B(6, clear=True)
def _(c):
    cal(c, 5, "DAYS 2-5")
    head(c, "RESEARCH", "chalk")

@B(7)
def _(c):
    row(c, [A.browser(), A.book(), A.mapsheet()], ["SITES", "DIRECTORIES", "MAPS"], y=480, x0=820, step=330, sc=[0.65, 0.65, 0.6])

@B(8)
def _(c):
    c.shape(A.say('"quote"', 40, fill="teal", tc="bg"), 950, 840, 1.0, delay=0.2, pop=True)
    c.shape(A.chain(), 1120, 840, 1.0, delay=0.5)
    c.shape(A.qmark(80, "amber"), 1300, 840, 1.0, delay=c.d * 0.6, pop=True)
    c.text("TO YOU", 1360, 840, 40, "amber", delay=c.d * 0.65, align="l")

@B(9, clear=True)
def _(c):
    cal(c, 5, "DAY 5")
    head(c, "YOU REVIEW BATCH ONE", "chalk")
    c.shape(A.workspace(560, 380), 1150, 560, 1.0, delay=0.3)

@B(10)
def _(c):
    checks(c, ["EVERY COMPANY", "EVERY PROOF", "EVERY CONTACT"], x=930, y0=480, step=90, size=40)

@B(11, clear=True)
def _(c):
    head(c, "MEANWHILE: SENDING SETUP", "chalk")

@B(12)
def _(c):
    badges(c, ["SPF", "DKIM", "DMARC"], x=480, y0=380, step=130, colr="teal", w=220, size=40)
    c.shape(A.shield(150), 960, 520, 1.0, delay=c.d * 0.3)
    c.shape(A.thermometer(), 1400, 540, 1.0, delay=c.d * 0.5)
    c.text("WARMING UP", 1400, 760, 44, "amber", delay=c.d * 0.55)
    c.shape(A.inbox(260, 180, label=None), 960, 840, 0.8, delay=c.d * 0.7)

@B(13, clear=True)
def _(c):
    cal(c, 14, "DAY 14")
    head(c, "SENDS GO LIVE", "green")
    for k in range(5):
        c.fly(A.envelope(), (800, 560), (1500, 520), delay=0.3 + k * 0.4, dur=1.1, sc=0.6, arc=-90)

@B(14)
def _(c):
    c.shape(A.badge("MAX FIFTEEN A DAY PER INBOX", c="amber", fill="amber", size=40, w=600), 1010, 820, 1.0, delay=0.2, pop=True)

@B(15, clear=True)
def _(c):
    head(c, "A PERSON READS EVERY REPLY")
    c.shape(A.person("amber", laptop=True), 520, 540, 1.2, pop=True)

@B(16)
def _(c):
    c.shape(A.badge("OPT-OUT: STOPPED", c="red", fill="red", tc="chalk", size=34, w=380), 1150, 400, 1.0, delay=0.2, pop=True)
    c.shape(A.arrow(760, 600, 1100, 640, "amber", bend=-0.1), 0, 0, 1.0, delay=c.d * 0.45)
    c.shape(A.crowd(3, ("teal", "blue", "green")), 1400, 620, 0.8, delay=c.d * 0.5, pop=True)
    c.text("YOUR TEAM", 1400, 820, 44, "teal", delay=c.d * 0.6)

@B(17)
def _(c):
    c.shape(A.badge("IT'S ALL YOURS + CSV", c="green", fill="green", size=36, w=440), 960, 960, 1.0, delay=0.3, pop=True)

@B(18, clear=True)
def _(c):
    c.text("NO BLACK BOX", 960, 380, 100, "amber", underline="amber")

@B(19)
def _(c):
    c.text("ASK FOR THE FIRST 14 DAYS. IN WRITING.", 960, 600, 56, "chalk", delay=0.4)
    c.shape(A.doc(150, 190, lines=4, title="14 DAYS"), 960, 820, 0.9, delay=c.d * 0.5)
