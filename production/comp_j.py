import art as A
from comp import Beats
from cutil import head, checks, badges, row

B = Beats()
TITLE_V = ["The Promise We Refuse", "to Make Clients"]

@B(0)
def _(c):
    c.shape(A.badge("20 MEETINGS / MONTH, GUARANTEED", c="amber", fill="amber", size=44, w=780), 960, 420, 1.0, pop=True)

@B(1)
def _(c):
    c.shape(A.shield(130), 960, 680, 1.0, delay=0.2)
    c.text("SOUNDS SAFE", 960, 860, 52, "chalk", delay=0.5)

@B(2, clear=True)
def _(c):
    c.shape(A.badge("GUARANTEED", c="red", fill="red", tc="chalk", size=60, w=520), 960, 480, 1.0, pop=True)
    c.shape(A.cross(110), 960, 480, 1.0, delay=c.d * 0.5)
    c.text("WHY WE SAY NO", 960, 720, 70, "amber", delay=c.d * 0.6)

@B(3, clear=True)
def _(c):
    head(c, "A NUMBER CHANGES THE JOB")
    c.shape(A.gauge(140), 960, 560, 1.0)

@B(4)
def _(c):
    c.shape(A.arrow(1250, 400, 1250, 680, "red", bend=0), 0, 0, 1.0, delay=0.2)
    c.text("LOWER THE BAR", 1250, 760, 50, "red", delay=0.4)

@B(5)
def _(c):
    badges(c, ["BOOK ANYONE", "STRETCH 'GOOD FIT'", "FILL THE CALENDAR"], x=480, y0=400, step=130, colr="red", w=380, size=34, tc="chalk")

@B(6, clear=True)
def _(c):
    c.shape(A.crowd(3, ("teal", "blue", "green"), mood="flat"), 560, 520, 0.9, pop=True)
    c.text("YOUR SALES TEAM", 560, 740, 44, "teal", delay=0.3)
    c.shape(A.cal(21, 21, w=360, h=280), 1300, 520, 1.0, delay=0.5)
    c.text("CALLS THAT WERE NEVER GOING TO BUY", 960, 860, 38, "red", delay=c.d * 0.5)

@B(7)
def _(c):
    c.text("MEETINGS: UP.  PIPELINE: FLAT.", 960, 970, 64, "amber", delay=0.3)

@B(8, clear=True)
def _(c):
    head(c, "WHAT WE PROMISE INSTEAD", "green")

def item(c, n, txt, icon, sc=1.0):
    y = 250 + n * 150
    c.text(f"{n}. {txt}", 320, y, 50, "chalk", delay=0.1, align="l")
    c.shape(icon, 1450, y, sc, delay=0.4, pop=True)

@B(9)
def _(c): item(c, 1, "RULES YOU APPROVE", A.check(60))

@B(10)
def _(c): item(c, 2, "PROOF YOU CAN CHECK", A.chain(), 0.8)

@B(11)
def _(c): item(c, 3, "CAREFUL SENDING, CAPPED PER INBOX", A.shield(70))

@B(12)
def _(c): item(c, 4, "EVERY REPLY READ BY A PERSON", A.say("Interested", 26, fill="green", tc="bg"))

@B(13, clear=True)
def _(c):
    head(c, "5. NOTHING HIDDEN", "green")
    c.shape(A.workspace(560, 360), 820, 560, 1.0, delay=0.3)
    c.shape(A.badge("CSV EXPORT", c="teal", fill="teal", size=40, w=300), 1450, 560, 1.0, delay=c.d * 0.5, pop=True)

@B(14, clear=True)
def _(c):
    c.text("DON'T TAKE OUR WORD FOR IT", 960, 300, 72, "amber", underline="amber")

@B(15)
def _(c):
    row(c, [A.building(), A.say('"quote"', 40, fill="teal", tc="bg"), A.person("blue")], ["COMPANIES", "EVIDENCE", "CONTACTS"], y=560, x0=560, step=400, sc=[0.7, 1.0, 0.8])

@B(16, clear=True)
def _(c):
    c.text("ASK ANY AGENCY:", 960, 320, 60, "chalk")
    c.text("WHAT HAPPENS WHEN THE NUMBER GETS HARD?", 960, 470, 60, "amber", delay=c.d * 0.3, underline="amber")

@B(17)
def _(c):
    c.shape(A.magnifier(70), 960, 700, 1.0, delay=0.2, bob=6)

@B(18, clear=True)
def _(c):
    c.text("A PROMISE YOU CAN CHECK", 960, 380, 84, "green", underline="green")
    c.text("BEATS A NUMBER YOU CAN'T", 960, 540, 64, "chalk", delay=c.d * 0.4)
