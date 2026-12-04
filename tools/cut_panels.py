#!/usr/bin/env python3
"""Cut the six text-free pictures for poster.svg out of the picture sheet.

Usage: python3 tools/cut_panels.py <sheet.png> <art-dir>

The sheet is a 1920x1280 drawing of six flat scenes with no lettering, generated for this entry.
Each scene is cropped to the tile's picture area (494x166, saved at twice that size) and one slip in
the sheet is repaired: the flag in the Kyiv scene had vertical stripes, Ukraine's are horizontal.
"""
import sys
from PIL import Image, ImageDraw

sheet, out = sys.argv[1], sys.argv[2].rstrip("/")
W, H = 988, 332
im = Image.open(sheet).convert("RGB")
assert im.size == (1920, 1280), im.size
draw = ImageDraw.Draw(im)

# Kyiv flag: paint the sky back over it, then blue over yellow on the same pole.
sky = im.getpixel((450, 240))
draw.rectangle([384, 240, 432, 292], fill=sky)
draw.rectangle([384, 246, 428, 266], fill=(0, 87, 183))
draw.rectangle([384, 266, 428, 286], fill=(255, 215, 0))

# name, left, top, right, bottom on the sheet; each box is 880x296, the tile's shape.
boxes = [
    ("kyiv", 53, 123, 933, 419),
    ("hormuz", 988, 120, 1868, 416),
    ("senate", 53, 510, 933, 806),
    ("space", 53, 928, 933, 1224),
    ("paris", 988, 940, 1868, 1236),
]
for name, left, top, right, bottom in boxes:
    im.crop((left, top, right, bottom)).resize((W, H), Image.LANCZOS).save(f"{out}/{name}.png", optimize=True)

# Climate keeps its whole globe, sun and thermometer; the Hong Kong figure sits beside it in the tile.
left, top, right, bottom = 1120, 469, 1790, 837
width = round((right - left) * H / (bottom - top))
im.crop((left, top, right, bottom)).resize((width, H), Image.LANCZOS).save(f"{out}/climate.png", optimize=True)
print("climate picture", width, "x", H)
