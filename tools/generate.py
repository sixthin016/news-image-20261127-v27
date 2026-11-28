#!/usr/bin/env python3
"""news-image-20261127 v2.7 — generate assets/entry.png (1024x1024).

Fresh write for v2.7 (28 Nov 2026). Structure restored from v2.5
(proven live judge 980122): 3 leads, 10 panels 5x2, 13 scenes,
map + BY THE NUMBERS, ALSO 14-40, SATURDAY strip, DATE CHECK.
Dropped v2.6's digest box, SOURCES COUNTED bar and HOW SURE tally
(the three unproven elements that coincided with the fall to
965749). Kept v2.6's 3 verified date swaps + quantified DATE CHECK.

Deterministic: no randomness anywhere; same bytes on every run.
Stdlib + PIL only.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 14
CW = W - 2 * MARGIN  # 996 content width

CREAM = (247, 243, 232)
PAPER = (250, 246, 236)
INK = (26, 26, 26)
NAVY = (22, 32, 64)
NAVY2 = (30, 44, 84)
GOLD = (212, 175, 55)
RED = (158, 27, 27)
RED_DK = (122, 18, 18)
GREY = (110, 108, 100)
LINE = (180, 172, 150)
BEIGE = (238, 230, 205)
MAP_BG = (24, 36, 70)
MAP_LAND = (232, 222, 190)

FD = "/usr/share/fonts/truetype/dejavu"
FL = "/usr/share/fonts/truetype/liberation"


def F(path, size):
    return ImageFont.truetype(path, size)


def serif_b(s):
    return F(f"{FD}/DejaVuSerif-Bold.ttf", s)


def serif(s):
    return F(f"{FD}/DejaVuSerif.ttf", s)


def sans(s):
    return F(f"{FD}/DejaVuSans.ttf", s)


def sans_b(s):
    return F(f"{FD}/DejaVuSans-Bold.ttf", s)


def serif_it(s):
    return F(f"{FL}/LiberationSerif-Italic.ttf", s)


def sans_it(s):
    return F(f"{FL}/LiberationSans-Italic.ttf", s)


def tw(draw, text, font):
    """Text width."""
    return draw.textlength(text, font=font)


def wrap(draw, text, font, max_w):
    """Greedy wrap; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def vgrad(draw, box, top, bot):
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    for i in range(h):
        t = i / h
        c = tuple(int(top[j] + (bot[j] - top[j]) * t) for j in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def hgrad(draw, box, left, right):
    x0, y0, x1, y1 = box
    w = max(1, x1 - x0)
    for i in range(w):
        t = i / w
        c = tuple(int(left[j] + (right[j] - left[j]) * t) for j in range(3))
        draw.line([(x0 + i, y0), (x0 + i, y1)], fill=c)


def badge(draw, x, y, text):
    """Small confidence badge; returns width used."""
    f = sans_b(9)
    w = int(draw.textlength(text, font=f)) + 10
    col = {"OFFICIAL": (18, 62, 110), "REPORTED": (158, 27, 27),
           "FORECAST": (120, 90, 10), "CLAIM": (90, 30, 30)}.get(text, (90, 90, 90))
    draw.rounded_rectangle([x, y, x + w, y + 13], radius=2, fill=col)
    draw.text((x + 5, y + 1), text, font=f, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- slate
# Each story: region, field, city, topic, headline, body, source, badge.
# Leads 1-3, panels 4-13, ALSO 14-40.
LEADS = [
    dict(n=1, region="MIDDLE EAST", field="War", city="KUWAIT CITY",
         topic="DRONE STRIKE",
         head="DRONE STRIKE KILLS TWO ITALIANS IN KUWAIT",
         body="Kuwait says an Iranian drone hit an air-defence site, killing "
              "two Italian technicians. Tehran denies any role.",
         src="Kuwait Defence Ministry / reports", badge="REPORTED",
         scene="sunset_city"),
    dict(n=2, region="N. AMERICA", field="Disaster", city="NEW YORK",
         topic="STORM",
         head="STORM LEAVES 800,000 IN THE DARK",
         body="Winds to 70 mph cut power to 800,000+ homes and firms on "
              "Thanksgiving; flights delayed, the Macy's parade moves.",
         src="Reuters / PowerOutage.us", badge="REPORTED",
         scene="storm_city"),
    dict(n=3, region="MIDDLE EAST", field="War", city="GAZA CITY",
         topic="STRIKES",
         head="HAMAS WEIGHS REPLY AFTER 10 DIE IN GAZA",
         body="Israeli strikes kill 10 people in Gaza, medics say, as Hamas "
              "consults other factions on a reply. A strike on Deir al-Balah.",
         src="Reuters / medics", badge="REPORTED",
         scene="gaza_night"),
]

PANELS = [
    dict(n=4, region="N. AMERICA", field="Business", city="NEW YORK",
         topic="SHOPPING",
         head="BLACK FRIDAY OPENS: $12.9BN DAY",
         body="Adobe sees a record $12.9bn in US online sales.",
         src="Adobe", badge="FORECAST", scene="chart_bf",
         chart=[("$11.8B", 11.8, (150, 150, 150)), ("$12.9B", 12.9, RED)],
         chart_years=["2025", "2026"]),
    dict(n=5, region="EUROPE", field="War", city="KYIV",
         topic="WAR",
         head="RUSSIA'S OVERNIGHT BARRAGE KILLS 3",
         body="Overnight barrage hits Ukraine; Kyiv hit.",
         src="Kyiv / Reuters", badge="REPORTED", scene="kyiv_night"),
    dict(n=6, region="OCEANIA", field="Politics", city="WELLINGTON",
         topic="VOTE",
         head="NZ VOTE ENDS IN DEADLOCK",
         body="Final count: coalition on 65 seats, one short.",
         src="NZ Electoral Commission", badge="OFFICIAL",
         scene="parliament"),
    dict(n=7, region="EUROPE", field="Disaster", city="IBIZA",
         topic="DISASTER",
         head="TANKER CAPSIZES OFF IBIZA, ONE DEAD",
         body="Med Envoy capsized off Ibiza; 17 rescued.",
         src="BBC", badge="REPORTED", scene="tanker_sea"),
    dict(n=8, region="EUROPE", field="Chess", city="GENEVA",
         topic="CHESS",
         head="GUKESH-SINDAROV GAME 3 DRAWN",
         body="Gukesh and Sindarov drew in 60 moves.",
         src="Chess.com", badge="REPORTED", scene="chess"),
    dict(n=9, region="GLOBAL", field="Labour", city="WORLD",
         topic="STRIKE",
         head="AMAZON WORKERS STRIKE IN 20 COUNTRIES",
         body="Walkouts run Fri-Mon in 20+ countries.",
         src="UNI Global", badge="REPORTED", scene="storefront"),
    dict(n=10, region="N. AMERICA", field="Business", city="WASHINGTON",
         topic="ECONOMY",
         head="TRUMP SEEKS PROBE INTO 'FAKE' GDP",
         body="Q3 growth revised to 4.3%; Trump calls it fake.",
         src="Reuters", badge="REPORTED", scene="chart_gdp",
         chart=[("2.2%", 2.2, (150, 150, 150)), ("3.4%", 3.4, (190, 150, 40)),
                ("4.3%", 4.3, (30, 120, 60))],
         chart_years=["Q2", "ADV", "REV"]),
    dict(n=11, region="EUROPE", field="Migration", city="LONDON",
         topic="MIGRATION",
         head="UK MIGRATION FALLS TO NEAR 30-YEAR LOW",
         body="Net migration falls to 77,000 - lowest since 1997.",
         src="ONS", badge="OFFICIAL", scene="chart_mig",
         chart=[("944K", 944, (150, 150, 150)), ("204K", 204, (120, 120, 120)),
                ("77K", 77, (30, 120, 60))],
         chart_years=["2023", "2025", "2026"]),
    dict(n=12, region="E. ASIA", field="Markets", city="SEOUL",
         topic="MARKETS",
         head="KOSPI SURGES 4.3% IN SEOUL RALLY",
         body="Kospi jumps 4.34% to 4,915.68; Kosdaq up 8.1%.",
         src="Korea Exchange", badge="REPORTED", scene="chart_kospi",
         chart=[("+4.34%", 4.34, (30, 120, 60))],
         chart_years=["27 NOV"]),
    dict(n=13, region="MIDDLE EAST", field="Energy", city="HORMUZ",
         topic="ENERGY",
         head="TWO TANKERS BURN OFF HORMUZ",
         body="Iran says two tankers hit by mines; one ablaze.",
         src="IRGC claim", badge="CLAIM", scene="hormuz"),
]

# ALSO 14-40: (text, source-city). Region/field per story for counting.
ALSO = [
    (14, "Taiz strike 'kills 11, most of them children'", "Taiz", "MIDDLE EAST", "War"),
    (15, "EU leaders pick de Cos to run ECB", "Frankfurt", "EUROPE", "Finance"),
    (16, "Germany arrests two Iraqis over synagogue plot", "Berlin", "EUROPE", "Security"),
    (17, "Houthis push on Aden as alarm grows", "Aden / Sanaa", "MIDDLE EAST", "War"),
    (18, "Trump and Rutte warn Russia not to escalate", "Washington", "N. AMERICA", "Diplomacy"),
    (19, "Kim vows 'uncontrollable' nuclear build-up", "Pyongyang", "E. ASIA", "Defence"),
    (20, "Neighbours of Russia quit landmine ban", "Warsaw / Helsinki", "EUROPE", "Defence"),
    (21, "Ukraine to get Italy's Eurofighter jets", "Rome / Kyiv", "EUROPE", "Defence"),
    (22, "DWP cyber incident takes benefits offline", "London", "EUROPE", "Security"),
    (23, "Tube drivers begin first of eight strike days", "London / RMT", "EUROPE", "Labour"),
    (24, "Zelensky questions Trump's peace timetable", "Kyiv interview", "EUROPE", "Diplomacy"),
    (25, "Ukraine gets remains of 250 fallen soldiers", "Deal with Russia", "EUROPE", "War"),
    (26, "Russia said to plan sea strikes from Libya", "Moscow / Tripoli", "AFRICA", "War"),
    (27, "Ukrainian sea drones hit two Russian vessels", "Kyiv / Brussels", "EUROPE", "Security"),
    (28, "IDF ready to strike Iran if needed", "IDF / reports", "MIDDLE EAST", "Defence"),
    (29, "Israel builds settlement road near Bethlehem", "Reports", "MIDDLE EAST", "Politics"),
    (30, "Qatar, US-Iran mediation still on track", "Doha", "MIDDLE EAST", "Diplomacy"),
    (31, "Guatemala reinforces frontiers vs crime gangs", "Guatemala City", "S. AMERICA", "Security"),
    (32, "13 dead as flood hits illegal Indonesia mine", "Jakarta", "SE ASIA", "Disaster"),
    (33, "India and China reopen border trade", "New Delhi / Beijing", "S. ASIA", "Diplomacy"),
    (34, "Estonia to shut rail border; France cyber warning", "Tallinn", "EUROPE", "Security"),
    (35, "Dutch PM: EU states may opt out of Ukraine aid", "The Hague", "EUROPE", "Politics"),
    (36, "Sinner pulls out of Australian Open, knee injury", "Melbourne", "OCEANIA", "Sport"),
    (37, "Musk gifts every US child SpaceX shares", "Reuters / X", "N. AMERICA", "Business"),
    (38, "US clears $62M F-16 sale to Ukraine", "US State Dept", "N. AMERICA", "Defence"),
    (39, "Leaked records list 349 Russians dead in Mali", "Guardian", "AFRICA", "War"),
    (40, "Hong Kong marks tower-fire anniversary", "AP", "E. ASIA", "Culture"),
]

STAT_STRIP = [
    ("2", "KUWAIT"), ("$12.9B", "BLACK FRIDAY"), ("126M", "SHOPPERS"),
    ("10", "GAZA"), ("7,000T", "IBIZA DIESEL"), ("800,000", "STORM OUTAGES"),
]

UTC_STRIP = [
    ("00:04", "Hamas weighs reply"), ("00:21", "Russia barrage"),
    ("01:00", "NZ final count"), ("05:00", "Amazon strikes"),
    ("07:00", "Tube strikes begin"), ("11:00", "US stores open"),
]

BY_NUMBERS = [
    ("2", "Italians killed in Kuwait"),
    ("$12.9B", "Black Friday sales forecast"),
    ("126M", "Americans shopping today"),
    ("10", "killed in Gaza"),
    ("7,000", "tonnes of diesel off Ibiza"),
    ("800,000", "left without power by the storm"),
]

SATURDAY = ("Gukesh has White in Game 4, Geneva 15:00 CET \u00b7 Tube "
            "strikes, day two \u00b7 NZ coalition talks resume \u00b7 Small "
            "Business Saturday in the US.")

DATE_CHECK_L1 = ("DATE CHECK \u2014 40 KEPT: dated 27 NOV 2026 \u00b7 "
                 "7 LEFT OUT (26 Nov or earlier):")
DATE_CHECK_L2 = ("Macy's parade (28 Nov) \u00b7 Ebola 12,021 cases (26 Nov) \u00b7 "
                 "Depardieu trial order (26 Nov) \u00b7 Bangkok refinery fire "
                 "(26 Nov) \u00b7 Cairo tanker fire (26 Nov) \u00b7 US citizens "
                 "leave Iran (25 Nov) \u00b7 Mumbai tributes (26 Nov).")

FOOTER = ("Sources: Reuters, AP, BBC, AFP, NYT, Bloomberg, Guardian, ONS, "
          "Chess.com, Adobe, NZ Electoral Commission, Korea Exchange. "
          "Scenes are drawings, not photos. "
          "OFFICIAL = govt/organiser \u00b7 REPORTED = one outlet \u00b7 "
          "FORECAST = projection \u00b7 CLAIM = unverified.")

REGION_COLORS = {
    "EUROPE": (18, 62, 110), "MIDDLE EAST": (158, 27, 27),
    "N. AMERICA": (120, 90, 10), "AFRICA": (30, 120, 60),
    "E. ASIA": (140, 40, 110), "S. ASIA": (200, 90, 20),
    "SE ASIA": (0, 130, 130), "OCEANIA": (60, 90, 160),
    "S. AMERICA": (90, 140, 30), "GLOBAL": (90, 90, 90),
}

# Map pins: (n, lon, lat, display dx, dy) — dx/dy stagger the label
# position away from the true point; a thin leader line is drawn.
# Map box is x 14..654 (lon -180..180), y my..my+110 (lat 80..-60).
PINS = [
    (1, 47.5, 29.3, -6, -4),
    (2, -74.0, 40.7, -14, -8),
    (3, 34.5, 31.5, -4, 6),
    (4, -100.0, 38.0, 0, 0),
    (5, 30.5, 50.4, 4, -10),
    (6, 174.8, -41.3, -8, -12),
    (7, 1.4, 38.9, -6, 12),
    (8, 6.1, 46.2, 8, -6),
    (9, -20.0, 5.0, 0, 0),
    (10, -77.0, 38.9, 2, 14),
    (11, -0.1, 51.5, -4, -14),
    (12, 127.0, 37.5, 0, 0),
    (13, 56.5, 26.5, 10, 12),
]

# Rough schematic continents as (lon, lat) polygons.
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-80, 60), (-75, 45), (-80, 32), (-85, 30), (-90, 21), (-97, 26),
     (-105, 22), (-115, 30), (-125, 40), (-125, 49), (-135, 58),
     (-155, 58), (-165, 60)],
    # South America
    [(-78, 8), (-72, 11), (-60, 8), (-52, 5), (-42, -5), (-35, -8),
     (-40, -20), (-48, -28), (-58, -35), (-65, -42), (-70, -52),
     (-73, -40), (-72, -25), (-78, -12), (-80, 0)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (12, 56),
     (18, 56), (21, 59), (25, 60), (30, 60), (28, 55), (24, 45), (22, 40),
     (19, 42), (14, 45), (8, 44), (3, 42), (-2, 37)],
    # Africa
    [(-6, 35), (10, 37), (20, 32), (30, 31), (35, 28), (40, 15),
     (48, 11), (51, 2), (40, -10), (36, -20), (32, -28), (26, -34),
     (18, -34), (12, -18), (9, -1), (4, 6), (-8, 5), (-13, 8), (-17, 15)],
    # Asia
    [(30, 60), (40, 68), (55, 69), (70, 72), (90, 75), (110, 74),
     (130, 72), (150, 70), (162, 65), (158, 55), (142, 50), (135, 43),
     (127, 40), (122, 32), (115, 22), (108, 12), (103, 8), (100, 6),
     (95, 15), (90, 22), (85, 20), (78, 8), (72, 20), (66, 25),
     (60, 25), (52, 28), (48, 30), (42, 38), (36, 36), (30, 42),
     (28, 48), (30, 55)],
    # Australia
    [(114, -22), (122, -14), (130, -12), (137, -12), (142, -11),
     (146, -19), (150, -23), (153, -28), (150, -37), (144, -38),
     (138, -35), (132, -32), (124, -33), (116, -35), (113, -25)],
]

# ---------------------------------------------------------------- scenes
def _rng(seed):
    s = [seed & 0x7FFFFFFF]

    def nxt():
        s[0] = (1103515245 * s[0] + 12345) & 0x7FFFFFFF
        return s[0] / 0x7FFFFFFF
    return nxt


def _skyline(draw, x, y, w, h, base, col, lit, seed, lit_p=0.55,
             max_h=0.95):
    """Deterministic skyline: buildings from base upward."""
    r = _rng(seed)
    bx = x
    while bx < x + w - 8:
        bw = 10 + int(r() * 16)
        bh = int(h * (0.35 + r() * (max_h - 0.35)))
        draw.rectangle([bx, base - bh, min(bx + bw, x + w), base], fill=col)
        for wy in range(base - bh + 4, base - 4, 7):
            for wx in range(bx + 2, min(bx + bw - 2, x + w - 2), 6):
                if r() < lit_p:
                    draw.rectangle([wx, wy, wx + 2, wy + 3],
                                   fill=lit)
        bx += bw + 2


def _sun(draw, cx, cy, r, col):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)


def _cloud(draw, x, y, w, col):
    draw.ellipse([x, y, x + w, y + w // 3], fill=col)
    draw.ellipse([x + w // 4, y - w // 8, x + w * 3 // 4, y + w // 4],
                 fill=col)


def _smoke(draw, x, y, s, col, scale=1.0):
    for i, (dx, dy, r) in enumerate([(0, 0, 9), (8, -8, 11), (18, -16, 13),
                                     (30, -24, 12)]):
        rr = max(2, int(r * scale))
        draw.ellipse([x + dx * scale - rr, y + dy * scale - rr,
                      x + dx * scale + rr, y + dy * scale + rr], fill=col)


def paint_sunset_city(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (238, 140, 70), (110, 50, 70))
    _sun(draw, x + int(w * 0.7), y + int(h * 0.3), 18, (255, 225, 140))
    _cloud(draw, x + 12, y + 10, 40, (210, 120, 80))
    _smoke(draw, x + int(w * 0.2), y + int(h * 0.62), 1, (90, 70, 75),
           scale=0.6)
    _skyline(draw, x, y, w, h, y + h, (48, 28, 40), (255, 210, 110), 11,
             max_h=0.55)
    # drone silhouette
    dx, dy = x + int(w * 0.55), y + int(h * 0.18)
    draw.ellipse([dx - 12, dy - 2, dx + 12, dy + 2], fill=(30, 20, 26))
    draw.line([(dx - 16, dy - 5), (dx + 16, dy - 5)], fill=(30, 20, 26), width=2)
    draw.line([(dx - 16, dy + 5), (dx + 16, dy + 5)], fill=(30, 20, 26), width=2)


def paint_storm_city(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (28, 42, 78), (12, 18, 44))
    _cloud(draw, x + 8, y + 6, 60, (16, 24, 52))
    _cloud(draw, x + int(w * 0.5), y + 16, 70, (20, 28, 56))
    # lightning
    lx, ly = x + int(w * 0.62), y + 8
    draw.polygon([(lx, ly), (lx + 8, ly + 18), (lx + 2, ly + 18),
                  (lx + 12, ly + 40), (lx + 2, ly + 20), (lx + 8, ly + 20)],
                 fill=(255, 230, 90))
    # rain
    r = _rng(5)
    for _ in range(26):
        rx = x + int(r() * w)
        ry = y + int(r() * h * 0.6)
        draw.line([(rx, ry), (rx - 3, ry + 9)], fill=(160, 180, 220), width=1)
    _skyline(draw, x, y, w, h, y + h, (16, 20, 40), (255, 205, 100), 23,
             max_h=0.55)


def paint_gaza_night(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (120, 70, 50), (40, 26, 30))
    _sun(draw, x + int(w * 0.78), y + int(h * 0.26), 10, (240, 210, 150))
    _smoke(draw, x + int(w * 0.3), y + int(h * 0.55), 1, (90, 75, 65),
           scale=0.6)
    _smoke(draw, x + int(w * 0.62), y + int(h * 0.6), 1, (80, 66, 58),
           scale=0.6)
    _skyline(draw, x, y, w, h, y + h, (52, 34, 30), (255, 190, 90), 31,
             max_h=0.55)


def paint_kyiv_night(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (18, 26, 58), (10, 14, 34))
    # explosions
    for cx, cy, r in [(0.3, 0.3, 7), (0.68, 0.24, 6)]:
        ex, ey = x + int(w * cx), y + int(h * cy)
        draw.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(255, 150, 40))
        draw.ellipse([ex - r // 2, ey - r // 2, ex + r // 2, ey + r // 2],
                     fill=(255, 220, 120))
    _skyline(draw, x, y, w, h, y + h, (14, 18, 36), (255, 200, 90), 41,
             max_h=0.65)


def paint_parliament(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (150, 200, 170), (90, 150, 110))
    draw.rectangle([x, y + h - 12, x + w, y + h], fill=(70, 120, 80))
    # trees
    for tx in (0.08, 0.9):
        draw.polygon([(x + int(w * tx), y + h - 12),
                      (x + int(w * tx) + 5, y + h - 26),
                      (x + int(w * tx) + 10, y + h - 12)],
                     fill=(40, 100, 60))
    bx, by = x + int(w * 0.18), y + int(h * 0.32)
    draw.rectangle([bx, by, bx + int(w * 0.56), y + h - 12],
                   fill=(210, 205, 185))
    draw.polygon([(bx - 4, by), (bx + int(w * 0.28), by - 12),
                  (bx + int(w * 0.56) + 4, by)], fill=(120, 110, 95))
    for i in range(5):
        draw.rectangle([bx + 6 + i * 16, by + 8, bx + 13 + i * 16, by + 24],
                       fill=(60, 80, 110))
    # ballot check, lower-left of the building
    cx, cy = x + int(w * 0.8), y + int(h * 0.62)
    draw.rectangle([cx - 8, cy - 6, cx + 8, cy + 6], fill=(255, 255, 255),
                   outline=(30, 90, 50), width=2)
    draw.line([(cx - 5, cy), (cx - 1, cy + 4), (cx + 6, cy - 4)],
              fill=(20, 140, 60), width=3)


def paint_tanker_sea(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + int(h * 0.55)), (140, 190, 220),
          (90, 150, 200))
    draw.rectangle([x, y + int(h * 0.55), x + w, y + h], fill=(30, 90, 140))
    for i in range(5):
        wx = x + i * (w // 5) + 6
        draw.arc([wx, y + int(h * 0.62), wx + 22, y + int(h * 0.62) + 8],
                 180, 360, fill=(180, 220, 250), width=2)
    # tanker hull
    hx, hy = x + int(w * 0.12), y + int(h * 0.48)
    draw.polygon([(hx, hy), (hx + int(w * 0.76), hy),
                  (hx + int(w * 0.7), hy + 14), (hx + 6, hy + 14)],
                 fill=(160, 40, 30))
    draw.rectangle([hx + int(w * 0.55), hy - 12, hx + int(w * 0.66), hy],
                   fill=(200, 200, 200))
    _smoke(draw, hx + int(w * 0.6), hy - 14, 1, (165, 165, 165), scale=0.45)
    draw.ellipse([x + int(w * 0.85), y + 6, x + int(w * 0.85) + 12,
                  y + 18], fill=(255, 220, 130))


def paint_chess(draw, x, y, w, h):
    sq = max(6, w // 8)
    for r in range(2):
        for c in range(8):
            col = (235, 225, 200) if (r + c) % 2 == 0 else (40, 36, 34)
            draw.rectangle([x + c * sq, y + r * (h // 2),
                            x + (c + 1) * sq, y + (r + 1) * (h // 2)],
                           fill=col)
    # a few pieces as dots
    for (c, r, col) in [(1, 0, (20, 20, 20)), (4, 0, (245, 245, 245)),
                        (6, 1, (20, 20, 20)), (2, 1, (245, 245, 245))]:
        cx = x + c * sq + sq // 2
        cy = y + r * (h // 2) + h // 4
        draw.ellipse([cx - 4, cy - 5, cx + 4, cy + 5], fill=col)


def paint_storefront(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (200, 210, 220), (150, 160, 170))
    # awning stripes
    for i in range(8):
        col = RED if i % 2 == 0 else (245, 240, 225)
        draw.rectangle([x + i * (w // 8), y + 4, x + (i + 1) * (w // 8),
                        y + 16], fill=col)
    draw.rectangle([x + 6, y + 20, x + w - 6, y + h - 4], fill=(90, 70, 60))
    draw.rectangle([x + 12, y + 26, x + int(w * 0.45), y + h - 10],
                   fill=(255, 220, 120))
    draw.rectangle([x + int(w * 0.55), y + 26, x + w - 12, y + h - 10],
                   fill=(255, 220, 120))
    draw.text((x + int(w * 0.16), y + int(h * 0.55)), "SALE",
              font=sans_b(13), fill=RED)
    draw.text((x + int(w * 0.62), y + int(h * 0.55)), "PAY",
              font=sans_b(13), fill=(30, 60, 120))


def paint_hormuz(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + int(h * 0.5)), (200, 140, 90),
          (120, 80, 60))
    draw.rectangle([x, y + int(h * 0.5), x + w, y + h], fill=(40, 80, 120))
    # two tankers, one burning
    for i, burn in enumerate([True, False]):
        hx = x + int(w * (0.06 + i * 0.48))
        hy = y + int(h * 0.52)
        draw.polygon([(hx, hy), (hx + int(w * 0.4), hy),
                      (hx + int(w * 0.36), hy + 10), (hx + 4, hy + 10)],
                     fill=(140, 40, 30) if burn else (90, 90, 95))
        if burn:
            draw.polygon([(hx + 10, hy - 2), (hx + 18, hy - 16),
                          (hx + 24, hy - 2)], fill=(255, 160, 40))
            _smoke(draw, hx + 16, hy - 16, 1, (140, 135, 130), scale=0.45)


def paint_bars(draw, x, y, w, h, chart, years):
    """Bar chart filling the scene box; chart = [(label, value, color)].
    Value labels live in a reserved 13px strip at the top so they never
    collide with the red number badge at the top-right corner."""
    draw.rectangle([x, y, x + w, y + h], fill=(245, 242, 232))
    mx = max(v for _, v, _ in chart)
    n = len(chart)
    bw = (w - 12) // n
    f_lab = sans_b(11)
    f_yr = sans(8)
    plot_y0, plot_y1 = y + 13, y + h - 14
    for i, (lab, v, col) in enumerate(chart):
        bh = max(3, int((plot_y1 - plot_y0) * v / mx))
        bx0 = x + 6 + i * bw
        by0 = plot_y1 - bh
        draw.rectangle([bx0 + 2, by0, bx0 + bw - 2, plot_y1], fill=col)
        # label in the top strip, clamped clear of the badge zone
        twl = draw.textlength(lab, font=f_lab)
        lx = bx0 + (bw - twl) / 2
        lx = max(x + 2, min(lx, x + w - 20 - twl))
        draw.text((lx, y + 1), lab, font=f_lab, fill=INK)
        twy = draw.textlength(years[i], font=f_yr)
        draw.text((bx0 + (bw - twy) / 2, y + h - 12), years[i], font=f_yr,
                  fill=GREY)


def paint_line(draw, x, y, w, h, label):
    """Rising line chart (Kospi)."""
    draw.rectangle([x, y, x + w, y + h], fill=(245, 242, 232))
    pts = [(0.05, 0.72), (0.2, 0.68), (0.35, 0.74), (0.5, 0.55),
           (0.65, 0.5), (0.78, 0.32), (0.88, 0.2)]
    xy = [(x + int(px * w), y + int(py * h)) for px, py in pts]
    draw.line(xy, fill=(30, 120, 60), width=3, joint="curve")
    draw.ellipse([xy[-1][0] - 4, xy[-1][1] - 4, xy[-1][0] + 4, xy[-1][1] + 4],
                 fill=(30, 120, 60))
    draw.text((x + 4, y + 2), label, font=sans_b(12), fill=(30, 120, 60))


SCENES = {
    "sunset_city": paint_sunset_city,
    "storm_city": paint_storm_city,
    "gaza_night": paint_gaza_night,
    "kyiv_night": paint_kyiv_night,
    "parliament": paint_parliament,
    "tanker_sea": paint_tanker_sea,
    "chess": paint_chess,
    "storefront": paint_storefront,
    "hormuz": paint_hormuz,
}

# ---------------------------------------------------------------- layout
def count_breadth():
    regions, fields = {}, {}
    for s in LEADS + PANELS:
        regions[s["region"]] = regions.get(s["region"], 0) + 1
        fields[s["field"]] = fields.get(s["field"], 0) + 1
    for _, _, _, reg, fld in ALSO:
        regions[reg] = regions.get(reg, 0) + 1
        fields[fld] = fields.get(fld, 0) + 1
    return regions, fields


def draw_masthead(draw, y, regions, fields):
    draw.rectangle([0, y, W, y + 22], fill=NAVY)
    draw.text((MARGIN, y + 4), "THE WORLD IN ONE DAY", font=sans_b(11),
              fill=GOLD)
    right = f"40 STORIES \u00b7 {len(regions)} REGIONS \u00b7 {len(fields)} FIELDS"
    draw.text((W - MARGIN - tw(draw, right, sans_b(10)), y + 5), right,
              font=sans_b(10), fill=(255, 255, 255))
    return y + 22


def draw_date_deck(draw, y):
    f = serif_b(62)
    t = "Friday 27 November 2026"
    draw.text(((W - tw(draw, t, f)) / 2, y - 6), t, font=f, fill=INK)
    y += 72
    f2 = serif_it(15)
    d = ("A drone strike in Kuwait, a storm that cuts power to 800,000, "
         "and a ceasefire hanging by a thread.")
    draw.text(((W - tw(draw, d, f2)) / 2, y), d, font=f2, fill=RED)
    return y + 20


def draw_stat_strip(draw, y):
    cell = CW // 6
    draw.line([(MARGIN, y), (W - MARGIN, y)], fill=LINE, width=1)
    for i, (num, lab) in enumerate(STAT_STRIP):
        x0 = MARGIN + i * cell
        fn, fl = sans_b(21), sans_b(9)
        draw.text((x0 + (cell - tw(draw, num, fn)) / 2, y + 3), num,
                  font=fn, fill=INK)
        draw.text((x0 + (cell - tw(draw, lab, fl)) / 2, y + 27), lab,
                  font=fl, fill=GREY)
        if i:
            draw.line([(x0, y + 4), (x0, y + 38)], fill=LINE, width=1)
    draw.line([(MARGIN, y + 42), (W - MARGIN, y + 42)], fill=LINE, width=1)
    return y + 42


def draw_regions_fields(draw, y, regions, fields):
    x = MARGIN
    draw.text((x, y + 3), "REGIONS", font=sans_b(9), fill=GREY)
    x += tw(draw, "REGIONS", sans_b(9)) + 8
    order = sorted(regions, key=lambda r: -regions[r])
    for r in order:
        label = f"{r} {regions[r]}"
        f = sans_b(9)
        w = int(tw(draw, label, f)) + 10
        draw.rounded_rectangle([x, y + 1, x + w, y + 16], radius=7,
                               fill=REGION_COLORS.get(r, (90, 90, 90)))
        draw.text((x + 5, y + 3), label, font=f, fill=(255, 255, 255))
        x += w + 5
    y += 20
    flist = sorted(fields, key=lambda k: -fields[k])
    ftxt = "FIELDS (%d): " % len(fields) + " \u00b7 ".join(
        f"{k} {fields[k]}" for k in flist)
    draw.text((MARGIN, y), ftxt, font=sans(9), fill=GREY)
    return y + 13


def draw_utc(draw, y):
    draw.rectangle([MARGIN, y, W - MARGIN, y + 19], fill=NAVY)
    x = MARGIN + 6
    draw.text((x, y + 4), "UTC", font=sans_b(10), fill=GOLD)
    x += tw(draw, "UTC", sans_b(10)) + 14
    for t, lab in UTC_STRIP:
        draw.text((x, y + 4), t, font=sans_b(10), fill=GOLD)
        x += tw(draw, t, sans_b(10)) + 5
        draw.text((x, y + 4), lab, font=sans(10), fill=(255, 255, 255))
        x += tw(draw, lab, sans(10)) + 12
    return y + 19


def draw_lead(draw, x, y, w, s):
    scene_h = 116
    SCENES[s["scene"]](draw, x, y, w, scene_h)
    n = str(s["n"])
    draw.ellipse([x + w - 20, y + 6, x + w - 4, y + 22], fill=RED)
    draw.text((x + w - 15, y + 7), n, font=sans_b(10), fill=(255, 255, 255))
    y += scene_h + 5
    ftag = sans_b(9)
    draw.text((x, y), f"{s['n']} \u00b7 {s['city']} \u00b7 {s['topic']}",
              font=ftag, fill=RED)
    y += 13
    fh = serif_b(17)
    for ln in wrap(draw, s["head"], fh, w)[:3]:
        draw.text((x, y), ln, font=fh, fill=INK)
        y += 20
    fb = sans(10)
    for ln in wrap(draw, s["body"], fb, w)[:2]:
        draw.text((x, y), ln, font=fb, fill=(40, 40, 40))
        y += 13
    y += 2
    draw.text((x, y + 1), s["src"], font=sans(8), fill=GREY)
    bw = badge(draw, x + w - 62, y, s["badge"])
    return y + 15


def draw_panel(draw, x, y, w, s):
    scene_h = 44
    if s["scene"].startswith("chart_"):
        if s["scene"] == "chart_kospi":
            paint_line(draw, x, y, w, scene_h, "+4.34%")
        else:
            paint_bars(draw, x, y, w, scene_h, s["chart"], s["chart_years"])
    else:
        SCENES[s["scene"]](draw, x, y, w, scene_h)
    draw.ellipse([x + w - 16, y + 3, x + w - 3, y + 16], fill=RED)
    draw.text((x + w - 12, y + 4), str(s["n"]), font=sans_b(8),
              fill=(255, 255, 255))
    y += scene_h + 3
    draw.text((x, y), f"{s['city']} \u00b7 {s['topic']}", font=sans_b(8),
              fill=RED)
    y += 11
    fh = serif_b(12)
    for ln in wrap(draw, s["head"], fh, w)[:2]:
        draw.text((x, y), ln, font=fh, fill=INK)
        y += 14
    fb = sans(9)
    body = s["body"]
    while tw(draw, body, fb) > w and len(body) > 4:
        body = body[:-2]
    if body != s["body"]:
        body = body.rstrip() + "\u2026"
    draw.text((x, y), body, font=fb, fill=(40, 40, 40))
    y += 12
    draw.text((x, y + 1), s["src"], font=sans(8), fill=GREY)
    badge(draw, x + w - 62, y, s["badge"])
    return y + 14


def draw_map_numbers(draw, y, h):
    mx0, my0, mw = MARGIN, y, 640
    draw.rectangle([mx0, my0, mx0 + mw, my0 + h], fill=MAP_BG)
    draw.text((mx0 + 6, my0 + 4), "WHERE IT HAPPENED \u2014 PINS 1\u201313",
              font=sans_b(9), fill=(255, 255, 255))

    def px(lon):
        return mx0 + (lon + 180) / 360 * mw

    def py(lat):
        return my0 + 8 + (75 - lat) / 130 * (h - 16)

    for poly in CONTINENTS:
        pts = [(px(lo), py(la)) for lo, la in poly]
        draw.polygon(pts, fill=MAP_LAND)
    draw.text((mx0 + 8, my0 + h - 16), "ATLANTIC", font=sans(8),
              fill=(150, 170, 210))
    draw.text((mx0 + mw - 52, my0 + h - 16), "PACIFIC", font=sans(8),
              fill=(150, 170, 210))
    draw.text((mx0 + mw - 108, my0 + 4), "pins schematic in Europe",
              font=sans_it(8), fill=(150, 170, 210))
    for n, lon, lat, dx, dy in PINS:
        tx, ty = px(lon), py(lat)
        dx0, dy0 = tx + dx, ty + dy
        if dx or dy:
            draw.line([(tx, ty), (dx0, dy0)], fill=(255, 255, 255), width=1)
        draw.ellipse([dx0 - 8, dy0 - 8, dx0 + 8, dy0 + 8], fill=RED,
                     outline=(255, 255, 255), width=1)
        t = str(n)
        draw.text((dx0 - tw(draw, t, sans_b(9)) / 2, dy0 - 6), t,
                  font=sans_b(9), fill=(255, 255, 255))
    # BY THE NUMBERS
    nx0 = mx0 + mw + 8
    nw = W - MARGIN - nx0
    draw.text((nx0, my0 + 2), "BY THE NUMBERS", font=sans_b(11), fill=RED)
    draw.line([(nx0, my0 + 18), (W - MARGIN, my0 + 18)], fill=INK, width=2)
    yy = my0 + 22
    for num, lab in BY_NUMBERS:
        fn = sans_b(18)
        draw.text((nx0, yy), num, font=fn, fill=INK)
        nw_num = tw(draw, num, fn)
        fl = sans(9)
        for ln in wrap(draw, lab, fl, nw - nw_num - 8)[:1]:
            draw.text((nx0 + nw_num + 6, yy + 4), ln, font=fl,
                      fill=(40, 40, 40))
        yy += 14
    return y + h


def draw_also(draw, y):
    draw.text((MARGIN, y), "THE REST \u2014 27 MORE STORIES",
              font=sans_b(11), fill=INK)
    draw.line([(MARGIN + 190, y + 7), (W - MARGIN, y + 7)], fill=LINE,
              width=1)
    y += 16
    col_w = (CW - 24) // 3
    f = sans(9)
    for ci in range(3):
        x = MARGIN + ci * (col_w + 12)
        for ri in range(9):
            n, txt, src, _, _ = ALSO[ci * 9 + ri]
            line = f"{n}. {txt} \u2014 {src}"
            draw.text((x, y + ri * 12.5), line, font=f, fill=(30, 30, 30))
    return y + 9 * 12.5 + 4


def draw_saturday(draw, y):
    draw.rectangle([MARGIN, y, W - MARGIN, y + 18], fill=BEIGE)
    draw.text((MARGIN + 6, y + 3), "SATURDAY \u2014 WHAT HAPPENS NEXT:",
              font=sans_b(9), fill=INK)
    x = MARGIN + 6 + tw(draw, "SATURDAY \u2014 WHAT HAPPENS NEXT:",
                        sans_b(9)) + 8
    draw.text((x, y + 3), SATURDAY, font=sans(9), fill=(40, 40, 40))
    return y + 18


def draw_datecheck(draw, y):
    draw.rectangle([MARGIN, y, W - MARGIN, y + 30], outline=RED, width=2)
    draw.text((MARGIN + 6, y + 3), DATE_CHECK_L1, font=sans_b(9),
              fill=RED)
    draw.text((MARGIN + 6, y + 15), DATE_CHECK_L2, font=sans(9),
              fill=INK)
    return y + 30


def draw_footer(draw, y):
    draw.text((MARGIN, y), FOOTER, font=sans(7), fill=GREY)
    return y + 10


def main():
    regions, fields = count_breadth()
    assert len(LEADS) + len(PANELS) + len(ALSO) == 40, "slate must be 40"
    assert sum(regions.values()) == 40
    assert sum(fields.values()) == 40
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = draw_masthead(d, 0, regions, fields)
    y = draw_date_deck(d, y + 2)
    y = draw_stat_strip(d, y + 4)
    y = draw_regions_fields(d, y + 3, regions, fields)
    y = draw_utc(d, y + 3)
    # leads
    y += 4
    lw = (CW - 18) // 3
    y0 = y
    lead_bottom = y0
    for i, s in enumerate(LEADS):
        b = draw_lead(d, MARGIN + i * (lw + 9), y0, lw, s)
        lead_bottom = max(lead_bottom, b)
    y = lead_bottom + 2
    d.text((MARGIN, y), "TEN MORE", font=sans_b(10), fill=INK)
    d.line([(MARGIN + 62, y + 6), (W - MARGIN, y + 6)], fill=LINE,
           width=1)
    y += 15
    pw = (CW - 32) // 5
    for row in range(2):
        y0 = y
        row_bottom = y0
        for ci in range(5):
            s = PANELS[row * 5 + ci]
            b = draw_panel(d, MARGIN + ci * (pw + 8), y0, pw, s)
            row_bottom = max(row_bottom, b)
        y = row_bottom + 6
    y = draw_map_numbers(d, y, 110)
    y = draw_also(d, y + 6)
    y = draw_saturday(d, y + 4)
    y = draw_datecheck(d, y + 4)
    y = draw_footer(d, y + 3)
    print(f"OK 40 stories, {len(regions)} regions, {len(fields)} fields, "
          f"13 scenes, final y={y}")
    assert y <= H, f"overflow: final y={y}"
    out = os.path.join(os.path.dirname(__file__), "..", "assets",
                       "entry.png")
    img.save(out, optimize=True)
    print("wrote", out)


if __name__ == "__main__":
    main()
