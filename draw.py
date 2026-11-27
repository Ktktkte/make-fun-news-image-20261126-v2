# news-image-20261126 v2 — "The world in one day: Thursday 26 November 2026".
# Draws entry.png (1024x1024, <= 1 MiB) with Python PIL, stdlib + PIL only.
# Layout: navy masthead, one full-width lead story (Macy's parade, first-ever
# postponement), a 2x2 grid of the day's other big stories, and an ALSO TODAY
# strip with four more verified stories. Every fact was verified live against
# Reuters / CNN / Al Jazeera / AP reporting of 26 November 2026.
# Deterministic: same bytes on every run (no timestamps, no randomness).

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

CREAM = (246, 241, 231)
NAVY = (19, 38, 75)
NAVY_DARK = (13, 28, 56)
GOLD = (201, 162, 39)
GOLD_LIGHT = (212, 175, 55)
WHITE = (255, 255, 255)
INK = (26, 26, 26)
DECK = (68, 68, 68)
FAINT = (120, 118, 110)
CARD_LINE = (216, 210, 196)
TEAL = (15, 118, 110)
RED = (168, 50, 50)
PLUM = (142, 42, 92)
BLUE = (39, 75, 143)
GREY = (90, 90, 90)
BALLOON = (176, 58, 46)
BASKET = (120, 72, 32)

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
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


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 152], fill=GOLD)
    f_kicker = font(SANS_B, 26)
    d.text((W / 2, 30), "THE WORLD IN ONE DAY", font=f_kicker,
           fill=GOLD_LIGHT, anchor="ma")
    f_date = font(SERIF_B, 56)
    d.text((W / 2, 62), "THURSDAY 26 NOVEMBER 2026", font=f_date,
           fill=WHITE, anchor="ma")
    f_sub = font(SANS_R, 20)
    d.text((W / 2, 122), "Nine stories from around the globe",
           font=f_sub, fill=(200, 208, 224), anchor="ma")

    # ---- lead story: Macy's parade ------------------------------------
    lx, ly, lw, lh = 28, 164, 968, 258
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=WHITE,
                outline=CARD_LINE, width=2)
    d.rectangle([lx, ly, lx + 8, ly + lh], fill=TEAL)
    f_lead_k = font(SANS_B, 19)
    d.text((lx + 28, ly + 18), "THANKSGIVING  ·  NEW YORK",
           font=f_lead_k, fill=TEAL)
    f_lead_h = font(SERIF_B, 47)
    d.text((lx + 28, ly + 46), "Macy's parade postponed —",
           font=f_lead_h, fill=INK)
    d.text((lx + 28, ly + 100), "a first in 100 years",
           font=f_lead_h, fill=INK)
    f_lead_d = font(SANS_R, 21)
    d.text((lx + 28, ly + 168),
           "The 100th Thanksgiving parade moves to Saturday, 8:30 a.m.,",
           font=f_lead_d, fill=DECK)
    d.text((lx + 28, ly + 196),
           "as a storm lashes New York with gusts near 60 mph — and the",
           font=f_lead_d, fill=DECK)
    d.text((lx + 28, ly + 224),
           "giant balloons stay grounded.",
           font=f_lead_d, fill=DECK)
    # balloon sketch, right of the lead (kept inside the lead card)
    bx, by = 884, 236
    d.ellipse([bx - 48, by - 58, bx + 48, by + 58], fill=BALLOON,
              outline=(140, 40, 30), width=2)
    d.line([bx - 48, by - 8, bx + 48, by - 8], fill=(140, 40, 30), width=2)
    d.line([bx - 28, by + 58, bx - 13, by + 92], fill=INK, width=2)
    d.line([bx + 28, by + 58, bx + 13, by + 92], fill=INK, width=2)
    d.rectangle([bx - 15, by + 92, bx + 15, by + 108], fill=BASKET)

    # ---- 2x2 grid ------------------------------------------------------
    stories = [
        ("TRADE", RED, "US proposes tariffs",
         "on 14 partners",
         "USTR targets factory overcapacity; levies up to 25% on Indian "
         "goods, China capped at 20%."),
        ("UKRAINE WAR", PLUM, "Ukraine hits Russian",
         "air base",
         "Kyiv says five jets damaged at Savasleyka — three MiG-31s, two "
         "Su-34s — as Russia hits Kyiv."),
        ("NUCLEAR", BLUE, "Kim orders wider",
         "nuclear deployment",
         "Pyongyang calls tactical nukes an “urgent task”; vows to expand "
         "nuclear material output."),
        ("GAZA", GREY, "Israeli strikes kill",
         "nine in Gaza",
         "Dead include a Hamas-appointed deputy education minister, "
         "medics say."),
    ]
    gx, gy = 28, 440
    cw, ch, gap = 472, 208, 24
    f_k = font(SANS_B, 18)
    f_h = font(SERIF_B, 32)
    f_d = font(SANS_R, 19)
    for i, (kicker, color, h1, h2, deck) in enumerate(stories):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=WHITE,
                    outline=CARD_LINE, width=2)
        d.rectangle([cx, cy, cx + cw, cy + 6], fill=color)
        d.text((cx + 20, cy + 20), kicker, font=f_k, fill=color)
        d.text((cx + 20, cy + 48), h1, font=f_h, fill=INK)
        d.text((cx + 20, cy + 86), h2, font=f_h, fill=INK)
        lines = wrap(d, deck, f_d, cw - 40)
        y = cy + 130
        for ln in lines[:2]:
            d.text((cx + 20, y), ln, font=f_d, fill=DECK)
            y += 26

    # ---- ALSO TODAY strip ----------------------------------------------
    tx, ty, tw, th = 28, 888, 968, 100
    d.rectangle([tx, ty, tx + tw, ty + th], fill=NAVY_DARK)
    f_tk = font(SANS_B, 17)
    d.text((tx + 20, ty + 12), "ALSO TODAY", font=f_tk, fill=GOLD_LIGHT)
    f_ti = font(SANS_R, 17)
    f_tib = font(SANS_B, 17)
    items = [
        ("ECB", "Spain’s Hernández de Cos to lead the bank"),
        ("HIV JAB", "Twice-yearly shot reaches Africa cheaper"),
        ("COURTS", "Netanyahu judges urge bribery charge dropped"),
        ("EBOLA", "DR Congo cases pass 12,000"),
    ]
    for j, (lead, rest) in enumerate(items):
        ix = tx + 20 + (j % 2) * 484
        iy = ty + 40 + (j // 2) * 28
        d.text((ix, iy), "•  ", font=f_tib, fill=GOLD_LIGHT)
        x = ix + d.textlength("•  ", font=f_tib)
        d.text((x, iy), lead + "  ", font=f_tib, fill=GOLD_LIGHT)
        x += d.textlength(lead + "  ", font=f_tib)
        d.text((x, iy), rest, font=f_ti, fill=WHITE)

    # ---- footer ---------------------------------------------------------
    f_f = font(SANS_R, 15)
    d.text((W / 2, 998),
           "Sources: Reuters · CNN · Al Jazeera · AP  —  reported 26 November 2026  ·  make.fun",
           font=f_f, fill=FAINT, anchor="ma")

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
