#!/usr/bin/env python3
"""Compose entry.png for news-image-20261129 (Sunday 29 November 2026).

Draws one 1024x1024 PNG: header, 13 illustrated cards, compact headline
lines, a world map with numbered pins, a UTC timeline strip, a
"Day in numbers" strip and a DATE CHECK footer. PIL only.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (13, 22, 40)
PANEL = (22, 36, 62)
CARD = (27, 45, 76)
INK = (240, 245, 255)
MUT = (168, 188, 216)
ACC = (255, 196, 64)
GRN = (88, 214, 141)
RED = (255, 107, 107)
BLU = (96, 165, 250)

# (number, big number, headline, source, tag, pin xy on map)
CARDS = [
    ("1", "38.7M", "Spain votes today: 350 seats, 176 for majority", "Reuters / NPR", "REPORTED", (492, 150)),
    ("2", "62%", "Taiwan: KMT wins 11/22 posts; nuclear referendum passes", "AP recap", "REPORTED", (800, 205)),
    ("3", "10 dead", "Kunar blast by school: 110 wounded, mostly children", "The Hindu", "CONFIRMED", (655, 185)),
    ("4", "M5.0", "Quake off California coast rattles Los Angeles", "USGS", "OFFICIAL", (105, 175)),
    ("5", "2-0", "Davis Cup: Spain beat Britain, final v Italy today", "The Hindu", "CONFIRMED", (498, 158)),
    ("6", "2-2", "Chess WC Game 4: fourth straight draw, Gukesh-Sindarov", "Sportstar", "CONFIRMED", (640, 240)),
    ("7", "PM first", "Israel: Netanyahu offers Eisenkot first turn as PM", "BBC / NYT", "REPORTED", (565, 195)),
    ("8", "Cloud One", "Hackers breach US Air Force flagship cloud platform", "Reuters", "REPORTED", (150, 160)),
    ("9", "17", "Hormuz: 17 tankers struck in November, JMIC counts", "IRGC / JMIC", "REPORTED", (600, 210)),
    ("10", "97 MPs", "India delimitation bill redraws 97 Lok Sabha seats", "NDTV", "REPORTED", (685, 225)),
    ("11", "Deadlock", "New Zealand election deadlocked; outsider kingmaker", "WSJ", "REPORTED", (905, 340)),
    ("12", "Pole", "F1 Qatar: Russell beats champion Antonelli to pole", "BBC", "CONFIRMED", (592, 222)),
    ("13", "9 dead", "Honduras bus plunges into ravine: 28 injured", "Reuters", "CONFIRMED", (180, 250)),
]

LINES = [
    "Pant passes Stokes as WTC's top six-hitter — The Hindu",
    "Real Madrid 1-2 Alaves in La Liga upset — Managing Madrid",
    "Nvidia tells partners to pause SE Asia shipments — WSJ",
    "Turkey flags India BrahMos sale to Cyprus at UNSC — TOI",
    "Ukraine deep strikes grow across Russia — NYT",
    "Brazilians duped by high pay into fighting for Russia — NYT",
    "Far-right vigilantes inflame France unrest, officials say — NYT",
    "Karachi building collapse toll reaches 11 — local reports",
    "Kapil Dev: 'I feel sorry' over Siraj Test snub — TOI",
    "J&K notifies National Law University, HQ Budgam — The Hindu",
    "Denmark explores defence cooperation with India — TOI",
    "Erdogan approves Mecca defence pact with Pakistan, Saudi — Jagran",
    "UK net migration lowest since 1997 — Jagran",
    "China tests Taiwan landing tactics in coastal drills — Jagran",
    "Spain election: PP ~31.5%, Socialists ~29-30%, Vox ~18% — polls",
    "Davis Cup final today 14:00 UTC: Spain v holders Italy",
    "Wordle #1989 for Sunday 29 Nov published — CNET",
]


def font(size, bold=False):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            continue
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def icon(draw, kind, x, y, s, col):
    # tiny simple glyphs: ball, bolt, wave, star, shield, flag
    if kind % 6 == 0:
        draw.ellipse([x, y, x + s, y + s], outline=col, width=2)
        draw.line([x + 3, y + s // 2, x + s - 3, y + s // 2], fill=col, width=1)
    elif kind % 6 == 1:
        draw.polygon([(x + s * .6, y), (x + s * .2, y + s * .55), (x + s * .5, y + s * .55),
                      (x + s * .4, y + s)], fill=col)
    elif kind % 6 == 2:
        for i in range(3):
            yy = y + 3 + i * (s // 3)
            draw.arc([x, yy - 3, x + s, yy + 5], 0, 180, fill=col, width=2)
    elif kind % 6 == 3:
        draw.polygon([(x + s // 2, y), (x + s, y + s), (x, y + s)], outline=col, width=2)
    elif kind % 6 == 4:
        draw.rectangle([x + 2, y + 2, x + s - 2, y + s - 2], outline=col, width=2)
        draw.line([x + 2, y + 2, x + s - 2, y + s - 2], fill=col, width=1)
    else:
        draw.line([x + 3, y, x + 3, y + s], fill=col, width=2)
        draw.rectangle([x + 3, y, x + s, y + s // 2], fill=col)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    fT, fB, fN, fS, fX = font(30, True), font(17, True), font(13), font(11), font(10)

    # header
    d.rectangle([0, 0, W, 86], fill=(8, 14, 28))
    d.text((18, 10), "Sunday 29 November 2026", font=fT, fill=ACC)
    d.text((18, 48), "WORLD NEWS IN ONE IMAGE  ·  early edition (APAC + overnight reports)", font=fB, fill=INK)
    d.text((W - 210, 18), "30 stories", font=fB, fill=GRN)
    d.text((W - 210, 42), "13 cards + 17 lines", font=fS, fill=MUT)

    # cards grid 3 cols x 5 rows area (13 cards), right column reserved for map
    cw, ch, gap = 236, 108, 8
    x0, y0 = 14, 96
    for i, (num, big, head, src, tag, _pin) in enumerate(CARDS):
        cx = x0 + (i % 3) * (cw + gap)
        cy = y0 + (i // 3) * (ch + gap)
        d.rounded_rectangle([cx, cy, cx + cw, cy + ch], 8, fill=CARD, outline=(52, 78, 120))
        tagcol = GRN if tag == "OFFICIAL" else (BLU if tag == "CONFIRMED" else ACC)
        d.ellipse([cx + 6, cy + 6, cx + 26, cy + 26], fill=ACC)
        d.text((cx + 16, cy + 16), num, font=fS, fill=(10, 16, 30), anchor="mm")
        icon(d, i, cx + cw - 30, cy + 8, 22, MUT)
        d.text((cx + 34, cy + 8), big, font=font(20, True), fill=INK)
        yy = cy + 36
        for ln in wrap(d, head, fN, cw - 16)[:3]:
            d.text((cx + 8, yy), ln, font=fN, fill=INK)
            yy += 16
        d.text((cx + 8, cy + ch - 18), src, font=fX, fill=MUT)
        tw = d.textlength(tag, font=fX)
        d.text((cx + cw - 8 - tw, cy + ch - 18), tag, font=fX, fill=tagcol)

    # map panel (right side, top)
    mx, my, mw, mh = 748, 96, 262, 330
    d.rounded_rectangle([mx, my, mx + mw, my + mh], 8, fill=PANEL, outline=(52, 78, 120))
    d.text((mx + 10, my + 8), "WORLD MAP — pins = cards 1-13", font=fS, fill=ACC)
    # crude continents
    land = (38, 66, 44)
    d.polygon([(mx+20,my+90),(mx+95,my+70),(mx+110,my+120),(mx+70,my+165),(mx+35,my+140)], fill=land)
    d.polygon([(mx+65,my+175),(mx+100,my+185),(mx+90,my+240),(mx+70,my+215)], fill=land)
    d.polygon([(mx+125,my+75),(mx+165,my+65),(mx+160,my+95),(mx+130,my+100)], fill=land)
    d.polygon([(mx+128,my+110),(mx+165,my+105),(mx+175,my+165),(mx+140,my+180)], fill=land)
    d.polygon([(mx+170,my+70),(mx+245,my+80),(mx+235,my+140),(mx+185,my+150),(mx+170,my+110)], fill=land)
    d.polygon([(mx+205,my+185),(mx+245,my+190),(mx+240,my+220),(mx+210,my+215)], fill=land)
    for num, _b, _h, _s, _t, (px, py) in CARDS:
        X = mx + int((px - 60) * mw / 900)
        Y = my + 40 + int((py - 130) * (mh - 60) / 260)
        X = max(mx + 8, min(mx + mw - 8, X)); Y = max(my + 34, min(my + mh - 10, Y))
        d.ellipse([X - 7, Y - 7, X + 7, Y + 7], fill=RED, outline=INK)
        d.text((X, Y), num, font=fX, fill=INK, anchor="mm")

    # compact lines panel under map
    lx, ly = 748, 434
    d.rounded_rectangle([lx, ly, lx + mw, ly + 238], 8, fill=PANEL, outline=(52, 78, 120))
    d.text((lx + 10, ly + 8), "MORE OF THE DAY (first reported 29 Nov)", font=fS, fill=ACC)
    yy = ly + 30
    for ln in LINES:
        for part in wrap(d, "• " + ln, fX, mw - 18)[:2]:
            d.text((lx + 8, yy), part, font=fX, fill=INK)
            yy += 12
        yy += 1
        if yy > ly + 230:
            break

    # timeline + day in numbers
    ty = 684
    d.rounded_rectangle([14, ty, W - 14, ty + 92], 8, fill=PANEL, outline=(52, 78, 120))
    d.text((24, ty + 8), "UTC TIMELINE — Sunday 29 Nov 2026 (early edition)", font=fS, fill=ACC)
    d.line([30, ty + 52, W - 30, ty + 52], fill=MUT, width=2)
    marks = [("00:30", "APAC\nmorning"), ("02:36", "CA quake\nreports"), ("08:00", "Spain polls\nopen"), ("14:00", "Davis Cup\nfinal"), ("19:00", "Spain polls\nclose")]
    for i, (t, lab) in enumerate(marks):
        x = 60 + i * 225
        d.ellipse([x - 5, ty + 47, x + 5, ty + 57], fill=ACC)
        d.text((x, ty + 34), t, font=fS, fill=INK, anchor="mm")
        for j, part in enumerate(lab.split("\n")):
            d.text((x, ty + 66 + j * 11), part, font=fX, fill=MUT, anchor="mm")

    ny = ty + 100
    d.rounded_rectangle([14, ny, W - 14, ny + 58], 8, fill=(30, 52, 30), outline=(70, 120, 70))
    d.text((24, ny + 8), "DAY IN NUMBERS", font=fS, fill=GRN)
    d.text((24, ny + 28), "38.7M Spanish voters  ·  7,434,677 Taiwan 'yes' votes  ·  110 wounded in Kunar  ·  M5.0 California  ·  2-2 chess  ·  17 tankers", font=fN, fill=INK)

    # footer date check
    fy = ny + 66
    d.rounded_rectangle([14, fy, W - 14, H - 12], 8, fill=(40, 26, 26), outline=(120, 70, 70))
    d.text((24, fy + 8), "DATE CHECK — excluded (28 Nov or earlier, not counted as 29 Nov news):", font=fS, fill=RED)
    excl = ("Gaza MSF funerals (Sat 28 Nov)  ·  100th Macy's Parade (Sat)  ·  Kuwait drone deaths (Thu)  ·  "
            "Merkury sinking (22 Nov)  ·  Ukraine deep-strike roundups dated 28 Nov.  "
            "This early v1 uses stories first reported on 29 Nov in APAC/IST time; a full-day final edition follows before the deadline.")
    yy = fy + 28
    for part in wrap(d, excl, fX, W - 56):
        d.text((24, yy), part, font=fX, fill=INK)
        yy += 13

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
