"""Draw the Tanner-Server mark: a rotated rounded square with three server-rack bars.

Run: python make_logo.py -> images/logo.png (transparent, top-bar logo)
                            images/icon-192.png, images/icon-512.png (phone app icons, solid ground)
"""
from pathlib import Path

from PIL import Image, ImageDraw

INK = (233, 230, 244, 255)
GROUND = (32, 26, 48, 255)
LED = (44, 199, 154, 255)
OUT = Path(__file__).with_name("images")


def mark(size: int, ground: tuple | None) -> Image.Image:
    s = size * 4  # supersample for smooth edges
    img = Image.new("RGBA", (s, s), ground or (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # Rotated rounded-square outline, drawn upright on a layer then turned 45 degrees.
    frame = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    fd = ImageDraw.Draw(frame)
    m = int(s * 0.22)
    fd.rounded_rectangle([m, m, s - m, s - m], radius=int(s * 0.09), outline=INK, width=int(s * 0.045))
    img.alpha_composite(frame.rotate(45, resample=Image.BICUBIC))

    # Three rack bars with a status light each.
    bw, bh = int(s * 0.34), int(s * 0.075)
    x0 = (s - bw) // 2
    for i, y in enumerate((0.385, 0.4625, 0.54)):
        y0 = int(s * y)
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=bh // 3, fill=INK)
        r = int(bh * 0.22)
        cx, cy = x0 + bw - int(bh * 0.6), y0 + bh // 2
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=LED if i == 0 else GROUND)
    return img.resize((size, size), Image.LANCZOS)


OUT.mkdir(exist_ok=True)
mark(128, None).save(OUT / "logo.png")
for px in (192, 512):
    mark(px, GROUND).save(OUT / f"icon-{px}.png")
print("wrote logo.png, icon-192.png, icon-512.png")
