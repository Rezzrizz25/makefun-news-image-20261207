#!/usr/bin/env python3
"""Draws THE WORLD TODAY — Monday 7 December 2026 front page (1024x1024 PNG).

Stories verified from live reporting on Monday 7 December 2026 (UTC):
  Lead  Gaza    — The Times / AP
  US    H-1B    — U.S. Dept. of Labor OIG
  Asia  Reko Diq— Reuters / CNN
  Asia  Sri Lanka — AFP
  Europe Le Pen/Meloni — Reuters
  Australia Bondi — AP
  Weekend strip (labelled background): Gambia result (Sun 6 Dec), MI6 Doha speech (Sat 5 Dec).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.environ.get("OUTPUT", "/output/entry.png")

PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (176, 42, 30)
GREY = (90, 86, 76)
RULE = (60, 58, 52)
CARD = (252, 250, 244)
SKY = (214, 226, 232)
SEA = (120, 170, 190)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(d, x, y, width, lines, fnt, fill=INK, leading=None):
    lh = leading or int(fnt.size * 1.28)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def card(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE, width=1)
    d.line([x + 8, y + 30, x + w - 8, y + 30], fill=RULE, width=1)


def kicker_head(d, x, y, w, kicker, headline, hfnt):
    d.text((x + 10, y + 8), kicker, font=font(SANSB, 14), fill=RED)
    lines = wrap(d, headline, hfnt, w - 20)
    return draw_text_block(d, x + 10, y + 34, w - 20, lines, hfnt,
                           leading=int(hfnt.size * 1.12))


# ---------- illustrations (flat, drawn scenes) ----------

def ill_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 42, 52))
    # skyline
    import random
    rnd = random.Random(7)
    bx = x + 8
    while bx < x + w - 20:
        bw = rnd.randint(22, 46)
        bh = rnd.randint(30, h - 26)
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(70, 74, 88))
        for wy in range(y + h - bh + 6, y + h - 6, 12):
            for wx in range(bx + 5, bx + bw - 5, 11):
                if rnd.random() < 0.5:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 214, 120))
        bx += bw + 6
    # smoke plume rising from a hit building, fire glow at its roofline
    cx = x + int(w * 0.72)
    for r, c, dy in [(18, (120, 120, 125), 20), (13, (150, 150, 155), 8),
                     (8, (190, 190, 195), 0)]:
        d.ellipse([cx - r, y + dy - r, cx + r, y + dy + r], fill=c)
    bx, by = cx, y + h - 30
    d.ellipse([bx - 26, by - 10, bx + 26, by + 10], fill=(255, 170, 40))
    d.ellipse([bx - 15, by - 5, bx + 15, by + 9], fill=(255, 220, 90))
    d.ellipse([bx - 7, by - 2, bx + 7, by + 8], fill=(255, 90, 30))


def ill_visa(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 236, 240))
    # document
    d.rectangle([x + 18, y + 8, x + int(w * 0.52), y + h - 8], fill=(255, 255, 255),
                outline=RULE, width=2)
    for i in range(4):
        ly = y + 20 + i * 13
        d.line([x + 28, ly, x + int(w * 0.52) - 12, ly], fill=(120, 120, 120), width=3)
    d.rectangle([x + 28, y + 20, x + 62, y + 30], fill=RED)
    # magnifier, clear of the document
    mx, my, r = x + int(w * 0.74), y + int(h * 0.50), 24
    d.ellipse([mx - r, my - r, mx + r, my + r], outline=(30, 60, 110), width=5)
    d.line([mx + r - 6, my + r - 6, mx + r + 20, my + r + 20], fill=(30, 60, 110), width=6)
    d.text((mx - 8, my - 10), "?", font=font(SANSB, 26), fill=(30, 60, 110))


def ill_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 224, 200))
    # mountains
    d.polygon([(x, y + h), (x + int(w * 0.32), y + 12), (x + int(w * 0.62), y + h)],
              fill=(150, 128, 92))
    d.polygon([(x + int(w * 0.30), y + h), (x + int(w * 0.62), y + 4),
               (x + w, y + h)], fill=(120, 100, 70))
    d.polygon([(x + int(w * 0.57), y + 14), (x + int(w * 0.62), y + 4),
               (x + int(w * 0.68), y + 16)], fill=(255, 255, 255))
    # tunnel mouth
    d.rectangle([x + int(w * 0.70), y + int(h * 0.55), x + w - 12, y + h - 6],
                fill=(60, 50, 40))
    d.pieslice([x + int(w * 0.72), y + int(h * 0.52), x + w - 22, y + h - 2],
               180, 360, fill=(60, 50, 40))
    # gold nuggets at the foot of the mountain
    for i, gx in enumerate([x + int(w * 0.10) + i * 26 for i in range(3)]):
        d.ellipse([gx, y + h - 16, gx + 16, y + h - 4], fill=(255, 200, 40))


def ill_scam(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 238))
    # phone with a scam message (text sized to fit the illustration height)
    px, pw = x + 18, 92
    d.rectangle([px, y + 6, px + pw, y + h - 6], fill=(40, 48, 60))
    d.rectangle([px + 6, y + 12, px + pw - 6, y + h - 12], fill=(255, 255, 255))
    d.text((px + 14, y + 14), "$ $ $", font=font(SANSB, max(13, min(22, h - 22))),
           fill=(30, 120, 50))
    if h >= 72:
        d.text((px + 14, y + 42), "SEND NOW!", font=font(SANSB, 14), fill=(180, 30, 20))
    # warning triangle
    tx, ty = x + int(w * 0.76), y + int(h * 0.42)
    d.polygon([(tx, ty - 30), (tx - 30, ty + 22), (tx + 30, ty + 22)],
              fill=(255, 200, 40), outline=(150, 100, 0))
    d.text((tx - 6, ty - 12), "!", font=font(SANSB, 30), fill=(150, 40, 20))


def ill_flags(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 234, 222))
    fh = min(48, h - 22)
    # France flag
    fx = x + 16
    fw = 74
    for i, c in enumerate([(0, 85, 164), (255, 255, 255), (239, 65, 53)]):
        d.rectangle([fx + i * fw // 3, y + 6, fx + (i + 1) * fw // 3, y + 6 + fh], fill=c)
    d.rectangle([fx, y + 6, fx + fw, y + 6 + fh], outline=RULE, width=1)
    d.line([fx + 4, y + 6 + fh, fx + 4, y + h - 4], fill=RULE, width=3)
    # Italy flag
    ix = x + w - 16 - fw
    for i, c in enumerate([(0, 146, 70), (255, 255, 255), (206, 43, 55)]):
        d.rectangle([ix + i * fw // 3, y + 6, ix + (i + 1) * fw // 3, y + 6 + fh], fill=c)
    d.rectangle([ix, y + 6, ix + fw, y + 6 + fh], outline=RULE, width=1)
    d.line([ix + fw - 4, y + 6 + fh, ix + fw - 4, y + h - 4], fill=RULE, width=3)
    d.text((x + w // 2, y + 10), "ROME", font=font(SANSB, 18), fill=INK, anchor="mt")


def ill_beach(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 225, 240))
    d.ellipse([x + w - 52, y + 6, x + w - 16, y + 42], fill=(255, 210, 90))
    d.rectangle([x, y + int(h * 0.52), x + w, y + h], fill=SEA)
    for i in range(3):
        wy = y + int(h * 0.58) + i * 14
        d.arc([x + 10, wy - 8, x + w - 10, wy + 10], 180, 360, fill=(255, 255, 255), width=3)
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(240, 220, 160))
    # beach umbrella
    ux, uy = x + 44, y + int(h * 0.42)
    d.line([ux, uy, ux, y + h - 12], fill=(120, 60, 30), width=3)
    d.pieslice([ux - 26, uy - 14, ux + 26, uy + 6], 180, 360, fill=(200, 60, 40))


def fit_body(d, text, fnt, width, max_lines):
    """Wrap body, dropping whole trailing sentences until it fits.
    Never leaves a sentence cut mid-thought. Returns (lines, complete)."""
    import re
    sents = re.split(r"(?<=[.!?])\s+", text.strip())
    full = wrap(d, text, fnt, width)
    if len(full) <= max_lines:
        return full, True
    for n in range(len(sents) - 1, 0, -1):
        lines = wrap(d, " ".join(sents[:n]), fnt, width)
        if len(lines) <= max_lines:
            return lines, False
    return wrap(d, sents[0], fnt, width)[:max_lines], False


def auto_fit(d, x, y, w, h, headline_top, hfnt, body, src_y, combos):
    """Try (body font size, illustration height) combos in order; take the
    first that fits the WHOLE body. Returns (bfnt, ill_h, blines, ill_top)."""
    hlines = wrap(d, headline_top, hfnt, w - 20)
    hh = len(hlines) * int(hfnt.size * 1.12)
    ill_top = y + 34 + hh + 6
    for size, ill_h in combos:
        bfnt = font(SANS, size)
        avail = src_y - 14 - (ill_top + ill_h + 8)
        max_lines = max(1, avail // int(bfnt.size * 1.28))
        lines, complete = fit_body(d, body, bfnt, w - 20, max_lines)
        if complete:
            return bfnt, ill_h, lines, ill_top
    # fallback: biggest combo, as many whole sentences as fit
    size, ill_h = combos[-1]
    bfnt = font(SANS, size)
    avail = src_y - 14 - (ill_top + ill_h + 8)
    max_lines = max(1, avail // int(bfnt.size * 1.28))
    lines, _ = fit_body(d, body, bfnt, w - 20, max_lines)
    return bfnt, ill_h, lines, ill_top


def story(d, x, y, w, h, kicker, headline, body, source, ill, hfnt,
         combos=((16, 56), (15, 48), (15, 40), (14, 40))):
    """Card that never overflows: headline measured, illustration sized,
    body in whole sentences that fit above the source line."""
    card(d, x, y, w, h)
    d.text((x + 10, y + 8), kicker, font=font(SANSB, 14), fill=RED)
    hlines = wrap(d, headline, hfnt, w - 20)
    draw_text_block(d, x + 10, y + 34, w - 20, hlines, hfnt,
                    leading=int(hfnt.size * 1.12))
    src_y = y + h - 22
    bfnt, ill_h, blines, ill_top = auto_fit(d, x, y, w, h, headline, hfnt,
                                            body, src_y, combos)
    ill(d, x + 10, ill_top, w - 20, ill_h)
    draw_text_block(d, x + 10, ill_top + ill_h + 8, w - 20, blines, bfnt)
    d.text((x + 10, src_y), source, font=font(SANS, 13), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.text((W // 2, 10), "THE WORLD TODAY", font=font(SERIFB, 54),
           fill=INK, anchor="mt")
    d.line([24, 76, W - 24, 76], fill=RED, width=3)
    d.line([24, 82, W - 24, 82], fill=RULE, width=1)
    d.text((24, 88), "MONDAY 7 DECEMBER 2026", font=font(SANSB, 16), fill=INK)
    d.text((W - 24, 88), "WORLD EDITION  •  ONE PAGE, ONE DAY", font=font(SANSB, 16),
           fill=INK, anchor="rt")
    d.text((W // 2, 88), "Every story sourced and dated", font=font(SANS, 15),
           fill=GREY, anchor="mt")

    bfnt_big = font(SANS, 18)

    # ---- lead: Gaza (left, tall) ----
    x, y, w, h = 24, 106, 612, 354
    card(d, x, y, w, h)
    lead_head = "Hamas military chief killed in Gaza strike"
    yy = kicker_head(d, x, y, w, "MIDDLE EAST  —  LEAD STORY",
                     lead_head, font(SERIFB, 33))
    body = ("Hamas confirmed on Monday that Nafiz Sobaih, head of its military "
            "wing, was killed in an overnight strike on a Gaza City apartment "
            "block. Hospital officials said four were killed and nine injured. "
            "Israel said it targeted Sobaih, the fifth wing commander since "
            "October 2023.")
    src_y = y + h - 22
    bfnt, ill_h, blines, ill_top = auto_fit(
        d, x, y, w, h, lead_head, font(SERIFB, 33), body, src_y,
        ((18, 84), (17, 84), (17, 72)))
    ill_gaza(d, x + 10, ill_top, w - 20, ill_h)
    draw_text_block(d, x + 10, ill_top + ill_h + 8, w - 20, blines, bfnt)
    d.text((x + 10, src_y), "Source: The Times / AP  —  Mon 7 Dec 2026",
           font=font(SANS, 13), fill=GREY)

    # ---- right column: H-1B ----
    story(d, 650, 106, 350, 354, "AMERICAS",
          "U.S. launches nationwide H-1B visa audit",
          "The Labor Department's inspector general opened an audit of the "
          "H-1B and PERM programmes to test whether U.S. workers get a fair "
          "shot at jobs certified for foreign workers. A July probe tied 498 "
          "approvals to one near-empty Texas office.",
          "Source: U.S. Dept. of Labor OIG  —  Mon 7 Dec 2026",
          ill_visa, font(SERIFB, 26),
          combos=((16, 72), (15, 64), (15, 56), (14, 48)))

    # ---- row B ----
    story(d, 24, 468, 476, 246, "ASIA  —  PAKISTAN",
          "Barrick halts mine after deadly raid",
          "Operations stopped at the Reko Diq copper-gold mine after militants "
          "detonated a 2,000kg car bomb and took 23 workers hostage. Nine were "
          "killed, including three foreigners; 19 hostages were freed.",
          "Source: Reuters / CNN  —  Mon 7 Dec 2026",
          ill_mine, font(SERIFB, 24))
    story(d, 524, 468, 476, 246, "ASIA  —  SRI LANKA",
          "120 held in Colombo scam-centre raid",
          "Police arrested 120 foreign nationals — 79 Vietnamese, 39 Chinese "
          "and two Cambodians — in a raid on a suspected cyber-scam centre, "
          "acting on intelligence shared by a Chinese team. All were remanded "
          "until 16 December.",
          "Source: AFP  —  Mon 7 Dec 2026",
          ill_scam, font(SERIFB, 24))

    # ---- row C ----
    story(d, 24, 722, 476, 198, "EUROPE  —  ITALY",
          "Le Pen meets Meloni in Rome",
          "France's Marine Le Pen and Italian PM Giorgia Meloni meet in Rome "
          "on Monday to talk political cooperation.",
          "Source: Reuters  —  Mon 7 Dec 2026",
          ill_flags, font(SERIFB, 24))
    story(d, 524, 722, 476, 198, "AUSTRALIA",
          "Bondi arrest before anniversary",
          "Police arrested a man at Bondi Beach ahead of an event marking the "
          "anniversary of the shooting there.",
          "Source: AP  —  Mon 7 Dec 2026",
          ill_beach, font(SERIFB, 24))

    # ---- footer: weekend, labelled background ----
    fy = 928
    d.rectangle([24, fy, W - 24, 1000], fill=(238, 232, 214), outline=RULE, width=1)
    d.text((36, fy + 7), "WEEKEND, IN BRIEF  —  BACKGROUND, NOT TODAY'S NEWS",
           font=font(SANSB, 14), fill=RED)
    f1 = ("Gambia: Barrow wins a third term with 39.3% of Saturday's vote "
          "(result confirmed Sun 6 Dec).  •  MI6 chief Blaise Metreweli warned "
          "at the Doha Forum of “potentially catastrophic” AI risks (Sat 5 Dec).  "
          "All stories above were reported on Monday 7 December 2026 (UTC).")
    draw_text_block(d, 36, fy + 27, W - 72, wrap(d, f1, font(SANS, 13), W - 72),
                    font(SANS, 13), leading=17)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print(f"Wrote {OUT} {img.size} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
