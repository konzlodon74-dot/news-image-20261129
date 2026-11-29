#!/usr/bin/env python3
"""Render the one-image summary of Sunday 29 November 2026 world news.

Output: entry.png (1024x1024, < 1 MiB). Run once at build time; main.py
simply copies the result to /output/entry.png.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (11, 18, 32)
PANEL = (19, 30, 52)
CARD = (24, 38, 66)
INK = (240, 245, 255)
MUTE = (150, 170, 200)
ACCENT = (255, 190, 60)
RED = (255, 90, 90)
GREEN = (80, 220, 140)
BLUE = (90, 170, 255)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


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


# Coarse dotted world map: '#' = land. ~64 x 30 cells.
MAP_ROWS = [
    "                                                                ",
    "      #######            ###        ########  ##########        ",
    "   ############        #####     ##########################     ",
    "  #############       ##   ##  ############################    ",
    "  ###########        #     #  #########################        ",
    "   #########                     #####################  ##     ",
    "    #######        ####           #################    ###     ",
    "     #####        ######           ##############      ##       ",
    "      ####       ########           ############     ###        ",
    "       ###      ##########           ##########      ####       ",
    "        ##     ###########            ########      ######      ",
    "        #      ##########              ######      ########     ",
    "               #########               #####      ##########    ",
    "                ########                ####     ############   ",
    "                 ######                 ###     ############    ",
    "                  ####                  ##       ##########     ",
    "                  ###                   #         ########      ",
    "                  ##                               ######       ",
    "                  #                                 ####        ",
    "                                                     ##         ",
]

# (number, x_frac, y_frac) pin positions on the map box
PINS = [
    (1, 0.47, 0.28), (2, 0.74, 0.42), (3, 0.68, 0.34), (4, 0.52, 0.30),
    (5, 0.55, 0.22), (6, 0.53, 0.48), (7, 0.16, 0.30), (8, 0.20, 0.36),
    (9, 0.30, 0.62), (10, 0.46, 0.20), (11, 0.44, 0.34), (12, 0.79, 0.56),
    (13, 0.86, 0.63),
]

# (big number, headline, source, tag, tag color)
CARDS = [
    ("40 YRS", "Spain votes: turnout highest in 40 years, far right eyes power", "France 24 / Guardian", "CONFIRMED", GREEN),
    ("70+", "Myanmar airstrikes kill 70+ civilians, incl. children", "Al Jazeera", "CONFIRMED", GREEN),
    ("10 / 110", "Afghanistan school blast: 10 dead, 110 injured in Kunar", "NewsDataHub", "CONFIRMED", GREEN),
    ("~2,000", "Migrants reach Crete by boat since Friday; 1,000+ rescued", "BBC / Al Jazeera", "CONFIRMED", GREEN),
    ("1,000+", "Russia claims 1,000+ drones downed; strikes kill 4+", "AFP feed", "REPORTED", ACCENT),
    ("14", "Drone attacks kill 14 civilians in Sudan's West Kordofan", "News feed", "REPORTED", ACCENT),
    ("$58,748", "Bitcoin Sun 08:23 UTC, -1.5% in 24h; Fear index at 11", "Coin Republic", "CONFIRMED", GREEN),
    ("$5.5B", "Bitcoin ETFs: record $5.5B November outflows", "Market feed", "CONFIRMED", GREEN),
    ("1-0", "Copa Libertadores Final: Palmeiras beat Estudiantes", "LiveScores", "OFFICIAL", BLUE),
    ("2-2 / 0-4", "Arsenal 2-2 Man City; Man Utd lose 0-4 to Brentford", "LiveScores", "OFFICIAL", BLUE),
    ("5-1 / 1-2", "Barcelona rout Deportivo 5-1; Real Madrid fall to Alaves", "LiveScores", "OFFICIAL", BLUE),
    ("15 PROV", "BMKG: 15 provinces on Siaga heavy-rain alert Sunday", "BMKG", "OFFICIAL", BLUE),
    ("29,311", "Silat performers set MURI world record in Surabaya", "Kamedia", "CONFIRMED", GREEN),
]

LEGEND = [
    "1 Spain vote, record turnout", "2 Myanmar strikes 70+ dead",
    "3 Kunar blast: 10 dead", "4 Crete migrants ~2,000",
    "5 Russia: 1,000+ drones", "6 Sudan drones kill 14",
    "7 BTC $58,748, Fear 11", "8 BTC ETFs -$5.5B Nov",
    "9 Palmeiras win final 1-0", "10 Arsenal 2-2; Utd 0-4",
    "11 Barca 5-1; Madrid 1-2", "12 BMKG Siaga 15 prov",
    "13 MURI silat 29,311", "14 Pakistan troops to Saudi",
    "15 US cartel line irks Mexico", "16 Zelenskyy grid warning",
    "17 Netanyahu rotation offer", "18 Taiwan local elections",
    "19 Drones at UK air base", "20 Palestine vote by 2027",
    "21 Houthi Red Sea threat", "22 Iran-Starlink report",
    "23 UN: Falklands oil stands", "24 Bangladesh rescues 317",
    "25 LA M5.0 quake", "26 Damascus rubble art",
    "27 Samsung humanoid robot", "28 Google MCP mandate",
    "29 UK DWP cyberattack", "30 Italy Davis Cup Final",
    "31 NFL Jaguars 37-20 Titans", "32 Landslide: 5 dead",
]

TIMELINE = [
    ("00 UTC", "Spain polls open"),
    ("08:23", "BTC $58,748 Binance"),
    ("12 UTC", "Crete rescues pass 1,000"),
    ("17 UTC", "Spain turnout: 40-yr high"),
    ("18 UTC", "NFL Week 12 kickoffs"),
    ("22 UTC", "Libertadores Final FT 1-0"),
]

DAY_NUMBERS = [
    ("70+", "killed in Myanmar airstrikes"),
    ("~2,000", "migrants reached Crete"),
    ("$58,748", "Bitcoin, Sunday 08:23 UTC"),
    ("$5.5B", "BTC ETF outflows in November"),
    ("29,311", "silat performers, MURI record"),
    ("15", "provinces on BMKG Siaga alert"),
]


def draw_map(d, x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], 10, fill=PANEL, outline=(60, 85, 130), width=2)
    d.text((x0 + 10, y0 + 6), "WHERE IT HAPPENED", font=font(FB, 15), fill=ACCENT)
    mw, mh = x1 - x0 - 16, y1 - y0 - 40
    rows, cols = len(MAP_ROWS), max(len(r) for r in MAP_ROWS)
    cw, ch = mw / cols, mh / rows
    for r, row in enumerate(MAP_ROWS):
        for c, ch_ in enumerate(row):
            if ch_ == "#":
                cx, cy = x0 + 8 + c * cw + cw / 2, y0 + 32 + r * ch + ch / 2
                d.ellipse([cx - 2.2, cy - 2.2, cx + 2.2, cy + 2.2], fill=(90, 130, 190))
    for num, fx, fy in PINS:
        px, py = x0 + 8 + fx * mw, y0 + 32 + fy * mh
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=2)
        t = str(num)
        tw = d.textlength(t, font=font(FB, 11))
        d.text((px - tw / 2, py - 7), t, font=font(FB, 11), fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 90], fill=(8, 13, 24))
    d.rectangle([0, 88, W, 92], fill=ACCENT)
    d.text((16, 10), "SUNDAY 29 NOVEMBER 2026", font=font(FB, 40), fill=INK)
    d.text((18, 58), "The world in one image - 32 verified stories from this day only",
           font=font(FR, 18), fill=MUTE)
    d.text((W - 210, 22), "ONE DAY", font=font(FB, 30), fill=ACCENT)
    d.text((W - 210, 56), "ONE IMAGE", font=font(FB, 20), fill=MUTE)

    # Map + legend (left)
    draw_map(d, 12, 100, 402, 424)
    ly = 432
    d.text((14, ly), "ALL 32 STORIES (pins 1-13 on map)", font=font(FB, 14), fill=ACCENT)
    ly += 22
    for i, s in enumerate(LEGEND):
        col = 0 if i < 16 else 1
        row = i if i < 16 else i - 16
        d.text((14 + col * 196, ly + row * 15), s, font=font(FR, 11.5), fill=INK)

    # Cards (right, 2 cols x 7 rows; last slot = note)
    cx0, cy0 = 412, 100
    cw, chh, gap = 298, 82, 6
    for i, (big, head, src, tag, tcol) in enumerate(CARDS):
        col, row = i % 2, i // 2
        x, y = cx0 + col * (cw + gap), cy0 + row * (chh + gap)
        d.rounded_rectangle([x, y, x + cw, y + chh], 8, fill=CARD, outline=(60, 85, 130), width=1)
        d.ellipse([x + 6, y + 6, x + 24, y + 24], fill=RED)
        n = str(i + 1)
        d.text((x + 15 - d.textlength(n, font=font(FB, 11)) / 2, y + 9), n,
               font=font(FB, 11), fill=(255, 255, 255))
        d.text((x + 30, y + 4), big, font=font(FB, 24), fill=ACCENT)
        lines = wrap(d, head, font(FR, 13), cw - 16)[:2]
        for j, ln in enumerate(lines):
            d.text((x + 8, y + 34 + j * 16), ln, font=font(FR, 13), fill=INK)
        d.text((x + 8, y + chh - 16), src, font=font(FR, 10.5), fill=MUTE)
        tw = d.textlength(tag, font=font(FB, 10)) + 10
        d.rounded_rectangle([x + cw - tw - 6, y + chh - 19, x + cw - 6, y + chh - 4], 4, fill=tcol)
        d.text((x + cw - tw - 1, y + chh - 17), tag, font=font(FB, 10), fill=(10, 15, 25))
    # 14th slot: how to read
    x, y = cx0 + (cw + gap), cy0 + 6 * (chh + gap)
    d.rounded_rectangle([x, y, x + cw, y + chh], 8, fill=(30, 26, 12), outline=ACCENT, width=1)
    d.text((x + 10, y + 8), "HOW TO READ", font=font(FB, 15), fill=ACCENT)
    for j, ln in enumerate(wrap(d, "Big number = the fact. Tag = trust level. "
                                    "Every story dated 29 Nov 2026.", font(FR, 12.5), cw - 20)[:3]):
        d.text((x + 10, y + 30 + j * 16), ln, font=font(FR, 12.5), fill=INK)

    # UTC timeline strip
    ty = 706
    d.rounded_rectangle([12, ty, W - 12, ty + 78], 10, fill=PANEL, outline=(60, 85, 130), width=2)
    d.text((22, ty + 6), "SUNDAY IN UTC", font=font(FB, 15), fill=ACCENT)
    d.line([30, ty + 46, W - 30, ty + 46], fill=MUTE, width=2)
    for i, (t, label) in enumerate(TIMELINE):
        px = 60 + i * ((W - 140) // (len(TIMELINE) - 1))
        d.ellipse([px - 5, ty + 41, px + 5, ty + 51], fill=ACCENT)
        d.text((px - d.textlength(t, font=font(FB, 12)) / 2, ty + 24), t, font=font(FB, 12), fill=INK)
        for j, ln in enumerate(wrap(d, label, font(FR, 10.5), 150)[:2]):
            d.text((px - d.textlength(ln, font=font(FR, 10.5)) / 2, ty + 54 + j * 12),
                   ln, font=font(FR, 10.5), fill=MUTE)

    # Day in numbers
    ny = 792
    d.rounded_rectangle([12, ny, W - 12, ny + 86], 10, fill=PANEL, outline=(60, 85, 130), width=2)
    d.text((22, ny + 6), "DAY IN NUMBERS", font=font(FB, 15), fill=ACCENT)
    bw = (W - 24 - 5 * 8) // 6
    for i, (num, label) in enumerate(DAY_NUMBERS):
        x = 12 + i * (bw + 8)
        d.rounded_rectangle([x, ny + 28, x + bw, ny + 80], 8, fill=CARD)
        d.text((x + bw / 2 - d.textlength(num, font=font(FB, 22)) / 2, ny + 32),
               num, font=font(FB, 22), fill=ACCENT)
        for j, ln in enumerate(wrap(d, label, font(FR, 10), bw - 10)[:2]):
            d.text((x + bw / 2 - d.textlength(ln, font=font(FR, 10)) / 2, ny + 58 + j * 11),
                   ln, font=font(FR, 10), fill=MUTE)

    # DATE CHECK footer
    fy = 886
    d.rounded_rectangle([12, fy, W - 12, H - 12], 10, fill=(30, 16, 16), outline=RED, width=2)
    d.text((22, fy + 8), "DATE CHECK - EXCLUDED (not 29 Nov 2026)", font=font(FB, 16), fill=RED)
    excluded = [
        "Eagles 39-38 Cowboys thriller - played Thanksgiving, 26 Nov -> EXCLUDED",
        "Bitcoin Core safer wallet migration - released 25 Nov -> EXCLUDED",
        "Trader call 'BTC bearish below $60,600' - made 25 Nov -> EXCLUDED",
        "CPNS 2026 registration opened (154,052 posts) - 27 Nov -> EXCLUDED",
        "All 32 stories above happened or were first reported on Sunday 29 Nov 2026.",
    ]
    for j, ln in enumerate(excluded):
        d.text((22, fy + 34 + j * 17), ln, font=font(FR, 13), fill=INK)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
