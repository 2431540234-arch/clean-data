# -*- coding: utf-8 -*-
"""Ghép thu nhỏ tất cả hình (hd_*, tt_*) thành _tong_hop.png, tên tệp ghi dưới mỗi hình."""
import glob
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
files = sorted(glob.glob(os.path.join(HERE, "hd_*.png"))) + sorted(glob.glob(os.path.join(HERE, "tt_*.png")))
COLS, TW, TH, LAB = 6, 320, 400, 34
font = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 15)
rows = -(-len(files) // COLS)
sheet = Image.new("RGB", (COLS * (TW + 12) + 12, rows * (TH + LAB + 12) + 12), "white")
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB")
    s = min(TW / im.size[0], TH / im.size[1])
    im = im.resize((int(im.size[0] * s), int(im.size[1] * s)))
    x = 12 + (i % COLS) * (TW + 12)
    y = 12 + (i // COLS) * (TH + LAB + 12)
    sheet.paste(im, (x, y))
    d.rectangle([x - 1, y - 1, x + im.size[0], y + im.size[1]], outline="#999999")
    d.text((x, y + TH + 4), os.path.basename(f), fill="black", font=font)
sheet.save(os.path.join(HERE, "_tong_hop.png"))
print(len(files), "hình ->", sheet.size)
