#!/usr/bin/env python3
"""Cut the twelve text-free pictures for poster.svg out of the two picture sheets.

Usage: python3 tools/cut_panels.py <sheet-1.png> <sheet-2.png> <art-dir>

Each sheet is a 1920x1280 drawing of six flat scenes with no lettering, generated for this entry:
sheet 1 for the first six stories (round 1), sheet 2 for the six tiles added in round 3, drawn to match.
Every scene is cropped to the tile's picture shape (241x92, saved at twice that size) and one slip in
sheet 1 is repaired: the flag in the Kyiv scene had vertical stripes, Ukraine's are horizontal.
"""
import sys
from PIL import Image, ImageDraw

sheet1, sheet2, out = sys.argv[1], sys.argv[2], sys.argv[3].rstrip("/")
W, H = 482, 184          # twice the 241x92 picture area of a tile
BOX_W, BOX_H = 880, 336  # the same shape on the sheet


def cut(im, name, left, top):
    box = (left, top, left + BOX_W, top + BOX_H)
    im.crop(box).resize((W, H), Image.LANCZOS).save(f"{out}/{name}.png", optimize=True)


first = Image.open(sheet1).convert("RGB")
assert first.size == (1920, 1280), first.size
draw = ImageDraw.Draw(first)

# Kyiv flag: paint the sky back over it, then blue over yellow on the same pole.
sky = first.getpixel((450, 240))
draw.rectangle([384, 240, 432, 292], fill=sky)
draw.rectangle([384, 246, 428, 266], fill=(0, 87, 183))
draw.rectangle([384, 266, 428, 286], fill=(255, 215, 0))

# name, left, top of each 880x336 box on sheet 1
for name, left, top in [
    ("kyiv", 53, 83),
    ("hormuz", 988, 83),
    ("senate", 53, 500),
    ("climate", 988, 490),
    ("space", 53, 900),
    ("paris", 988, 905),
]:
    cut(first, name, left, top)

second = Image.open(sheet2).convert("RGB")
assert second.size == (1920, 1280), second.size

# name, left, top of each 880x336 box on sheet 2
for name, left, top in [
    ("india", 57, 78),
    ("ethiopia", 983, 68),
    ("bitcoin", 57, 480),
    ("whale", 983, 492),
    ("train", 57, 893),
    ("chess", 983, 902),
]:
    cut(second, name, left, top)
print("cut 12 pictures at", W, "x", H)
