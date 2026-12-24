"""Typeset the English specimens directly from the release's weight axis."""
from pathlib import Path
from shutil import copyfile
from html.parser import HTMLParser

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONT = ROOT / "fonts/variable/RutheniumSans[wght].ttf"
DOC = ROOT / "documentation"
ARTICLE = DOC / "article"
SOCIAL = DOC / "social-assets"
INK = "#141414"
ACCENT = "#DF3A16"
GRAY = "#56595C"
RULE = "#C9CBCD"


class Sheet:
    def __init__(self, width=1600, height=900):
        self.canvas = Image.new("RGB", (width, height), "white")
        self.pen = ImageDraw.Draw(self.canvas)
        self.width = width

    def line(self, y, left=68, right=None):
        self.pen.line((left, y, right or self.width - 68, y), RULE, 2)

    def set(self, x, y, text, size, weight=400, color=INK, align="l",
            width=None, features=()):
        while size > 0:
            font = ImageFont.truetype(str(FONT), size)
            font.set_variation_by_axes([weight])
            params = dict(font=font, anchor=align + "s", language="en", features=list(features))
            bounds = self.pen.textbbox((x, y), text, **params)
            if width is None or bounds[2] - bounds[0] <= width:
                break
            size -= 1
        l, t, r, b = bounds
        assert l >= 0 and t >= 0 and r < self.width and b < self.canvas.height, (text, bounds)
        self.pen.text((x, y), text, fill=color, **params)

    def heading(self, label, right):
        self.set(65, 74, "Ru", 50, 650, ACCENT)
        self.set(131, 50, "44", 21, 640, ACCENT)
        self.set(198, 72, label, 30, 520)
        self.set(self.width - 68, 72, right, 30, 460, GRAY, "r")
        self.line(112)

    def export(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.canvas.save(path, optimize=True, dpi=(72, 72))
        assert path.stat().st_size < 800_000


def cover():
    a = Sheet()
    a.heading("Variable sans serif", "Demir Sürmeli")
    a.set(53, 334, "Ruthenium Sans", 227, 540, width=1490)
    a.line(407)
    a.set(53, 695, "Rg", 358, 530, ACCENT)
    for i, (weight, style) in enumerate(zip(range(300, 701, 100),
                                            ["Light", "Regular", "Medium", "SemiBold", "Bold"])):
        y = 495 + i * 65
        a.set(649, y, str(weight), 32, 450, GRAY, features=("tnum",))
        a.set(776, y, style, 55, weight)
        a.set(1530, y, "Aa 01 &", 55, weight, INK, "r")
    a.line(803)
    a.set(68, 865, "ABCDEFGHIJKLMNOPQRSTUVWXYZ", 35, 480)
    a.set(775, 865, "abcdefghijklmnopqrstuvwxyz", 35, 430)
    a.set(1530, 865, "0123456789", 35, 480, INK, "r")
    a.export(ARTICLE / "ruthenium-sans.png")
    copyfile(ARTICLE / "ruthenium-sans.png", DOC / "specimen.png")


def timetable():
    a = Sheet()
    a.heading("Ruthenium Sans", "Tabular figures")
    a.set(56, 294, "Ferry departures", 150, 570)
    a.set(1530, 289, "→", 179, 410, ACCENT, "r")
    for x, word in zip((66, 465, 1088, 1391), ("Time", "Destination", "Pier", "Gate")):
        a.set(x, 398, word, 34, 465, GRAY)
    for i, row in enumerate([("07:04", "Kadıköy", "03", "A"),
                             ("08:11", "Üsküdar", "01", "C"),
                             ("09:28", "Beşiktaş", "04", "B")]):
        a.line(427 + i * 135)
        for col, (x, value) in enumerate(zip((63, 461, 1084, 1389), row)):
            a.set(x, 526 + i * 135, value, 83, 520 if col == 0 else 400,
                  ACCENT if col == 0 else INK, features=("tnum",))
    a.line(832)
    a.export(ARTICLE / "figures.png")


def letters():
    a = Sheet()
    a.heading("Ruthenium Sans", "Letterforms")
    for i, (letter, label) in enumerate(zip("Iıil1", ["Capital I", "Dotless i",
                                                       "Lowercase i", "Lowercase L", "One"])):
        x = 212 + i * 294
        a.set(x, 535, letter, 430, 465, ACCENT if i in (1, 2) else INK, "m")
        a.set(x, 633, label, 32, 460, GRAY, "m")
    a.line(686)
    a.set(800, 818, "Illusion   Illinois   Istanbul   İzmir   Iğdır", 81, 420, INK, "m", 1440)
    a.export(ARTICLE / "letterforms.png")


def square():
    a = Sheet(1080, 1080)
    a.heading("Ruthenium Sans", "300 – 700")
    a.set(40, 464, "Ru", 390, 660, ACCENT)
    a.set(556, 275, "44", 127, 580, ACCENT)
    a.line(560)
    a.set(60, 697, "From light", 123, 300)
    a.set(60, 833, "to bold.", 123, 700)
    a.line(926)
    a.set(68, 1011, "Variable typeface", 36, 480)
    a.set(1012, 1011, "Demir Sürmeli", 36, 480, INK, "r")
    a.export(SOCIAL / "ruthenium-square.png")


class CheckArticle(HTMLParser):
    """Keep image references and dimensions compatible with the catalog."""

    def handle_starttag(self, tag, attrs):
        if tag != "img":
            return
        fields = dict(attrs)
        assert fields.get("alt")
        path = ARTICLE / fields["src"]
        with Image.open(path) as sheet:
            assert sheet.width <= 2048 and sheet.height <= 1024
            assert sheet.getpixel((0, 0)) == (255, 255, 255)
            assert all(round(d) == 72 for d in sheet.info["dpi"])
            sheet.load()


if __name__ == "__main__":
    cover()
    timetable()
    letters()
    square()
    CheckArticle().feed((ARTICLE / "ARTICLE.en_us.html").read_text(encoding="utf-8"))
