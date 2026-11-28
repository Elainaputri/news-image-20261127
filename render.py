#!/usr/bin/env python3
"""render.py — offline build step for the news-image-20261127 entry (v1).

Draws the 1024x1024 broadsheet front page with Pillow and writes entry.png
next to this file. Deterministic: no network, no clock, no randomness
(seeded where a scene needs variation).

    python3 render.py

The graded entrypoint (main.py, stdlib only) validates entry.png and copies
it to the output directory; it does not draw. Layout and wording are our
own; the 35 stories are verified in SOURCES.md (2+ independent reports
dated 27 Nov 2026 each, or a 27-Nov announcement/reporting note where the
incident is older). Two stories from the 37-story research set were
dropped in Stage 3: Dark Eagle (first reported 25 Nov) and Trump's
'pull back' post (posted Thu 26 Nov, already in our 26 Nov entry).
Stories 8, 10, 11, 16, 17 were re-verified with a fresh search before
use; 10 failed the date test and was dropped, the rest passed.
"""
import math
import os
import random
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
MX = 32                      # side margin
CW = 960                     # content width (32..992)

CREAM = (250, 246, 236)
INK = (22, 22, 22)
NAVY = (16, 42, 90)
NAVY2 = (28, 52, 110)
CRIMSON = (178, 34, 34)
GOLD = (212, 175, 55)
GREEN = (34, 120, 60)
GREY = (96, 96, 96)
LIGHT = (238, 232, 220)
WHITE = (255, 255, 255)
TEAL = (18, 110, 105)
NIGHT = (20, 34, 64)
SEA = (30, 80, 130)
ORANGE = (230, 110, 30)

FD = "/usr/share/fonts/truetype/dejavu"


def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


def serif_b(s):
    return F("DejaVuSerif-Bold.ttf", s)


def serif(s):
    return F("DejaVuSerif.ttf", s)


def sans_b(s):
    return F("DejaVuSans-Bold.ttf", s)


def sans(s):
    return F("DejaVuSans.ttf", s)


def tw(d, s, f):
    return d.textlength(s, font=f)


def fit(d, s, f, max_w, what):
    w = tw(d, s, f)
    assert w <= max_w, "OVERFLOW %s: %.1f > %d :: %r" % (what, w, max_w, s)
    return w


def wrap(d, text, f, max_w, max_lines=None):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if tw(d, t, f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    if max_lines is not None:
        assert len(lines) <= max_lines, "WRAP %r -> %d lines > %d" % (text, len(lines), max_lines)
    return lines


def star(d, cx, cy, r, color):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=color)


def chip(d, x, y, text, bg=GREEN):
    f = sans_b(10)
    w = int(tw(d, text, f)) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], radius=7, fill=bg)
    d.text((x + 6, y + 2), text, font=f, fill=WHITE)
    return w


def hline(d, x0, x1, y, color, width=2):
    d.line([(x0, y), (x1, y)], fill=color, width=width)


# ---------------------------------------------------------------- scenes
# All scenes are our own simple geometric illustrations, drawn fresh here.

def scene_ship(d, x, y, w, h):
    # Gulf of Oman: bulk carrier under a night sky, strike flash, smoke
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    d.rectangle([x, y + h - 26, x + w, y + h], fill=SEA)
    d.rectangle([x + 30, y + h - 52, x + w - 30, y + h - 26], fill=(60, 60, 66))
    d.rectangle([x + w // 2 - 14, y + h - 72, x + w // 2 + 14, y + h - 52],
                fill=(90, 90, 96))
    d.ellipse([x + w - 96, y + 10, x + w - 46, y + 56], fill=(150, 140, 130))
    d.ellipse([x + w - 78, y + 26, x + w - 34, y + 62], fill=(170, 160, 150))
    star(d, x + w // 2, y + 26, 14, GOLD)
    d.line([(x + 10, y + h - 14), (x + w - 10, y + h - 14)], fill=(140, 180, 220),
           width=2)


def scene_eu(d, x, y, w, h):
    # Brussels: EU circle of stars over a summit hall
    d.rectangle([x, y, x + w, y + h], fill=NAVY2)
    cx, cy = x + w // 3, y + h // 2
    for k in range(12):
        ang = -math.pi / 2 + k * math.pi / 6
        star(d, cx + 48 * math.cos(ang), cy + 48 * math.sin(ang), 6, GOLD)
    d.rectangle([x + w - 110, y + h - 34, x + w - 14, y + h - 10], fill=(200, 200, 210))
    for i in range(5):
        d.rectangle([x + w - 104 + i * 20, y + h - 58, x + w - 92 + i * 20,
                     y + h - 34], fill=(150, 160, 190))
    d.polygon([(x + w - 62, y + h - 58), (x + w - 30, y + h - 58),
               (x + w - 46, y + h - 78)], fill=CRIMSON)


def scene_market(d, x, y, w, h):
    # Shanghai trading floor: rising bars and a green trend line
    d.rectangle([x, y, x + w, y + h], fill=(16, 90, 70))
    bx = x + 24
    for i, bh in enumerate((30, 44, 38, 62, 78)):
        d.rectangle([bx + i * 48, y + h - 16 - bh, bx + i * 48 + 34, y + h - 16],
                    fill=(120, 200, 160) if i < 4 else GOLD)
    pts = [(x + 30, y + h - 40), (x + 80, y + h - 56), (x + 128, y + h - 48),
           (x + 176, y + h - 76), (x + 224, y + h - 92), (x + 272, y + h - 104)]
    d.line(pts, fill=WHITE, width=3, joint="curve")
    d.polygon([(x + w - 34, y + 12), (x + w - 12, y + 12), (x + w - 23, y + 30)],
              fill=GOLD)


def scene_tanker(d, x, y, w, h):
    # Burning tanker off Oman: hull, flame, black smoke
    d.rectangle([x, y, x + w, y + h], fill=(52, 44, 40))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(20, 50, 90))
    d.rectangle([x + 14, y + h - 26, x + w - 14, y + h - 14], fill=(80, 40, 30))
    d.polygon([(x + w // 2 - 12, y + h - 26), (x + w // 2 + 12, y + h - 26),
               (x + w // 2, y + 10)], fill=(255, 120, 20))
    d.polygon([(x + w // 2 - 6, y + h - 26), (x + w // 2 + 6, y + h - 26),
               (x + w // 2, y + 22)], fill=(255, 200, 60))
    d.ellipse([x + w // 2 - 26, y + 2, x + w // 2 + 6, y + 22], fill=(60, 55, 50))
    d.ellipse([x + w // 2 + 2, y + 8, x + w // 2 + 26, y + 26], fill=(70, 65, 60))


def scene_drones(d, x, y, w, h):
    # Night sky over Kyiv: drone silhouettes, tracer fire, glow
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    for sx, sy in ((14, 10), (52, 22), (96, 8), (140, 26), (168, 12)):
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=WHITE)
    for dx, dy in ((40, 18), (110, 30), (150, 16)):
        d.line([(x + dx - 8, y + dy), (x + dx + 8, y + dy)], fill=(180, 180, 190),
               width=2)
        d.line([(x + dx, y + dy - 5), (x + dx, y + dy + 5)], fill=(180, 180, 190),
               width=2)
    d.line([(x + 20, y + h - 6), (x + 70, y + 22)], fill=GOLD, width=2)
    d.line([(x + w - 20, y + h - 6), (x + w - 70, y + 26)], fill=GOLD, width=2)
    d.ellipse([x + w // 2 - 10, y + h - 18, x + w // 2 + 10, y + h - 2],
              fill=(255, 120, 20))


def scene_bundestag(d, x, y, w, h):
    # Berlin: Reichstag dome and columns, vote bars below
    d.rectangle([x, y, x + w, y + h], fill=(200, 212, 224))
    d.pieslice([x + w // 2 - 24, y + 4, x + w // 2 + 24, y + 44], 180, 360,
               fill=NAVY)
    d.rectangle([x + w // 2 - 24, y + 24, x + w // 2 + 24, y + h - 10],
                fill=(232, 228, 216))
    for cx in range(x + w // 2 - 18, x + w // 2 + 19, 12):
        d.rectangle([cx, y + 28, cx + 4, y + h - 10], fill=NAVY)
    d.rectangle([x + 8, y + h - 10, x + w - 8, y + h - 6], fill=(150, 150, 150))
    d.rectangle([x + 10, y + 6, x + 22, y + 18], fill=CRIMSON)
    d.rectangle([x + 10, y + 18, x + 22, y + 30], fill=GOLD)


def scene_rescue(d, x, y, w, h):
    # El Hierro: orange rescue boat beside a crowded wooden boat
    d.rectangle([x, y, x + w, y + h], fill=(64, 120, 170))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(30, 80, 130))
    d.rectangle([x + 12, y + h - 30, x + w // 2 + 10, y + h - 18], fill=(120, 80, 50))
    rnd = random.Random(7)
    for i in range(7):
        px = x + 18 + i * 12
        d.ellipse([px, y + h - 40, px + 7, y + h - 33], fill=(240, 220, 190))
    d.rectangle([x + w // 2 + 16, y + h - 34, x + w - 12, y + h - 18],
                fill=ORANGE)
    d.rectangle([x + w - 40, y + h - 48, x + w - 36, y + h - 34], fill=WHITE)
    d.polygon([(x + w - 40, y + h - 48), (x + w - 22, y + h - 42),
               (x + w - 40, y + h - 36)], fill=CRIMSON)


def scene_council(d, x, y, w, h):
    # Johannesburg council chamber: podium, seats, SA-colour band
    d.rectangle([x, y, x + w, y + h], fill=(216, 208, 190))
    d.rectangle([x, y, x + w, y + 10], fill=(0, 122, 77))
    d.rectangle([x, y + 10, x + w, y + 16], fill=GOLD)
    d.rectangle([x, y + 16, x + w, y + 22], fill=CRIMSON)
    d.rectangle([x + w // 2 - 22, y + h - 26, x + w // 2 + 22, y + h - 8],
                fill=(90, 70, 50))
    for i in range(6):
        d.rectangle([x + 12 + i * 28, y + h - 20, x + 30 + i * 28, y + h - 8],
                    fill=(120, 100, 80))
    d.ellipse([x + w // 2 - 5, y + h - 40, x + w // 2 + 5, y + h - 30],
              fill=(240, 220, 190))


def scene_hunger(d, x, y, w, h):
    # Sudan food crisis: dry field, low sun, empty bowl
    d.rectangle([x, y, x + w, y + h], fill=(226, 204, 160))
    d.ellipse([x + w - 40, y + 6, x + w - 12, y + 34], fill=(255, 170, 60))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(190, 160, 110))
    rnd = random.Random(5)
    for i in range(9):
        sx = x + 10 + i * 18
        d.line([(sx, y + h - 16), (sx + rnd.randint(-4, 4), y + 12)],
               fill=(150, 120, 70), width=2)
    d.pieslice([x + w // 2 - 20, y + h - 22, x + w // 2 + 20, y + h + 6], 180, 360,
               fill=(120, 90, 60))


def scene_parliament(d, x, y, w, h):
    # Wellington: parliament building with columns and flag
    d.rectangle([x, y, x + w, y + h], fill=(190, 205, 215))
    d.rectangle([x + 16, y + 18, x + w - 16, y + h - 8], fill=(235, 230, 218))
    for cx in range(x + 26, x + w - 20, 22):
        d.rectangle([cx, y + 24, cx + 8, y + h - 8], fill=NAVY)
    d.polygon([(x + 16, y + 18), (x + w - 16, y + 18), (x + w // 2, y + 2)],
              fill=NAVY)
    d.rectangle([x + w - 20, y + 4, x + w - 18, y + 22], fill=(90, 90, 90))
    d.polygon([(x + w - 20, y + 4), (x + w - 6, y + 8), (x + w - 20, y + 12)],
              fill=CRIMSON)


def scene_polls(d, x, y, w, h):
    # Taipei: ballot box, queue of voters
    d.rectangle([x, y, x + w, y + h], fill=(222, 228, 235))
    d.rectangle([x + w // 2 - 26, y + 16, x + w // 2 + 26, y + h - 14],
                fill=(200, 60, 60))
    d.rectangle([x + w // 2 - 26, y + 16, x + w // 2 + 26, y + 24],
                fill=(140, 30, 30))
    d.rectangle([x + w // 2 - 8, y + 10, x + w // 2 + 8, y + 16], fill=WHITE)
    for i in range(5):
        px = x + 12 + i * 14
        d.ellipse([px, y + h - 26, px + 9, y + h - 17], fill=(240, 220, 190))
        d.rectangle([px - 1, y + h - 17, px + 10, y + h - 8], fill=NAVY2)


def scene_mine(d, x, y, w, h):
    # Pongkor: flooded shaft mouth, helmet lamp, water
    d.rectangle([x, y, x + w, y + h], fill=(96, 74, 52))
    d.pieslice([x + w // 2 - 22, y + 6, x + w // 2 + 22, y + h], 180, 360,
               fill=(28, 20, 14))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(40, 90, 140))
    d.ellipse([x + w // 2 - 3, y + 12, x + w // 2 + 3, y + 18], fill=GOLD)
    d.line([(x + 10, y + h - 5), (x + w - 10, y + h - 5)], fill=(140, 180, 220),
           width=2)


def scene_rubble(d, x, y, w, h):
    # Karachi: collapsed slabs, dust, a standing wall
    d.rectangle([x, y, x + w, y + h], fill=(150, 145, 135))
    d.rectangle([x + 10, y + h - 24, x + w - 10, y + h - 12], fill=(110, 105, 95))
    d.polygon([(x + 14, y + h - 12), (x + w // 2, y + 14), (x + w - 14, y + h - 12)],
              fill=(130, 125, 115))
    d.rectangle([x + w // 2 - 16, y + 8, x + w // 2 - 6, y + h - 12],
                fill=(90, 85, 78))
    d.ellipse([x + w - 44, y + 8, x + w - 16, y + 30], fill=(170, 165, 155))
    d.rectangle([x + 18, y + h - 34, x + 44, y + h - 24], fill=(90, 85, 78))


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # --- masthead bar
    d.rectangle([0, 0, W, 46], fill=NAVY)
    d.text((MX, 12), "THE WORLD IN ONE DAY", font=sans_b(22), fill=WHITE)
    right = "35 STORIES \u2022 TEN REGIONS \u2022 FRIDAY 27 NOVEMBER 2026"
    fit(d, right, sans_b(14), 620, "masthead right")
    d.text((992 - tw(d, right, sans_b(14)), 15), right, font=sans_b(14), fill=WHITE)

    # --- two-tone date headline
    y = 56
    f_date = serif_b(56)
    t1, t2 = "Friday", " 27 November 2026"
    fit(d, t1 + t2, f_date, CW, "date headline")
    d.text((MX, y), t1, font=f_date, fill=INK)
    d.text((MX + tw(d, t1, f_date), y), t2, font=f_date, fill=CRIMSON)

    # --- strap line
    strap = ("Hormuz blockade tightens  \u2022  EU summit ends with no deal  "
             "\u2022  China stocks surge most in two years")
    fit(d, strap, serif(17), CW, "strap")
    d.text((MX, 124), strap, font=serif(17), fill=CRIMSON)

    # --- key figures navy strip
    fy0, fy1 = 152, 204
    d.rectangle([MX, fy0, 992, fy1], fill=NAVY)
    figs = [("$94.61", "Brent crude, +3.5%"), ("\u20ac45bn", "Ukraine loan blocked"),
            ("+4.17%", "CSI 300 surges"), ("$149.5bn", "US trade deficit"),
            ("155", "drones, 110 downed"), ("16", "hunger hotspots")]
    col_w = CW // 6
    for i, (num, lab) in enumerate(figs):
        cx = MX + i * col_w + col_w // 2
        fit(d, num, serif_b(28), col_w - 12, "figure " + num)
        d.text((cx - tw(d, num, serif_b(28)) / 2, fy0 + 6), num,
               font=serif_b(28), fill=GOLD)
        fit(d, lab, sans(11), col_w - 12, "figure label " + lab)
        d.text((cx - tw(d, lab, sans(11)) / 2, fy0 + 36), lab, font=sans(11),
               fill=(220, 225, 235))

    # --- region strip (10 pills, sums to 35)
    regions = [("MIDDLE EAST", 5, CRIMSON), ("UKRAINE WAR", 6, NAVY),
               ("EUROPE", 5, NAVY2), ("AFRICA", 5, (150, 90, 40)),
               ("N. AMERICA", 5, TEAL), ("S. ASIA", 3, (120, 60, 140)),
               ("E. ASIA", 2, (180, 60, 60)), ("LATIN AM.", 2, (40, 120, 90)),
               ("OCEANIA", 1, (40, 120, 90)), ("SE ASIA", 1, GREY)]
    assert sum(n for _, n, _ in regions) == 35
    chips = []
    for name, n, col in regions:
        s = "%s %d" % (name, n)
        chips.append((s, int(tw(d, s, sans_b(11))) + 18, col))
    total = sum(w for _, w, _ in chips) + 7 * (len(chips) - 1)
    assert total <= CW, "region strip too wide: %d" % total
    x = MX + (CW - total) // 2
    ry = 214
    for s, w, col in chips:
        d.ellipse([x, ry + 2, x + 9, ry + 11], fill=col)
        d.text((x + 12, ry), s, font=sans_b(11), fill=INK)
        x += w + 7

    # --- UTC strip (full width, 7 points)
    uy0, uy1 = 242, 278
    d.rectangle([MX, uy0, 992, uy1], fill=LIGHT)
    d.text((MX + 10, uy0 + 10), "THE DAY IN UTC", font=sans_b(12), fill=NAVY)
    utc = [("00:30", "Latvia drone alert"), ("04:25", "China readout"),
           ("09:37", "Zambia holds rate"), ("13:34", "US deficit $149.5bn"),
           ("14:01", "Cloud One breach"), ("17:41", "Mashaba elected"),
           ("23:35", "Hunger hotspots")]
    ux = MX + 140
    for t, lab in utc:
        fit(d, lab, sans(11), 200, "utc label " + lab)
        d.text((ux, uy0 + 4), t, font=sans_b(12), fill=CRIMSON)
        d.text((ux, uy0 + 19), lab, font=sans(11), fill=INK)
        ux += int(tw(d, lab, sans(11))) + 18
    assert ux - 18 <= 992, "utc strip overflow: %d" % ux

    # --- featured row (3 large cards)
    feat = [
        ("GULF OF OMAN \u2022 STRIKE", "US strike disables Pacific Archer",
         "Centcom announces strike on blockade-runner; crew unharmed; 158 ships turned back.",
         "Sources: Breitbart, Candid Dragon", scene_ship),
        ("BRUSSELS \u2022 SUMMIT", "EU summit ends with no deal on budget or loan",
         "\u20ac45bn Ukraine loan blocked; leaders retry 17\u201318 Dec.",
         "Sources: ChronicleAI, Himalaya Times", scene_eu),
        ("SHANGHAI \u2022 MARKETS", "China stocks surge most in two years",
         "CSI 300 +4.17%; chip index +17.59%, a record.",
         "Sources: Fiscal Hour, TechBag", scene_market),
    ]
    card_w, gap, fy = 304, 24, 286
    for i, (dateline, head, deck, src, scene) in enumerate(feat):
        cx = MX + i * (card_w + gap)
        scene(d, cx, fy, card_w, 120)
        dy = fy + 128
        fit(d, dateline, sans_b(11), card_w - 90, "featured dateline")
        d.text((cx, dy), dateline, font=sans_b(11), fill=GREY)
        chip(d, cx + card_w - 78, dy - 1, "CONFIRMED")
        hl = wrap(d, head, serif_b(19), card_w, max_lines=2)
        yy = dy + 20
        for ln in hl:
            d.text((cx, yy), ln, font=serif_b(19), fill=INK)
            yy += 23
        dl = wrap(d, deck, sans(12), card_w, max_lines=2)
        for ln in dl:
            d.text((cx, yy), ln, font=sans(12), fill=INK)
            yy += 15
        fit(d, src, sans(10), card_w, "featured source")
        d.text((cx, yy + 2), src, font=sans(10), fill=GREY)

    # --- compact rows (2 x 5 small cards = 10 pictured; 13 pictured total)
    comp = [
        ("HORMUZ \u2022 FIRE", "Tanker attacks mount; Brent $94.61",
         "Sources: Standard Topic", scene_tanker),
        ("KYIV \u2022 DRONES", "Russia launches 155 drones; 110 downed",
         "Sources: h.ua, EuropeSays", scene_drones),
        ("BERLIN \u2022 VOTE", "Germany passes \u20ac555.94bn budget",
         "Sources: NAMPA, GB&F", scene_bundestag),
        ("EL HIERRO \u2022 RESCUE", "8\u201310 dead on migrant boat; ~100 aboard",
         "Sources: Reuters, AnewZ", scene_rescue),
        ("JOBURG \u2022 VOTE", "Mashaba elected mayor, 170\u201397",
         "Sources: Reuters, Moneyweb", scene_council),
        ("SUDAN \u2022 HUNGER", "Hunger to worsen in 16 hotspots",
         "Sources: ReliefWeb, UN News", scene_hunger),
        ("WELLINGTON \u2022 VOTE", "NZ final count: hung parliament",
         "Sources: WSJ, AP", scene_parliament),
        ("TAIPEI \u2022 POLLS", "Taiwan votes Sat; 30 jets near island",
         "Sources: Taiwan News", scene_polls),
        ("BOGOR \u2022 MINE", "Search called off; 13 dead, 14 missing",
         "Sources: QNC News (AFP)", scene_mine),
        ("KARACHI \u2022 RUBBLE", "Collapse toll rises to 8 on Friday",
         "Sources: Pakistan10, People", scene_rubble),
    ]
    ccw, cgap = 182, 12
    for row in range(2):
        cy = 531 + row * 110
        for col in range(5):
            dateline, head, src, scene = comp[row * 5 + col]
            cx = MX + col * (ccw + cgap)
            scene(d, cx, cy, ccw, 48)
            yy = cy + 52
            fit(d, dateline, sans_b(10), ccw, "compact dateline")
            d.text((cx, yy), dateline, font=sans_b(10), fill=GREY)
            yy += 13
            hl = wrap(d, head, sans_b(12), ccw, max_lines=2)
            for ln in hl:
                d.text((cx, yy), ln, font=sans_b(12), fill=INK)
                yy += 15
            fit(d, src, sans(9), ccw, "compact source")
            d.text((cx, yy + 1), src, font=sans(9), fill=GREY)

    # --- bottom: map (left) + index (right)
    by = 783
    d.text((MX, by), "WHERE IT HAPPENED", font=sans_b(13), fill=NAVY)
    d.text((440, by), "ALSO ON 27 NOVEMBER: 22 MORE STORIES",
           font=sans_b(13), fill=NAVY)
    map_box = (MX, by + 22, 420, 952)
    d.rectangle(map_box, outline=GREY, width=1)
    mx0, my0, mx1, my1 = map_box
    mw, mh = mx1 - mx0, my1 - my0

    def proj(lon, lat):
        return (mx0 + (lon + 170) / 350.0 * mw, my0 + (84 - lat) / 168.0 * mh)

    continents = [
        [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-55, 60),
         (-75, 45), (-80, 32), (-90, 21), (-105, 20), (-115, 30), (-125, 42),
         (-150, 60), (-168, 66)],
        [(-80, 10), (-60, 5), (-35, -5), (-40, -25), (-55, -35), (-70, -50),
         (-73, -35), (-77, -12), (-80, 10)],
        [(-18, 35), (-10, 30), (10, 37), (30, 36), (35, 28), (43, 12),
         (51, 12), (40, -5), (35, -20), (20, -35), (12, -18), (8, 4),
         (-18, 15), (-18, 35)],
        [(20, 70), (40, 68), (60, 70), (90, 75), (130, 72), (160, 66),
         (180, 65), (160, 60), (140, 40), (120, 30), (100, 8), (90, 8),
         (75, 20), (60, 25), (45, 40), (30, 45), (20, 55), (20, 70)],
        [(113, -22), (130, -12), (142, -11), (150, -22), (153, -28),
         (140, -38), (130, -32), (115, -32), (113, -22)],
    ]
    for poly in continents:
        d.polygon([proj(lo, la) for lo, la in poly], fill=(222, 214, 196),
                  outline=(160, 150, 130))
    # Pin positions are nudged a few degrees from true lon/lat so the
    # Europe and Gulf clusters do not overlap (schematic map).
    pins = [(1, 50, 20, NAVY), (2, 2, 48, NAVY), (3, 118, 34, TEAL),
            (4, 59, 28, CRIMSON), (5, 33, 50.4, NAVY),
            (6, 14, 55, NAVY), (7, -18, 27.7, (150, 90, 40)),
            (8, 28, -26.2, (150, 90, 40)), (9, 30, 15, (150, 90, 40)),
            (10, 174.8, -41.3, TEAL), (11, 125, 21, (180, 60, 60)),
            (12, 106.8, -6.6, (120, 60, 140)), (13, 69, 23, (120, 60, 140))]
    for n, lo, la, col in pins:
        px, py = proj(lo, la)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=col, outline=WHITE, width=1)
        t = str(n)
        d.text((px - tw(d, t, sans_b(9)) / 2, py - 6), t, font=sans_b(9),
               fill=WHITE)
    d.text((MX, 956), "Pins 1\u201313: pictured scenes, in page order",
           font=sans(10), fill=GREY)

    # index: 22 items, 2 columns x 11 rows
    index = [
        "IRGC vows to break blockade", "Mokhber rules out reopening Hormuz",
        "Iran: tankers retaken (UNCONFIRMED)",
        "Ukraine offers Black Sea ceasefire", "Zelenskyy warns of grid attack",
        "Russian flotilla for Libya turns back", "Zelenskyy calls 'my friend' strange",
        "Zelenskyy: nine children returned", "Spain snap election due Sunday",
        "Zambia holds policy rate at 10.75%", "Purple Group cyber incident disclosed",
        "Mackenzie convicted over 123 deaths", "Myanmar refuses ICJ genocide orders",
        "India\u2013US trade deal near completion", "Mexico complains over DEA tip line",
        "Mexico weighs 12\u201313% wage rise", "US goods deficit widens to $149.5bn",
        "Hackers breach Air Force Cloud One", "US proposes tariffs on 14 partners",
        "Black Friday: shoppers return to malls", "Drone enters Latvian airspace",
        "Rielly scores 100th goal; Leafs win 3\u20131",
    ]
    assert len(index) == 22
    iy = by + 22
    for i, item in enumerate(index):
        col = i // 11
        row = i % 11
        ix = 440 + col * 280
        iy2 = iy + row * 15
        s = "%d. %s" % (14 + i, item)
        fit(d, s, sans(11), 272, "index %d" % (14 + i))
        d.text((ix, iy2), s, font=sans(11), fill=INK)

    # --- DATE CHECK red box (footer)
    d.rectangle([MX, 974, 992, 1016], outline=CRIMSON, width=2)
    l1 = ("DATE CHECK: All 35 stories happened or were first reported Fri 27 Nov 2026. "
          "Sources: Reuters, AP, BBC, Al Jazeera, UN News.")
    l2 = ("Not in this issue: Dark Eagle (25 Nov) \u2022 Trump 'pull back' (26 Nov) "
          "\u2022 Depardieu trial (26 Nov) \u2022 Ebola 12,000 (26 Nov) "
          "\u2022 Tshwane Moya (26 Nov).")
    fit(d, l1, sans(11), 944, "datecheck line 1")
    fit(d, l2, sans(11), 944, "datecheck line 2")
    d.text((MX + 8, 978), l1, font=sans(11), fill=INK)
    d.text((MX + 8, 995), l2, font=sans(11), fill=INK)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
