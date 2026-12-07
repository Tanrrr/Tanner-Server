"""Generate a flat, decal-style tropical leaf wallpaper (dark violet) for Homepage.

Run: python make_wallpaper.py  -> images/wallpaper.jpg (1920x1080)
Change SEED for a different arrangement, PALETTE for different tones.
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

SEED = 7
W, H = 3840, 2160  # drawn at 2x, downsampled for smooth edges
BG = "#14111d"
PALETTE = ["#231c35", "#2b2242", "#33294f", "#3c305c", "#2f2547", "#463869"]
RIB = "#191424"

rng = random.Random(SEED)
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def rot(x, y, cx, cy, a):
    ca, sa = math.cos(a), math.sin(a)
    return cx + x * ca - y * sa, cy + x * sa + y * ca


def broad_leaf(cx, cy, length, width, angle, color):
    """Flat lance/ovate leaf with midrib and side veins, base at (cx, cy)."""
    n = 40
    top, bottom = [], []
    for i in range(n + 1):
        t = i / n
        hw = width / 2 * (math.sin(math.pi * t) ** 0.75) * (1 - 0.25 * t)
        top.append(rot(t * length, -hw, cx, cy, angle))
        bottom.append(rot(t * length, hw, cx, cy, angle))
    d.polygon(top + bottom[::-1], fill=color)
    d.line([rot(0, 0, cx, cy, angle), rot(length * 0.97, 0, cx, cy, angle)], fill=RIB, width=7)
    veins = rng.randint(7, 11)
    for k in range(1, veins):
        t = k / veins
        hw = width / 2 * (math.sin(math.pi * t) ** 0.75) * (1 - 0.25 * t) * 0.85
        for side in (-1, 1):
            d.line([rot(t * length, 0, cx, cy, angle),
                    rot(t * length + hw * 0.9, side * hw, cx, cy, angle)], fill=RIB, width=4)


def frond(cx, cy, length, angle, color):
    """Palm-like frond: a curved stem with tapering leaflets on both sides."""
    bend = rng.uniform(-0.35, 0.35)
    steps = 26
    prev = (cx, cy)
    for i in range(1, steps + 1):
        t = i / steps
        a = angle + bend * t
        x = prev[0] + math.cos(a) * length / steps
        y = prev[1] + math.sin(a) * length / steps
        d.line([prev, (x, y)], fill=RIB, width=6)
        leaf_len = length * 0.32 * (1 - t * 0.75)
        for side in (-1, 1):
            la = a + side * (math.pi / 2.6)
            tipx, tipy = x + math.cos(la) * leaf_len, y + math.sin(la) * leaf_len
            nx, ny = -math.sin(la) * leaf_len * 0.09, math.cos(la) * leaf_len * 0.09
            mx, my = (x + tipx) / 2, (y + tipy) / 2
            d.polygon([(x, y), (mx + nx, my + ny), (tipx, tipy), (mx - nx, my - ny)], fill=color)
        prev = (x, y)


# Back layer of fronds, then broad leaves on top, darker toward the back.
for _ in range(14):
    frond(rng.uniform(-200, W + 200), rng.uniform(-200, H + 200), rng.uniform(900, 1500),
          rng.uniform(0, math.tau), rng.choice(PALETTE[:3]))
for _ in range(46):
    L = rng.uniform(520, 1100)
    broad_leaf(rng.uniform(-300, W + 100), rng.uniform(-300, H + 100), L, L * rng.uniform(0.34, 0.5),
               rng.uniform(0, math.tau), rng.choice(PALETTE))

out = img.filter(ImageFilter.GaussianBlur(1.2)).resize((1920, 1080), Image.LANCZOS)
out = ImageEnhance.Brightness(out).enhance(0.8)  # sit back behind the dashboard panels
dest = Path(__file__).with_name("images") / "wallpaper.jpg"
out.save(dest, quality=88, optimize=True)
print("wrote", dest)
