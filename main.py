#!/usr/bin/env python3
"""
Draw the Cutest Puppy — make.fun bounty entry.

A single self-contained Python program (Pillow only, no network, no
external assets) that draws one cute puppy illustration and writes it to
/output/entry.png (1024x1024 PNG, well under the 1 MiB gate).

The puppy: a big-headed golden pup sitting front-on, floppy chocolate
ears, huge glossy eyes, pink nose and tongue, blushing cheeks, tiny
paws, a red polka-dot bandana, on a warm sunny background with floating
hearts and paw prints.

Drawn at 2x supersampling and downscaled with LANCZOS so every edge is
smooth.
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

S = 2                      # supersampling factor
W, H = 1024 * S, 1024 * S  # working canvas
OUT = "/output/entry.png"

# ---------------------------------------------------------------- palette
CREAM_BG_TOP = (255, 244, 224)
CREAM_BG_BOT = (255, 222, 178)
SUN_GLOW = (255, 214, 130)
FUR = (247, 203, 138)          # golden fur
FUR_LIGHT = (252, 222, 170)    # belly / muzzle highlight
FUR_DARK = (232, 178, 105)     # shading
EAR = (139, 90, 43)            # chocolate floppy ears
EAR_DARK = (112, 69, 30)
EAR_INNER = (196, 141, 90)
OUTLINE = (96, 58, 28)         # soft dark-brown outline
EYE = (58, 32, 18)
NOSE = (74, 42, 28)
PINK = (244, 143, 158)         # tongue / blush
PINK_DARK = (232, 110, 130)
BLUSH = (245, 158, 148)
BANDANA = (214, 69, 65)
BANDANA_DARK = (178, 48, 48)
WHITE = (255, 255, 255)
GRASS = (139, 195, 110)
GRASS_DARK = (110, 168, 88)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def ellipse(d, box, fill=None, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def rrect(d, box, radius, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=radius, fill=fill,
                        outline=outline, width=width)


def poly(d, pts, fill=None, outline=None, width=1):
    d.polygon(pts, fill=fill, outline=outline)
    if outline and width > 1:
        d.line(pts + [pts[0]], fill=outline, width=width, joint="curve")


def rot(cx, cy, angle_deg, pts):
    """Rotate points (x, y) around (cx, cy)."""
    a = math.radians(angle_deg)
    ca, sa = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * ca - (y - cy) * sa,
             cy + (x - cx) * sa + (y - cy) * ca) for x, y in pts]


# ------------------------------------------------------------------ scene
def draw_background(img, d):
    # vertical warm gradient
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=lerp(CREAM_BG_TOP, CREAM_BG_BOT, t))
    # soft sun glow, top-left
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-260 * S, -260 * S, 560 * S, 560 * S],
               fill=SUN_GLOW + (90,))
    glow = glow.filter(ImageFilter.GaussianBlur(90 * S))
    img.alpha_composite(glow)
    # faint polka dots
    random.seed(7)
    for _ in range(26):
        x = random.randint(30, 994) * S
        y = random.randint(30, 700) * S
        r = random.randint(5, 11) * S
        d.ellipse([x - r, y - r, x + r, y + r],
                  fill=(255, 255, 255, 46))


def draw_paw_print(d, cx, cy, scale, color, alpha=255):
    """A little paw print: one big pad + three toes."""
    c = color + (alpha,)
    pad_w, pad_h = 34 * scale, 26 * scale
    d.ellipse([cx - pad_w / 2, cy - pad_h / 2 + 8 * scale,
               cx + pad_w / 2, cy + pad_h / 2 + 8 * scale], fill=c)
    for dx, dy in ((-26, -16), (0, -26), (26, -16)):
        r = 11 * scale
        d.ellipse([cx + dx * scale - r, cy + dy * scale - r,
                   cx + dx * scale + r, cy + dy * scale + r], fill=c)


def draw_heart(d, cx, cy, s, color, alpha=255):
    """A plump heart made of two circles + a triangle."""
    c = color + (alpha,)
    r = s * 0.52
    d.ellipse([cx - r - s * 0.28, cy - s * 0.55, cx - s * 0.28 + r,
               cy - s * 0.55 + 2 * r], fill=c)
    d.ellipse([cx + s * 0.28 - r, cy - s * 0.55, cx + r + s * 0.28,
               cy - s * 0.55 + 2 * r], fill=c)
    d.polygon([(cx - s * 0.98, cy - s * 0.05), (cx + s * 0.98, cy - s * 0.05),
               (cx, cy + s * 0.95)], fill=c)


def rot_ellipse(d, cx, cy, rx, ry, angle_deg, fill=None, outline=None,
                width=1, n=56):
    """A rotated ellipse drawn as a polygon (PIL has no rotated ellipse)."""
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    pts = rot(cx, cy, angle_deg, pts)
    d.polygon(pts, fill=fill, outline=outline)
    if outline and width > 1:
        d.line(pts + [pts[0]], fill=outline, width=width, joint="curve")


def draw_grass(d):
    # soft ground band at the bottom
    d.ellipse([-80 * S, 880 * S, 1104 * S, 1080 * S],
              fill=(255, 236, 196, 255))
    # grass tufts: three leaning blades each, varied heights
    random.seed(11)
    for cx in range(50, 1000, 88):
        x, y = cx * S, 968 * S
        for k in range(3):
            dx = (k - 1) * 14
            hgt = random.randint(26, 44)
            lean = random.choice((-16, -8, 0, 8, 16))
            d.line([(x + dx * S, y),
                    (x + (dx + lean) * S, y - hgt * S)],
                   fill=(GRASS if k % 2 else GRASS_DARK) + (255,),
                   width=6 * S)


# ------------------------------------------------------------------ puppy
def draw_tail(d):
    # curled tail peeking out on the pup's left side, with wag lines
    cx, cy = 700 * S, 800 * S
    d.arc([cx - 90 * S, cy - 90 * S, cx + 90 * S, cy + 90 * S],
          start=200, end=20, fill=FUR + (255,), width=52 * S)
    d.arc([cx - 90 * S, cy - 90 * S, cx + 90 * S, cy + 90 * S],
          start=200, end=20, fill=OUTLINE + (255,), width=6 * S)
    # wag motion arcs
    for r, a in ((120, 200), (140, 235)):
        d.arc([cx - r * S, cy - r * S, cx + r * S, cy + r * S],
              start=250, end=290, fill=(180, 140, 90, 160), width=8 * S)


def draw_ear(d, side):
    """One big floppy ear: a long rounded shape drooping down beside
    the head. Drawn before the head, so the head covers the ear's top
    and it reads as hanging from behind the skull."""
    cx = 512 * S + side * 248 * S
    cy = 385 * S
    angle = side * -20  # bottom tip swings outward
    rot_ellipse(d, cx, cy, 80 * S, 168 * S, angle,
                fill=EAR + (255,), outline=OUTLINE + (255,), width=7 * S)
    # inner ear, lighter, smaller, slightly lower
    rot_ellipse(d, cx + side * 6 * S, cy + 14 * S, 46 * S, 122 * S, angle,
                fill=EAR_INNER + (255,))


def draw_body(d):
    # body: a soft rounded torso below the head
    ellipse(d, [330 * S, 660 * S, 694 * S, 940 * S],
            fill=FUR + (255,), outline=OUTLINE + (255,), width=7 * S)
    # belly patch
    ellipse(d, [420 * S, 700 * S, 604 * S, 930 * S],
            fill=FUR_LIGHT + (255,))
    # chest shading
    d.arc([380 * S, 700 * S, 644 * S, 900 * S], start=40, end=140,
          fill=FUR_DARK + (200,), width=10 * S)


def draw_front_paws(d):
    for side in (-1, 1):
        cx = 512 * S + side * 108 * S
        cy = 892 * S
        # paw: rounded oval
        ellipse(d, [cx - 62 * S, cy - 46 * S, cx + 62 * S, cy + 46 * S],
                fill=FUR_LIGHT + (255,), outline=OUTLINE + (255,),
                width=6 * S)
        # toe lines
        for dx in (-22, 22):
            d.line([(cx + dx * S, cy - 8 * S), (cx + dx * S, cy + 40 * S)],
                   fill=OUTLINE + (255,), width=5 * S)
        # tiny toe beans
        for dx in (-30, 0, 30):
            ellipse(d, [cx + dx * S - 9 * S, cy + 26 * S,
                        cx + dx * S + 9 * S, cy + 44 * S],
                    fill=PINK + (220,))


def draw_head(d):
    cx, cy = 512 * S, 430 * S
    # head: wide, slightly squashed circle (big head = cute)
    ellipse(d, [cx - 268 * S, cy - 218 * S, cx + 268 * S, cy + 218 * S],
            fill=FUR + (255,), outline=OUTLINE + (255,), width=8 * S)
    # forehead patch (lighter)
    ellipse(d, [cx - 150 * S, cy - 210 * S, cx + 150 * S, cy - 60 * S],
            fill=FUR_LIGHT + (255,))
    # head-top cowlick: three short spikes angled outward
    for dx, lean, hgt in ((-26, -18, 34), (0, -2, 40), (26, 16, 34)):
        d.line([(cx + dx * S, cy - 212 * S),
                (cx + (dx + lean) * S, cy - (212 + hgt) * S)],
               fill=FUR_DARK + (255,), width=10 * S)


def draw_eye(d, side):
    cx = 512 * S + side * 118 * S
    cy = 400 * S
    # eye white (barely visible, big dark eyes)
    ellipse(d, [cx - 62 * S, cy - 66 * S, cx + 62 * S, cy + 66 * S],
            fill=WHITE + (255,), outline=OUTLINE + (255,), width=5 * S)
    # iris / pupil: huge glossy dark brown
    ellipse(d, [cx - 48 * S, cy - 52 * S, cx + 48 * S, cy + 52 * S],
            fill=EYE + (255,))
    # big catchlight
    ellipse(d, [cx - 34 * S, cy - 40 * S, cx + 2 * S, cy - 4 * S],
            fill=WHITE + (255,))
    # small second sparkle
    ellipse(d, [cx + 12 * S, cy + 8 * S, cx + 30 * S, cy + 26 * S],
            fill=(255, 255, 255, 220))
    # upper lash line
    d.arc([cx - 62 * S, cy - 66 * S, cx + 62 * S, cy + 66 * S],
          start=200, end=340, fill=OUTLINE + (255,), width=9 * S)
    # lashes
    for ang in (215, 245, 275):
        a = math.radians(ang)
        x0 = cx + 62 * S * math.cos(a)
        y0 = cy + 66 * S * math.sin(a)
        x1 = cx + 82 * S * math.cos(a)
        y1 = cy + 86 * S * math.sin(a)
        d.line([(x0, y0), (x1, y1)], fill=OUTLINE + (255,), width=6 * S)


def draw_muzzle(d):
    cx, cy = 512 * S, 545 * S
    # muzzle: two overlapping cream ovals
    ellipse(d, [cx - 132 * S, cy - 58 * S, cx + 6 * S, cy + 62 * S],
            fill=FUR_LIGHT + (255,), outline=OUTLINE + (255,), width=5 * S)
    ellipse(d, [cx - 6 * S, cy - 58 * S, cx + 132 * S, cy + 62 * S],
            fill=FUR_LIGHT + (255,), outline=OUTLINE + (255,), width=5 * S)
    # nose: soft rounded triangle
    nose_pts = [(cx - 58 * S, cy - 52 * S), (cx + 58 * S, cy - 52 * S),
                (cx + 26 * S, cy + 6 * S), (cx - 26 * S, cy + 6 * S)]
    poly(d, nose_pts, fill=NOSE + (255,), outline=OUTLINE + (255,),
         width=5 * S)
    ellipse(d, [cx - 40 * S, cy - 48 * S, cx - 8 * S, cy - 28 * S],
            fill=(255, 255, 255, 200))
    # philtrum + mouth: little "w" smile
    d.line([(cx, cy + 4 * S), (cx, cy + 30 * S)],
           fill=OUTLINE + (255,), width=5 * S)
    d.arc([cx - 58 * S, cy - 6 * S, cx + 2 * S, cy + 58 * S],
          start=20, end=160, fill=OUTLINE + (255,), width=5 * S)
    d.arc([cx - 2 * S, cy - 6 * S, cx + 58 * S, cy + 58 * S],
          start=20, end=160, fill=OUTLINE + (255,), width=5 * S)
    # tongue: pink, sticking out below the mouth (drawn over the
    # bandana, so it stays visible)
    tx, ty = cx, cy + 38 * S
    rrect(d, [tx - 38 * S, ty, tx + 38 * S, ty + 96 * S], radius=36 * S,
          fill=PINK + (255,), outline=OUTLINE + (255,), width=5 * S)
    d.line([(tx, ty + 26 * S), (tx, ty + 70 * S)],
           fill=PINK_DARK + (255,), width=5 * S)
    ellipse(d, [tx - 20 * S, ty + 8 * S, tx + 4 * S, ty + 28 * S],
            fill=(255, 255, 255, 170))


def draw_blush(d):
    for side in (-1, 1):
        cx = 512 * S + side * 196 * S
        cy = 512 * S
        ellipse(d, [cx - 34 * S, cy - 20 * S, cx + 34 * S, cy + 20 * S],
                fill=BLUSH + (150,))


def draw_bandana(d):
    cx, cy = 512 * S, 668 * S
    # bandana knot band across the neck
    d.polygon([(cx - 190 * S, cy - 26 * S), (cx + 190 * S, cy - 26 * S),
               (cx + 150 * S, cy + 40 * S), (cx - 150 * S, cy + 40 * S)],
              fill=BANDANA + (255,), outline=OUTLINE + (255,))
    # knot + hanging triangle
    ellipse(d, [cx - 34 * S, cy - 34 * S, cx + 34 * S, cy + 34 * S],
            fill=BANDANA_DARK + (255,), outline=OUTLINE + (255,),
            width=5 * S)
    tri = [(cx - 66 * S, cy + 26 * S), (cx + 66 * S, cy + 26 * S),
           (cx, cy + 118 * S)]
    poly(d, tri, fill=BANDANA + (255,), outline=OUTLINE + (255,),
         width=5 * S)
    # white polka dots on the band
    for dx in (-140, -80, 90, 150):
        ellipse(d, [cx + dx * S - 9 * S, cy - 12 * S,
                    cx + dx * S + 9 * S, cy + 6 * S],
                fill=WHITE + (255,))
    ellipse(d, [cx - 8 * S, cy + 52 * S, cx + 10 * S, cy + 70 * S],
            fill=WHITE + (255,))


def draw_decorations(d):
    # floating hearts around the puppy
    draw_heart(d, 150 * S, 180 * S, 34 * S, PINK, 235)
    draw_heart(d, 880 * S, 210 * S, 26 * S, PINK, 220)
    draw_heart(d, 920 * S, 620 * S, 30 * S, (245, 158, 148), 210)
    draw_heart(d, 110 * S, 640 * S, 22 * S, (245, 158, 148), 200)
    draw_heart(d, 820 * S, 110 * S, 18 * S, PINK, 200)
    # small paw prints wandering up the sides (kept clear of the ears)
    draw_paw_print(d, 130 * S, 820 * S, 0.9, (190, 150, 105), 150)
    draw_paw_print(d, 890 * S, 800 * S, 0.8, (190, 150, 105), 150)


def main():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    draw_background(img, d)
    draw_grass(d)

    # soft drop shadow under the puppy
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.ellipse([300 * S, 920 * S, 724 * S, 985 * S],
               fill=(120, 80, 40, 90))
    shadow = shadow.filter(ImageFilter.GaussianBlur(18 * S))
    img.alpha_composite(shadow)
    d = ImageDraw.Draw(img, "RGBA")

    # puppy, back to front
    draw_tail(d)
    draw_body(d)
    draw_ear(d, -1)
    draw_ear(d, 1)
    draw_head(d)
    draw_bandana(d)
    draw_eye(d, -1)
    draw_eye(d, 1)
    draw_blush(d)
    draw_muzzle(d)
    draw_front_paws(d)
    draw_decorations(d)

    # downscale to the final 1024x1024 for smooth edges
    img = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)

    os.makedirs("/output", exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
