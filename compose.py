#!/usr/bin/env python3
"""Compose the news-image-20261206 front page: 1024x1024, PNG <= 1 MiB."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 34                      # margin
INK = (17, 17, 17)
PAPER = (246, 241, 231)
GREY = (90, 86, 78)
RED = (158, 27, 27)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def cover_crop(im, tw, th):
    """Centre-crop to target aspect, then resize."""
    iw, ih = im.size
    scale = max(tw / iw, th / ih)
    im = im.resize((round(iw * scale), round(ih * scale)), Image.LANCZOS)
    x = (im.width - tw) // 2
    y = (im.height - th) // 2
    return im.crop((x, y, x + tw, y + th))

def wrap(draw, text, fnt, width):
    """Greedy word wrap returning list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def draw_lines(draw, lines, fnt, x, y, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

page = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(page)

# ---- Masthead ----
title_f = font(SERIF_B, 72)
title = "THE WORLD TODAY"
tw = d.textlength(title, font=title_f)
d.text(((W - tw) / 2, 16), title, font=title_f, fill=INK)
date_f = font(SANS, 21)
dateline = "SUNDAY, 6 DECEMBER 2026  ·  ONE PICTURE, THE WHOLE DAY"
dw = d.textlength(dateline, font=date_f)
d.text(((W - dw) / 2, 104), dateline, font=date_f, fill=GREY)
d.line([(M, 140), (W - M, 140)], fill=INK, width=3)
d.line([(M, 146), (W - M, 146)], fill=INK, width=1)

# ---- Lead photo ----
lead = cover_crop(
    Image.open("photos/media-generation-fort-hood-flag-0-032dadf9-326f-457e-b9ec-7fc7d968dba2.jpg"),
    W - 2 * M, 240)
page.paste(lead, (M, 156))
y = 156 + 240 + 8
cap_f = font(SERIF_I, 15)
d.text((M, y), "The flag at half-mast at Fort Hood, Texas, after the first US military execution in 65 years.",
       font=cap_f, fill=GREY)
y += 26

# ---- Lead headline + standfirst ----
h_f = font(SERIF_B, 38)
for hl in ["FORT HOOD GUNMAN EXECUTED", "BY FIRING SQUAD"]:
    d.text((M, y), hl, font=h_f, fill=INK)
    y += 46
y += 4
body_f = font(SANS, 18)
stand = ("Former US Army Maj. Nidal Hasan was put to death at the Texas base where he "
         "killed 13 people in 2009 — the first US military execution in 65 years, "
         "carried out by firing squad.")
y = draw_lines(d, wrap(d, stand, body_f, W - 2 * M), body_f, M, y, INK, 24)
y += 10
d.line([(M, y), (W - M, y)], fill=INK, width=2)
y += 14

# ---- Two columns ----
col_w = (W - 2 * M - 24) // 2
cols = [
    ("photos/media-generation-tunnel-fire-0-209f610d-ff7b-46f7-b14d-ac22dbe1502c.jpg",
     "TUNNEL BLAZE KILLS 26 IN EASTERN CHINA",
     "A truck fire filled an expressway tunnel with thick smoke, trapping "
     "vehicles and passengers."),
    ("photos/media-generation-riyadh-night-0-3e3d55a8-8a4a-48df-9314-c6908e6f2994.jpg",
     "MISSILES OVER RIYADH AS GULF TENSIONS FLARE",
     "Saudi defences shot down a Houthi missile aimed at the capital as the "
     "coalition vowed to strike back."),
]
col_h_f = font(SERIF_B, 25)
col_b_f = font(SANS, 16)
start_y = y
col_bottom = start_y
for i, (photo, head, body) in enumerate(cols):
    x = M + i * (col_w + 24)
    im = cover_crop(Image.open(photo), col_w, 180)
    page.paste(im, (x, start_y))
    yy = start_y + 180 + 10
    yy = draw_lines(d, wrap(d, head, col_h_f, col_w), col_h_f, x, yy, INK, 30)
    yy = draw_lines(d, wrap(d, body, col_b_f, col_w), col_b_f, x, yy + 4, INK, 21)
    col_bottom = max(col_bottom, yy)
assert col_bottom < 912, col_bottom

# ---- Bottom briefs band ----
band_y = 912
d.rectangle([(0, band_y), (W, H)], fill=INK)
bx, by = M, band_y + 14
lab_f = font(SANS_B, 16)
d.text((bx, by), "ALSO TODAY", font=lab_f, fill=(232, 196, 90))
by += 26
brief_f = font(SANS, 16)
briefs = ("Trump names UN envoy Mike Waltz as press secretary  ·  MI6 chief: 600,000+ Russian troops "
          "killed in Ukraine  ·  Eight killed in attack on Pakistan gold mine  ·  Kyiv hit by ballistic "
          "missiles  ·  Henna joins UNESCO heritage list")
by = draw_lines(d, wrap(d, briefs, brief_f, W - 2 * M), brief_f, bx, by, (240, 236, 228), 21)

page.save("assets-entry.png", optimize=True)
import os
print("saved assets-entry.png", os.path.getsize("assets-entry.png"), "bytes")
