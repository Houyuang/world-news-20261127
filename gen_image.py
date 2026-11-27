#!/usr/bin/env python3
"""Generator for the make.fun news-image-20261127 entry.

Draws a one-page newspaper front page, "THE WORLD ON 27 NOVEMBER 2026",
with PIL: masthead, a dotted world map, a lead story and a grid of
verified news items (see news-20261127-research.md for sourcing).
Writes entry.png (1024x1024) beside this file.
"""
from PIL import Image, ImageDraw, ImageFont
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
PAPER = (246, 241, 229)
INK = (20, 18, 14)
MUTED = (92, 84, 66)
RED = (158, 32, 22)
RULE = (20, 18, 14)
HAIR = (178, 168, 146)
CHIP_OFFICIAL_BG = (30, 84, 52)
CHIP_OFFICIAL_FG = (246, 241, 229)
CHIP_REPORTED_BG = (246, 241, 229)
CHIP_REPORTED_FG = (110, 30, 20)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

MX = 36            # side margin
CW = W - 2 * MX    # content width


def text_w(s, font):
    return d.textlength(s, font=font)


def wrap(text, font, maxw, max_lines=None):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(t, font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and text_w(last + "…", font) > maxw:
            last = last[:-1].rsplit(" ", 1)[0] if " " in last else last[:-1]
        lines[-1] = last + "…"
    return lines


def draw_lines(x, y, lines, font, fill, lh):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def chip(x_right, y, tag):
    f = F(SANS_B, 13)
    label = tag
    w_ = text_w(label, f) + 14
    x0 = x_right - w_
    if tag == "OFFICIAL":
        d.rectangle([x0, y, x_right, y + 19], fill=CHIP_OFFICIAL_BG)
        d.text((x0 + 7, y + 2), label, font=f, fill=CHIP_OFFICIAL_FG)
    else:
        d.rectangle([x0, y, x_right, y + 19], outline=CHIP_REPORTED_FG, width=1)
        d.text((x0 + 7, y + 2), label, font=f, fill=CHIP_REPORTED_FG)
    return x0


# ---------------------------------------------------------------- masthead
y = 16
d.rectangle([MX, y, W - MX, y + 3], fill=RULE)
y += 9
f_kick = F(SANS_B, 15)
kick_l = "FRIDAY"
kick_r = "ALL TIMES UTC"
d.text((MX, y), kick_l, font=f_kick, fill=MUTED)
d.text((W - MX - text_w(kick_r, f_kick), y), kick_r, font=f_kick, fill=MUTED)
kick_c = "O N E   D A Y   ·   O N E   P A G E"
d.text(((W - text_w(kick_c, f_kick)) / 2, y), kick_c, font=f_kick, fill=RED)
y += 22
f_title = F(SERIF_B, 45)
title = "THE WORLD ON 27 NOVEMBER 2026"
tw = text_w(title, f_title)
d.text(((W - tw) / 2, y), title, font=f_title, fill=INK)
y += 55
f_sub = F(SANS_I, 19)
sub = "12 verified stories · 6 regions · one day — the world as reported on Friday 27 November 2026"
d.text(((W - text_w(sub, f_sub)) / 2, y), sub, font=f_sub, fill=MUTED)
y += 27
d.rectangle([MX, y, W - MX, y + 4], fill=RULE)
d.rectangle([MX, y + 6, W - MX, y + 7], fill=RULE)
y += 16

# ---------------------------------------------------------------- world map
# Coarse landmass spans on a 76 x 35 grid (lon -180..180, lat ~77N..-55S).
# Each entry: (row, col_start, col_end) inclusive.
LAND = [
    (0, 5, 9), (0, 30, 31), (0, 52, 54), (0, 60, 63), (0, 68, 70),
    (1, 3, 8), (1, 11, 21), (1, 28, 33), (1, 47, 55), (1, 60, 66), (1, 70, 74),
    (2, 3, 9), (2, 10, 25), (2, 28, 32), (2, 40, 44), (2, 46, 75),
    (3, 3, 9), (3, 9, 26), (3, 29, 31), (3, 40, 45), (3, 46, 75),
    (4, 4, 9), (4, 10, 26), (4, 40, 44), (4, 45, 74),
    (5, 10, 25), (5, 36, 37), (5, 44, 72),
    (6, 11, 24), (6, 36, 37), (6, 38, 44), (6, 45, 68), (6, 69, 69),
    (7, 12, 24), (7, 37, 45), (7, 46, 66), (7, 68, 68),
    (8, 12, 23), (8, 37, 44), (8, 47, 65), (8, 67, 68),
    (9, 12, 23), (9, 36, 39), (9, 41, 43), (9, 45, 52), (9, 55, 65),
    (10, 12, 22), (10, 36, 50), (10, 47, 53), (10, 56, 64),
    (11, 12, 17), (11, 35, 50), (11, 48, 53), (11, 53, 57), (11, 58, 63),
    (12, 12, 16), (12, 35, 49), (12, 48, 52), (12, 53, 56), (12, 58, 62),
    (13, 13, 17), (13, 35, 49), (13, 53, 56), (13, 59, 62),
    (14, 15, 18), (14, 35, 48), (14, 53, 55), (14, 58, 61),
    (15, 20, 25), (15, 35, 47), (15, 58, 60), (15, 54, 54),
    (16, 20, 26), (16, 36, 46), (16, 60, 63),
    (17, 20, 27), (17, 37, 46), (17, 60, 62), (17, 65, 67),
    (18, 20, 28), (18, 38, 45),
    (19, 21, 29), (19, 39, 45),
    (20, 21, 30), (20, 40, 46),
    (21, 21, 30), (21, 40, 46), (21, 67, 71),
    (22, 22, 30), (22, 41, 47), (22, 62, 65),
    (23, 22, 29), (23, 41, 47), (23, 61, 68),
    (24, 22, 29), (24, 42, 47), (24, 49, 49), (24, 61, 69),
    (25, 22, 28), (25, 42, 47), (25, 49, 49), (25, 61, 69),
    (26, 23, 27), (26, 42, 46), (26, 62, 68),
    (27, 23, 27), (27, 42, 46), (27, 63, 67),
    (28, 23, 26), (28, 43, 45), (28, 64, 66),
    (29, 23, 26),
    (30, 23, 25), (30, 74, 74),
    (31, 23, 24), (31, 73, 74),
    (32, 23, 24),
    (33, 23, 23),
]
land = set()
for r, c0, c1 in LAND:
    for c in range(c0, c1 + 1):
        land.add((r, c))

MAP_X, MAP_Y = 692, y + 4
CELL = 3.9
DOT = 2.6
for (r, c) in land:
    cx = MAP_X + c * CELL
    cy = MAP_Y + r * CELL
    d.ellipse([cx, cy, cx + DOT, cy + DOT], fill=(96, 88, 70))
f_cap = F(SANS_B, 12)
cap = "THE DAY AT A GLANCE"
d.text((MAP_X + 8, MAP_Y + 35 * CELL + 6), cap, font=f_cap, fill=MUTED)

# ---------------------------------------------------------------- lead story
LX = MX
LW = MAP_X - MX - 22
f_lead_meta = F(SANS_B, 14)
d.text((LX, y + 2), "AMERICAS · WEATHER — THE DAY'S BIGGEST STORY", font=f_lead_meta, fill=RED)
chip(LX + LW, y, "REPORTED")
y += 24
f_lead_h = F(SANS_B, 30)
lead_h = wrap("THANKSGIVING STORM BATTERS THE US EAST COAST", f_lead_h, LW, 2)
y = draw_lines(LX, y, lead_h, f_lead_h, INK, 35)
y += 3
f_lead_d = F(SANS, 18)
lead_d = ("A powerful nor'easter left more than 900,000 homes and businesses "
          "without power and 400+ flights cancelled, as reported on 27 Nov. "
          "Macy's Thanksgiving Day Parade was postponed until Saturday — "
          "for the first time in its history.")
y = draw_lines(LX, y, wrap(lead_d, f_lead_d, LW, 4), f_lead_d, INK, 23)
lead_bottom = y + 8

grid_top = max(lead_bottom, MAP_Y + 35 * CELL + 24)
d.rectangle([MX, grid_top, W - MX, grid_top + 2], fill=RULE)
grid_top += 10

# ---------------------------------------------------------------- grid items
ITEMS = [
    ("US – RUSSIA · DIPLOMACY", "REPORTED",
     "TRUMP: PUTIN “WOULD LIKE TO MAKE A DEAL”",
     "Trump says Putin wants a deal to end the Ukraine war — and could come to the Miami G20 “if he wants”."),
    ("OCEANIA · POLITICS", "OFFICIAL",
     "NZ COALITION FALLS ONE SEAT SHORT",
     "Final official count: the ruling coalition holds 65 of 130 seats; PM Luxon needs the Opportunity Party to govern."),
    ("MIDDLE EAST · CONFLICT", "REPORTED",
     "STRIKES KILL 10 IN GAZA; DRONES HIT KUWAIT",
     "Israeli strikes kill 10 in Gaza; Iranian drones kill two Italian technicians in Kuwait."),
    ("AFRICA · HEALTH", "OFFICIAL",
     "CONGO EBOLA CASES PASS 12,000",
     "Government data reported worldwide on 27 Nov: 12,021 confirmed cases, 5,904 dead; fighting disrupts the response."),
    ("GLOBAL · MARKETS", "REPORTED",
     "STOCKS RISE AS AI TRADE REBOUNDS",
     "Shares climb worldwide; Brent crude tops $96 a barrel, gold nears $3,570 an ounce, Stoxx 600 up 1.7%."),
    ("EUROPE · POLITICS", "REPORTED",
     "EU DEADLOCKED ON 2028–34 BUDGET",
     "Leaders fail to agree the €1.6 trillion budget; 24 member states back the Ukraine loan proposal."),
    ("OCEANIA · SPACE", "REPORTED",
     "ROCKET LAB FLIES ITS 101ST ELECTRON",
     "A Synspective radar satellite lifts off from New Zealand; 22 missions in 2026 set a company record."),
    ("AMERICAS · ECONOMY", "REPORTED",
     "ARGENTINA BARS STATE MONEY-PRINTING",
     "Buenos Aires approves a ban on the central bank financing government spending."),
    ("EUROPE · TECHNOLOGY", "REPORTED",
     "SAP PLANS 10,000+ JOB CUTS FOR AI ERA",
     "The software giant prepares to eliminate at least 10,000 roles in an AI-driven reshaping."),
    ("AMERICAS · DISASTER", "REPORTED",
     "CARGO SHIP SINKS OFF CUBA: 1 DEAD, 3 MISSING",
     "One crew member is dead and three are missing after a cargo ship sinks off Cuba."),
]

COLW = (CW - 26) / 2
ROW_H = 108
f_meta = F(SANS_B, 13)
f_head = F(SANS_B, 21)
f_det = F(SANS, 15)

for i, (region, tag, head, det) in enumerate(ITEMS):
    col = i % 2
    row = i // 2
    x0 = MX + col * (COLW + 26)
    y0 = grid_top + row * ROW_H
    if col == 1:
        d.line([MX + COLW + 13, y0 + 4, MX + COLW + 13, y0 + ROW_H - 12], fill=HAIR, width=1)
    if row > 0:
        d.line([x0, y0 - 5, x0 + COLW, y0 - 5], fill=HAIR, width=1)
    d.text((x0, y0), region, font=f_meta, fill=RED)
    chip(x0 + COLW, y0 - 2, tag)
    hl = wrap(head, f_head, COLW, 2)
    yy = draw_lines(x0, y0 + 21, hl, f_head, INK, 24)
    max_det = 3 if len(hl) == 1 else 2
    draw_lines(x0, yy + 2, wrap(det, f_det, COLW, max_det), f_det, (46, 42, 34), 19)

grid_bottom = grid_top + 5 * ROW_H

# ---------------------------------------------------------------- wide strip
wy = grid_bottom + 4
d.rectangle([MX, wy, W - MX, wy + 2], fill=RULE)
wy += 10
d.text((MX, wy), "GLOBAL · SPORT & SECURITY", font=f_meta, fill=RED)
chip(W - MX, wy - 2, "OFFICIAL")
f_wide_h = F(SANS_B, 22)
d.text((MX, wy + 19), "FIFA CONFIRMS CYBERATTACK BREACH", font=f_wide_h, fill=INK)
f_wide_d = F(SANS, 15)
d.text((MX, wy + 48),
       "Football's governing body says a criminal cyberattack accessed a limited amount of personal and business information.",
       font=f_wide_d, fill=(46, 42, 34))
wy += 72
d.rectangle([MX, wy, W - MX, wy + 2], fill=RULE)

# ---------------------------------------------------------------- footer
fy = wy + 12
f_foot = F(SANS, 13)
foot1 = "All times UTC · Friday 27 November 2026"
d.text((MX, fy), foot1, font=f_foot, fill=INK)
foot2 = "One page, one day: every story above was reported on 27 Nov 2026."
d.text((W - MX - text_w(foot2, f_foot), fy), foot2, font=f_foot, fill=MUTED)
fy += 20
f_src = F(SANS, 12)
src = ("Sources: Reuters · AP · Bloomberg · Channel NewsAsia · RNZ · Nikkei Asia · Deccan Chronicle · "
       "The Economic Times · Daily Pioneer · ET Healthworld · MyKhel · Space & Defense · swissinfo")
for ln in wrap(src, f_src, CW, 2):
    d.text((MX, fy), ln, font=f_src, fill=MUTED)
    fy += 15

img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes; footer ends at", fy)
