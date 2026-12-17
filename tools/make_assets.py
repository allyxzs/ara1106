#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real UI: terracotta/cream dark night market, striped stall
awnings as food cards, string lights, glass KPI cards.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CREAM = (247, 234, 217); TERRA = (198, 93, 58); AMBER = (255, 209, 102)


def font(size, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()


STALLS = [("Carrot sticks", "vegetable", (198, 93, 58), (242, 166, 90)),
          ("Leafy salad", "vegetable", (124, 138, 58), (163, 230, 53)),
          ("Apple", "fruit", (178, 58, 72), (251, 113, 133)),
          ("Grilled chicken", "protein", (198, 93, 58), (245, 158, 11)),
          ("Brown rice", "grain", (146, 104, 52), (231, 200, 115)),
          ("Plain yogurt", "dairy", (178, 58, 72), (245, 234, 214)),
          ("Water", "drink", (124, 138, 58), (56, 189, 248)),
          ("Potato chips", "snack", (198, 93, 58), (192, 132, 252))]


def frame(step=0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (29, 16, 11))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(29 + y // 28, 16 + y // 55, 11 + y // 90))
    d.ellipse([-220, -260, 460, 300], fill=TERRA + (70,))
    d.ellipse([820, 440, 1380, 920], fill=(132, 204, 22, 42))
    # string lights
    cols = [AMBER, (251, 113, 133), (163, 230, 53)]
    for i in range(18):
        x = 40 + i * 64; y = 118 + (14 if i % 2 else 0)
        c = cols[(i + step) % 3]
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=c + (60,))
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=c)
    # top pills
    d.rounded_rectangle([48, 34, 600, 90], 28, fill=(255, 255, 255, 20),
                        outline=(247, 234, 217, 60))
    d.text((72, 48), "ARA 1106 · Mindful Eating Guide", font=font(25, True), fill=CREAM)
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 34, x + 60, 90], 28,
                            fill=(228, 87, 46) if i == 0 else (255, 255, 255, 22))
        d.text((x + 15, 50), lab, font=font(20, True),
               fill=(42, 18, 6) if i == 0 else CREAM)
    d.text((52, 146), "Food stalls · plate balance", font=font(32, True), fill=CREAM)
    # stall grid (hero)
    sel = step % len(STALLS)
    for i, (name, cat, awn, dot) in enumerate(STALLS):
        x = 48 + (i % 4) * 188; y = 206 + (i // 4) * 196
        d.rounded_rectangle([x, y, x + 172, y + 176], 20, fill=(247, 234, 217, 20),
                            outline=AMBER + (255,) if i == sel else (247, 234, 217, 55),
                            width=4 if i == sel else 2)
        for s in range(6):  # striped awning
            d.rectangle([x + 4 + s * 28, y + 4, x + 30 + s * 28, y + 38],
                        fill=awn if s % 2 == 0 else CREAM)
        d.ellipse([x + 58, y + 58, x + 114, y + 114], fill=dot,
                  outline=CREAM, width=3)
        d.text((x + 14, y + 124), name, font=font(17, True), fill=CREAM)
        d.text((x + 14, y + 148), cat, font=font(15), fill=(232, 195, 158))
    # side KPIs
    for i, (lab, val) in enumerate([("FOODS", "10"), ("GROUPS", "7 / 7"),
                                    ("MINIMAL", "60%")]):
        y = 206 + i * 132
        d.rounded_rectangle([824, y, 1152, y + 112], 28, fill=(247, 234, 217, 20),
                            outline=(247, 234, 217, 55))
        d.text((854, y + 18), lab, font=font(19, True), fill=AMBER)
        d.text((854, y + 48), val, font=font(38, True), fill=CREAM)
    d.text((52, 700), "General information only — not medical or nutrition advice.",
           font=font(18), fill=(232, 195, 158))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(2).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=150, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
