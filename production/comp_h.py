import art as A
from comp import Beats
from cutil import head, checks, badges, row

B = Beats()
TITLE_V = ["How Much Can You", "Pay to Win a Customer?"]

@B(0)
def _(c):
    c.shape(A.person("teal"), 1100, 540, 1.2, pop=True)
    c.shape(A.coin(50), 700, 540, 1.0, delay=0.4, pop=True)
    c.shape(A.qmark(130, "amber"), 820, 380, 1.0, delay=0.8, pop=True)

@B(1)
def _(c):
    c.text("MOST ANSWER IT BACKWARDS", 960, 860, 60, "red", delay=0.3)

@B(2, clear=True)
def _(c):
    c.shape(A.badge("COST PER LEAD", c="red", fill="red", tc="chalk", size=44, w=420), 600, 520, 1.0, pop=True)
    c.shape(A.cross(60), 600, 640, 1.0, delay=0.5)
    c.shape(A.badge("CUSTOMER VALUE", c="green", fill="green", size=44, w=440), 1320, 520, 1.0, delay=c.d * 0.5, pop=True)
    c.shape(A.check(70), 1320, 650, 1.0, delay=c.d * 0.6)

@B(3, clear=True)
def _(c):
    head(c, "CUSTOMER ACQUISITION COST (CAC)")
    c.text("SALES + MARKETING SPEND", 960, 400, 56, "chalk", delay=0.5)
    c.shape(A.arrow(660, 460, 1260, 460, "muted", w=5, bend=0), 0, 0, 1.0, delay=1.0)
    c.text("NEW CUSTOMERS", 960, 520, 56, "chalk", delay=1.2)

@B(4)
def _(c):
    c.text("$10,000 / 5 = $2,000 EACH", 960, 780, 80, "amber", delay=0.3)

@B(5, clear=True)
def _(c):
    head(c, "LIFETIME VALUE (LTV)")
    c.shape(A.person("green"), 560, 540, 1.2, pop=True)
    for k in range(4):
        c.shape(A.coin(36), 820 + k * 110, 540, 1.0, delay=0.6 + k * 0.4, pop=True)

@B(6)
def _(c):
    c.text("$1,000 / MONTH x 24 MONTHS", 960, 780, 60, "chalk", delay=0.2)
    c.text("= $24,000", 960, 900, 90, "green", delay=c.d * 0.5)

@B(7, clear=True)
def _(c):
    head(c, "PUT THEM TOGETHER")
    c.shape(A.scale(), 960, 580, 1.1)

@B(8)
def _(c):
    c.text("LTV : CAC", 960, 860, 60, "chalk", delay=0.2)
    c.text("AT LEAST 3 : 1", 960, 960, 70, "amber", delay=c.d * 0.4)

@B(9, clear=True)
def _(c):
    c.text("$24,000 / 3", 960, 360, 80, "chalk")
    c.text("= UP TO $8,000 PER CUSTOMER", 960, 520, 80, "green", delay=c.d * 0.4, underline="green")

@B(10)
def _(c):
    c.shape(A.badge("A LEAD FOR A FEW HUNDRED?", c="amber", fill="amber", size=40, w=620), 960, 760, 1.0, delay=0.3, pop=True)
    c.text("NOT EXPENSIVE. IF IT'S THE RIGHT CUSTOMER.", 960, 900, 46, "chalk", delay=c.d * 0.5)

@B(11, clear=True)
def _(c):
    head(c, "THE TRAP", "red")
    c.shape(A.warning(150), 960, 480, 1.0, pop=True)

@B(12)
def _(c):
    badges(c, ["SMALLER DEALS", "MORE CHURN", "MORE WORK"], x=480, y0=420, step=130, colr="red", w=320, size=36, tc="chalk")

@B(13)
def _(c):
    c.text("COST PER LEAD", 1300, 400, 44, "chalk", delay=0.1)
    c.shape(A.arrow(1300, 440, 1300, 560, "amber", bend=0), 0, 0, 1.0, delay=0.3)
    c.text("VALUE PER CUSTOMER", 1300, 680, 44, "chalk", delay=c.d * 0.45)
    c.shape(A.arrow(1300, 720, 1300, 960, "red", bend=0), 0, 0, 1.0, delay=c.d * 0.5)

@B(14, clear=True)
def _(c):
    c.text("HOW DO I GET CHEAPER LEADS?", 960, 330, 60, "muted")
    c.shape(A.cross(70), 1460, 330, 1.0, delay=c.d * 0.5)

@B(15)
def _(c):
    c.text("HOW DO I REACH MORE", 960, 500, 66, "green", delay=0.2)
    c.text("OF MY BEST CUSTOMERS?", 960, 590, 66, "green", delay=0.6, underline="green")

@B(16)
def _(c):
    c.shape(A.crowd(3, ("green", "green", "green")), 520, 830, 0.8, pop=True)
    c.shape(A.arrow(700, 830, 900, 830, "amber", bend=0), 0, 0, 1.0, delay=c.d * 0.5)
    c.shape(A.magnifier(60), 1040, 830, 1.0, delay=c.d * 0.6, bob=6)
    c.text("MORE LIKE THEM", 1150, 830, 44, "amber", delay=c.d * 0.7, align="l")

@B(17, clear=True)
def _(c):
    head(c, "HOW PIPELEO TARGETS")
    c.shape(A.crowd(3, ("green", "green", "green")), 480, 540, 0.8)
    c.shape(A.arrow(680, 540, 820, 540, "amber", bend=0), 0, 0, 1.0, delay=0.4)
    c.shape(A.doc(170, 220, title="RULES", lines=4), 960, 540, 1.0, delay=0.6, pop=True)
    c.shape(A.arrow(1100, 540, 1240, 540, "amber", bend=0), 0, 0, 1.0, delay=c.d * 0.5)
    c.shape(A.say('"proof"', 40, fill="teal", tc="bg"), 1440, 520, 1.0, delay=c.d * 0.6, pop=True)

@B(18, clear=True)
def _(c):
    checks(c, ["WHAT IS A CUSTOMER WORTH?", "WHAT CAN YOU AFFORD TO WIN ONE?"], x=480, y0=360, step=150, size=54, colr="amber")

@B(19)
def _(c):
    c.text("THEN SPEND LIKE IT.", 960, 760, 90, "green", delay=0.2)
