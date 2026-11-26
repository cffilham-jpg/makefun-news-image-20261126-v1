"""Render a compact, purely geometric daily news front page."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
PAPER = "#F8F6EF"
INK = "#17272B"
ACCENT = "#B5472E"
FONTS = Path("/usr/share/fonts/truetype/dejavu")
image = Image.new("RGB", (1024, 1024), PAPER)
draw = ImageDraw.Draw(image)


def font(size, bold=False):
    return ImageFont.truetype(str(FONTS / (
        "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")), size)


def label(x, y, text, size, bold=False, color=INK, max_width=None):
    face = font(size, bold)
    width = draw.textlength(text, font=face)
    if max_width is not None:
        assert width <= max_width, (text, width, max_width)
    draw.text((x, y), text, font=face, fill=color, anchor="lt")


def icon(kind, x, y):
    """Small geometric pictograms in the single accent color."""
    c = ACCENT
    if kind == "talk":
        draw.rectangle((x, y, x + 23, y + 16), outline=c, width=3)
        draw.polygon([(x + 5, y + 16), (x + 5, y + 23), (x + 12, y + 16)], fill=c)
    elif kind == "bolt":
        draw.polygon([(x + 14, y), (x + 2, y + 14), (x + 11, y + 14),
                      (x + 7, y + 26), (x + 24, y + 9), (x + 15, y + 9)], fill=c)
    elif kind == "fire":
        draw.polygon([(x + 13, y), (x + 24, y + 18), (x + 19, y + 25),
                      (x + 5, y + 25), (x, y + 18)], fill=c)
    elif kind == "atom":
        draw.ellipse((x + 8, y + 8, x + 17, y + 17), fill=c)
        draw.ellipse((x, y + 4, x + 25, y + 21), outline=c, width=3)
        draw.line((x + 6, y, x + 20, y + 26), fill=c, width=3)
    elif kind == "ship":
        draw.polygon([(x, y + 14), (x + 26, y + 14), (x + 20, y + 24),
                      (x + 6, y + 24)], fill=c)
        draw.rectangle((x + 7, y + 5, x + 20, y + 11), outline=c, width=3)
    elif kind == "chip":
        draw.rectangle((x + 4, y + 4, x + 22, y + 22), outline=c, width=3)
        for offset in (7, 13, 19):
            draw.line((x + offset, y, x + offset, y + 26), fill=c, width=2)
    elif kind == "law":
        draw.line((x + 13, y, x + 13, y + 24), fill=c, width=3)
        draw.line((x + 2, y + 5, x + 24, y + 5), fill=c, width=3)
        draw.line((x + 4, y + 24, x + 23, y + 24), fill=c, width=3)
        for dx in (2, 17):
            draw.polygon([(x + dx, y + 8), (x + dx - 2, y + 16),
                          (x + dx + 8, y + 16)], outline=c, width=2)
    elif kind == "music":
        draw.line((x + 10, y + 21, x + 10, y + 3, x + 24, y), fill=c, width=4)
        draw.ellipse((x, y + 16, x + 12, y + 25), fill=c)
    elif kind == "blast":
        draw.polygon([(x + 13, y), (x + 17, y + 9), (x + 26, y + 7),
                      (x + 21, y + 17), (x + 25, y + 26), (x + 13, y + 22),
                      (x + 2, y + 26), (x + 6, y + 15), (x, y + 7),
                      (x + 9, y + 9)], fill=c)
    elif kind == "calendar":
        draw.rectangle((x, y + 3, x + 25, y + 25), outline=c, width=3)
        draw.line((x, y + 10, x + 25, y + 10), fill=c, width=3)
        draw.line((x + 7, y, x + 7, y + 7), fill=c, width=3)
        draw.line((x + 18, y, x + 18, y + 7), fill=c, width=3)
    elif kind == "seizure":
        draw.polygon([(x + 13, y), (x + 25, y + 5), (x + 22, y + 19),
                      (x + 13, y + 26), (x + 4, y + 19), (x + 1, y + 5)], outline=c, width=3)
    elif kind == "orbit":
        draw.ellipse((x + 7, y + 7, x + 20, y + 20), fill=c)
        draw.ellipse((x, y, x + 27, y + 27), outline=c, width=2)
        draw.rectangle((x + 21, y, x + 27, y + 6), fill=c)


label(24, 22, "THE WORLD IN ONE DAY", 34, True)
label(24, 70, "Thursday, 26 November 2026", 44, True, ACCENT)
draw.line((24, 130, 1000, 130), fill=INK, width=3)

label(24, 154, "NEW U.S. TARIFFS", 64, True, max_width=755)
label(24, 226, "HIT 14 NATIONS", 64, True, max_width=755)
label(24, 321, "Stocks slide: S&P −2.1% · Nasdaq −3.2%", 34, max_width=976)

# Cargo containers and a falling price line, all drawn from basic shapes.
for x, y, w, h in ((804, 218, 86, 72), (900, 244, 83, 46)):
    draw.rectangle((x, y, x + w, y + h), outline=INK, width=3)
    for dx in range(12, w, 15):
        draw.line((x + dx, y + 7, x + dx, y + h - 7), fill=INK, width=2)
draw.line((800, 155, 850, 174, 885, 166, 958, 215), fill=ACCENT, width=12)
draw.polygon([(939, 215), (975, 227), (969, 190)], fill=ACCENT)

STORIES = [
    ("TALKS STALL", "POW exchange agreed", "talk"),
    ("KYIV STRUCK", "Five regions lose power", "bolt"),
    ("EGYPT FIRE", "31 dead, 21 wounded", "fire"),
    ("KIM’S NUKES", "Wider deployment urged", "atom"),
    ("HORMUZ MINES", "Two oil tankers hit", "ship"),
    ("NVIDIA WATCH", "S&P eyes downgrade", "chip"),
    ("ORDER BLOCKED", "Birthright order halted", "law"),
    ("NETANYAHU", "Judges urge case rethink", "law"),
    ("ANDY TAYLOR", "Dies at 65 from cancer", "music"),
    ("ARMY BLAST", "68 barrels destroyed", "blast"),
    ("PARADE DELAY", "Storm shifts it to Sat.", "calendar"),
    ("NIGERIA RAID", "$227M meth seized", "seizure"),
    ("MERCURY ORBIT", "BepiColombo arrives after eight years", "orbit"),
]

for i, (headline, summary, symbol) in enumerate(STORIES):
    row, col = divmod(i, 2)
    x = 24 + col * 500
    y = 383 + row * 87
    width = 976 if i == 12 else 476
    draw.line((x, y, x + width, y), fill=INK, width=1)
    icon(symbol, x, y + 14)
    label(x + 36, y + 9, headline, 46, True, max_width=width - 36)
    label(x, y + 54, summary, 34, max_width=width)

image.save(ROOT / "entry.png", optimize=True)
assert (ROOT / "entry.png").stat().st_size <= 1048576
print("Rendered entry.png: 1024 × 1024;", (ROOT / "entry.png").stat().st_size, "bytes")
