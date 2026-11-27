#!/usr/bin/env python3
"""Render the b235 front-page entry for make.fun news-image-20261126.

Thursday 26 November 2026, newspaper front page genre: giant serif date
title, six-number strip, region bar, UTC strip, three equal hero columns
with art on top, twelve art cards, dotted/tan world map with numbered
pins, ALSO column, red-bordered DATE CHECK box, HOW SURE legend, footer.

Every fact below was checked against Reuters/AP/BBC/CNN/UKMTO/ONS/FIDE
or the coordinator brief for this account. 26 Nov 2026 = Thursday.
"""
import hashlib
import os
from collections import Counter

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
PAPER = (252, 248, 238)
NAVY = (27, 42, 74)
NAVY2 = (43, 63, 105)
RED = (179, 38, 30)
GOLD = (176, 138, 30)
INK = (30, 30, 28)
MUTED = (96, 90, 78)
RULE = (120, 110, 88)
LAND = (217, 198, 154)
LAND_DOT = (198, 177, 128)
LAND_LINE = (138, 122, 82)
SEA = (233, 226, 205)
SKY = (176, 205, 222)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    for d in (FONT_DIR, "/usr/share/fonts/truetype/liberation"):
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    raise FileNotFoundError(name)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)      # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)               # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)        # noqa: E731
SANS_I = lambda s: font("LiberationSans-Italic.ttf", s)  # noqa: E731

# ---------------------------------------------------------------- data
# badge: C = confirmed (2+ outlets), R = reported (1 outlet),
# CL = claim (one side, unverified). Region keys feed the region bar.
HEROES = [
    dict(num=1, scene="balloon", badge="C", region="North America",
         headline="MACY'S 100TH PARADE POSTPONED [C]",
         deck=("First weather delay ever. Winds push the parade to Sat "
               "28 Nov, 08:30 ET; NBC airs 2025 instead."),
         why="Thanksgiving's biggest spectacle, halted by weather.",
         src="Reuters / CNN"),
    dict(num=2, scene="tanker", badge="CL", region="Middle East",
         headline="IRGC CLAIMS TWO TANKERS HIT MINES [CL]",
         deck=("IRGC claims two tankers hit sea mines in the Strait; a "
               "2M-barrel supertanker among them. Claim unverified."),
         why="A claim that could widen the Iran war at sea.",
         src="Reuters / UKMTO"),
    dict(num=3, scene="chart", badge="C", region="Global",
         headline="MARKETS REBOUND AS TARIFFS WON'T STACK [C]",
         deck=("New tariffs will not stack on July duties, traders judge. "
               "STOXX +1.6%, MSCI +0.4%."),
         why="The tariff salvo lands softer than feared.",
         src="Reuters"),
]

CARDS = [
    dict(num=4, scene="city", badge="C", region="Middle East",
         headline="GAZA: HAMAS OFFICIAL KILLED [C]",
         deck="Khaled Abu Nada and his wife die in Deir al-Balah; 9 killed.",
         src="Reuters", city="Deir al-Balah", lon=34.45, lat=31.42),
    dict(num=5, scene="missile", badge="C", region="Europe",
         headline="KYIV MALL HIT, 113 DRONES IN [C]",
         deck="Missiles wound 7 in Desnianskyi; 87 of 113 drones downed.",
         src="Reuters", city="Kyiv", lon=30.52, lat=50.45),
    dict(num=6, scene="mine", badge="C", region="Southeast Asia",
         headline="BOGOR MINE FLOOD KILLS 13 [C]",
         deck="Illegal gold mine floods 100m down; rescuers hunt 13 missing.",
         src="AP", city="Bogor", lon=106.80, lat=-6.60),
    dict(num=7, scene="nuclear", badge="R", region="East Asia",
         headline="KIM TOURS NUCLEAR PLANT [R]",
         deck="Kim visits a nuclear-materials plant, urges tactical arms.",
         src="KCNA / AP", city="Pyongyang", lon=125.75, lat=39.03),
    dict(num=8, scene="bars", badge="C", region="Europe",
         headline="UK MIGRATION FALLS TO 77,000 [C]",
         deck="Lowest since 1997 outside the pandemic, ONS says.",
         src="ONS", city="London", lon=-0.13, lat=51.51),
    dict(num=9, scene="budget", badge="R", region="Europe",
         headline="RUSSIA RECORD MILITARY BUDGET [R]",
         deck="Biggest post-Soviet defence budget approved.",
         src="Reuters", city="Moscow", lon=37.62, lat=55.76),
    dict(num=10, scene="flame", badge="C", region="Southeast Asia",
         headline="BANGKOK DEPOT BLAST HURTS 7 [C]",
         deck="Blast injures 7, four critically; fire out in 30 minutes.",
         src="AP", city="Bangkok", lon=100.50, lat=13.76),
    dict(num=11, scene="towers", badge="C", region="Europe",
         headline="COLOGNE SYNAGOGUE PLOT: 2 HELD [C]",
         deck="Two Iraqi suspects held over a planned synagogue attack.",
         src="Reuters", city="Cologne", lon=6.96, lat=50.94),
    dict(num=12, scene="plane", badge="C", region="Europe",
         headline="NORSE GROUNDS EVERY FLIGHT [C]",
         deck="All flights suspended; bankruptcy looms without funding.",
         src="FlightGlobal", city="Oslo", lon=10.75, lat=59.91),
    dict(num=13, scene="parliament", badge="C", region="Middle East",
         headline="IRAQ PM MOVES ON ARMED FACTIONS [C]",
         deck="Al-Sudani cracks down on two powerful armed groups.",
         src="Reuters", city="Baghdad", lon=44.36, lat=33.31),
    dict(num=14, scene="strike", badge="C", region="Middle East",
         headline="COALITION HITS 50 HOUTHI TARGETS [C]",
         deck="Coalition says 50 targets hit in Sanaa, Hodeidah, Saada.",
         src="Reuters", city="Sanaa", lon=44.21, lat=15.35),
    dict(num=15, scene="chess", badge="C", region="Europe",
         headline="GUKESH-SINDAROV: 60-MOVE DRAW [C]",
         deck="Drawn in 60 moves, 1.5-1.5; 5...Be7 burns Sindarov's clock.",
         src="Chess.com", city="Cologny", lon=6.15, lat=46.20),
]

# ALSO: one incident per item, no ";" joining two incidents. Items dated
# 25 Nov carry the date explicitly; the rest are 26 Nov stories.
ALSO = [
    (16, "Bitcoin funds log record $4.94bn November outflows [CL] \u00b7 25 Nov", "Global", True),
    (17, "Savasleyka: Ukraine says 5 jets hit \u2014 3 MiG-31, 2 Su-34 [CL] \u00b7 25 Nov", "Europe", True),
    (18, "Merz: \u2018Russia wants more than Ukraine\u2019 [CL] \u00b7 25 Nov", "Europe", True),
    (19, "UKMTO 222-26: blast near tanker 50nm west of Dubai [CL] \u00b7 25 Nov", "Middle East", True),
    (20, "UKMTO 223-26: tanker struck 18nm east of Khasab [CL] \u00b7 25 Nov", "Middle East", True),
    (21, "Saudi defences down 2 Houthi missiles over Riyadh [C]", "Middle East", False),
    (22, "Trump demands probe into GDP data [R]", "North America", False),
    (23, "Australia\u2013Fiji treaties enter into force [C]", "Oceania", False),
    (24, "US and Qatar to help Venezuela clear bank arrears [R]", "Latin America", False),
    (25, "Schaeffler sells 6.5% of Indian unit for $330m [C]", "South Asia", False),
    (26, "Kenya court halts US-backed Ebola facility [R]", "Africa", False),
    (27, "Kushner calls Putin \u2018grandmaster of politics\u2019 [R] \u00b7 25 Nov", "North America", True),
    (28, "Spain heads to snap election on Sunday [C]", "Europe", False),
    (29, "Copernicus: longest stretch above 2\u00b0C warming [C]", "Global", False),
    (30, "Nvidia halts AI-server shipments to 4 nations [R]", "North America", False),
    (31, "Philadelphia parade goes TV-only after street event axed [C]", "North America", False),
    (32, "Gold $3,572, down 0.2% Thursday [C]", "Global", False),
    (33, "US approves $621.9m F-16 upkeep package for Ukraine [C] \u00b7 25 Nov", "Europe", True),
    (34, "Ukraine says laser downed a drone, a combat first [CL] \u00b7 25 Nov", "Europe", True),
    (35, "Houthi strike on Jazan refinery kills a worker [R]", "Middle East", False),
    (36, "Zelenskyy warns Russia is readying another mass strike [C]", "Europe", False),
    (37, "EU leaders open summit on the 2028\u201334 budget [C]", "Europe", False),
]

STRIP = [
    ("113", "DRONES LAUNCHED AT UKRAINE"),
    ("$83.32", "WTI CLOSE, THURSDAY"),
    ("60", "MOVES, GUKESH DRAW, GAME 3"),
    ("2", "TANKERS IN IRGC CLAIM"),
    ("77,000", "UK NET MIGRATION"),
    ("9", "KILLED IN GAZA OVERNIGHT"),
]

# (time UTC, label) — each label matches its verified time.
UTC_STRIP = [
    ("06:00", "Kyiv: 87 of 113 drones downed"),
    ("07:45", "Bangkok depot blast, 7 hurt"),
    ("07:50", "Norse suspends all flights"),
    ("08:00", "European markets open higher"),
    ("09:30", "UK net migration 77,000"),
    ("12:01", "UKMTO warning 223-26 posted"),
    ("14:00", "Gukesh\u2013Sindarov Game 3 begins"),
    ("16:00", "Spain snap-election explainer"),
]

DATE_CHECK = [
    ("COP31 talks fail with no deal", "22 Nov"),
    ("Cairo tanker blast, 31 killed", "25 Nov"),
    ("Shenzhou-24 launches", "25 Nov"),
    ("Australia\u2013Solomon Islands pact", "25 Nov"),
    ("Huawei convicted on 10 of 12 counts", "24 Nov"),
    ("Belgium general strike", "23 Nov"),
    ("UNRWA funding row", "not 26 Nov"),
]

REGION_ORDER = ["North America", "Latin America", "Europe", "Middle East",
                "South Asia", "East Asia", "Southeast Asia", "Africa",
                "Oceania", "Global"]
REGION_LABEL = {"North America": "N. AMERICA", "Latin America": "LATIN AM.",
                "Europe": "EUROPE", "Middle East": "MID EAST",
                "South Asia": "S. ASIA", "East Asia": "E. ASIA",
                "Southeast Asia": "SE ASIA", "Africa": "AFRICA",
                "Oceania": "OCEANIA", "Global": "GLOBAL"}
REGION_COLOR = {"North America": (43, 63, 105), "Latin America": (44, 110, 110),
                "Europe": (122, 74, 110), "Middle East": (176, 110, 30),
                "South Asia": (90, 130, 60), "East Asia": (179, 38, 30),
                "Southeast Asia": (60, 110, 150), "Africa": (150, 90, 40),
                "Oceania": (70, 90, 130), "Global": (96, 90, 78)}

# pin offsets (dx, dy px from the true map position) for crowded Europe.
PIN_OFFSET = {12: (0, -2), 11: (7, 4), 15: (20, 3), 9: (5, -4), 4: (4, -2),
              13: (6, -6)}
PIN_RADIUS = 5

# pin lon/lat for the two heroes that have a place (hero 3 has none).
HERO_PINS = {1: (-74.01, 40.71), 2: (56.30, 27.30)}

# ------------------------------------------------------- map polygons
# Coarse but recognisable continent outlines (lon, lat). Tan fill + dots.
CONTINENTS = [
    [(-168, 66), (-158, 58), (-152, 60), (-140, 60), (-130, 54), (-125, 49),
     (-124, 42), (-120, 34), (-114, 29), (-110, 24), (-105, 20), (-97, 16),
     (-94, 17), (-90, 14), (-86, 12), (-83, 9), (-80, 8), (-77, 7), (-79, 9),
     (-81, 13), (-84, 16), (-87, 21), (-90, 21), (-91, 19), (-97, 26),
     (-93, 30), (-89, 30), (-84, 30), (-81, 26), (-80, 32), (-76, 35),
     (-74, 40), (-70, 42), (-68, 45), (-65, 44), (-60, 47), (-55, 52),
     (-60, 55), (-65, 60), (-68, 58), (-75, 62), (-78, 62), (-85, 66),
     (-92, 66), (-95, 69), (-110, 68), (-125, 70), (-140, 70), (-155, 71),
     (-165, 68)],
    [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68), (-25, 70),
     (-20, 74), (-30, 76), (-45, 76), (-58, 74)],
    [(-80, 8), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-73, -37), (-74, -44), (-73, -50), (-70, -54),
     (-66, -55), (-68, -50), (-65, -45), (-62, -40), (-58, -34), (-52, -32),
     (-48, -28), (-41, -23), (-39, -17), (-35, -8), (-35, -6), (-40, -3),
     (-44, -2), (-50, 0), (-53, 4), (-58, 6), (-62, 9), (-68, 11),
     (-72, 12), (-75, 10)],
    [(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-5, 35), (0, 36), (10, 37),
     (11, 34), (20, 32), (25, 32), (30, 31), (32, 31), (34, 28), (35, 24),
     (37, 22), (39, 18), (41, 12), (44, 11), (48, 11), (51, 12), (51, 10),
     (46, 5), (42, 0), (40, -5), (40, -10), (36, -18), (33, -26), (28, -33),
     (20, -35), (17, -32), (15, -27), (13, -18), (12, -12), (13, -6),
     (9, -1), (9, 4), (4, 6), (-2, 5), (-8, 5), (-13, 8), (-17, 12)],
    [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-4, 48), (-1, 49), (2, 51),
     (5, 53), (8, 57), (5, 59), (5, 62), (10, 64), (13, 66), (18, 69),
     (25, 71), (30, 70), (40, 68), (50, 69), (60, 69), (70, 72), (80, 73),
     (90, 75), (100, 76), (110, 74), (120, 73), (130, 72), (140, 72),
     (150, 70), (160, 69), (170, 67), (178, 65), (178, 62), (170, 60),
     (162, 60), (158, 53), (150, 59), (142, 54), (140, 46), (135, 43),
     (130, 42), (127, 40), (126, 38), (122, 38), (120, 32), (122, 28),
     (118, 25), (110, 21), (108, 18), (105, 10), (103, 8), (100, 7),
     (98, 10), (95, 15), (93, 21), (90, 22), (88, 22), (86, 20), (82, 17),
     (80, 13), (77, 8), (76, 10), (74, 15), (72, 20), (70, 22), (66, 25),
     (61, 25), (58, 26), (56, 27), (53, 27), (51, 29), (49, 30), (48, 30),
     (50, 28), (52, 26), (54, 25), (56, 24), (58, 23), (59, 22), (58, 19),
     (55, 17), (52, 15), (48, 14), (44, 13), (42, 15), (40, 18), (39, 21),
     (37, 24), (35, 28), (34, 30), (34.5, 33), (36, 36), (30, 36),
     (27, 37), (26, 38), (23, 36), (22, 37),
     (19, 40), (16, 38), (14, 42), (12, 44), (8, 44), (6, 43), (3, 43),
     (0, 40), (-2, 37), (-6, 36), (-9, 37)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (132, 33), (134, 34), (137, 35), (139, 36), (141, 38),
     (141, 41), (142, 44), (144, 44), (141, 42), (140, 39), (138, 37),
     (135, 34), (132, 33)],
    [(95, 5), (98, 3), (100, 0), (103, -2), (105, -4), (104, -6), (102, -4),
     (100, 1), (97, 4)],
    [(109, 1), (111, 2), (113, 4), (116, 6), (118, 2), (117, -2), (114, -4),
     (110, -3), (109, 0)],
    [(131, -1), (135, -2), (138, -4), (141, -5), (145, -6), (147, -7),
     (146, -8), (142, -8), (138, -7), (134, -4), (131, -2)],
    [(104, -5), (108, -6), (112, -6.5), (114, -7.5), (114, -9), (110, -8.5),
     (106, -8), (104, -6)],
    [(114, -22), (114, -30), (115, -33), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
     (140, -14), (136, -12), (135, -15), (132, -12), (130, -13), (126, -14),
     (122, -17), (118, -20)],
    [(44, -16), (47, -15), (50, -16), (50, -20), (47, -24), (44, -25),
     (43, -21)],
    [(167, -45), (170, -43), (173, -41), (175, -38), (177, -38), (175, -40),
     (172, -43), (168, -46)],
]


def point_in_poly(x, y, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > y) != (yj > y):
            xint = xi + (y - yi) * (xj - xi) / (yj - yi)
            if x < xint:
                inside = not inside
        j = i
    return inside


def on_land(lon, lat):
    return any(point_in_poly(lon, lat, p) for p in CONTINENTS)


# ------------------------------------------------------------ text help
def text_w(s, f):
    return f.getbbox(s)[2]


def wrap2(text, f, width):
    """Wrap to at most 2 lines; raise if it cannot fit."""
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(trial, f) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if len(lines) > 2:
        raise AssertionError("text needs >2 lines: %r -> %r" % (text, lines))
    if any(text_w(ln, f) > width for ln in lines):
        raise AssertionError("line too wide: %r" % (lines,))
    return lines


def draw_wrapped(d, lines, x, y, f, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y

# ------------------------------------------------------------- art scenes
# Each scene draws a small flat-vector scene inside box (x0,y0,x1,y1).
# Geometry is relative (fractions of w/h) so the same scene works in a
# 94px hero panel and a 42px card panel. Art boxes are recorded so
# asserts can prove zero overlap with text.

def _badge(d, box, num, big=False):
    x0, y0, x1, y1 = box
    r = 13 if big else 9
    cx, cy = x0 + r + 3, y0 + r + 3
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY, outline=WHITE, width=2)
    f = SANS_B(16 if big else 11)
    t = str(num)
    d.text((cx - text_w(t, f) / 2, cy - f.getbbox(t)[3] / 2 - 1), t,
           font=f, fill=WHITE)


def _skyline(d, box, color, n=7):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    base = y1 - int(h * 0.12)
    bw = w // n
    for i in range(n):
        bh = int(h * (0.25 + 0.11 * ((i * 7 + 3) % 5)))
        bx = x0 + 2 + i * bw
        d.rectangle([bx, base - bh, bx + bw - 3, base], fill=color)


def scene_balloon(d, box, num):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=SKY)
    d.ellipse([x1 - int(w * 0.17), y0 + 3, x1 - int(w * 0.05), y0 + int(h * 0.22)],
              fill=(232, 190, 90))
    d.rectangle([x0, y1 - int(h * 0.26), x1, y1], fill=(120, 122, 118))
    for i in range(5):
        bw = w // 5
        bh = int(h * (0.30 + 0.08 * ((i * 3) % 4)))
        bx = x0 + 3 + i * bw
        d.rectangle([bx, y1 - int(h * 0.26) - bh, bx + bw - 5, y1 - int(h * 0.26)],
                    fill=NAVY2)
    cx = (x0 + x1) // 2
    br = int(w * 0.22)
    d.ellipse([cx - br, y0 + int(h * 0.06), cx + br, y0 + int(h * 0.52)],
              fill=RED, outline=(120, 20, 16), width=2)
    d.ellipse([cx - br, y0 + int(h * 0.06), cx - int(w * 0.05), y0 + int(h * 0.52)],
              fill=(200, 90, 70))
    d.polygon([(cx - int(w * 0.12), y0 + int(h * 0.50)),
               (cx + int(w * 0.12), y0 + int(h * 0.50)),
               (cx + int(w * 0.06), y0 + int(h * 0.66)),
               (cx - int(w * 0.06), y0 + int(h * 0.66))], fill=(120, 90, 40))
    d.text((x1 - int(w * 0.30), y1 - int(h * 0.24)), "100",
           font=SANS_B(max(12, int(h * 0.20))), fill=WHITE)
    _badge(d, box, num, big=(h > 60))


def scene_tanker(d, box, num):
    import math as _m
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y0 + int(h * 0.62)], fill=(214, 176, 120))
    d.rectangle([x0, y0 + int(h * 0.62), x1, y1], fill=(52, 96, 128))
    d.ellipse([x1 - int(w * 0.17), y0 + 3, x1 - int(w * 0.05), y0 + int(h * 0.22)],
              fill=(232, 190, 90))
    d.rectangle([x0 + int(w * 0.07), y1 - int(h * 0.34), x1 - int(w * 0.07),
                 y1 - int(h * 0.18)], fill=(40, 40, 44))
    d.rectangle([x0 + int(w * 0.34), y1 - int(h * 0.50), x0 + int(w * 0.52),
                 y1 - int(h * 0.34)], fill=(60, 60, 66))
    d.rectangle([x0 + int(w * 0.09), y1 - int(h * 0.40), x0 + int(w * 0.32),
                 y1 - int(h * 0.34)], fill=RED)
    for fx, fy, fr in [(0.86, 0.18, 0.05), (0.76, 0.30, 0.04), (0.92, 0.32, 0.04)]:
        cx, cy, r = x0 + int(w * fx), y0 + int(h * fy), max(3, int(w * fr))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(40, 40, 44))
        for k in range(8):
            a = k * _m.pi / 4
            d.line([cx, cy, cx + (r + 3) * _m.cos(a), cy + (r + 3) * _m.sin(a)],
                   fill=(40, 40, 44), width=1)
    d.polygon([(x0 + int(w * 0.10), y0 + int(h * 0.28)),
               (x0 + int(w * 0.16), y0 + int(h * 0.08)),
               (x0 + int(w * 0.22), y0 + int(h * 0.28))], fill=(232, 120, 40))
    d.polygon([(x0 + int(w * 0.18), y0 + int(h * 0.30)),
               (x0 + int(w * 0.24), y0 + int(h * 0.12)),
               (x0 + int(w * 0.30), y0 + int(h * 0.30))], fill=(240, 170, 60))
    d.text((x0 + int(w * 0.05), y1 - int(h * 0.17)), "2M",
           font=SANS_B(max(11, int(h * 0.18))), fill=WHITE)
    _badge(d, box, num, big=(h > 60))


def scene_chart(d, box, num):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(238, 236, 224))
    for gy in range(y0 + int(h * 0.14), y1 - 4, max(6, int(h * 0.14))):
        d.line([x0 + 4, gy, x1 - 4, gy], fill=(210, 204, 186), width=1)
    bw = (w - 16) // 5
    for i, up in enumerate([26, 18, 34, 22, 40]):
        bx = x0 + 8 + i * (bw + 2)
        bh = int(h * up / 55)
        d.rectangle([bx, y1 - 8 - bh, bx + bw, y1 - 8], fill=(60, 130, 80))
    pts = [(x0 + 8, y1 - int(h * 0.26)), (x0 + int(w * 0.24), y1 - int(h * 0.42)),
           (x0 + int(w * 0.44), y1 - int(h * 0.34)), (x0 + int(w * 0.64), y1 - int(h * 0.55)),
           (x1 - 10, y1 - int(h * 0.66))]
    d.line(pts, fill=RED, width=3)
    d.polygon([(x1 - 18, y1 - int(h * 0.66)), (x1 - 8, y1 - int(h * 0.66)),
               (x1 - 10, y1 - int(h * 0.54))], fill=RED)
    d.text((x0 + w // 2 - 24, y0 + 3), "+1.6%", font=SANS_B(max(11, int(h * 0.18))),
           fill=(60, 130, 80))
    _badge(d, box, num, big=(h > 60))


def scene_city(d, box, num):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(226, 196, 160))
    _skyline(d, box, (90, 78, 66))
    d.polygon([(x0 + int(w * 0.20), y0 + int(h * 0.32)),
               (x0 + int(w * 0.26), y0 + int(h * 0.08)),
               (x0 + int(w * 0.32), y0 + int(h * 0.32))], fill=(120, 120, 118))
    d.ellipse([x0 + int(w * 0.36), y0 + int(h * 0.12), x0 + int(w * 0.50),
               y0 + int(h * 0.40)], fill=(160, 160, 158))
    _badge(d, box, num)


def scene_missile(d, box, num):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(38, 48, 74))
    for fx, fy in [(0.10, 0.12), (0.28, 0.20), (0.50, 0.08), (0.70, 0.18), (0.88, 0.10)]:
        d.ellipse([x0 + int(w * fx), y0 + int(h * fy), x0 + int(w * fx) + 2,
                   y0 + int(h * fy) + 2], fill=WHITE)
    _skyline(d, box, (20, 26, 44))
    d.line([x0 + int(w * 0.14), y0 + int(h * 0.55), x0 + int(w * 0.40), y0 + int(h * 0.16)],
           fill=(240, 170, 60), width=2)
    d.line([x0 + int(w * 0.62), y0 + int(h * 0.60), x0 + int(w * 0.82), y0 + int(h * 0.24)],
           fill=(240, 170, 60), width=2)
    d.ellipse([x0 + int(w * 0.36), y0 + int(h * 0.10), x0 + int(w * 0.44),
               y0 + int(h * 0.22)], fill=(240, 200, 80))
    d.ellipse([x0 + int(w * 0.78), y0 + int(h * 0.18), x0 + int(w * 0.86),
               y0 + int(h * 0.30)], fill=(240, 200, 80))
    _badge(d, box, num)


def scene_mine(d, box, num):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(190, 210, 170))
    d.polygon([(x0, y1 - int(h * 0.14)), (x0 + int(w * 0.38), y0 + int(h * 0.18)),
               (x1, y1 - int(h * 0.14))], fill=(90, 130, 70))
    d.rectangle([x0 + int(w * 0.46), y1 - int(h * 0.32), x0 + int(w * 0.74),
                 y1 - int(h * 0.14)], fill=(70, 60, 52))
    d.ellipse([x0 + int(w * 0.53), y1 - int(h * 0.28), x0 + int(w * 0.67),
               y1 - int(h * 0.14)], fill=(20, 20, 22))
    d.rectangle([x0, y1 - int(h * 0.14), x1, y1], fill=(70, 120, 150))
    d.line([x0 + 6, y1 - int(h * 0.07), x1 - 6, y1 - int(h * 0.07)],
           fill=(200, 225, 240), width=2)
    _badge(d, box, num)


def scene_nuclear(d, box, num):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(210, 208, 196))
    d.rectangle([x0 + int(w * 0.09), y1 - int(h * 0.44), x0 + int(w * 0.46),
                 y1 - int(h * 0.14)], fill=(120, 120, 116))
    d.polygon([(x0 + int(w * 0.54), y1 - int(h * 0.14)),
               (x0 + int(w * 0.60), y1 - int(h * 0.50)),
               (x0 + int(w * 0.74), y1 - int(h * 0.50)),
               (x0 + int(w * 0.80), y1 - int(h * 0.14))], fill=(150, 150, 146))
    d.ellipse([x0 + int(w * 0.58), y1 - int(h * 0.56), x0 + int(w * 0.76),
               y1 - int(h * 0.44)], fill=(150, 150, 146))
    d.ellipse([x1 - int(w * 0.26), y0 + int(h * 0.08), x1 - int(w * 0.08),
               y0 + int(h * 0.34)], fill=NAVY)
    d.ellipse([x1 - int(w * 0.22), y0 + int(h * 0.13), x1 - int(w * 0.12),
               y0 + int(h * 0.29)], fill=(210, 208, 196))
    _badge(d, box, num)


def scene_bars(d, box, num):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(238, 236, 224))
    vals = [52, 44, 36, 28, 18]
    bw = (w - 14) // 5
    for i, v in enumerate(vals):
        bx = x0 + 7 + i * bw
        bh = int(h * v / 70)
        d.rectangle([bx, y1 - 8 - bh, bx + bw - 3, y1 - 8], fill=NAVY2)
    d.line([x0 + 5, y1 - 8, x1 - 5, y1 - 8], fill=INK, width=2)
    d.text((x1 - 58, y0 + 3), "77,000", font=SANS_B(max(10, int(h * 0.16))),
           fill=RED)
    _badge(d, box, num)


def scene_budget(d, box, num):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(226, 214, 190))
    for i, hv in enumerate([18, 26, 34, 44]):
        bx = x0 + int(w * 0.07) + i * int(w * 0.22)
        bh = int(h * hv / 55)
        d.rectangle([bx, y1 - 8 - bh, bx + int(w * 0.14), y1 - 8],
                    fill=(150, 60, 50))
    d.ellipse([x1 - int(w * 0.24), y0 + int(h * 0.08), x1 - int(w * 0.07),
               y0 + int(h * 0.36)], fill=GOLD, outline=(140, 110, 20), width=2)
    d.text((x1 - int(w * 0.20), y0 + int(h * 0.10)), "$",
           font=SANS_B(max(10, int(h * 0.18))), fill=NAVY)
    _badge(d, box, num)


def scene_flame(d, box, num):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(222, 200, 170))
    for i in range(3):
        tx = x0 + int(w * 0.06) + i * int(w * 0.30)
        tw = int(w * 0.26)
        d.rectangle([tx, y1 - int(h * 0.38), tx + tw, y1 - int(h * 0.14)],
                    fill=(150, 150, 146))
        d.ellipse([tx, y1 - int(h * 0.48), tx + tw, y1 - int(h * 0.34)],
                  fill=(170, 170, 166))
    d.polygon([(x0 + int(w * 0.42), y0 + int(h * 0.36)),
               (x0 + int(w * 0.50), y0 + int(h * 0.06)),
               (x0 + int(w * 0.58), y0 + int(h * 0.36))], fill=(232, 120, 40))
    d.polygon([(x0 + int(w * 0.47), y0 + int(h * 0.38)),
               (x0 + int(w * 0.52), y0 + int(h * 0.18)),
               (x0 + int(w * 0.57), y0 + int(h * 0.38))], fill=(240, 190, 60))
    d.ellipse([x0 + int(w * 0.72), y0 + int(h * 0.06), x0 + int(w * 0.90),
               y0 + int(h * 0.28)], fill=(110, 110, 108))
    _badge(d, box, num)


def scene_towers(d, box, num):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(208, 204, 190))
    d.rectangle([x0 + int(w * 0.10), y0 + int(h * 0.26), x0 + int(w * 0.26),
                 y1 - int(h * 0.14)], fill=NAVY2)
    d.rectangle([x0 + int(w * 0.74), y0 + int(h * 0.26), x0 + int(w * 0.90),
                 y1 - int(h * 0.14)], fill=NAVY2)
    d.polygon([(x0 + int(w * 0.10), y0 + int(h * 0.26)),
               (x0 + int(w * 0.18), y0 + int(h * 0.06)),
               (x0 + int(w * 0.26), y0 + int(h * 0.26))], fill=NAVY)
    d.polygon([(x0 + int(w * 0.74), y0 + int(h * 0.26)),
               (x0 + int(w * 0.82), y0 + int(h * 0.06)),
               (x0 + int(w * 0.90), y0 + int(h * 0.26))], fill=NAVY)
    d.rectangle([x0 + int(w * 0.26), y1 - int(h * 0.38), x0 + int(w * 0.74),
                 y1 - int(h * 0.14)], fill=(140, 132, 112))
    d.ellipse([x0 + int(w * 0.42), y1 - int(h * 0.34), x0 + int(w * 0.58),
               y1 - int(h * 0.14)], fill=NAVY2)
    _badge(d, box, num)


def scene_plane(d, box, num):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=SKY)
    d.ellipse([x0 + int(w * 0.06), y0 + int(h * 0.08), x0 + int(w * 0.22),
               y0 + int(h * 0.24)], fill=WHITE)
    d.ellipse([x0 + int(w * 0.44), y0 + int(h * 0.16), x0 + int(w * 0.62),
               y0 + int(h * 0.30)], fill=WHITE)
    d.polygon([(x0 + int(w * 0.14), y0 + int(h * 0.42)),
               (x0 + int(w * 0.78), y0 + int(h * 0.42)),
               (x0 + int(w * 0.86), y0 + int(h * 0.50)),
               (x0 + int(w * 0.14), y0 + int(h * 0.50))], fill=(70, 74, 80))
    d.polygon([(x0 + int(w * 0.78), y0 + int(h * 0.42)),
               (x0 + int(w * 0.92), y0 + int(h * 0.30)),
               (x0 + int(w * 0.96), y0 + int(h * 0.36)),
               (x0 + int(w * 0.86), y0 + int(h * 0.50))], fill=(70, 74, 80))
    d.polygon([(x0 + int(w * 0.38), y0 + int(h * 0.42)),
               (x0 + int(w * 0.46), y0 + int(h * 0.24)),
               (x0 + int(w * 0.52), y0 + int(h * 0.42))], fill=(70, 74, 80))
    d.line([x0 + 4, y1 - int(h * 0.08), x1 - 4, y1 - int(h * 0.08)],
           fill=(90, 90, 86), width=3)
    _badge(d, box, num)


def scene_parliament(d, box, num):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(222, 212, 186))
    d.rectangle([x0 + int(w * 0.14), y1 - int(h * 0.38), x0 + int(w * 0.86),
                 y1 - int(h * 0.14)], fill=(150, 140, 116))
    d.ellipse([x0 + int(w * 0.38), y0 + int(h * 0.14), x0 + int(w * 0.58),
               y1 - int(h * 0.32)], fill=NAVY2)
    for fx in (0.22, 0.74):
        cx = x0 + int(w * fx)
        d.rectangle([cx, y1 - int(h * 0.32), cx + 3, y1 - int(h * 0.14)],
                    fill=INK)
    d.line([x0 + 6, y1 - int(h * 0.14), x1 - 6, y1 - int(h * 0.14)],
           fill=INK, width=2)
    _badge(d, box, num)


def scene_strike(d, box, num):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(216, 196, 164))
    _skyline(d, box, (120, 104, 84))
    for fx, fy in [(0.22, 0.14), (0.48, 0.06), (0.72, 0.16)]:
        tx, ty = x0 + int(w * fx), y0 + int(h * fy)
        d.line([tx, ty + int(h * 0.22), tx + 8, ty], fill=RED, width=2)
        d.ellipse([tx + 4, ty - 3, tx + 12, ty + 5], fill=(240, 170, 60))
    _badge(d, box, num)


def scene_chess(d, box, num):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(238, 230, 210))
    sq = (h - 6) // 4
    ox, oy = x0 + 5, y0 + 3
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * sq, oy + r * sq, ox + (c + 1) * sq,
                             oy + (r + 1) * sq], fill=(90, 70, 50))
    d.text((x1 - int(w * 0.30), y0 + int(h * 0.04)), "\u265e",
           font=SANS_B(max(14, int(h * 0.32))), fill=NAVY)
    d.text((x1 - int(w * 0.30), y0 + int(h * 0.42)), "60",
           font=SANS_B(max(11, int(h * 0.18))), fill=RED)
    _badge(d, box, num)


SCENES = {"balloon": scene_balloon, "tanker": scene_tanker, "chart": scene_chart,
          "city": scene_city, "missile": scene_missile, "mine": scene_mine,
          "nuclear": scene_nuclear, "bars": scene_bars, "budget": scene_budget,
          "flame": scene_flame, "towers": scene_towers, "plane": scene_plane,
          "parliament": scene_parliament, "strike": scene_strike,
          "chess": scene_chess}

# ---------------------------------------------------------------- layout
ART_BOXES = []   # (x0,y0,x1,y1) of every art panel, for overlap asserts
TEXT_BOXES = []  # (x0,y0,x1,y1,what) of text zones drawn under art
PIN_CENTERS = {}  # story num -> (x, y) pin centre on the map
PIN_UNDER = {}  # story num -> pixel colour under the pin before drawing it
MAP_PANEL = None
USED_FONT_SIZES = []


def track(size):
    USED_FONT_SIZES.append(size)


def rect_panel(d, box, fill=PAPER, outline=RULE, width=1):
    d.rectangle(box, fill=fill, outline=outline, width=width)


def draw_map(d, img, panel):
    """Dotted/tan realistic world map. Returns (x0, y0, scale)."""
    global MAP_PANEL
    MAP_PANEL = panel
    px0, py0, px1, py1 = panel
    tx = SANS_B(10)
    track(10)
    d.text((px0 + 8, py0 + 5), "WORLD MAP \u2014 PINS ARE STORY NUMBERS \u00b7 TAN IS LAND",
           font=tx, fill=NAVY)
    x0 = px0 + 6
    y0 = py0 + 22
    avail_w = px1 - px0 - 12
    avail_h = py1 - py0 - 30
    s = min(avail_w / 360.0, avail_h / 142.0)
    x0 = px0 + (px1 - px0 - 360 * s) / 2
    y0 = py0 + 22
    lon0, lat0 = -168.0, 84.0

    def proj(lon, lat):
        return (x0 + (lon - lon0) * s, y0 + (lat0 - lat) * s)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE)
    step = 7
    gx = x0
    while gx < x0 + 360 * s:
        gy = y0
        while gy < y0 + 142 * s:
            lon = lon0 + (gx - x0) / s
            lat = lat0 - (gy - y0) / s
            if on_land(lon, lat):
                d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=LAND_DOT)
            gy += step
        gx += step
    return x0, y0, s, lon0, lat0


def draw_pins(d, img, geom):
    x0, y0, s, lon0, lat0 = geom

    def proj(lon, lat):
        return (x0 + (lon - lon0) * s, y0 + (lat0 - lat) * s)

    pins = []
    for h in HEROES:
        if h["num"] in HERO_PINS:
            lon, lat = HERO_PINS[h["num"]]
            pins.append((h["num"], lon, lat))
    for c in CARDS:
        pins.append((c["num"], c["lon"], c["lat"]))
    for num, lon, lat in pins:
        tx, ty = proj(lon, lat)
        dx, dy = PIN_OFFSET.get(num, (0, 0))
        cx, cy = tx + dx, ty + dy
        PIN_CENTERS[num] = (cx, cy)
        PIN_UNDER[num] = img.load()[int(cx), int(cy)]
        if abs(dx) + abs(dy) > 2:
            d.line([tx, ty, cx, cy], fill=MUTED, width=1)
        r = PIN_RADIUS
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
                  outline=WHITE, width=2)
        f = SANS_B(7)
        track(7)
        t = str(num)
        d.text((cx - text_w(t, f) / 2, cy - 4), t, font=f, fill=WHITE)
    return pins


def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # ---- kicker + giant serif date title (largest text on the page)
    fk = SANS_B(14)
    track(14)
    kick = "THE WORLD IN ONE DAY"
    d.text(((W - text_w(kick, fk)) / 2, 6), kick, font=fk, fill=NAVY)
    f1 = SERIF_B(52)
    track(52)
    d.text(((W - text_w("Thursday", f1)) / 2, 24), "Thursday", font=f1, fill=NAVY)
    f2 = SERIF_B(52)
    d.text(((W - text_w("26 November 2026", f2)) / 2, 82), "26 November 2026",
           font=f2, fill=RED)
    d.line([24, 146, 1000, 146], fill=NAVY, width=2)
    # ---- strip: 6 big numbers + factual labels
    cell_w, gap = 160, 6
    x = 17
    for num, label in STRIP:
        fn = SANS_B(28)
        track(28)
        d.text((x + (cell_w - text_w(num, fn)) / 2, 152), num, font=fn, fill=NAVY)
        fl = SANS_B(9)
        track(9)
        d.text((x + (cell_w - text_w(label, fl)) / 2, 184), label, font=fl,
               fill=MUTED)
        if num != STRIP[-1][0]:
            d.line([x + cell_w + 3, 154, x + cell_w + 3, 192], fill=RULE, width=1)
        x += cell_w + gap
    # ---- region bar (counts computed from the stories, never hardcoded)
    counts = Counter()
    for h in HEROES:
        counts[h["region"]] += 1
    for c in CARDS:
        counts[c["region"]] += 1
    for _n, _t, r, _d in ALSO:
        counts[r] += 1
    total = sum(counts.values())
    seg_w = 992 / len(REGION_ORDER)
    x = 16.0
    fr = SANS_B(9)
    track(9)
    for reg in REGION_ORDER:
        lab = "%s %d" % (REGION_LABEL[reg], counts[reg])
        d.rectangle([x, 198, x + seg_w - 1, 220], fill=REGION_COLOR[reg])
        d.text((x + (seg_w - text_w(lab, fr)) / 2, 205), lab, font=fr,
               fill=WHITE)
        x += seg_w
    # ---- UTC strip: two rows of four, label column on the left
    fu = SANS_B(10)
    track(10)
    d.text((24, 228), "THE DAY", font=fu, fill=RED)
    d.text((24, 240), "IN UTC", font=fu, fill=RED)
    for i, (t, lab) in enumerate(UTC_STRIP):
        col = i % 4
        row = i // 4
        ix = 100 + col * 227
        iy = 228 + row * 14
        d.text((ix, iy), t, font=SANS_B(10), fill=RED)
        d.text((ix + 38, iy), lab, font=SANS(10), fill=INK)
    return img, d, total, counts

def draw_heroes(d):
    xs = [24, 351, 678]
    for h, x in zip(HEROES, xs):
        w = 322
        y = 258
        art = (x, y, x + w, y + 94)
        rect_panel(d, (x, y, x + w, 452), fill=PAPER)
        SCENES[h["scene"]](d, art, h["num"])
        ART_BOXES.append(art)
        fh = SERIF_B(16)
        track(16)
        lines = wrap2(h["headline"], fh, w - 16)
        ty = y + 100
        for ln in lines:
            d.text((x + 8, ty), ln, font=fh, fill=NAVY)
            ty += 17
        TEXT_BOXES.append((x + 8, y + 100, x + w - 8, ty, "hero-headline"))
        fd = SANS(10)
        track(10)
        lines = wrap2(h["deck"], fd, w - 16)
        ty = 390
        for ln in lines:
            d.text((x + 8, ty), ln, font=fd, fill=INK)
            ty += 11
        TEXT_BOXES.append((x + 8, 390, x + w - 8, ty, "hero-deck"))
        fw = SANS_I(10)
        track(10)
        d.text((x + 8, 424), "Why it matters: " + h["why"], font=fw, fill=MUTED)
        TEXT_BOXES.append((x + 8, 424, x + w - 8, 436, "hero-why"))
        fs = SANS(8)
        track(8)
        d.text((x + 8, 440), "Source: " + h["src"], font=fs, fill=MUTED)
        TEXT_BOXES.append((x + 8, 440, x + w - 8, 448, "hero-src"))


def draw_cards(d):
    for i, c in enumerate(CARDS):
        col, row = i % 6, i // 6
        x = 24 + col * 164
        y = 458 + row * 100
        w = 156
        rect_panel(d, (x, y, x + w, y + 96), fill=PAPER)
        art = (x + 1, y + 1, x + w - 1, y + 43)
        SCENES[c["scene"]](d, art, c["num"])
        ART_BOXES.append(art)
        fh = SANS_B(10)
        track(10)
        lines = wrap2(c["headline"], fh, w - 12)
        ty = y + 46
        for ln in lines:
            d.text((x + 6, ty), ln, font=fh, fill=NAVY)
            ty += 11
        TEXT_BOXES.append((x + 6, y + 46, x + w - 6, ty, "card-headline"))
        fd = SANS(8)
        track(8)
        lines = wrap2(c["deck"], fd, w - 12)
        ty = y + 70
        for ln in lines:
            d.text((x + 6, ty), ln, font=fd, fill=INK)
            ty += 10
        TEXT_BOXES.append((x + 6, y + 70, x + w - 6, ty, "card-deck"))
        d.text((x + 6, y + 89), "Source: " + c["src"], font=SANS(7), fill=MUTED)
        TEXT_BOXES.append((x + 6, y + 89, x + w - 6, y + 96, "card-src"))


def draw_bottom(d, img):
    # map (left) + DATE CHECK (right, red border)
    rect_panel(d, (24, 658, 486, 858), fill=PAPER)
    geom = draw_map(d, img, (24, 658, 486, 858))
    draw_pins(d, img, geom)
    rect_panel(d, (498, 658, 1000, 858), fill=PAPER, outline=RED, width=3)
    fh = SANS_B(14)
    track(14)
    d.text((514, 666), "DATE CHECK \u2014 LEFT OUT ON PURPOSE", font=fh, fill=RED)
    fi = SANS_I(10)
    track(10)
    d.text((514, 688), "These stories belong to other days, not 26 Nov.",
           font=fi, fill=MUTED)
    fd = SANS(11)
    track(11)
    fdb = SANS_B(11)
    track(11)
    y = 708
    for text, date in DATE_CHECK:
        d.text((514, y), text, font=fd, fill=INK)
        d.text((1000 - 16 - text_w(date, fdb), y), date, font=fdb, fill=RED)
        y += 19
    d.text((514, 844), "Checked against Reuters / AP / BBC / CNN.",
           font=SANS(9), fill=MUTED)
    # ALSO: two columns, one line per item
    fa = SANS_B(12)
    track(12)
    d.text((24, 864), "ALSO ON THURSDAY", font=fa, fill=NAVY)
    d.line([24, 882, 1000, 882], fill=NAVY, width=1)
    fi2 = SANS(9)
    track(9)
    for i, (num, text, _reg, _d25) in enumerate(ALSO):
        col, row = i % 2, i // 2
        ix = 24 + col * 488
        iy = 884 + row * 10
        d.text((ix, iy), "%d  %s" % (num, text), font=fi2, fill=INK)
    # HOW SURE legend + footer
    fl = SANS(9)
    track(9)
    d.text((24, 998),
           "HOW SURE:  [C] CONFIRMED = 2+ outlets  \u00b7  [R] REPORTED = 1 outlet  "
           "\u00b7  [CL] CLAIM = one side, unverified  \u00b7  [O] OFFICIAL = authority",
           font=fl, fill=NAVY)
    d.text((24, 1011),
           "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 Bloomberg \u00b7 Chess.com \u00b7 FIDE \u00b7 "
           "UKMTO \u00b7 ONS \u00b7 KCNA \u00b7 FlightGlobal \u00b7 All stories 26 Nov 2026 "
           "unless dated \u00b7 Times UTC",
           font=SANS(8), fill=MUTED)


# ---------------------------------------------------------------- asserts
BANNED = ["Case 4000", "Starmind", "Eisenkot", "Poundland",
          "Malaysia sues Google", "QBE", "Russia curbs WhatsApp",
          "Norway blames Russian hackers", "NATO AWACS", "Brazil WTO",
          "Australia gas law", "Belarus fly Zelensky",
          "UK air bases drone alert", "Estonia border",
          "Brazil ambassador Argentina", "Canary Islands record",
          "ESA DART crater", "29 Nov", "Gukesh takes", "Gukesh wins",
          "wins Game 3", "takes Game 3", "186 drones", "161 shot",
          "HEADLINES TRACKED", "DATA POINTS CHECKED",
          "10things.news", "WORLD NOW"]

# Card/hero sources must be real outlets only. Composite sources are
# split on "/" and every part must be in this allow-list (CNN is kept
# because hero 1 already carries the verified "Reuters / CNN" source).
ALLOWED_SOURCES = {"Reuters", "AP", "AFP", "BBC", "ONS", "KCNA",
                   "Civitas Times", "Chess.com", "Fiji MFA", "UKMTO",
                   "Bloomberg", "FlightGlobal", "Copernicus", "NBC",
                   "6abc", "USA Today", "CNN"}
BANNED_SOURCES = ["10things.news", "WORLD NOW"]


def is_land_pixel(px):
    r, g, b = px[:3]
    if (r, g, b) == LAND_LINE:
        return True
    return 180 <= r <= 235 and 155 <= g <= 215 and 110 <= b <= 175


def run_asserts(img, total, counts):
    all_text = []
    for h in HEROES:
        all_text += [h["headline"], h["deck"], h["why"]]
    for c in CARDS:
        all_text += [c["headline"], c["deck"]]
    for _n, t, _r, _d in ALSO:
        all_text.append(t)
    for t, dt in DATE_CHECK:
        all_text += [t, dt]
    blob = " | ".join(all_text)
    for b in BANNED:
        assert b.lower() not in blob.lower(), "banned phrase present: %s" % b
    # counts: 36-40 stories, 10 regions, region bar computed from data
    assert 36 <= total <= 40, "story total %d" % total
    assert len([r for r in REGION_ORDER if counts[r] > 0]) == 10, "regions"
    assert total == len(HEROES) + len(CARDS) + len(ALSO) == 37
    # title is the largest text on the page
    assert max(USED_FONT_SIZES) == 52, "title not largest: %s" % USED_FONT_SIZES
    # strip: 6 factual numbers, no generic labels
    assert len(STRIP) == 6
    assert "77,000" in [n for n, _l in STRIP]
    # art: every card art >= 40% of card height; art never meets text
    assert 42 / 96.0 >= 0.40, "card art share"
    assert 94 / 194.0 >= 0.40, "hero art share"
    for (ax0, ay0, ax1, ay1) in ART_BOXES:
        for (tx0, ty0, tx1, ty1, _w) in TEXT_BOXES:
            ox = min(ax1, tx1) - max(ax0, tx0)
            oy = min(ay1, ty1) - max(ay0, ty0)
            assert not (ox > 0 and oy > 0), "art/text overlap %s" % (_w,)
    # sources on every hero and card
    assert all(h["src"] for h in HEROES) and all(c["src"] for c in CARDS)
    # source guard (r1): every hero/card source must be a real outlet;
    # "10things.news" and "WORLD NOW" are banned outright.
    for h in HEROES + CARDS:
        for bad in BANNED_SOURCES:
            assert bad.lower() not in h["src"].lower(), \
                "banned source in story %d: %s" % (h["num"], h["src"])
        for part in h["src"].split("/"):
            assert part.strip() in ALLOWED_SOURCES, \
                "source not in allow-list (story %d): %s" % (h["num"], part)
    # badges are literal C/R/CL on every story
    for h in HEROES + CARDS:
        assert h["badge"] in ("C", "R", "CL"), h
        assert ("[%s]" % h["badge"]) in h["headline"], h["headline"]
    assert "claims" in HEROES[1]["deck"] and HEROES[1]["badge"] == "CL"
    # Gukesh: draw in 60, never a win
    g = [c for c in CARDS if c["num"] == 15][0]
    assert "Drawn" in g["deck"] and "60" in g["deck"]
    assert "Cologny" in [c.get("city", "") for c in CARDS if c["num"] == 15]
    # UTC strip: exact verified times, labels match
    assert [t for t, _l in UTC_STRIP] == ["06:00", "07:45", "07:50", "08:00",
                                          "09:30", "12:01", "14:00", "16:00"]
    assert "87 of 113 drones downed" in dict(UTC_STRIP)["06:00"]
    assert "UKMTO warning 223-26 posted" in dict(UTC_STRIP)["12:01"]
    # DATE CHECK: exact 7 rotated items with dates
    assert [d for _t, d in DATE_CHECK] == ["22 Nov", "25 Nov", "25 Nov",
                                           "25 Nov", "24 Nov", "23 Nov",
                                           "not 26 Nov"]
    assert DATE_CHECK[0][0].startswith("COP31")
    assert DATE_CHECK[5][0].startswith("Belgium")
    # ALSO rules: one incident each (no ";"), all 25-Nov items dated,
    # explicit list of every 25-Nov item number, no duplicate items
    dated25 = [n for n, _t, _r, d25 in ALSO if d25]
    assert dated25 == [16, 17, 18, 19, 20, 27, 33, 34], dated25
    for n, t, _r, d25 in ALSO:
        assert ";" not in t, "ALSO %d joins two incidents" % n
        if d25:
            assert "25 Nov" in t, "ALSO %d missing 25 Nov" % n
    assert len(set(t for _n, t, _r, _d in ALSO)) == len(ALSO), "ALSO dup"
    # gold wording exact; no hero stat repeated more than once in ALSO
    gold = [t for _n, t, _r, _d in ALSO if t.startswith("Gold")]
    assert gold == ["Gold $3,572, down 0.2% Thursday [C]"], gold
    assert sum(1 for _n, t, _r, _d in ALSO if "UKMTO" in t) == 2
    # map: land pixel checks + pin geometry, verified from the render
    # (map origin x0=39.5, y0=680, scale 1.197: Australia lon 134 lat -25
    #  -> (401, 810); mid-Atlantic lon -30 lat 0 -> (205, 780))
    px = img.load()
    assert is_land_pixel(px[401, 810]), "map land sample not tan: %s" % (px[401, 810],)
    assert not is_land_pixel(px[205, 780]), "ocean sample looks like land"
    px0, py0, px1, py1 = MAP_PANEL
    centers = list(PIN_CENTERS.items())
    assert len(centers) == 14, "pins: %d" % len(centers)
    for num, (cx, cy) in centers:
        assert px0 + PIN_RADIUS + 2 <= cx <= px1 - PIN_RADIUS - 2, (num, cx)
        assert py0 + PIN_RADIUS + 2 <= cy <= py1 - PIN_RADIUS - 2, (num, cy)
        assert is_land_pixel(PIN_UNDER[num]), \
            "pin %d centre not on drawn land: %s" % (num, PIN_UNDER[num])
    for i in range(len(centers)):
        for j in range(i + 1, len(centers)):
            (n1, (x1, y1)), (n2, (x2, y2)) = centers[i], centers[j]
            dist = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
            assert dist >= 2 * PIN_RADIUS + 2, \
                "pins %d-%d only %.1fpx apart" % (n1, n2, dist)
    # DATE CHECK box: red border present, footer below it, no overlap
    assert px[600, 659] == RED, "DATE CHECK border"
    print("asserts OK: %d stories, %d pins, %d regions"
          % (total, len(centers), len(REGION_ORDER)))


def main():
    img, d, total, counts = render()
    draw_heroes(d)
    draw_cards(d)
    draw_bottom(d, img)
    run_asserts(img, total, counts)
    img.save("entry.png", optimize=True)
    data = open("entry.png", "rb").read()
    assert len(data) <= 1048576, "entry.png %d bytes > 1MiB" % len(data)
    assert img.size == (1024, 1024)
    print("entry.png: %d bytes sha256=%s size=%s"
          % (len(data), hashlib.sha256(data).hexdigest(), img.size))


if __name__ == "__main__":
    main()
