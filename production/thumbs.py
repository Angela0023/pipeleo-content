import cairocffi as cairo, sys
sys.path.insert(0, "/home/claude/pv")
from engine import text, draw_shape, col, PAL
import art as A
W, H = 1280, 720
T = {
 "Pipeleo_Same_1000_Prospects": ("SAME 1,000", "PROSPECTS?", lambda: A.inbox(300, 210, label=None), 1.1),
 "Pipeleo_Cold_Email_Deliverability": ("PERFECT EMAIL.", "STILL SPAM.", lambda: A.warning(170), 1.3),
 "Pipeleo_Choosing_A_Lead_Gen_Agency": ("ASK THIS", "BEFORE YOU SIGN", lambda: A.doc(200, 260, title="CONTRACT", lines=4), 1.3),
 "Pipeleo_Cold_Email_Asks_Too_Much": ("COUNT THE", "ASKS", lambda: A.envelope(), 2.4),
 "Pipeleo_Proof_Of_Fit": ("PROVE IT", "BEFORE YOU EMAIL", lambda: A.magnifier(90), 1.2),
 "Pipeleo_First_14_Days": ("YOUR FIRST", "14 DAYS", lambda: A.cal(14, 9, w=330, h=250), 1.1),
 "Pipeleo_SDR_vs_Outsourcing": ("THE SDR MATH", "NOBODY DOES", lambda: A.person("amber", laptop=True), 1.5),
 "Pipeleo_CAC_vs_LTV": ("WHAT CAN YOU", "PAY PER CUSTOMER?", lambda: A.coin(100), 1.1),
 "Pipeleo_What_We_Wont_Promise": ("THE PROMISE", "WE REFUSE", lambda: A.shield(190), 1.2),
}
logo = cairo.ImageSurface.create_from_png("/home/claude/pv/logo.png")
for name, (l1, l2, mk, sc) in T.items():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    c.set_source_rgb(*[v / 255 for v in PAL["bg"]]); c.paint()
    c.save(); c.translate(40, 34); c.scale(110 / logo.get_width(), 110 / logo.get_height()); c.set_source_surface(logo, 0, 0); c.paint(); c.restore()
    text(c, l1, 60, 330, 104, "chalk", align="l")
    text(c, l2, 60, 470, 104 if len(l2) < 12 else 78, "amber", align="l")
    c.set_source_rgba(*col("brand")); c.rectangle(60, 560, 220, 12); c.fill()
    c.save(); c.translate(1080, 370); c.scale(sc, sc); draw_shape(c, mk(), 1.0); c.restore()
    s.write_to_png(f"/home/claude/hub/thumbs3/{name}.png")
print("ok")
