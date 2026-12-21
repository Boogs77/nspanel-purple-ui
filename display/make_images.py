"""Draws the pictures of the purple interface. Usage: python make_images.py (writes into ./images)

The panel is 480x320 but the NSPanel EU bezel hides the right 30 px: backgrounds are drawn at 480 px
and squeezed to 450 px. Needs Pillow and the Segoe UI / Arial fonts of Windows."""
import math, os
from PIL import Image, ImageDraw, ImageFont
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")
W, H = 480, 320
S = 4  # supersampling for smooth edges
BG0, BG1 = (24, 12, 44), (10, 5, 20)
CARD, OFF, BORD = (38, 22, 66), (52, 32, 92), (84, 56, 140)
ON, ACC, TXT, SEC = (124, 58, 237), (196, 181, 253), (243, 238, 255), (178, 156, 240)
WARN, RED = (245, 158, 11), (239, 68, 68)
FD = "C:/Windows/Fonts/"
def font(sz, bold=False): return ImageFont.truetype(FD + ("segoeuib.ttf" if bold else "segoeui.ttf"), sz)

def gradient():
    im = Image.new("RGB", (W, H)); px = im.load()
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(BG0[i] + (BG1[i] - BG0[i]) * t) for i in range(3))
        for x in range(W): px[x, y] = c
    return im

def rrect(im, box, r, fill, outline=None, width=2):
    """antialiased rounded rectangle"""
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    m = Image.new("L", (w * S, h * S), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * S - 1, h * S - 1), r * S, fill=255)
    m = m.resize((w, h), Image.LANCZOS)
    im.paste(Image.new("RGB", (w, h), fill), (x0, y0), m)
    if outline:
        m2 = Image.new("L", (w * S, h * S), 0)
        d = ImageDraw.Draw(m2)
        d.rounded_rectangle((0, 0, w * S - 1, h * S - 1), r * S, fill=255)
        d.rounded_rectangle((width * S, width * S, w * S - 1 - width * S, h * S - 1 - width * S), max(r - width, 1) * S, fill=0)
        m2 = m2.resize((w, h), Image.LANCZOS)
        im.paste(Image.new("RGB", (w, h), outline), (x0, y0), m2)

def text(im, xy, s, sz, col=TXT, bold=False, anchor="la"):
    ImageDraw.Draw(im).text(xy, s, font=font(sz, bold), fill=col, anchor=anchor)

# ---------- vector icons (24x24 grid) ----------
ICONS = {
 "bed":   [("l", [(3,18),(3,11),(5,9),(19,9),(21,11),(21,18)]), ("l", [(3,15),(21,15)]), ("l", [(3,18),(3,20)]), ("l", [(21,18),(21,20)]), ("l", [(7,9),(7,7),(11,7),(11,9)])],
 "lamp":  [("l", [(8,3),(16,3),(19,12),(5,12),(8,3)]), ("l", [(12,12),(12,19)]), ("l", [(8,21),(16,21)])],
 "porch": [("l", [(2,8),(22,8)]), ("l", [(4,8),(4,20)]), ("l", [(20,8),(20,20)]), ("l", [(8,8),(8,20)]), ("l", [(16,8),(16,20)])],
 "house": [("l", [(3,11),(12,3),(21,11)]), ("l", [(5,10),(5,20),(19,20),(19,10)]), ("l", [(10,20),(10,15),(14,15),(14,20)])],
 "tree":  [("l", [(12,22),(12,14)]), ("c", (12,8,6)), ("l", [(12,17),(9,14)]), ("l", [(12,18),(15,15)])],
 "battery":[("l", [(3,8),(18,8),(18,16),(3,16),(3,8)]), ("l", [(20,11),(20,13)]), ("l", [(6,11),(6,13)]), ("l", [(9,11),(9,13)])],
 "note":  [("l", [(9,18),(9,5),(19,3),(19,16)]), ("c", (7,18,2)), ("c", (17,16,2))],
 "power": [("l", [(12,3),(12,12)]), ("a", (12,13,8,-55,235))],
 "shield":[("l", [(12,3),(20,6),(20,12),(12,21),(4,12),(4,6),(12,3)])],
 "moon":  [("a", (12,12,8,-200,70)), ("l", [(8,6),(10,10),(14,13),(18,13)])],
 "gate":  [("l", [(3,20),(3,6)]), ("l", [(21,20),(21,6)]), ("l", [(3,9),(21,9)]), ("l", [(3,15),(21,15)]), ("l", [(8,9),(8,15)]), ("l", [(12,9),(12,15)]), ("l", [(16,9),(16,15)])],
 "door":  [("l", [(6,21),(6,3),(18,3),(18,21)]), ("l", [(4,21),(20,21)]), ("c", (15,12,1))],
 "window":[("l", [(4,4),(20,4),(20,20),(4,20),(4,4)]), ("l", [(12,4),(12,20)]), ("l", [(4,12),(20,12)])],
 "bell":  [("l", [(6,17),(6,11),(9,5),(15,5),(18,11),(18,17),(6,17)]), ("l", [(10,20),(14,20)])],
 "sun":   [("c", (12,12,4.5))] + [("l", [(12+7*math.cos(a*0.7854),12+7*math.sin(a*0.7854)),(12+10*math.cos(a*0.7854),12+10*math.sin(a*0.7854))]) for a in range(8)],
 "cloud": [("l", [(6,18),(18,18),(21,15),(21,13),(18,10),(15,10),(13,7),(9,7),(7,10),(4,12),(3,15),(6,18)])],
 "play":  [("l", [(8,5),(19,12),(8,19),(8,5)])],
 "pause": [("l", [(8,5),(8,19)]), ("l", [(16,5),(16,19)])],
 "prev":  [("l", [(18,5),(9,12),(18,19),(18,5)]), ("l", [(6,5),(6,19)])],
 "next":  [("l", [(6,5),(15,12),(6,19),(6,5)]), ("l", [(18,5),(18,19)])],
 "minus": [("l", [(5,12),(19,12)])],
 "plus":  [("l", [(5,12),(19,12)]), ("l", [(12,5),(12,19)])],
 "thermo":[("l", [(10,14),(10,4),(14,4),(14,14)]), ("c", (12,17,4))],
 "bolt":  [("l", [(13,2),(5,13),(12,13),(11,22),(19,10),(12,10),(13,2)])],
 "car":   [("l", [(4,16),(4,11),(7,7),(17,7),(20,11),(20,16),(4,16)]), ("c", (8,17,1.5)), ("c", (16,17,1.5))],
}
def icon(sz, name, col, sw=1.9):
    k = sz * S / 24.0
    m = Image.new("L", (sz * S, sz * S), 0); d = ImageDraw.Draw(m)
    w = max(int(sw * k), 2)
    for kind, g in ICONS[name]:
        if kind == "l":
            pts = [(x * k, y * k) for x, y in g]
            d.line(pts, fill=255, width=w, joint="curve")
            for p in pts: d.ellipse((p[0]-w/2, p[1]-w/2, p[0]+w/2, p[1]+w/2), fill=255)
        elif kind == "c":
            cx, cy, r = g; d.ellipse(((cx-r)*k, (cy-r)*k, (cx+r)*k, (cy+r)*k), outline=255, width=w)
        elif kind == "a":
            cx, cy, r, a0, a1 = g; d.arc(((cx-r)*k, (cy-r)*k, (cx+r)*k, (cy+r)*k), a0, a1, fill=255, width=w)
    m = m.resize((sz, sz), Image.LANCZOS)
    return Image.new("RGB", (sz, sz), col), m
def put_icon(im, x, y, sz, name, col):
    c, m = icon(sz, name, col); im.paste(c, (x, y), m)

# ---------- common layout ----------
NAV = ["Home", "Lights", "Scenes", "Climate", "House", "Energy"]
NAVICON = ["house", "lamp", "moon", "thermo", "door", "bolt"]
def base(title, active=None, preview=False, time="21:42"):
    im = gradient()
    text(im, (16, 6), title, 20, ACC, True)
    if preview: text(im, (464, 8), time, 17, TXT, True, "ra")
    rrect(im, (0, 274, 480, 320), 0, CARD)
    ImageDraw.Draw(im).line((0, 274, 480, 274), fill=BORD, width=1)
    for i, n in enumerate(NAV):
        x0 = i * 80
        if i == active:
            rrect(im, (x0 + 5, 279, x0 + 75, 316), 9, OFF, BORD, 1)
        col = TXT if i == active else SEC
        put_icon(im, x0 + 29, 282, 22, NAVICON[i], col)
        text(im, (x0 + 40, 305), n, 11, col, i == active, "mm")
    return im

def tile(im, box, name, sub=None, on=False, r=12, sz=17):
    rrect(im, box, r, ON if on else CARD, ACC if on else BORD, 1)
    x0, y0, x1, y1 = box
    text(im, (x0 + 14, y0 + (10 if sub else (y1 - y0) // 2 - 12)), name, sz, TXT, True)
    if sub: text(im, (x0 + 14, y0 + 10 + sz + 6), sub, 12, ACC if on else SEC)

def save(im, name, d="backgrounds"):
    if im.size == (W, H):
        out = Image.new("RGB", (W, H), (0, 0, 0))
        out.paste(im.convert("RGB").resize((450, H), Image.LANCZOS), (0, 0))
        im = out
    p = os.path.join(OUT, d); os.makedirs(p, exist_ok=True); im.convert("RGB").save(os.path.join(p, name + ".png"))

def pages(preview):
    sfx = "_preview" if preview else ""
    d = "preview" if preview else "backgrounds"
    # 00 Home
    im = base("Home", 0, preview)
    rrect(im, (330, 44, 468, 160), 14, CARD, BORD, 1)
    for i, (k, v) in enumerate((("Alarm", ""), ("Lights on", ""), ("Openings", ""))):
        rrect(im, (12 + i * 156, 176, 12 + i * 156 + 148, 258), 12, CARD, BORD, 1)
        text(im, (24 + i * 156, 186), k, 12, SEC)
    if preview:
        text(im, (16, 44), "21:42", 76, TXT, True); text(im, (20, 136), "Sunday 20 December", 18, ACC)
        text(im, (344, 54), "12.4°", 34, TXT, True); text(im, (344, 100), "feels like 10.8°", 12, SEC); text(im, (344, 120), "Partly cloudy", 12, TXT)
        for i, v in enumerate(("Armed", "3", "All closed")): text(im, (24 + i * 156, 212), v, 20, TXT, True)
    save(im, "p00_home", d)
    # 01 Lights (the button icons are separate pictures)
    im = base("Lights", 1, preview); save(im, "p01_lights", d)
    # 02 Scenes
    im = base("Scenes", 2, preview)
    sc = [("Night", "All off except the garden"), ("Day", "All off, alarm on"), ("All off", "Turns off every light"), ("Arriving", "Disarms, porch light on")]
    for i, (n, s) in enumerate(sc):
        x = 12 + (i % 2) * 234; y = 44 + (i // 2) * 114
        tile(im, (x, y, x + 222, y + 106), n, s, i == 3, 14, 22)
    save(im, "p02_scenes", d)
    # 03 Climate
    im = base("Climate", 3, preview)
    rrect(im, (12, 60, 112, 160), 16, OFF, BORD, 1); put_icon(im, 38, 86, 48, "minus", TXT)
    rrect(im, (368, 60, 468, 160), 16, ON, ACC, 1); put_icon(im, 394, 86, 48, "plus", TXT)
    for i, n in enumerate(("Auto", "Comfort", "Eco", "Off")):
        x = 12 + i * 114
        rrect(im, (x, 204, x + 108, 256), 10, ON if i == 0 else CARD, ACC if i == 0 else BORD, 1)
        text(im, (x + 54, 230), n, 16, TXT, True, "mm")
    if preview:
        text(im, (240, 44), "Target", 13, SEC, False, "ma"); text(im, (240, 62), "21.0°", 60, TXT, True, "ma"); text(im, (240, 140), "Now 20.5°", 13, ACC, False, "ma")
    save(im, "p03_climate", d)
    # 04 Alarm
    im = base("Alarm", 4, preview)
    rrect(im, (12, 44, 232, 258), 14, CARD, BORD, 1); text(im, (28, 58), "Status", 13, SEC)
    al = [("Home", "Arm"), ("Night", "Arm"), ("Away", "Arm"), ("Disarm", "No code")]
    for i, (n, s) in enumerate(al):
        x = 244 + (i % 2) * 118; y = 44 + (i // 2) * 110
        rrect(im, (x, y, x + 110, y + 104), 12, ON if i == 0 else OFF, ACC if i == 0 else (WARN if i == 3 else BORD), 1)
        text(im, (x + 55, y + 44), n, 17, TXT, True, "mm"); text(im, (x + 55, y + 70), s, 11, WARN if i == 3 else ACC, False, "mm")
    if preview: text(im, (28, 100), "Armed", 34, TXT, True); text(im, (28, 150), "Home mode", 16, ACC)
    save(im, "p04_alarm", d)
    # 05 House (rows with an action)
    im = base("House", 4, preview)
    rows = [("Gate", "Closed", "Open"), ("Front door", "Closed", ""), ("Windows", "All closed", ""), ("Intercom", "No calls", "Open gate")]
    for i, (n, s, b) in enumerate(rows):
        y = 42 + i * 58
        rrect(im, (12, y, 468, y + 52), 10, CARD, BORD, 1)
        text(im, (26, y + 6), n, 16, TXT, True)
        if preview: text(im, (26, y + 28), s, 12, ACC)
        if b:
            rrect(im, (354, y + 8, 456, y + 44), 8, ON, None); text(im, (405, y + 26), b, 14 if len(b) < 8 else 12, TXT, True, "mm")
    save(im, "p05_house", d)
    # 06 Music
    im = base("Music", 0, preview)
    rrect(im, (12, 44, 140, 172), 12, OFF, BORD, 1); put_icon(im, 52, 84, 48, "note", SEC)
    for i, (ic, a) in enumerate((("prev", 0), ("play", 1), ("next", 0))):
        x = 152 + i * 104
        rrect(im, (x, 128, x + 96, 172), 10, ON if a else OFF, ACC if a else BORD, 1); put_icon(im, x + 36, 138, 24, ic, TXT)
    rrect(im, (152, 100, 468, 108), 4, OFF)
    for i, n in enumerate(("Mix 1", "Mix 2", "Mix 3", "Mix 4")):
        x = 12 + i * 117
        rrect(im, (x, 190, x + 111, 240), 10, ON if i == 0 else CARD, ACC if i == 0 else BORD, 1); text(im, (x + 55, 215), n, 15, TXT, True, "mm")
    rrect(im, (12, 246, 60, 268), 6, OFF, BORD, 1); text(im, (36, 257), "−", 16, TXT, True, "mm")
    rrect(im, (420, 246, 468, 268), 6, OFF, BORD, 1); text(im, (444, 257), "+", 16, TXT, True, "mm")
    if preview: text(im, (152, 48), "Track title", 20, TXT, True); text(im, (152, 76), "Artist", 14, ACC)
    save(im, "p06_music", d)
    # 07 Energy
    im = base("Energy", 5, preview)
    en = [("Solar", "bolt"), ("Home load", "house"), ("Grid", "bolt"), ("Battery", "battery")]
    for i, (n, ic) in enumerate(en):
        x = 12 + (i % 2) * 234; y = 44 + (i // 2) * 114
        rrect(im, (x, y, x + 222, y + 106), 14, CARD, BORD, 1); text(im, (x + 16, y + 10), n, 14, SEC)
        put_icon(im, x + 182, y + 10, 24, ic, WARN if i == 0 else ACC)
        if preview: text(im, (x + 16, y + 44), ("3.2 kW", "1.1 kW", "2.1 kW", "78%")[i], 36, WARN if i == 0 else TXT, True)
    save(im, "p07_energy", d)
    # 08 Notification, 09 Alarm triggered, 10 Boot, 11 Weather
    for nm, bord, ttl in (("p08_notification", WARN, "Notification"), ("p09_alarm", RED, "ALARM")):
        im = gradient()
        if nm.endswith("alarm"):
            im = Image.new("RGB", (W, H), (60, 8, 14))
        rrect(im, (16, 16, 464, 304), 18, CARD if not nm.endswith("alarm") else (90, 14, 24), bord, 3)
        text(im, (36, 28), ttl, 22, bord, True)
        rrect(im, (150, 250, 330, 292), 12, ON, None); text(im, (240, 271), "Ok", 18, TXT, True, "mm")
        save(im, nm, d)
    im = gradient(); put_icon(im, 192, 70, 96, "house", ACC); text(im, (240, 190), "NSPanel", 28, TXT, True, "ma")
    rrect(im, (90, 262, 390, 270), 4, OFF); save(im, "p10_boot", d)
    im = base("Weather", 0, preview)
    rrect(im, (16, 48, 196, 260), 16, CARD, BORD, 1)
    save(im, "p11_weather", d)

def tiles():
    names = [("bed", "1"), ("bed", "2"), ("bed", "3"), ("lamp", "4"), ("porch", "5"), ("house", "6"), ("tree", "7"), ("power", "all_off")]
    for ic, n in names:
        for on in (0, 1):
            im = Image.new("RGB", (85, 85), BG0)
            rrect(im, (0, 0, 85, 85), 14, ON if on else CARD, ACC if on else BORD, 2)
            put_icon(im, 19, 14, 47, ic, TXT if on else SEC)
            save(im, f"light_{n}_{'on' if on else 'off'}", "buttons")

SIZE = 150  # icon side in panel pixels
SUN, CLOUD, DARK = (251, 191, 36), (226, 220, 245), (150, 135, 190)
RAIN, SNOW, MOON = (96, 165, 250), (240, 249, 255), (196, 181, 253)

class Icon:
    """drawing on a 100x100 grid, supersampled"""
    def __init__(self):
        self.im = Image.new("RGB", (SIZE * S, SIZE * S), CARD)
        self.d = ImageDraw.Draw(self.im)
        self.k = SIZE * S / 100.0
    def circle(self, x, y, r, col):
        k = self.k
        self.d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=col)
    def line(self, pts, col, w):
        k = self.k
        self.d.line([(x * k, y * k) for x, y in pts], fill=col, width=int(w * k), joint="curve")
        for x, y in (pts[0], pts[-1]):
            self.circle(x, y, w / 2.0, col)
    def sun(self, x, y, r):
        for i in range(8):
            a = i * math.pi / 4
            self.line([(x + r * 1.4 * math.cos(a), y + r * 1.4 * math.sin(a)),
                       (x + r * 1.9 * math.cos(a), y + r * 1.9 * math.sin(a))], SUN, r * 0.28)
        self.circle(x, y, r, SUN)
    def moon(self, x, y, r):
        self.circle(x, y, r, MOON)
        self.circle(x + r * 0.55, y - r * 0.4, r * 0.85, CARD)
    def cloud(self, x, y, s, col):
        k = self.k
        self.circle(x - 18 * s, y + 4 * s, 14 * s, col)
        self.circle(x, y - 6 * s, 21 * s, col)
        self.circle(x + 21 * s, y + 3 * s, 15 * s, col)
        self.d.rounded_rectangle(((x - 32 * s) * k, (y + 2 * s) * k, (x + 36 * s) * k, (y + 18 * s) * k), 8 * s * k, fill=col)
    def done(self):
        return self.im.resize((SIZE, SIZE), Image.LANCZOS)

def draw(kind):
    i = Icon()
    if kind == "sunny":
        i.sun(50, 50, 22)
    elif kind == "clear_night":
        i.moon(48, 50, 32)
        for x, y in ((80, 24), (86, 52), (70, 74)):
            i.circle(x, y, 2.5, SNOW)
    elif kind == "cloudy":
        i.cloud(62, 36, 0.8, DARK); i.cloud(46, 54, 1.1, CLOUD)
    elif kind == "partly_cloudy":
        i.sun(62, 36, 17); i.cloud(44, 60, 1.0, CLOUD)
    elif kind == "fog":
        i.cloud(50, 30, 1.0, CLOUD)
        for y, a, b in ((62, 16, 78), (74, 26, 88), (86, 18, 72)):
            i.line([(a, y), (b, y)], DARK, 6)
    elif kind == "rain":
        i.cloud(50, 36, 1.15, CLOUD)
        for x in (28, 46, 64, 80):
            i.line([(x, 66), (x - 7, 84)], RAIN, 5.5)
    elif kind == "storm":
        i.cloud(50, 34, 1.15, DARK)
        i.d.polygon([(x * i.k, y * i.k) for x, y in ((54, 52), (38, 74), (50, 74), (43, 94), (66, 66), (53, 66), (62, 52))], fill=SUN)
        for x in (28, 80):
            i.line([(x, 66), (x - 6, 80)], RAIN, 5)
    elif kind == "snow":
        i.cloud(50, 34, 1.15, CLOUD)
        for x, y in ((28, 68), (52, 72), (76, 68), (40, 88), (64, 88)):
            for a in range(3):
                dx, dy = 6 * math.cos(a * math.pi / 3), 6 * math.sin(a * math.pi / 3)
                i.line([(x - dx, y - dy), (x + dx, y + dy)], SNOW, 2.4)
    elif kind == "wind":
        for y, a, b in ((34, 12, 66), (52, 20, 84), (70, 12, 56)):
            i.line([(a, y), (b, y)], CLOUD, 6)
            i.line([(b, y), (b + 7, y - 3), (b + 8, y - 9), (b + 3, y - 12), (b - 2, y - 9)], CLOUD, 6)
    return i.done()

KINDS = ["sunny", "clear_night", "partly_cloudy", "cloudy", "fog", "rain", "storm", "snow", "wind"]

if __name__ == "__main__":
    pages(False)
    pages(True)
    tiles()
    for k in KINDS:
        save(draw(k), k, "weather")
    print("done")
