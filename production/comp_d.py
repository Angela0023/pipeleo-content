import art as A
from engine import Shape, line_pts
from comp import Beats
from cutil import head, checks, badges, row

B = Beats()
TITLE_V = ["Count the Asks in", "Your Cold Email"]

@B(0)
def _(c):
    d = A.doc(240, 300, title="EMAIL", lines=6)
    c.shape(d, 620, 560, 1.1)
    c.shape(A.check(60), 820, 380, 1.0, delay=c.d * 0.6)
    c.text("LOOKS FINE", 620, 800, 48, "green", delay=c.d * 0.6)

@B(1)
def _(c):
    badges(c, ["INTRODUCTION", "OUR SERVICE", "BOOK A CALL?"], x=1300, y0=380, step=140, colr="teal", w=360, size=36)

@B(2, clear=True)
def _(c):
    c.shape(A.inbox(300, 210, label=None), 960, 600, 1.0)
    c.fly(A.envelope(), (420, 260), (960, 600), delay=0.2, dur=1.0, sc=0.7)
    c.text("NO REPLY", 960, 820, 64, "red", delay=c.d * 0.3)
    head(c, "IT ASKS TOO MUCH", "amber", delay=c.d * 0.6)

@B(3, clear=True)
def _(c):
    head(c, "EVERY REPLY IS A SMALL DECISION")
    c.shape(A.person("teal", mood="flat"), 960, 500, 1.2, pop=True)

@B(4)
def _(c):
    c.text("FIRST, THEY HAVE TO BELIEVE...", 960, 880, 52, "chalk", delay=0.4)

@B(5, clear=True)
def _(c):
    labs = ["I HAVE THIS PROBLEM", "THEY UNDERSTAND IT", "IT'S WORTH MY TIME"]
    third = c.d / 3.2
    for k, t in enumerate(labs):
        x = 560 + k * 400
        c.shape(A.hill(280, 160), x, 600, 1.0, delay=0.2 + k * third)
        c.text(t, x, 780, 38, "amber", delay=0.4 + k * third)

@B(6)
def _(c):
    head(c, "ALL THREE, IN 10 SECONDS")
    c.shape(A.person("teal", mood="sad"), 380, 400, 0.6, pop=True)

@B(7)
def _(c):
    c.shape(A.badge("ARCHIVED", c="red", fill="red", tc="chalk", size=40), 960, 920, 1.0, delay=0.3, pop=True)

@B(8, clear=True)
def _(c):
    head(c, "COUNT THE BELIEFS")
    c.shape(A.doc(240, 300, title="EMAIL", lines=6), 560, 580, 1.0)

@B(9)
def _(c):
    badges(c, ["1  WE'RE CREDIBLE", "2  WE'RE DIFFERENT", "3  YOU HAVE THIS PROBLEM", "4  GIVE US 30 MINUTES"], x=1250, y0=330, step=135, colr="amber", w=520, size=34)

@B(10)
def _(c):
    c.text("= 4", 860, 580, 130, "red", delay=0.2)
    c.text("FROM A STRANGER", 960, 960, 48, "red", delay=c.d * 0.5)

@B(11, clear=True)
def _(c):
    head(c, "ASK FOR ONE THING", "green")
    c.shape(A.hill(320, 120, fill="green"), 960, 620, 1.0, delay=0.4)

@B(12)
def _(c):
    badges(c, ["NEW OFFICE", "HIRING FOR A ROLE", "NEW SYSTEM"], x=480, y0=420, step=120, colr="teal", w=330, size=32)

@B(13)
def _(c):
    c.shape(A.arrow(600, 540, 780, 560, "amber", bend=0), 0, 0, 1.0, delay=0.2)
    c.shape(A.badge("ONE PROBLEM", c="amber", fill="amber", size=34, w=300), 1450, 560, 1.0, delay=c.d * 0.4, pop=True)

@B(14)
def _(c):
    c.shape(A.say("Is this on your radar?", 40, fill="dim"), 1300, 820, 1.0, delay=0.3, pop=True)

@B(15)
def _(c):
    c.shape(A.check(90), 960, 470, 1.0, delay=0.3)
    c.text("EASY TO SAY YES", 640, 860, 48, "green", delay=0.6)

@B(16, clear=True)
def _(c):
    head(c, "START A CONVERSATION FIRST")
    c.shape(A.say("Conversation", 44, fill="green", tc="bg"), 640, 560, 1.0, pop=True)
    c.shape(A.arrow(860, 580, 1120, 580, "amber", bend=0), 0, 0, 1.0, delay=c.d * 0.4)
    c.shape(A.badge("MEETING LATER", c="muted", fill="dim", tc="chalk", size=36, w=340), 1340, 580, 1.0, delay=c.d * 0.5, pop=True)

@B(17, clear=True)
def _(c):
    head(c, "IT HAS TO BE REAL")

@B(18)
def _(c):
    c.shape(A.qmark(170, "red"), 620, 540, 1.0, pop=True)
    c.text("GUESSED", 620, 760, 52, "red", delay=0.3)
    c.shape(A.magnifier(70), 1300, 520, 1.0, delay=c.d * 0.5, bob=6)
    c.text("CHECKED", 1300, 760, 52, "green", delay=c.d * 0.55)

@B(19, clear=True)
def _(c):
    head(c, "HOW PIPELEO DOES IT")
    c.shape(A.browser(), 520, 560, 0.95)
    c.shape(A.say('"quote"', 40, fill="teal", tc="bg"), 980, 430, 1.0, delay=c.d * 0.4, pop=True)
    c.shape(A.chain(), 980, 580, 0.9, delay=c.d * 0.55)
    c.text("PROOF FOR EVERY COMPANY", 760, 820, 44, "green", delay=c.d * 0.6)

@B(20)
def _(c):
    c.shape(A.envelope(), 1420, 560, 1.0, delay=0.2)
    c.text("FIRST LINE: TRUE", 1420, 700, 40, "amber", delay=0.6)

@B(21, clear=True)
def _(c):
    c.shape(A.person("amber", laptop=True), 560, 520, 1.2, pop=True)
    head(c, "A PERSON READS EVERY REPLY")
    c.shape(A.say("Interested!", 40, fill="green", tc="bg"), 720, 270, 1.0, delay=0.6, pop=True)
    c.shape(A.arrow(760, 560, 1120, 560, "amber", bend=-0.15), 0, 0, 1.0, delay=c.d * 0.5)
    c.shape(A.crowd(3, ("teal", "blue", "green")), 1380, 500, 0.85, delay=c.d * 0.6, pop=True)
    c.text("YOUR TEAM", 1380, 740, 48, "teal", delay=c.d * 0.7)

@B(22, clear=True)
def _(c):
    c.text("BEFORE YOUR NEXT COLD EMAIL", 960, 330, 52, "chalk")
    c.text("COUNT THE BELIEFS", 960, 480, 100, "amber", delay=c.d * 0.4, underline="amber")

@B(23)
def _(c):
    c.text("MORE THAN ONE? CUT.", 960, 700, 72, "green", delay=0.3)
