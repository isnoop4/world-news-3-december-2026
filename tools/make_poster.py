#!/usr/bin/env python3
"""Write poster.svg: the world's news of Thursday 3 December 2026 as 12 pictured tiles and 24 briefs.

Usage: python3 tools/make_poster.py > poster.svg

Every line of lettering is measured in Liberation Sans Bold before it is written, and the script stops
if a line would not fit its box or if the region counts in the footer do not add up to the stories drawn.
The briefs are kept to a few words each so they can be set large enough to read when the image is small.
"""
import sys
from collections import Counter
from xml.sax.saxutils import escape
from PIL import ImageFont

BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
NAVY, PANEL, RED, GOLD, PALE = "#0f1b2d", "#16233a", "#c1121f", "#ffd166", "#9fb3cc"


def width(text, size, spacing=0.0):
    return ImageFont.truetype(BOLD, size).getlength(text) + spacing * len(text)


def fits(text, size, limit, spacing=0.0):
    w = width(text, size, spacing)
    if w > limit:
        sys.exit(f"too wide ({w:.0f} > {limit}): {text}")
    return w


# picture, place tag, source tag, keyword, headline line 1, headline line 2, region
TILES = [
    ("kyiv", "UKRAINE", "REUTERS", "KYIV", "Russian strike on a", "shopping mall kills four", "EUROPE"),
    ("hormuz", "STRAIT OF HORMUZ", "REUTERS", "HORMUZ", "Tanker hits sea mine,", "Iran's Guards say", "MIDDLE EAST"),
    ("senate", "WASHINGTON", "REUTERS", "NVIDIA", "US senators grill chief", "over chips to China", "AMERICAS"),
    ("climate", "WORLD", "AFP", "EL NIÑO", "Strongest on record,", "UN agency warns", "SCIENCE & MARKETS"),
    ("india", "NEW DELHI", "REUTERS", "INDIA", "Upper house approves", "a bigger parliament", "ASIA"),
    ("paris", "PARIS", "REUTERS", "DENMARK", "Signs up to French", "nuclear deterrence", "EUROPE"),
    ("ethiopia", "ADDIS ABABA", "REUTERS", "ETHIOPIA", "MPs vote to adopt a", "presidential system", "AFRICA"),
    ("bitcoin", "MARKETS", "REUTERS", "BITCOIN", "Sinks to two-year low", "as crypto market falls", "SCIENCE & MARKETS"),
    ("whale", "OCEANS", "REUTERS", "SEI WHALE", "Numbers have tripled,", "Red List update says", "SCIENCE & MARKETS"),
    ("space", "EARTH FLYBY", "NASA", "NASA", "Europa Clipper swings", "past Earth to Jupiter", "SCIENCE & MARKETS"),
    ("train", "CHINA", "REUTERS", "KIM JONG UN", "Ends first state visit", "to China, heads home", "ASIA"),
    ("chess", "GENEVA", "CHESS.COM", "CHESS", "Sindarov leads Gukesh", "5–3 in world title match", "SPORT"),
]

# tag, line, region. Two columns of twelve, read down the left column and then the right.
BRIEFS = [
    ("FIJI", "Japan funds navy port design", "OCEANIA"),
    ("AUSTRALIA", "Victoria Cross for Hore", "OCEANIA"),
    ("AUSTRALIA", "Broker fined for deal leaks", "OCEANIA"),
    ("GAZA", "Peace force due within 60 days", "MIDDLE EAST"),
    ("ISRAEL", "Eisenkot bid back on track", "MIDDLE EAST"),
    ("SAUDI ARABIA", "Syrian officers killed", "MIDDLE EAST"),
    ("TURKEY", "5.5 quake hits Corum", "MIDDLE EAST"),
    ("NIGERIA", "Dangote stock near IPO price", "AFRICA"),
    ("CAMEROON", "Sees wider 2027 deficit", "AFRICA"),
    ("DR CONGO", "Unveils 35 tax reforms", "AFRICA"),
    ("SOUTH AFRICA", "Ball is in DA's court", "AFRICA"),
    ("MEXICO", "Recruited for Ukraine war", "AMERICAS"),
    ("US JOBS", "Claims lowest since 1969", "AMERICAS"),
    ("VENEZUELA", "Quake bill put at $22bn", "AMERICAS"),
    ("BRAZIL", "Lula signs airline aid", "AMERICAS"),
    ("ARGENTINA", "Targets Falklands oil", "AMERICAS"),
    ("SEOUL", "Kim Keon Hee term upheld", "ASIA"),
    ("HONG KONG", "Hottest December day", "ASIA"),
    ("INDONESIA", "Rupiah at record low", "ASIA"),
    ("FRANCE", "Hottest year on record", "EUROPE"),
    ("BRITAIN", "To ban ransom payments", "EUROPE"),
    ("RUSSIA", "Summons UK, French envoys", "EUROPE"),
    ("HEALTH", "J&J cancer drug passes trial", "SCIENCE & MARKETS"),
    ("FOOTBALL", "Brazil in U-17 last eight", "SPORT"),
]

ORDER = ["EUROPE", "AMERICAS", "ASIA", "MIDDLE EAST", "AFRICA", "OCEANIA", "SCIENCE & MARKETS", "SPORT"]
TOTAL = len(TILES) + len(BRIEFS)
counts = Counter(t[-1] for t in TILES) + Counter(b[-1] for b in BRIEFS)
assert set(counts) == set(ORDER) and sum(counts.values()) == TOTAL, counts

out = []
add = out.append
add('<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024" '
    'font-family="Liberation Sans, Arial, Helvetica, sans-serif" font-weight="700">')
add("  <!-- The world's news of Thursday 3 December 2026. Written by tools/make_poster.py; "
    "rendered to entry.png by tools/render.sh. -->")
add(f'  <rect width="1024" height="1024" fill="{NAVY}"/>')

# Header: the day this image sums up
strap = f"THE WORLD'S NEWS IN ONE DAY · {TOTAL} STORIES"
fits(strap, 21, 720, 1.5)
add('  <rect x="12" y="12" width="10" height="100" fill="#e63946"/>')
add(f'  <text x="36" y="37" font-size="26" fill="{GOLD}" letter-spacing="6">THURSDAY</text>')
add(f'  <text x="1012" y="37" font-size="21" fill="{PALE}" text-anchor="end" letter-spacing="1.5">{escape(strap)}</text>')
add('  <text x="34" y="109" font-size="80" fill="#ffffff" textLength="978" lengthAdjust="spacingAndGlyphs">3 DECEMBER 2026</text>')

# Twelve pictured stories, four across. Tile 244x156: picture 66, label 90.
TW, TH, PH, GAP, TOP = 244, 156, 66, 8, 122
for i, (pic, place, source, key, a, b, _region) in enumerate(TILES):
    x, y = 12 + (i % 4) * (TW + GAP), TOP + (i // 4) * (TH + 6)
    num = str(i + 1)
    place_w = fits(place, 13, TW - 44, 0.6)
    source_w = fits(source, 11, 90, 0.5)
    fits(key, 27, TW - 20, 0.5)
    fits(a, 20, TW - 16)
    fits(b, 20, TW - 16)
    add(f'  <!-- {num}. {escape(key)} -->')
    add(f'  <svg x="{x}" y="{y}" width="{TW}" height="{TH}" viewBox="0 0 {TW} {TH}">')
    add(f'    <image href="art/{pic}.png" width="{TW}" height="{PH}" preserveAspectRatio="xMidYMid slice"/>')
    add(f'    <rect width="30" height="24" fill="{RED}"/>')
    add(f'    <text x="15" y="18" font-size="17" fill="#ffffff" text-anchor="middle">{num}</text>')
    add(f'    <rect x="30" width="{place_w + 12:.0f}" height="24" fill="#000000" fill-opacity="0.72"/>')
    add(f'    <text x="36" y="17" font-size="13" fill="#ffffff" letter-spacing="0.6">{escape(place)}</text>')
    add(f'    <rect x="{TW - source_w - 10:.0f}" y="{PH - 17}" width="{source_w + 10:.0f}" height="17" fill="#000000" fill-opacity="0.72"/>')
    add(f'    <text x="{TW - 5}" y="{PH - 4}" font-size="11" fill="{GOLD}" text-anchor="end" letter-spacing="0.5">{escape(source)}</text>')
    add(f'    <rect y="{PH}" width="{TW}" height="{TH - PH}" fill="#ffffff"/>')
    add(f'    <text x="8" y="{PH + 30}" font-size="27" fill="{RED}" letter-spacing="0.5">{escape(key)}</text>')
    add(f'    <text x="8" y="{PH + 55}" font-size="20" fill="#111111">{escape(a)}</text>')
    add(f'    <text x="8" y="{PH + 79}" font-size="20" fill="#111111">{escape(b)}</text>')
    add('  </svg>')

# The briefs: two columns, numbered on from the tiles, set large so they still read when the image is small.
BY = TOP + 3 * TH + 2 * 6 + 8          # top of the briefs panel
ROWS, PITCH, SIZE, COLW = 12, 30, 24, 488
assert len(BRIEFS) <= 2 * ROWS, len(BRIEFS)
PANEL_H = 6 + ROWS * PITCH + 6
add(f'  <rect x="12" y="{BY}" width="1000" height="{PANEL_H}" fill="{PANEL}"/>')
add(f'  <rect x="12" y="{BY}" width="6" height="{PANEL_H}" fill="{GOLD}"/>')
add(f'  <rect x="515" y="{BY + 10}" width="2" height="{PANEL_H - 20}" fill="{PALE}" fill-opacity="0.35"/>')
for j, (tag, line, _region) in enumerate(BRIEFS):
    col, row = divmod(j, ROWS)
    x, y = 26 + col * 500, BY + 6 + row * PITCH + 23
    num = str(len(TILES) + j + 1)
    fits(f"{num} {tag} {line}", SIZE, COLW - 6)
    add(f'  <text x="{x}" y="{y}" font-size="{SIZE}" fill="#ffffff"><tspan fill="{PALE}">{num}</tspan> '
        f'<tspan fill="{GOLD}">{escape(tag)}</tspan> {escape(line)}</text>')

# Footer: where the stories come from, and whose reporting they rest on.
FY = BY + PANEL_H + 4
tally = " · ".join(f"{name} {counts[name]}" for name in ORDER)
foot = f"{TOTAL} STORIES:  {tally}"
fits(foot, 16, 1000)
add(f'  <text x="512" y="{FY + 16}" font-size="16" fill="#ffffff" text-anchor="middle">{escape(foot)}</text>')
credit = ("All reported on 3 December 2026 · Sources: Reuters, AP, AFP, NASA, FIFA, Chess.com, "
          "Japan's foreign ministry, Australia's Governor-General")
fits(credit, 13, 1000)
add(f'  <text x="512" y="{FY + 34}" font-size="13" fill="{PALE}" text-anchor="middle">{escape(credit)}</text>')
assert FY + 38 <= 1024, FY
add('</svg>')
print("\n".join(out))
