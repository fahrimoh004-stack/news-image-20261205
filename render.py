#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (entry.png).

All content is hardcoded from that day's reported headlines; the drawing
is done fresh here with Pillow shapes and text. Run once to (re)create
entry.png beside this file. The shipped entry program is main.py, which
only copies the finished image.
"""

import math
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))

CREAM = (247, 241, 227)
INK = (28, 26, 24)
RED = (178, 34, 34)
NAVY = (24, 42, 74)
SKY_TOP = (250, 205, 140)
SKY_BOT = (244, 141, 92)
GREY = (92, 86, 78)
RULE = (60, 54, 48)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def centred(draw, cx, y, text, fnt, fill=INK):
    box = draw.textbbox((0, 0), text, font=fnt)
    draw.text((cx - (box[2] - box[0]) / 2 - box[0], y), text, font=fnt, fill=fill)
    return y + (box[3] - box[1])


def wrap(draw, text, fnt, max_width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_plane(draw, cx, cy, scale, colour, flip=False):
    """A simple side-view propeller plane silhouette."""
    s = -scale if flip else scale
    body = [(cx - 46 * s, cy), (cx + 30 * s, cy - 7 * scale),
            (cx + 48 * s, cy - 2 * scale), (cx + 30 * s, cy + 5 * scale),
            (cx - 40 * s, cy + 6 * scale)]
    draw.polygon(body, fill=colour)
    draw.polygon([(cx - 2 * s, cy), (cx + 14 * s, cy - 26 * scale),
                  (cx + 22 * s, cy - 26 * scale), (cx + 12 * s, cy)],
                 fill=colour)
    draw.polygon([(cx - 42 * s, cy), (cx - 54 * s, cy - 18 * scale),
                  (cx - 44 * s, cy - 18 * scale), (cx - 32 * s, cy)],
                 fill=colour)
    draw.ellipse([cx + 44 * s - 3, cy - 16 * scale,
                  cx + 44 * s + 3, cy + 12 * scale], fill=colour)


def draw_jet(draw, cx, cy, scale, colour):
    """A swept-wing jet silhouette chasing across the panel."""
    pts = [(cx - 58 * scale, cy + 4 * scale), (cx - 10 * scale, cy - 4 * scale),
           (cx + 52 * scale, cy - 10 * scale), (cx + 62 * scale, cy - 4 * scale),
           (cx + 20 * scale, cy + 4 * scale), (cx + 30 * scale, cy + 22 * scale),
           (cx + 12 * scale, cy + 22 * scale), (cx - 4 * scale, cy + 8 * scale),
           (cx - 34 * scale, cy + 20 * scale), (cx - 46 * scale, cy + 20 * scale)]
    draw.polygon(pts, fill=colour)
    draw.polygon([(cx - 52 * scale, cy), (cx - 66 * scale, cy - 20 * scale),
                  (cx - 54 * scale, cy - 20 * scale), (cx - 38 * scale, cy)],
                 fill=colour)


def lead_panel(draw, x0, y0, x1, y1):
    """Sunset sky over a Havana skyline, leaflets falling, jet in pursuit."""
    for i in range(y1 - y0):
        t = i / max(1, (y1 - y0 - 1))
        col = tuple(int(SKY_TOP[c] + (SKY_BOT[c] - SKY_TOP[c]) * t)
                    for c in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=col)
    draw.ellipse([x1 - 190, y0 + 18, x1 - 96, y0 + 112],
                 fill=(255, 226, 150))
    # falling leaflets
    leaflets = [(120, 40), (190, 78), (260, 34), (330, 92), (420, 52),
                (500, 110), (585, 66), (660, 118), (735, 48), (150, 128),
                (300, 140), (470, 152), (620, 160), (800, 96), (880, 140)]
    for lx, ly in leaflets:
        px, py = x0 + lx * (x1 - x0) / 940.0, y0 + ly
        draw.polygon([(px, py), (px + 13, py + 4), (px + 10, py + 17),
                      (px - 3, py + 13)], fill=(255, 252, 240))
    draw_plane(draw, x0 + 300, y0 + 56, 1.15, NAVY)
    draw_jet(draw, x0 + 668, y0 + 58, 0.95, (52, 58, 48))
    # skyline silhouette with a domed capitol
    base = y1
    blocks = [(0, 58), (70, 92), (150, 64), (225, 110), (310, 72),
              (560, 84), (645, 96), (735, 68), (815, 98), (895, 60)]
    for bx, bh in blocks:
        draw.rectangle([x0 + bx, base - bh, x0 + bx + 66, base], fill=NAVY)
        for wy in range(base - bh + 12, base - 14, 22):
            for wx in (x0 + bx + 12, x0 + bx + 34):
                draw.rectangle([wx, wy, wx + 9, wy + 12],
                               fill=(255, 214, 130))
    dome_cx = x0 + 472
    draw.rectangle([dome_cx - 62, base - 96, dome_cx + 62, base], fill=NAVY)
    draw.pieslice([dome_cx - 52, base - 148, dome_cx + 52, base - 44],
                  180, 360, fill=NAVY)
    draw.rectangle([dome_cx - 5, base - 172, dome_cx + 5, base - 140],
                   fill=NAVY)
    draw.ellipse([dome_cx - 8, base - 184, dome_cx + 8, base - 168],
                 fill=NAVY)
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=3)


STORIES = [
    ("GAZA", "CAMPS FLOODED BY STORM",
     "Winter rain swamps displacement tents; the UN urges aid in. "
     "A boy of five drowned."),
    ("ASIA", "KIM HOME FROM CHINA",
     "First state visit ends; Pyongyang hails ties at a "
     "\u201cnew higher stage\u201d."),
    ("CLIMATE", "SUPER EL NI\u00d1O TO LINGER",
     "WMO: the record event runs into 2027, bringing more "
     "extreme weather."),
    ("INDIA", "RATES JACKED UP TO 6%",
     "Reserve Bank's surprise half-point rise aims to tame "
     "inflation."),
    ("UNITED STATES", "BOLTON GETS 6 MONTHS",
     "Trump's ex-adviser jailed for hoarding classified "
     "documents."),
    ("TECH", "NVIDIA CHIEF GRILLED",
     "Senators press Jensen Huang on chips; Trump leaps to "
     "his defence."),
]

TICKER = ("ALSO TODAY  \u2022  UN seeks $2.8bn for Horn of Africa  "
          "\u2022  Cheetah has 4 cubs at Kuno  "
          "\u2022  Chess: Sindarov leads Gukesh  "
          "\u2022  Grenade wounds 3 in Lebanon")


def story_cell(draw, x, y, width, kicker, headline, summary):
    draw.text((x, y), kicker, font=font(SANS_B, 17), fill=RED)
    y += 26
    head_font = font(SERIF_B, 27)
    for line in wrap(draw, headline, head_font, width):
        draw.text((x, y), line, font=head_font, fill=INK)
        y += 33
    body_font = font(SANS, 19)
    for line in wrap(draw, summary, body_font, width):
        draw.text((x, y), line, font=body_font, fill=(52, 48, 44))
        y += 25
    return y


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
    d.rectangle([10, 10, W - 11, 22], fill=RED)

    y = centred(d, W / 2, 34, "THE WORLD TODAY", font(SERIF_B, 66))
    y = centred(d, W / 2, y + 16, "SATURDAY  \u00b7  5 DECEMBER 2026",
                font(SANS_B, 26), fill=NAVY)
    d.line([(42, y + 18), (W - 42, y + 18)], fill=RULE, width=3)
    d.line([(42, y + 25), (W - 42, y + 25)], fill=RULE, width=1)

    lead_y = y + 42
    centred(d, W / 2, lead_y, "MYSTERY PLANE SHOWERS",
            font(SERIF_B, 47))
    centred(d, W / 2, lead_y + 56, "HAVANA WITH LEAFLETS",
            font(SERIF_B, 47))
    centred(d, W / 2, lead_y + 122,
            "Cuba scrambles a jet, denounces a \u201cflagrant violation\u201d",
            font(SERIF, 23), fill=GREY)

    panel_top = lead_y + 164
    lead_panel(d, 42, panel_top, W - 42, panel_top + 196)

    grid_top = panel_top + 222
    col_w = (W - 84 - 36) / 2
    row_h = 128
    for i, (kicker, headline, summary) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = 42 + col * (col_w + 36)
        yy = grid_top + row * row_h
        if row:
            d.line([(42, yy - 14), (W - 42, yy - 14)], fill=(196, 186, 166),
                   width=1)
        story_cell(d, x, yy, col_w, kicker, headline, summary)
    d.line([(W / 2, grid_top - 4), (W / 2, grid_top + 3 * row_h - 26)],
           fill=(196, 186, 166), width=1)

    tick_y = H - 92
    d.rectangle([10, tick_y, W - 11, H - 11], fill=NAVY)
    tick_font = font(SANS_B, 19)
    lines = wrap(d, TICKER, tick_font, W - 90)
    ty = tick_y + 14
    for line in lines[:3]:
        centred(d, W / 2, ty, line, tick_font, fill=(250, 246, 236))
        ty += 26

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print(out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
