#!/usr/bin/env python3
"""Render entry.png for news-image-20261204.

Build tool only — the grader never runs this file. It draws a 1024x1024
front-page-style image with four panels, one per top story of Friday
4 December 2026, using Pillow. Deterministic: no timestamps, no random
values, fixed fonts, fixed palette.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
RED = (178, 34, 34)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_panel(draw, x, y, w, h, tag, tag_bg, headline, body, art):
    # card
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=(255, 255, 255),
                   outline=INK, width=3)
    # tag strip
    draw.rectangle([x, y, x + w - 1, y + 34], fill=tag_bg)
    draw.text((x + 12, y + 6), tag, font=font(SANS_B, 20), fill=(255, 255, 255))
    # art area
    ay = y + 34
    art(draw, x, ay, w, 168)
    # headline
    hy = ay + 168 + 10
    for i, line in enumerate(wrap(draw, headline, font(SANS_B, 27), w - 24)):
        draw.text((x + 12, hy + i * 32), line, font=font(SANS_B, 27), fill=INK)
    # body
    by = hy + 32 * len(wrap(draw, headline, font(SANS_B, 27), w - 24)) + 6
    for i, line in enumerate(wrap(draw, body, font(SANS, 19), w - 24)):
        draw.text((x + 12, by + i * 24), line, font=font(SANS, 19),
                  fill=(60, 60, 60))


def art_venezuela(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(135, 206, 235))
    # sun
    draw.ellipse([x + w - 90, y + 14, x + w - 26, y + 78], fill=(255, 214, 64),
                 outline=(230, 180, 0), width=3)
    # Venezuelan flag stripes across the middle
    draw.rectangle([x, y + 84, x + w, y + 112], fill=(255, 204, 0))
    draw.rectangle([x, y + 112, x + w, y + 140], fill=(0, 51, 153))
    draw.rectangle([x, y + 140, x + w, y + 168], fill=(207, 20, 43))
    # crowd of people below the flag
    cols = [(30, 30, 30), (178, 34, 34), (0, 90, 60), (120, 60, 140),
            (200, 120, 20), (40, 90, 160)]
    for row in range(2):
        for i in range(9):
            cx = x + 28 + i * 50 + (12 if row else 0)
            cy = y + 96 + row * 34
            c = cols[(i + row) % len(cols)]
            draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=c)
            draw.rectangle([cx - 10, cy + 9, cx + 10, cy + 26], fill=c)
    # placard
    draw.rectangle([x + w // 2 - 130, y + 8, x + w // 2 + 130, y + 52],
                   fill=(255, 255, 255), outline=INK, width=3)
    draw.text((x + w // 2 - 116, y + 17), "ELECTIONS NOW",
              font=font(SANS_B, 22), fill=RED)


def art_elnino(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(255, 122, 26))
    # heat bands
    for i, c in enumerate([(255, 160, 60), (255, 100, 20), (230, 60, 10)]):
        draw.rectangle([x, y + i * 56, x + w, y + (i + 1) * 56], fill=c)
    # blazing sun
    cx, cy = x + 110, y + 84
    for r, c in ((78, (255, 230, 120)), (58, (255, 200, 40))):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c,
                     outline=(180, 60, 0), width=3)
    # rays
    for a in range(0, 360, 30):
        rad = math.radians(a)
        x1 = cx + int(88 * math.cos(rad))
        y1 = cy + int(88 * math.sin(rad))
        x2 = cx + int(104 * math.cos(rad))
        y2 = cy + int(104 * math.sin(rad))
        draw.line([x1, y1, x2, y2], fill=(255, 240, 160), width=6)
    # ocean waves
    for row, yy in enumerate((118, 142)):
        pts = []
        for px in range(0, w + 1, 8):
            pts.append((x + px, y + yy + int(8 * math.sin(px / 28.0 + row))))
        draw.line(pts, fill=(0, 80, 160), width=7)
    # thermometer
    tx = x + w - 70
    draw.rounded_rectangle([tx, y + 18, tx + 30, y + 130], radius=15,
                           fill=(255, 255, 255), outline=INK, width=3)
    draw.ellipse([tx - 8, y + 118, tx + 38, y + 164], fill=(207, 20, 43),
                 outline=INK, width=3)
    draw.rectangle([tx + 10, y + 60, tx + 20, y + 140], fill=(207, 20, 43))
    draw.text((x + 268, y + 18), "RECORD", font=font(SANS_B, 22),
              fill=(255, 255, 255))


def art_ai(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(18, 24, 54))
    # circuit traces
    for yy in (y + 30, y + 60, y + 140):
        draw.line([x + 20, yy, x + w - 20, yy], fill=(60, 90, 180), width=3)
    # chip
    cx, cy = x + w // 2 - 30, y + 34
    for i in range(4):
        draw.line([cx + 20 + i * 26, y + 34, cx + 20 + i * 26, y + 14],
                  fill=(180, 200, 255), width=4)
    draw.rounded_rectangle([cx, y + 34, cx + 100, y + 134], radius=12,
                           fill=(40, 70, 160), outline=(180, 200, 255), width=4)
    draw.text((cx + 26, y + 62), "AI", font=font(SANS_B, 46),
              fill=(255, 255, 255))
    # warning triangle
    tx, ty = x + w - 96, y + 92
    draw.polygon([(tx, ty + 56), (tx + 34, ty), (tx + 68, ty + 56)],
                 fill=(255, 200, 0), outline=(255, 255, 255), width=3)
    draw.text((tx + 27, ty + 18), "!", font=font(SANS_B, 30), fill=(18, 24, 54))
    draw.text((x + 22, y + 142), "SENATE  •  CHIPS  •  ENCRYPTION",
              font=font(SANS_B, 17), fill=(150, 180, 255))


def art_ukraine(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(90, 110, 140))
    # sky + ground
    draw.rectangle([x, y + 118, x + w, y + h], fill=(70, 85, 110))
    # embassy building with columns
    bx, by = x + 60, y + 30
    draw.rectangle([bx, by, bx + 190, by + 118], fill=(220, 220, 210),
                   outline=INK, width=3)
    draw.polygon([(bx - 12, by), (bx + 95, by - 26), (bx + 202, by)],
                 fill=(180, 40, 40), outline=INK, width=2)
    for i in range(4):
        cx = bx + 24 + i * 44
        draw.rectangle([cx, by + 22, cx + 20, by + 118], fill=(255, 255, 255),
                       outline=INK, width=2)
    # shield with Ukrainian colours
    sx, sy = x + w - 150, y + 26
    draw.polygon([(sx, sy), (sx + 90, sy), (sx + 90, sy + 60),
                  (sx + 45, sy + 100), (sx, sy + 60)], fill=(0, 91, 187),
                 outline=(255, 255, 255), width=4)
    draw.polygon([(sx, sy + 50), (sx + 90, sy + 50), (sx + 90, sy + 60),
                  (sx + 45, sy + 100), (sx, sy + 60)], fill=(255, 213, 0))
    # missile / air-defence streak (upper sky, clear of the shield)
    draw.line([x + 300, y + 118, x + w - 170, y + 14], fill=(255, 255, 255),
              width=4)
    draw.ellipse([x + w - 184, y + 4, x + w - 164, y + 24], fill=(255, 200, 0),
                 outline=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 118], fill=INK)
    d.text((24, 14), "THE WORLD IN ONE PICTURE",
           font=font(SERIF_B, 52), fill=(255, 255, 255))
    d.text((24, 78), "FRIDAY  •  4 DECEMBER 2026  •  FOUR STORIES, ONE DAY",
           font=font(SANS_B, 22), fill=(255, 213, 0))
    d.line([0, 118, W, 118], fill=RED, width=6)

    # 2 x 2 panels
    gx, gy = 12, 134
    pw, ph = 494, 392
    gap = 12
    panels = [
        (gx, gy, "1  •  VENEZUELA", (0, 51, 153),
         "Exiled leader comes home",
         "Edmundo Gonzalez returns after two years in exile, greeted by "
         "crowds chanting \u201celections now\u201d as Venezuela turns a page "
         "after Maduro\u2019s removal.",
         art_venezuela),
        (gx + pw + gap, gy, "2  •  CLIMATE", (200, 60, 10),
         "Record El Nino to run into 2027",
         "The strongest El Nino since records began in 1950 will last well "
         "into 2027, the WMO says \u2014 raising the risk of heat, floods "
         "and droughts worldwide.",
         art_elnino),
        (gx, gy + ph + gap, "3  •  TECH & AI", (18, 24, 54),
         "AI on trial: chips and secrets",
         "Nvidia chief Jensen Huang is grilled in the US Senate over China "
         "chip claims, as OpenAI, Google, Apple and others warn AI could "
         "break today\u2019s encryption.",
         art_ai),
        (gx + pw + gap, gy + ph + gap, "4  •  EUROPE", (70, 85, 110),
         "Berlin answers the Kyiv strike",
         "Germany summons Russia\u2019s envoy and pledges more IRIS-T air-"
         "defence missiles after a drone strike damaged its embassy in Kyiv.",
         art_ukraine),
    ]
    for x, y, tag, bg, head, body, art in panels:
        draw_panel(d, x, y, pw, ph, tag, bg, head, body, art)

    # footer ticker
    fy = 934
    d.rectangle([0, fy, W, H], fill=INK)
    d.text((24, fy + 10),
           "MARKETS:  BRENT $92.94  \u25bc2.5%    WTI $84.36  \u25bc3%    "
           "GOLD $3,756  \u25b22.6%",
           font=font(SANS_B, 21), fill=(255, 255, 255))
    d.text((24, fy + 44),
           "Sources: BBC, Euronews, WMO, US Senate, Reuters via press "
           "roundups  •  4 December 2026",
           font=font(SANS, 17), fill=(180, 180, 180))

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
