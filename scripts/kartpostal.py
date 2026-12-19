#!/usr/bin/env python3
"""Kartpostal (6x4 inç, 300 dpi = 1800x1200): seçilen görsel + İngilizce başlık bandı.
Kullanım: python3 scripts/kartpostal.py <girdi.png> <çıktı.png> [koyu]"""
import sys
from PIL import Image, ImageDraw, ImageFont

TITLE = "The Circle of Learning · 2030"
SUB = "Inspired by Türkiye's Village Institutes: learning by doing, people and nature at the centre."
W, H, IMG_H = 1800, 1200, 1012
src, dst = sys.argv[1], sys.argv[2]
dark = len(sys.argv) > 3
bg, fg, fg2 = ((24, 38, 30), (236, 240, 226), (150, 215, 160)) if dark else ((247, 241, 226), (38, 84, 60), (90, 120, 95))

im = Image.open(src).convert("RGB")
s = max(W / im.width, IMG_H / im.height)
im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
x, y = (im.width - W) // 2, (im.height - IMG_H) // 2
card = Image.new("RGB", (W, H), bg)
card.paste(im.crop((x, y, x + W, y + IMG_H)), (0, 0))
d = ImageDraw.Draw(card)
f1 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 72)
f2 = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Regular.otf", 34)
d.text((W / 2, IMG_H + 68), TITLE, font=f1, fill=fg, anchor="mm")
d.text((W / 2, IMG_H + 140), SUB, font=f2, fill=fg2, anchor="mm")
card.save(dst, dpi=(300, 300))
print(dst, card.size)
