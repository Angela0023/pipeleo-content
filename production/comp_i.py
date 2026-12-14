import art as A
from comp import Beats
from cutil import head, checks, badges, row

B = Beats()
TITLE_V = ["5 IT Services Buyers", "Hiding in Plain Sight"]

def buyer(c, n, icon, label, quote, sc=1.0):
    head(c, f"BUYER {n}", "amber")
    c.shape(icon, 560, 520, sc, pop=True)
    c.text(label, 560, 760, 42, "chalk", delay=0.4)
    c.shape(A.browser(460, 280, url="example-company.com"), 1230, 480, 1.0, delay=0.5)
    c.shape(A.say(quote, 30, fill="teal", tc="bg"), 1230, 470, 1.0, delay=c.d * 0.55, pop=True)

def why(c, txt):
    c.shape(A.badge(txt, c="green", fill="green", size=36), 960, 900, 1.0, delay=0.3, pop=True)

@B(0)
def _(c):
    c.shape(A.server(), 560, 520, 1.0, pop=True)
    c.text("IT SERVICES / MSP", 560, 760, 48, "amber", delay=0.4)
    c.shape(A.building(), 1300, 520, 1.0, delay=c.d * 0.4, pop=True)
    c.shape(A.say("We need help", 36, fill="dim"), 1400, 300, 1.0, delay=c.d * 0.6, pop=True)

@B(1)
def _(c):
    c.shape(A.database(), 900, 880, 0.4, delay=0.1)
    c.shape(A.cross(50), 900, 880, 1.0, delay=0.3)
    c.shape(A.browser(220, 150), 1300, 880, 0.8, delay=c.d * 0.4)
    c.shape(A.check(50), 1440, 830, 1.0, delay=c.d * 0.6)

@B(2, clear=True)
def _(c):
    c.text("5 BUYERS", 960, 380, 130, "amber", underline="amber")
    c.text("HIDING IN PLAIN SIGHT", 960, 560, 70, "chalk", delay=c.d * 0.4)

@B(3, clear=True)
def _(c):
    c.shape(A.badge("EXAMPLE COMPANIES, NAMES HIDDEN", c="muted", fill="dim", tc="chalk", size=36, w=700), 960, 200, 1.0, pop=True)

@B(4)
def _(c):
    c.shape(A.doc(240, 300, title="BUYER RULES", lines=0), 600, 580, 1.0)
    checks(c, ["MANAGED IT PROVIDER", "OFFICES OF 20-200 STAFF", "WITHIN DRIVING DISTANCE"], x=820, y0=440, step=110, size=42, colr="amber", start=0.6)

@B(5, clear=True)
def _(c):
    buyer(c, 1, A.building(fill="blue"), "ACCOUNTING FIRM, 60 PEOPLE", '"Opening our second office"')

@B(6)
def _(c):
    why(c, "NEW OFFICE = NETWORKS, DEVICES, SECURITY")

@B(7, clear=True)
def _(c):
    buyer(c, 2, A.crowd(3, ("teal", "teal", "teal")), "DENTAL GROUP, 6 CLINICS", '"Hiring: IT Coordinator"', 0.7)

@B(8)
def _(c):
    why(c, "ONE IT PERSON, NO IT TEAM")

@B(9, clear=True)
def _(c):
    buyer(c, 3, A.building(fill="amber"), "LAW FIRM", '"...and help staff with computers"')

@B(10)
def _(c):
    why(c, "IT IS A SIDE TASK")

@B(11, clear=True)
def _(c):
    buyer(c, 4, A.factory(), "MANUFACTURER", '"Moving to a cloud system next year"', 0.8)

@B(12)
def _(c):
    why(c, "MIGRATION = PROJECTS = HANDS")

@B(13, clear=True)
def _(c):
    buyer(c, 5, A.building(fill="red"), "MEDICAL PRACTICE", '"New online patient portal"')

@B(14)
def _(c):
    why(c, "MORE SYSTEMS, MORE TO SECURE")

@B(15, clear=True)
def _(c):
    head(c, "A SIMPLE FILTER MISSES THEM")
    for k in range(5):
        c.shape(A.building(fill=("blue", "teal", "amber", "muted", "red")[k]), 470 + k * 245, 520, 0.6, delay=0.3 + k * 0.25, pop=True)
        c.shape(A.say("why", 28, fill="teal", tc="bg"), 490 + k * 245, 380, 1.0, delay=c.d * 0.5 + k * 0.15, pop=True)

@B(16)
def _(c):
    c.shape(A.say('"quote"', 40, fill="teal", tc="bg"), 760, 860, 1.0, delay=0.2, pop=True)
    c.shape(A.chain(), 1000, 860, 1.0, delay=0.5)
    c.text("CHECK IT BEFORE ANY EMAIL", 1090, 860, 40, "green", delay=c.d * 0.5, align="l")

@B(17, clear=True)
def _(c):
    row(c, [A.person("blue"), A.server(), A.envelope()], ["DECISION-MAKER", "ADDRESS VERIFIED", "FIRST LINE FROM EVIDENCE"], y=500, x0=460, step=500, sc=[1.0, 0.8, 1.2])

@B(18, clear=True)
def _(c):
    c.text("NOT MORE CONTACTS", 960, 360, 70, "muted")
    c.text("BETTER REASONS TO REACH OUT", 960, 520, 84, "amber", delay=c.d * 0.4, underline="amber")

@B(19)
def _(c):
    c.text("WANT 5 REAL ONES FOR YOUR IT BUSINESS?", 960, 760, 54, "green", delay=0.3)
