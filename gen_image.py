#!/usr/bin/env python3
"""Draw the news-image-20261205 broadsheet: one 1024x1024 PNG summing up
Saturday 5 December 2026 in six verified stories. Deterministic output."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 247, 238)
INK = (22, 22, 22)
GREY = (96, 94, 88)
RED = (178, 34, 34)
RULE = (180, 176, 166)
BLUE = (28, 68, 120)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def headline_block(draw, x, y, w, kicker, head, dek, hsize=30, dsize=17):
    draw.rectangle([x, y, x + 46, y + 5], fill=RED)
    draw.text((x, y + 12), kicker, font=font(BOLD, 14), fill=RED)
    yy = y + 34
    for ln in wrap(draw, head, font(SERIF, hsize), w):
        draw.text((x, yy), ln, font=font(SERIF, hsize), fill=INK)
        yy += hsize + 6
    yy += 4
    for ln in wrap(draw, dek, font(REG, dsize), w):
        draw.text((x, yy), ln, font=font(REG, dsize), fill=GREY)
        yy += dsize + 5
    return yy

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Masthead
d.rectangle([0, 0, W, 118], fill=INK)
d.text((36, 22), "THE WORLD IN ONE PAGE", font=font(SERIF, 52), fill=PAPER)
d.text((36, 84), "SATURDAY 5 DECEMBER 2026  ·  SIX STORIES FROM AROUND THE GLOBE",
       font=font(BOLD, 17), fill=(200, 196, 186))
d.rectangle([0, 118, W, 122], fill=RED)

# Lead story: Ukraine strikes
y = headline_block(
    d, 36, 142, 952,
    "UKRAINE  ·  LEAD",
    "MISSILES RAIN ON KYIV AS DAM IS HIT",
    "Russian strikes kill at least 12 across Ukraine overnight: ballistic missiles hit Kyiv and "
    "Kaniv, and a key dam across the Dnipro river is damaged as the air war grinds on.",
    hsize=40, dsize=19)
d.line([36, y + 8, 988, y + 8], fill=RULE, width=2)

# Two-column grid, four stories
col_w, gap = 464, 24
y0 = y + 26
y1 = headline_block(
    d, 36, y0, col_w,
    "PAKISTAN",
    "SIEGE ENDS AT REKO DIQ MINE",
    "Gunmen storm the copper-mine camp: eight hostages are killed, all seven attackers die, "
    "and 1,000 staff are evacuated.")
y2 = headline_block(
    d, 524, y0, col_w,
    "UNITED STATES",
    "FORT HOOD KILLER EXECUTED",
    "Nidal Hasan is put to death by firing squad — the US military's first execution in more "
    "than six decades.")
mid = max(y1, y2) + 10
d.line([36, mid, 988, mid], fill=RULE, width=2)
y3 = headline_block(
    d, 36, mid + 18, col_w,
    "THE GULF",
    "F-16 DOWN NEAR HORMUZ",
    "A US jet crashes by the strait; the pilot is rescued safe. Iran claims friendly fire — "
    "Washington investigates.")
y4 = headline_block(
    d, 524, mid + 18, col_w,
    "MARKETS",
    "NVIDIA MISSES SEC DEADLINE",
    "The chip giant delays its 10-Q, citing control flaws. The Dow slips and the Nasdaq falls "
    "2.4% as AI shares slide.")
ybot = max(y3, y4) + 12
d.line([36, ybot, 988, ybot], fill=RULE, width=2)

# Bottom band: space story
headline_block(
    d, 36, ybot + 16, 952,
    "SPACE",
    "CHINA TOUCHES AN ASTEROID",
    "Tianwen-2 samples Kamo'oalewa, the smallest body ever sampled, and brings its dust home in 2027.",
    hsize=30, dsize=17)

# Footer
d.rectangle([0, 968, W, H], fill=INK)
d.text((36, 986), "COMPILED FROM WIRE REPORTS  ·  REUTERS / AP / BBC  ·  5 DECEMBER 2026",
       font=font(BOLD, 15), fill=(200, 196, 186))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
