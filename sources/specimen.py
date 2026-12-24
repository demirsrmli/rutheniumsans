"""Typeset the GitHub specimen using the current local variable TTF."""

from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

path = Path("fonts/variable/RutheniumSans[wght].ttf")
paper = "#F4F4EB"
dark = "#122B25"
ink = "#132D27"
lime = "#DDFA74"
grey = "#63736C"
im = Image.new("RGB", (1800, 1120), paper)
d = ImageDraw.Draw(im)


def txt(x, y, line, size, w=400, color=ink, align="l", width=None):
    f = ImageFont.truetype(str(path), size)
    f.set_variation_by_axes([w])
    if width and f.getlength(line) > width:
        return txt(x, y, line, size - 1, w, color, align, width)
    d.text((x, y), line, color, f, anchor=align + "s", language="tr")


def rule(x, y, r, b, color):
    d.rectangle((x, y, r, b), fill=color)


rule(0, 0, 1799, 592, dark)
txt(72, 84, "Ru", 50, 650, lime)
txt(147, 58, "44", 21, 600, lime)
txt(240, 82, "VARIABLE TYPEFACE", 27, 520, paper)
txt(1726, 82, "300 — 700", 30, 450, paper, "r")
rule(74, 127, 1726, 128, "#637970")
txt(57, 385, "Ruthenium Sans", 245, 550, lime, width=1684)
txt(77, 527, "İstanbul   /   41° N   29° E", 44, 390, paper)
txt(1725, 527, "Çç  Ğğ  Iı  İi  Öö  Şş  Üü", 44, 390, paper, "r")
rule(889, 658, 890, 1052, "#B3BEB0")
txt(72, 691, "WEIGHT", 24, 600, grey)
txt(299, 691, "STYLE", 24, 600, grey)
for i, (w, style) in enumerate(
    [
        (300, "Light"),
        (400, "Regular"),
        (500, "Medium"),
        (600, "SemiBold"),
        (700, "Bold"),
    ]
):
    y = 776 + i * 69
    txt(73, y, str(w), 51, w)
    txt(295, y, style, 60, w)
txt(956, 691, "TEXT   /   REGULAR", 24, 600, grey)
txt(951, 794, "Boğaz’da sabah.", 84, 400, width=770)
txt(954, 873, "İlk vapur kıyıya yaklaşırken", 53, 400, width=763)
txt(954, 940, "şehrin ışıkları sönüyor.", 53, 400, width=763)
rule(958, 981, 1726, 982, "#B3BEB0")
txt(954, 1054, "0123456789", 48, 480)
txt(1726, 1054, "₺    €    $    @    &", 48, 480, ink, "r")
im.save("documentation/specimen.png", optimize=True)
