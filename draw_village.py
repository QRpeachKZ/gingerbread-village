#!/usr/bin/env python3
"""Draw a cozy gingerbread village illustration as a PNG (Pillow only)."""
import math
import random

from PIL import Image, ImageDraw, ImageFilter

W = H = 1080
random.seed(12)

img = Image.new("RGB", (W, H), (11, 31, 42))
d = ImageDraw.Draw(img, "RGBA")

# Night sky gradient
for y in range(H):
    t = y / H
    col = (
        int(11 + 18 * (1 - t)),
        int(31 + 42 * (1 - t)),
        int(42 + 50 * (1 - t)),
    )
    d.line([(0, y), (W, y)], fill=col)

# Moon glow
moon = Image.new("RGBA", (W, H), (0, 0, 0, 0))
md = ImageDraw.Draw(moon)
md.ellipse((948, 40, 1048, 140), fill=(255, 244, 205, 255))
md.ellipse((964, 46, 1034, 116), fill=(255, 250, 225, 255))
img = Image.alpha_composite(img.convert("RGBA"), moon.filter(ImageFilter.GaussianBlur(2))).convert("RGB")
d = ImageDraw.Draw(img, "RGBA")

# Snow ground
d.ellipse((-300, 760, W + 300, 1300), fill=(236, 247, 253))

# Title
from PIL import ImageFont
F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
title_f = ImageFont.truetype(F_BOLD, 58)
sub_f = ImageFont.truetype(F_REG, 22)


def center_text(draw, y, text, font, fill):
    box = draw.textbbox((0, 0), text, font=font)
    draw.text(((W - (box[2] - box[0])) / 2, y), text, font=font, fill=fill)


center_text(d, 96, "Gingerbread Village", title_f, (255, 233, 196, 255))
center_text(d, 172, "WARM HOUSES · SWEET ROOFS · FRESH SNOW", sub_f, (159, 211, 232, 220))


def house(x, baseline, width, height, roof_h, scale=1.0):
    """Gingerbread house with icing roof, glowing windows and a door."""
    left = x - width // 2
    top = baseline - height
    # body
    d.rounded_rectangle((left, top, left + width, baseline), radius=14,
                        fill=(190, 120, 65), outline=(122, 59, 31), width=6)
    # side shading
    d.rounded_rectangle((left + width * 0.72, top, left + width, baseline), radius=10,
                        fill=(160, 95, 50, 90))
    # roof
    roof_w = int(width * 1.22)
    rleft = x - roof_w // 2
    d.polygon([(rleft, top + 6), (x, top - roof_h), (rleft + roof_w, top + 6)],
              fill=(250, 240, 226), outline=(228, 205, 182))
    # dripping icing on roof
    for i in range(9):
        ix = rleft + int(roof_w * (i + 0.5) / 9)
        ih = 10 + (i * 7) % 14
        d.rounded_rectangle((ix - 7, top - 2, ix + 7, top + ih), radius=6, fill=(252, 244, 232))
    # windows
    wy0, wy1 = top + int(height * 0.18), top + int(height * 0.42)
    win_w = max(18, int(width * 0.20))
    for wx in (left + int(width * 0.16), left + width - int(width * 0.16) - win_w):
        d.rounded_rectangle((wx, wy0, wx + win_w, wy1), radius=4, fill=(255, 214, 102))
        d.rounded_rectangle((wx, wy0, wx + win_w, wy1), radius=4, outline=(140, 82, 30), width=3)
        # cross bars
        d.line((wx + win_w // 2, wy0, wx + win_w // 2, wy1), fill=(140, 82, 30), width=3)
        d.line((wx, (wy0 + wy1) // 2, wx + win_w, (wy0 + wy1) // 2), fill=(140, 82, 30), width=3)
    # door
    dw = max(30, int(width * 0.24))
    dh = int(height * 0.38)
    d.rounded_rectangle((x - dw // 2, baseline - dh, x + dw // 2, baseline), radius=12,
                        fill=(107, 49, 24), outline=(70, 32, 15), width=4)
    d.ellipse((x + dw // 2 - 14, baseline - dh // 2 - 5, x + dw // 2 - 6, baseline - dh // 2 + 3),
              fill=(255, 210, 120))
    # icing band above door
    d.rounded_rectangle((left + 14, baseline - dh - 22, left + width - 14, baseline - dh - 10),
                        radius=6, fill=(252, 244, 232))


# Houses
house(280, 860, 250, 210, 112)
house(560, 900, 330, 285, 150)
house(840, 870, 220, 180, 96)


# Gumdrop trees
def tree(cx, base, size):
    for i, (w, col) in enumerate([(size, (47, 143, 91)), (int(size * .76), (56, 163, 105)), (int(size * .52), (66, 184, 119))]):
        h = int(w * 0.95)
        y0 = base - h - i * int(size * 0.42)
        d.ellipse((cx - w // 2, y0, cx + w // 2, y0 + h), fill=col)
    for k in range(5):
        gx = cx + random.randint(-size // 3, size // 3)
        gy = base - random.randint(10, int(size * 1.4))
        col = random.choice([(230, 57, 70), (255, 209, 102), (142, 202, 230), (255, 255, 255)])
        d.ellipse((gx - 8, gy - 8, gx + 8, gy + 8), fill=col)


tree(430, 930, 120)
tree(700, 960, 96)
tree(950, 935, 84)

# Candy cane
cx, cb = 170, 900
d.rounded_rectangle((cx - 9, cb - 150, cx + 9, cb), radius=9, fill=(255, 255, 255))
for i in range(7):
    y = cb - 150 + i * 22
    d.rounded_rectangle((cx - 9, y, cx + 9, y + 11), radius=5, fill=(230, 57, 70))
d.arc((cx - 48, cb - 205, cx + 9, cb - 145), start=180, end=360, fill=(255, 255, 255), width=18)
d.arc((cx - 48, cb - 205, cx + 9, cb - 145), start=180, end=270, fill=(230, 57, 70), width=18)

# Snowflakes
for _ in range(90):
    x, y = random.randint(0, W), random.randint(0, 780)
    r = random.choice([2, 2, 3, 4])
    a = random.randint(90, 220)
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, a))

out = "/home/grokbot/.hermes/cache/scratch/gingerbread_village/village.png"
img.save(out)
print("SAVED", out, img.size)
