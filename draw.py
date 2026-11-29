#!/usr/bin/env python3
"""Draw entry.png for news-image-20261128 (Saturday 28 November 2026).

Draft 2 — fixes from the draft-1 visual check: masthead date no longer
clips into the orange rule; hero crop keeps the cracked pavement and
the fallen sign; M5.0 badge is one line; story rows start a touch lower.

Layout (1024x1024, newspaper front page):
  masthead (navy band, date) -> hero illustration (LA quake) ->
  headline band (navy, LOS ANGELES SHAKES) -> 5 one-line stories ->
  sources footer.
All text is drawn locally with PIL so every letter is exact; the hero
illustration is an original generated image (assets/la-quake-hero.webp),
never a news photo. Palette is 4 colours: navy, cream, burnt orange,
ink grey.
"""
import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
HERO = os.path.join(HERE, "assets", "la-quake-hero.webp")
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
NAVY = (20, 38, 74)
CREAM = (247, 241, 227)
ORANGE = (232, 106, 44)
INK = (28, 28, 28)
GREY = (90, 88, 82)

BLACK = "/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf"
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, text, path, size, max_w):
    """Largest font size <= `size` that fits `max_w`, else the text as-is."""
    while size > 10:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return font(path, size)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ---- masthead: navy band, kicker + date ----
    d.rectangle([0, 0, W, 100], fill=NAVY)
    d.rectangle([0, 100, W, 106], fill=ORANGE)
    d.text((512, 20), "THE WORLD IN ONE PICTURE", font=font(BOLD, 25),
           fill=ORANGE, anchor="ma")
    d.text((512, 46), "SATURDAY  28 NOVEMBER 2026", font=font(BLACK, 40),
           fill=CREAM, anchor="ma")

    # ---- hero illustration ----
    hero = Image.open(HERO).convert("RGB")
    # scale to width 1024 (height 683), crop a 440-tall window that keeps
    # the palm crowns, the pier, the seismic rings and the cracked
    # pavement with the fallen sign.
    scaled = hero.resize((1024, 683), Image.LANCZOS)
    hero_crop = scaled.crop((0, 120, 1024, 560))
    img.paste(hero_crop, (0, 106))
    # M5.0 badge, top-right of the hero
    cx, cy, r = 928, 180, 58
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ORANGE,
              outline=CREAM, width=4)
    d.text((cx, cy), "M5.0", font=font(BLACK, 36), fill=NAVY, anchor="mm")

    # ---- headline band ----
    d.rectangle([0, 546, W, 676], fill=NAVY)
    d.text((512, 556), "LOS ANGELES SHAKES", font=font(BLACK, 74),
           fill=CREAM, anchor="ma")
    sub = "Magnitude 5.0 quake off Manhattan Beach  ·  40 aftershocks  ·  no major damage"
    d.text((512, 638), sub, font=fit(d, sub, BOLD, 27, 960),
           fill=ORANGE, anchor="ma")

    # ---- five supporting stories, one line each ----
    stories = [
        ("TAIWAN VOTES", "Local elections held as China sends warplanes around the island"),
        ("NETANYAHU'S GAMBLE", "PM offers rival Eisenkot the premiership first in a rotation deal"),
        ("BLACK FRIDAY RECORD", "US online spending hits $13.1bn, up 11% on last year"),
        ("KUNAR SCHOOL BLAST", "Explosion in Afghanistan kills 7, injures 97"),
        ("KENYA CULT VERDICT", "Pastor Mackenzie guilty over 123 followers' deaths"),
    ]
    y = 688
    for i, (head, detail) in enumerate(stories):
        if i % 2 == 1:
            d.rectangle([0, y, W, y + 50], fill=(241, 234, 216))
        # orange square marker
        d.rectangle([28, y + 13, 48, y + 33], fill=ORANGE)
        line = f"{head}  —  {detail}"
        f = fit(d, line, BOLD, 28, 940)
        d.text((64, y + 25), line, font=f, fill=INK, anchor="lm")
        y += 50
    # rule above footer
    d.rectangle([0, 938, W, 940], fill=NAVY)

    # ---- footer: sources ----
    foot = "Sources: USGS · Reuters · AP · CNN · The Hindu  —  All events 28 November 2026"
    d.text((512, 968), foot, font=fit(d, foot, REG, 21, 960),
           fill=GREY, anchor="ma")

    img.save(OUT, "PNG", optimize=True)
    data = open(OUT, "rb").read()
    print(f"wrote {OUT}: {len(data)} bytes, "
          f"sha256={hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
