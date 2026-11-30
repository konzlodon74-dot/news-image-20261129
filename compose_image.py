#!/usr/bin/env python3
"""Draw entry.png: Sunday 29 November 2026 — the world in one image (FINAL full-day edition)."""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

def font(size, bold=False, mono=False):
    if mono:
        name = "DejaVuSansMono-Bold.ttf" if bold else "DejaVuSansMono.ttf"
    else:
        name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

# palette
BG = (13, 20, 38)
PANEL = (22, 32, 56)
PANEL2 = (28, 40, 68)
GOLD = (245, 197, 66)
TEAL = (45, 212, 191)
RED = (248, 113, 113)
WHITE = (255, 255, 255)
MUTED = (148, 163, 184)
LIGHT = (226, 232, 240)
TAG_COLORS = {"OFFICIAL": (34, 197, 94), "CONFIRMED": (59, 130, 246), "REPORTED": (245, 158, 11)}

# lead cards: (num, headline, big, source, tag, icon, color)
LEAD = [
    ("1", "Spain: right coalition wins, Sánchez concedes", "187 seats", "The Guardian", "CONFIRMED", "ballot", GOLD),
    ("6", "Ukraine orders Saab Giraffe 1X radars", "€450M", "Saab / Ukraine MoD", "OFFICIAL", "radar", TEAL),
    ("14", "Bundestag passes 2027 budget incl. Ukraine aid", "€12B", "Bundestag", "OFFICIAL", "euro", GOLD),
    ("22", "Russia claims record drone interceptions", "1,017 drones", "Russian MoD claim", "REPORTED", "drone", RED),
    ("9", "Kamchatka earthquake", "M6.7", "USGS-style reports", "OFFICIAL", "quake", RED),
    ("10", "Quake off LA coast — strongest in 12 years", "M5.0", "US reports", "REPORTED", "quake", RED),
    ("2", "Afghanistan school blast, Kunar", "10 killed · 110 injured", "NewsDataHub", "REPORTED", "alert", RED),
    ("15", "Kenya cult leader convicted over deaths", "100+ deaths", "Kenyan court reports", "CONFIRMED", "scale", GOLD),
    ("17", "Jharkhand highway crash", "13 killed", "Indian press / PMO", "OFFICIAL", "alert", RED),
    ("19", "China Nov manufacturing PMI edges up", "49.4 PMI", "Nat. Bureau of Statistics", "OFFICIAL", "chart", TEAL),
    ("21", "China court: Tetra Pak record damages", "¥492M", "Supreme People's Court", "CONFIRMED", "scale", GOLD),
    ("28", "Cricket: NZ lead India, Jurel 88", "243-run lead", "match reports", "CONFIRMED", "trophy", TEAL),
    ("30", "Ramayana Part One box office, 3 weeks", "₹963 crore", "trade reports", "REPORTED", "film", GOLD),
]

ALSO = [
    ("3", "Israel approves pilot foreign force into Gaza", "The National / Al Jazeera", "CONFIRMED"),
    ("4", "Israeli strike kills 2 MSF aid workers in Gaza", "MSF", "CONFIRMED"),
    ("5", "Iran used Starlink vs US forces, Musk outraged", "Washington Post", "REPORTED"),
    ("7", "Zelensky: ready to negotiate ceasefire on front lines", "President Zelensky", "OFFICIAL"),
    ("8", "Russia-linked sabotage in Europe up sharply +16%", "security report", "REPORTED"),
    ("11", "Taiwan elections: DPP wins 10 of 22; China insists", "Taiwan CEC reports", "CONFIRMED"),
    ("12", "Shenzhou 23 + Pakistani astronaut begins return", "China space reports", "REPORTED"),
    ("13", "UN court rejects Argentina bid on Falklands drilling", "UN tribunal", "CONFIRMED"),
    ("16", "India delimitation bill: Centre claims 371 MPs", "Indian press", "REPORTED"),
    ("18", "Delhi e-rickshaw parking fire — 4 killed", "Indian press", "REPORTED"),
    ("20", "S. Korea reviews ₩10.76T stabilization fund", "SBS", "REPORTED"),
    ("23", "Trump family crypto token loses −50%+ overnight", "market reports", "REPORTED"),
    ("24", "F1 Qatar GP qualifying: Russell pole, Mercedes lockout", "F1 / Al Jazeera", "CONFIRMED"),
    ("25", "Alavés stuns Real Madrid 2–1, Bellingham sent off", "La Liga reports", "CONFIRMED"),
    ("26", "Bayern 0–0 at Hamburg; Schalke routed 8–1", "Bundesliga reports", "CONFIRMED"),
    ("27", "Davis Cup: Italy beats Czech Republic 2–1, final", "Davis Cup", "CONFIRMED"),
    ("29", "CAT 2026 exam in 3 slots, 170+ cities, 68 Qs", "IIM Indore", "OFFICIAL"),
    ("31", "Mexico & Canada qualify: WWC 2027 + LA 2028", "CONCACAF", "CONFIRMED"),
    ("32", "Bukele ultimatum to Haitian gangs: 4 technicians", "President Bukele", "OFFICIAL"),
]

TIMELINE = [
    (2, "Kamchatka M6.7"), (5, "Shenzhou return"), (8, "China PMI 49.4"), (10, "Kenya verdict"),
    (12, "Bundestag €12B"), (14, "Gaza pilot force"), (16, "LA M5.0"), (18, "Russell pole"),
    (20, "Alavés 2–1"), (22, "Spain 187 seats"),
]

NUMBERS = [("187", "Spain seats"), ("€450M", "Saab radars"), ("€12B", "DE budget"), ("1,017", "drones claimed"),
           ("M6.7", "Kamchatka"), ("49.4", "China PMI"), ("₹963cr", "Ramayana"), ("243", "NZ lead")]

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def draw_icon(d, cx, cy, r, kind, color):
    d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=color, width=2)
    if kind == "ballot":
        d.rectangle([cx-7, cy-2, cx+7, cy+8], outline=color, width=2)
        d.line([cx-4, cy-8, cx+4, cy-8], fill=color, width=2)
    elif kind == "radar":
        for rr in (4, 8, 12):
            d.arc([cx-rr, cy-rr, cx+rr, cy+rr], start=200, end=340, fill=color, width=2)
        d.ellipse([cx-2, cy-2, cx+2, cy+2], fill=color)
    elif kind == "euro":
        d.text((cx, cy), "€", font=font(16, True), fill=color, anchor="mm")
    elif kind == "drone":
        d.line([cx-8, cy, cx+8, cy], fill=color, width=2); d.line([cx, cy-8, cx, cy+8], fill=color, width=2)
        d.ellipse([cx-3, cy-3, cx+3, cy+3], fill=color)
    elif kind == "quake":
        pts = [(cx-11, cy), (cx-5, cy-7), (cx, cy+7), (cx+5, cy-7), (cx+11, cy)]
        d.line(pts, fill=color, width=2)
    elif kind == "alert":
        d.polygon([(cx, cy-11), (cx-10, cy+8), (cx+10, cy+8)], outline=color, width=2)
        d.text((cx, cy+1), "!", font=font(13, True), fill=color, anchor="mm")
    elif kind == "scale":
        d.line([cx, cy-10, cx, cy+8], fill=color, width=2); d.line([cx-9, cy-6, cx+9, cy-6], fill=color, width=2)
        d.arc([cx-13, cy-6, cx-5, cy+4], start=0, end=180, fill=color, width=2)
        d.arc([cx+5, cy-6, cx+13, cy+4], start=0, end=180, fill=color, width=2)
    elif kind == "chart":
        d.line([cx-10, cy+8, cx+10, cy+8], fill=color, width=2)
        for i, h in enumerate((5, 9, 7, 13)):
            x = cx - 8 + i * 5
            d.rectangle([x, cy+8-h, x+3, cy+8], fill=color)
    elif kind == "trophy":
        d.rectangle([cx-6, cy-9, cx+6, cy+2], outline=color, width=2)
        d.line([cx, cy+2, cx, cy+7], fill=color, width=2); d.line([cx-5, cy+9, cx+5, cy+9], fill=color, width=2)
    elif kind == "film":
        d.rectangle([cx-9, cy-7, cx+9, cy+7], outline=color, width=2)
        d.polygon([(cx-3, cy-4), (cx-3, cy+4), (cx+5, cy)], fill=color)

def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # header
    d.rectangle([0, 0, W, 62], fill=(8, 12, 26))
    d.rectangle([0, 62, W, 65], fill=GOLD)
    d.text((512, 22), "SUNDAY 29 NOVEMBER 2026 — THE WORLD IN ONE IMAGE", font=font(24, True), fill=WHITE, anchor="mm")
    d.text((512, 48), "FINAL full-day edition  •  all times UTC  •  32 stories first reported 29 Nov 2026 (UTC)", font=font(13), fill=GOLD, anchor="mm")

    # lead cards: rows of 5 / 4 / 4
    rows = [(LEAD[0:5], 5), (LEAD[5:9], 4), (LEAD[9:13], 4)]
    y = 74
    for cards, n in rows:
        cw = (1024 - 24 - (n - 1) * 8) // n
        ch = 138
        for i, (num, head, big, src, tag, icon, color) in enumerate(cards):
            x = 12 + i * (cw + 8)
            d.rounded_rectangle([x, y, x+cw, y+ch], radius=8, fill=PANEL, outline=(51, 65, 85), width=1)
            d.rectangle([x, y, x+cw, y+4], fill=color)
            # number badge + icon
            d.ellipse([x+8, y+10, x+30, y+32], fill=color)
            d.text((x+19, y+21), num, font=font(11, True), fill=(8, 12, 26), anchor="mm")
            draw_icon(d, x+cw-22, y+22, 13, icon, color)
            # big number
            bf = font(20 if len(big) <= 12 else 16, True)
            d.text((x+10, y+38), big, font=bf, fill=WHITE)
            # headline
            hf = font(10.5, True) if hasattr(font, "x") else font(11, True)
            lines = wrap(d, head, font(11, True), cw - 16)[:3]
            ty = y + 64
            for ln in lines:
                d.text((x+10, ty), ln, font=font(11, True), fill=LIGHT); ty += 14
            # source + tag
            d.text((x+10, y+ch-18), src, font=font(8.5), fill=MUTED)
            tc = TAG_COLORS[tag]
            tw = d.textlength(tag, font=font(8, True)) + 8
            d.rounded_rectangle([x+cw-tw-6, y+ch-20, x+cw-6, y+ch-6], radius=4, fill=tc)
            d.text((x+cw-tw/2-6, y+ch-13), tag, font=font(8, True), fill=(8, 12, 26), anchor="mm")
        y += ch + 8

    # map strip
    my = y + 2
    d.rounded_rectangle([12, my, 1012, my+112], radius=8, fill=PANEL, outline=(51, 65, 85), width=1)
    d.text((22, my+8), "WHERE IT HAPPENED — pins match card numbers", font=font(11, True), fill=GOLD)
    # simplified continents (polygons, equirect-ish)
    land = (38, 58, 92)
    polys = [
        [(60, 30), (200, 22), (260, 45), (230, 75), (150, 85), (80, 70)],          # N America
        [(250, 78), (300, 80), (310, 100), (280, 108), (255, 95)],                  # S America
        [(450, 28), (560, 25), (580, 50), (520, 60), (460, 55)],                    # Europe
        [(480, 62), (560, 60), (575, 90), (530, 105), (495, 88)],                   # Africa
        [(580, 28), (820, 24), (880, 45), (840, 75), (680, 80), (600, 60)],         # Asia
        [(830, 82), (900, 80), (915, 98), (860, 102)],                              # Australia
    ]
    for p in polys:
        d.polygon([(x, my + yy) for x, yy in p], fill=land, outline=(71, 85, 105))
    pins = [("1", 478, 48), ("6", 545, 42), ("14", 505, 40), ("22", 640, 38), ("9", 870, 38),
            ("10", 105, 55), ("2", 690, 52), ("15", 545, 80), ("17", 720, 58), ("19", 790, 55),
            ("21", 798, 62), ("28", 872, 92), ("30", 725, 68)]
    for num, px, py in pins:
        d.ellipse([px-9, my+py-9, px+9, my+py+9], fill=GOLD, outline=(8, 12, 26), width=1)
        d.text((px, my+py), num, font=font(8, True), fill=(8, 12, 26), anchor="mm")
    d.text((990, my+96), "simplified map", font=font(8), fill=MUTED, anchor="rm")

    # timeline strip
    ty = my + 120
    d.rounded_rectangle([12, ty, 1012, ty+58], radius=8, fill=PANEL, outline=(51, 65, 85), width=1)
    d.text((22, ty+6), "UTC TIMELINE — 29 NOV (approximate reported times)", font=font(11, True), fill=GOLD)
    lx0, lx1, ly = 40, 984, ty + 40
    d.line([lx0, ly, lx1, ly], fill=MUTED, width=2)
    for h in range(0, 25, 4):
        x = lx0 + (lx1 - lx0) * h // 24
        d.line([x, ly-4, x, ly+4], fill=MUTED, width=1)
        d.text((x, ly+12), f"{h:02d}:00", font=font(8), fill=MUTED, anchor="mm")
    for h, label in TIMELINE:
        x = lx0 + (lx1 - lx0) * h // 24
        d.ellipse([x-4, ly-4, x+4, ly+4], fill=TEAL)
        d.text((x, ty+24), label, font=font(8, True), fill=LIGHT, anchor="mm")

    # day in numbers
    ny = ty + 66
    d.rounded_rectangle([12, ny, 1012, ny+62], radius=8, fill=(8, 12, 26), outline=GOLD, width=1)
    d.text((22, ny+6), "DAY IN NUMBERS", font=font(11, True), fill=GOLD)
    nw = 1000 // len(NUMBERS)
    for i, (big, label) in enumerate(NUMBERS):
        cx = 12 + i * nw + nw // 2
        d.text((cx, ny+32), big, font=font(20, True), fill=WHITE, anchor="mm")
        d.text((cx, ny+52), label, font=font(9), fill=MUTED, anchor="mm")

    # also today: 19 stories in 2 columns
    ay = ny + 70
    d.rounded_rectangle([12, ay, 1012, ay+168], radius=8, fill=PANEL, outline=(51, 65, 85), width=1)
    d.text((22, ay+8), "ALSO TODAY — 19 more stories (32 total)", font=font(11, True), fill=GOLD)
    col_w = 492
    for i, (num, head, src, tag) in enumerate(ALSO):
        col = i % 2
        row = i // 2
        x = 20 + col * col_w
        yy = ay + 28 + row * 14
        d.text((x, yy), f"#{num}", font=font(9, True), fill=GOLD)
        txt = f"{head}  —  {src}"
        # truncate to fit
        while d.textlength(txt, font=font(9)) > col_w - 60 and len(txt) > 10:
            txt = txt[:-1]
        d.text((x+30, yy), txt, font=font(9), fill=LIGHT)
        tc = TAG_COLORS[tag]
        d.text((x+col_w-52, yy), tag, font=font(7, True), fill=tc)

    # footer date check
    fy = ay + 176
    d.rectangle([0, fy, W, H], fill=(8, 12, 26))
    d.rectangle([0, fy, W, fy+3], fill=RED)
    d.text((14, fy+8), "DATE CHECK — all 32 stories first reported 29 Nov 2026 (UTC). Excluded:", font=font(10, True), fill=RED)
    excl = [
        "• Israel Gaza force full-cabinet follow-ups dated 30 Nov (Al Jazeera) — excluded",
        "• US Commerce SI-export notice dated 30 Nov — excluded",
        "• Sánchez 'sad night' analysis pieces dated 30 Nov — excluded (result itself counted above)",
    ]
    ey = fy + 26
    for line in excl:
        d.text((14, ey), line, font=font(9), fill=LIGHT); ey += 14
    d.text((1010, H-16), "Sources named per story  •  FINAL full-day edition", font=font(8), fill=MUTED, anchor="rm")

    img.save(OUT)
    print(f"saved {OUT} {img.size} stories=32 lead=13 also=19")

if __name__ == "__main__":
    main()
