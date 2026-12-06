#!/usr/bin/env python3
"""Draw one cute puppy with code (PIL shapes only) -> entry.png, 1024x1024.

A golden-cream cartoon puppy face, front-on: floppy brown ears, big round
eyes with highlights, a pink heart nose, a smiling mouth with a tongue out,
blush cheeks, little paws at the bottom, on a soft sky background with a
sun, clouds, grass and floating hearts. Everything is drawn with PIL
primitives — no photo, no copied artwork.
"""
import math
from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (0, 0, 0))
d = ImageDraw.Draw(img, "RGBA")

SKY_TOP = (176, 224, 248)
SKY_BOT = (232, 245, 253)
# vertical sky gradient
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=tuple(
        int(SKY_TOP[i] + (SKY_BOT[i] - SKY_TOP[i]) * t) for i in range(3)))

# sun (top-left) with rays
sx, sy, sr = 150, 140, 62
for ang in range(0, 360, 30):
    a = math.radians(ang)
    x1, y1 = sx + int(math.cos(a) * (sr + 12)), sy + int(math.sin(a) * (sr + 12))
    x2, y2 = sx + int(math.cos(a) * (sr + 42)), sy + int(math.sin(a) * (sr + 42))
    d.line([(x1, y1), (x2, y2)], fill=(255, 214, 90, 255), width=10)
d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 222, 105, 255))
d.ellipse([sx - sr + 14, sy - sr + 14, sx + sr - 22, sy + sr - 22],
          fill=(255, 236, 150, 255))

# clouds
def cloud(cx, cy, s):
    d.ellipse([cx - 70 * s, cy - 25 * s, cx + 10 * s, cy + 25 * s],
              fill=(255, 255, 255, 235))
    d.ellipse([cx - 30 * s, cy - 45 * s, cx + 55 * s, cy + 25 * s],
              fill=(255, 255, 255, 235))
    d.ellipse([cx + 20 * s, cy - 20 * s, cx + 85 * s, cy + 25 * s],
              fill=(255, 255, 255, 235))

cloud(820, 130, 1.0)
cloud(300, 250, 0.7)

# floating hearts
def heart(cx, cy, s, color=(255, 120, 150, 255)):
    pts = []
    for t in [i / 40 for i in range(41)]:
        a = 2 * math.pi * t
        x = 16 * math.sin(a) ** 3
        y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
        pts.append((cx + x * s, cy - y * s))
    d.polygon(pts, fill=color)

heart(880, 330, 2.2)
heart(120, 420, 1.7)
heart(905, 560, 1.4)

# grass at the bottom
d.rectangle([0, 880, W, H], fill=(140, 205, 120, 255))
for gx in range(0, W, 46):
    d.polygon([(gx, 880), (gx + 14, 838), (gx + 28, 880)], fill=(110, 185, 95, 255))
# flowers
for fx, fy in [(90, 930), (930, 950), (700, 920), (330, 955)]:
    for ang in range(0, 360, 72):
        a = math.radians(ang)
        d.ellipse([fx + int(math.cos(a) * 12) - 8, fy + int(math.sin(a) * 12) - 8,
                   fx + int(math.cos(a) * 12) + 8, fy + int(math.sin(a) * 12) + 8],
                  fill=(255, 255, 255, 255))
    d.ellipse([fx - 7, fy - 7, fx + 7, fy + 7], fill=(255, 200, 60, 255))

# ---- puppy ----
cx, cy = 512, 560
GOLD = (232, 178, 110, 255)      # head fur
GOLD_DARK = (214, 158, 92, 255)
CREAM = (250, 232, 205, 255)     # muzzle / chest
BROWN = (146, 96, 58, 255)       # ears
BROWN_DARK = (122, 78, 44, 255)
OUTLINE = (96, 62, 36, 255)

# tail wagging out behind (right side, overlapping the body so it connects)
d.ellipse([cx + 130, cy + 230, cx + 290, cy + 320], fill=GOLD)
d.ellipse([cx + 215, cy + 205, cx + 295, cy + 285], fill=CREAM)

# body / chest
d.ellipse([cx - 190, cy + 230, cx + 190, cy + 430], fill=GOLD)
d.ellipse([cx - 120, cy + 250, cx + 120, cy + 420], fill=CREAM)

# floppy ears (behind head)
d.ellipse([cx - 330, cy - 210, cx - 130, cy + 60], fill=BROWN)       # left ear
d.ellipse([cx + 130, cy - 210, cx + 330, cy + 60], fill=BROWN)       # right ear
d.ellipse([cx - 310, cy - 190, cx - 170, cy + 10], fill=BROWN_DARK)  # inner left
d.ellipse([cx + 170, cy - 190, cx + 310, cy + 10], fill=BROWN_DARK)  # inner right

# head
d.ellipse([cx - 235, cy - 215, cx + 235, cy + 215], fill=GOLD)
# forehead patch
d.ellipse([cx - 95, cy - 215, cx + 95, cy - 60], fill=(240, 196, 132, 255))
# muzzle
d.ellipse([cx - 150, cy + 30, cx + 150, cy + 195], fill=CREAM)
d.ellipse([cx - 105, cy + 55, cx + 105, cy + 180], fill=(253, 240, 218, 255))

# eyes: big, round, glossy
for ex in (cx - 118, cx + 118):
    d.ellipse([ex - 52, cy - 105, ex + 52, cy - 5], fill=(255, 255, 255, 255))
    d.ellipse([ex - 40, cy - 92, ex + 40, cy - 12], fill=(58, 38, 28, 255))
    d.ellipse([ex - 26, cy - 78, ex + 26, cy - 26], fill=(30, 18, 14, 255))
    d.ellipse([ex - 26, cy - 88, ex - 2, cy - 64], fill=(255, 255, 255, 255))
    d.ellipse([ex + 12, cy - 42, ex + 26, cy - 28], fill=(255, 255, 255, 220))
# happy eye curves (eyelids)
d.arc([cx - 170, cy - 130, cx - 66, cy - 30], 200, 340, fill=OUTLINE, width=7)
d.arc([cx + 66, cy - 130, cx + 170, cy - 30], 200, 340, fill=OUTLINE, width=7)

# blush cheeks
d.ellipse([cx - 215, cy + 55, cx - 135, cy + 105], fill=(255, 150, 150, 160))
d.ellipse([cx + 135, cy + 55, cx + 215, cy + 105], fill=(255, 150, 150, 160))

# nose: pink heart
heart(cx, cy + 92, 2.6, color=(235, 110, 130, 255))
d.ellipse([cx - 34, cy + 62, cx - 12, cy + 82], fill=(255, 255, 255, 110))

# mouth + tongue
d.arc([cx - 70, cy + 110, cx, cy + 185], 0, 180, fill=OUTLINE, width=6)
d.arc([cx, cy + 110, cx + 70, cy + 185], 0, 180, fill=OUTLINE, width=6)
d.rounded_rectangle([cx - 42, cy + 150, cx + 42, cy + 225],
                    radius=30, fill=(244, 130, 150, 255))
d.line([(cx, cy + 160), (cx, cy + 218)], fill=(214, 90, 115, 255), width=5)

# paws at the bottom
for px in (cx - 165, cx + 165):
    d.ellipse([px - 62, cy + 330, px + 62, cy + 420], fill=GOLD)
    d.ellipse([px - 62, cy + 330, px + 62, cy + 375], fill=CREAM)
    for toe in (-28, 0, 28):
        d.line([(px + toe, cy + 360), (px + toe, cy + 395)],
               fill=GOLD_DARK, width=5)

# tiny red bow on the right ear
bx, by = cx + 235, cy - 185
d.polygon([(bx, by), (bx - 52, by - 30), (bx - 52, by + 30)], fill=(228, 70, 90, 255))
d.polygon([(bx, by), (bx + 52, by - 30), (bx + 52, by + 30)], fill=(228, 70, 90, 255))
d.ellipse([bx - 16, by - 16, bx + 16, by + 16], fill=(190, 45, 65, 255))

img.convert("RGB").save("entry.png", "PNG")
print("wrote entry.png")
