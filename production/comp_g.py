import art as A
from comp import Beats
from cutil import head, checks, badges, row

B = Beats()
TITLE_V = ["Hiring an SDR?", "Do This Math First"]

@B(0)
def _(c):
    c.shape(A.person("amber", laptop=True), 600, 540, 1.1, pop=True)
    c.shape(A.jobpost("HIRING"), 1250, 540, 1.0, delay=c.d * 0.5, pop=True)

@B(1)
def _(c):
    c.text("SDR = SALES DEVELOPMENT REP", 960, 880, 52, "amber", delay=0.2)

@B(2, clear=True)
def _(c):
    c.text("THE SALARY IS", 960, 380, 64, "chalk")
    c.text("ONLY THE FIRST LINE", 960, 520, 96, "amber", delay=c.d * 0.5, underline="amber")

@B(3, clear=True)
def _(c):
    head(c, "1. COST")
    c.text("~$80K", 700, 520, 150, "amber", delay=0.5)
    c.text("MEDIAN SDR ON-TARGET EARNINGS (US)", 700, 680, 36, "chalk", delay=0.9)
    c.text("Source: The Bridge Group, 2025", 700, 760, 30, "muted", delay=1.2)

@B(4)
def _(c):
    badges(c, ["+ DATA", "+ SENDING TOOLS", "+ CRM", "+ MANAGER TIME"], x=1380, y0=360, step=120, colr="teal", w=380, size=36)

@B(5, clear=True)
def _(c):
    head(c, "2. TIME")
    c.shape(A.clock(110), 520, 540, 1.0)

@B(6)
def _(c):
    c.shape(A.cal(21, 0, w=420, h=300), 1200, 520, 1.0, delay=0.2)
    c.text("~3 MONTHS TO RAMP", 1200, 760, 56, "amber", delay=c.d * 0.4)

@B(7)
def _(c):
    c.text("AVG TENURE: UNDER 2 YEARS", 960, 920, 56, "red", delay=0.3)

@B(8, clear=True)
def _(c):
    head(c, "3. WHAT NO SPREADSHEET SHOWS")

@B(9)
def _(c):
    checks(c, ["DEFINE WHO TO TARGET", "SET UP DOMAINS + WARM INBOXES", "CHECK THE LISTS"], x=420, y0=340, step=130, size=46, colr="amber")

@B(10)
def _(c):
    c.shape(A.person("amber", mood="flat"), 1500, 560, 1.2, pop=True)
    c.text("= YOU", 1500, 800, 64, "amber", delay=0.4)

@B(11, clear=True)
def _(c):
    head(c, "OUTSOURCING")
    c.shape(A.scale(), 760, 560, 0.9)
    c.text("HIRE", 610, 610, 40, "chalk", delay=0.6)
    c.text("SERVICE", 910, 610, 40, "chalk", delay=0.8)

@B(12)
def _(c):
    badges(c, ["NO RECRUITING", "NO RAMP", "NO STARTING OVER"], x=1400, y0=420, step=120, colr="green", w=380, size=34)

@B(13)
def _(c):
    c.text("ONLY IF THE PARTNER DOES THE HARD PARTS", 960, 900, 46, "amber", delay=0.3)

@B(14, clear=True)
def _(c):
    head(c, "WHEN TO HIRE?")

@B(15)
def _(c):
    checks(c, ["YOU KNOW WHO TO TARGET", "YOUR MESSAGING WORKS", "SOMEONE CAN MANAGE IT"], x=420, y0=340, step=130, size=46)

@B(16)
def _(c):
    c.shape(A.arrow(1080, 600, 1240, 600, "amber", bend=0), 0, 0, 1.0, delay=0.2)
    c.text("NOT YET?", 1290, 520, 56, "amber", delay=0.3, align="l")
    c.text("TEST WITH A PARTNER FIRST", 1290, 610, 40, "chalk", delay=0.6, align="l")

@B(17, clear=True)
def _(c):
    head(c, "WHERE PIPELEO FITS")
    row(c, [A.doc(150, 190, title="RULES", lines=4), A.magnifier(60), A.shield(110), A.crowd(2, ("teal", "blue"))], ["BUYER RULES", "PROOF", "SENDING SETUP", "BUYERS TO YOUR TEAM"], y=520, x0=360, step=400, lsize=34)

@B(18, clear=True)
def _(c):
    c.text("DECIDE WITH THE FULL MATH", 960, 420, 80, "amber", underline="amber")
    c.text("NOT JUST THE SALARY", 960, 580, 56, "chalk", delay=c.d * 0.4)
