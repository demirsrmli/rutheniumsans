"""Generate the editable UFO masters and designspace from the drawings."""

from pathlib import Path
from fontTools import agl
from fontTools.designspaceLib import DesignSpaceDocument
from fontTools.pens.transformPen import TransformPen
from fontTools.misc.transform import Transform
from ufoLib2 import Font
from ufoLib2.objects import Anchor
from draw import design
import unicodedata as ud
import glyphsets, os, zipfile, io

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
family = "Ruthenium Sans"
url = "https://github.com/demirsrmli/rutheniumsans"
styles = {300: "Light", 400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold"}


def name(c):
    if len(c) > 1:
        return agl.UV2AGL[ord(c[0])] + ".tf" if c.endswith(".tf") else c
    return agl.UV2AGL.get(ord(c), f"uni{ord(c):04X}")


def feature(G, base):
    lines = [
        "languagesystem DFLT dflt;",
        "languagesystem latn dflt;",
        "languagesystem latn TRK;",
        "languagesystem latn AZE;",
        "languagesystem latn CAT;",
        "feature locl { script latn; language TRK; sub i by idotaccent; language AZE; sub i by idotaccent;",
        "language CAT; sub l periodcentered' l by periodcentered.loclCAT; sub L periodcentered' L by periodcentered.loclCAT.case; } locl;",
        "feature tnum { sub [zero one two three four five six seven eight nine] by [zero.tf one.tf two.tf three.tf four.tf five.tf six.tf seven.tf eight.tf nine.tf]; } tnum;",
    ]
    above = " ".join(name(chr(u)) for u in range(768, 781) if chr(u) in G)
    lines += [
        "@AboveMarks = [" + above + "];",
        "feature ccmp {",
        "sub i' @AboveMarks by dotlessi;",
        "sub j' @AboveMarks by uni0237;",
        "sub iogonek' @AboveMarks by iogonek.dotless;",
        "} ccmp;",
        "feature kern {",
    ]
    pairs = {}

    def pair(a, b, n):
        for l in a:
            for r in b:
                pairs[l, r] = n

    pair("A", "VWY", -70)
    pair("A", "T", -62)
    pair("A", "CGOQU", -21)
    pair("A", "vwy", -32)
    pair("A", "ft", -16)
    pair("A", "’”", -71)
    pair("VYW", "A", -68)
    pair("VW", "acegoq", -42)
    pair("VYW", "u", -25)
    pair("VYW", "CGOQ", -26)
    pair("VYW", ".,", -77)
    pair("Y", "acegoq", -69)
    pair("Y", "nusmpr", -45)
    pair("Y", "vwy", -27)
    pair("Y", "-", -49)
    pair("T", "A", -61)
    pair("T", "acegoq", -70)
    pair("T", "rumsnpvwxyz", -48)
    pair("T", ".,-", -66)
    pair("T", "CGOQ", -22)
    pair("P", "A", -48)
    pair("P", ".,", -81)
    pair("P", "aeo", -23)
    pair("F", "A", -41)
    pair("F", "acego", -24)
    pair("F", ".,", -54)
    pair("L", "VWYT", -74)
    pair("L", "vwy", -43)
    pair("L", "CGOQ", -26)
    pair("KX", "CGOQ", -29)
    pair("K", "eo", -22)
    pair("K", "vwy", -27)
    pair("DO", "AVWXY", -23)
    pair("O", "T", -22)
    pair("B", "Y", -21)
    pair("vwy", "aoec", -10)
    pair("vwy", ".,", -45)
    pair("r", "acegoq", -12)
    pair("r", ".,", -46)
    pair("fk", "oe", -13)
    pair("oecb", "vxy", -9)
    pair("‘“", "A", -63)
    pair(".,", "”’", -63)
    pair(".,", "VYW", -66)
    pair(".,", "vwy", -30)
    for (l, r), val in pairs.items():

        def group(b, second):
            return (
                "["
                + " ".join(
                    name(k)
                    for k in G
                    if base.get(k, k) == b
                    and not (second and k != b and b.islower() and l in "FVYWT" and k not in "çş")
                )
                + "]"
            )

        lines.append(f"pos {group(l,False)} {group(r,True)} {val};")
    lines.append("} kern;")
    lines.append("feature zero { sub zero by zero.slash; sub zero.tf by zero.tfslash; } zero;")
    return "\n".join(lines) + "\n"


def build_master(weight, stem):
    d = stem - 82
    G = design(stem)
    f = Font()
    i = f.info
    i.familyName = family
    i.styleName = styles[weight]
    i.unitsPerEm = 1000
    i.versionMajor = 1
    i.versionMinor = 1
    i.ascender = 745
    i.descender = -219
    i.capHeight = 710
    i.xHeight = 530
    i.openTypeHheaAscender = i.openTypeOS2TypoAscender = 980
    i.openTypeHheaDescender = i.openTypeOS2TypoDescender = -260
    i.openTypeHheaLineGap = i.openTypeOS2TypoLineGap = 0
    i.openTypeOS2WinAscent = 1030
    i.openTypeOS2WinDescent = 290
    i.openTypeOS2Selection = [7, 8]
    i.openTypeOS2Type = []
    i.openTypeOS2WeightClass = weight
    i.openTypeOS2VendorID = "RUTH"
    i.openTypeHeadCreated = "2026/12/24 00:00:00"
    i.copyright = (ROOT.parent / "OFL.txt").read_text().splitlines()[0]
    i.openTypeNameDesigner = "Demir Sürmeli"
    i.openTypeNameDesignerURL = "https://github.com/demirsrmli"
    i.openTypeNameManufacturer = "The Ruthenium Sans Project Authors"
    i.openTypeNameManufacturerURL = url
    i.openTypeNameLicense = "This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org"
    i.openTypeNameLicenseURL = "https://openfontlicense.org"
    i.postscriptUnderlineThickness = 72
    i.postscriptUnderlinePosition = -106
    i.postscriptFontName = "RutheniumSans-" + styles[weight]
    scale = 1 + d * 0.00095
    base = {}
    marks = {}

    def anchors(g, c, w):
        top = 170 if c.isupper() or c in "bdfhklłþı" and c != "ı" else 0
        mid = {"l": 70 + stem / 2, "L": 155 + d * 0.4, "ȷ": 75 + stem / 2, "f": 216, "r": 162}.get(c, w / 2)
        og = {
            "A": w - 117 - d * 0.7,
            "a": w - 137 - d * 0.56,
            "E": w - 107,
            "i": w / 2 - 34,
            "I": w / 2 - 22,
            "u": w - 124 - d * 0.19,
        }.get(c, w / 2 + 23)
        for slot, x, y in [("top", mid, top), ("bottom", w / 2, 0), ("ogonek", og, 0)]:
            g.appendAnchor(Anchor(round(x * scale), y, name=slot))

    for c, (w, parts) in G.items():
        g = f.newGlyph(name(c))
        if len(c) == 1:
            g.unicodes = [ord(c)]
        g.width = round(w * scale)
        for contour in parts:
            contour.replay(TransformPen(g.getPen(), Transform().scale(scale, 1)))
        if len(c) == 1 and ud.category(c).startswith("L") or c in ["idotaccent", "◌"]:
            anchors(g, c, w)
        if len(c) == 1 and ud.combining(c):
            slot = "ogonek" if c == "̨" else "bottom" if c in "\u0323\u0326\u0327" else "top"
            marks[c] = slot
            g.appendAnchor(Anchor(0, 0, name="_" + slot))
            g.appendAnchor(Anchor(0, 182 if slot == "top" else -206, name=slot))
    for cp in sorted(
        set(glyphsets.unicodes_per_glyphset("GF_Latin_Core"))
        | set(range(0xC0, 0x180))
        | {
            0x1E6,
            0x1E7,
            0x1E8,
            0x1E9,
            0x1EE,
            0x1EF,
            0x21E,
            0x21F,
            0x1E24,  # H and h with dot below
            0x1E25,
            0x1E36,  # L and l with dot below
            0x1E37,
            0x1EBC,
            0x1EBD,
            0x1FE,
            0x1FF,
            0x1CD,
            0x1CE,
            0x1CF,
            0x1D0,
            0x1D1,
            0x1D2,
            0x1D3,
            0x1D4,
        }
    ):
        c = chr(cp)
        if c in G:
            continue
        parts = ud.normalize("NFD", c)
        if len(parts) != 2 or parts[0] not in G or parts[1] not in marks:
            continue
        b, m = parts
        base[c] = b
        if b == "i" and marks[m] == "top":
            b = "ı"
        g = f.newGlyph(name(c))
        g.unicodes = [cp]
        g.width = f[name(b)].width
        pen = g.getPen()
        pen.addComponent(name(b), Transform())
        a = next(a for a in f[name(b)].anchors if a.name == marks[m])
        x, y, sy = a.x, a.y, 1
        mn = name(m)
        if c in "ďľťĽ":
            mn = "caroncomb.alt"
            x = round(({"ď": 624, "ľ": 231 + d, "ť": 403 + d * 0.45, "Ľ": 335 + d}[c]) * scale)
            g.width = max(g.width, x + 101)
        elif c == "ģ":
            y = 0
            mn = "commaabove.alt"
        elif c in "ĢĶķĻļŅņŖŗ":
            mn = name("̦")
            if c in "ŗļ":
                x = round((70 + stem / 2) * scale)
        elif c in "ÇçŞşŢţ":
            x -= round(9 * scale)
        pen.addComponent(mn, Transform(1, 0, 0, sy, x, y))
        for old in f[name(b)].anchors:
            lift = 180 if old.name == "top" and marks[m] == "top" else 0
            g.appendAnchor(Anchor(old.x, old.y + lift, name=old.name))
        G[c] = (g.width, [])
    g = f.newGlyph("iogonek.dotless")
    g.width = f[name("ı")].width
    pen = g.getPen()
    pen.addComponent(name("ı"), Transform())
    pen.addComponent(name("̨"), Transform().translate(round(g.width / 2 - 34), 0))
    anchors(g, "ı", G["ı"][0])
    f.features.text = feature(G, base)
    # Keep the condensed caron and comma-above available in the source.

    f.glyphOrder = [".notdef"] + [name(c) for c in G if c != ".notdef"] + ["iogonek.dotless"]
    # Preserve every glyph ID from 1.000.
    additions = [name(c) for c in "ḤḥḶḷᵃᵉᵒʳˢᵘ\u0323"]
    f.glyphOrder = [n for n in f.glyphOrder if n not in additions] + additions
    path = ROOT / (i.postscriptFontName + ".ufoz")
    f.save(path, structure="zip", overwrite=True)
    # Stable zip ordering, timestamps and Unix permissions.
    data = io.BytesIO(path.read_bytes())
    with zipfile.ZipFile(data) as z, zipfile.ZipFile(path, "w") as out:
        for n in sorted(z.namelist()):
            out.writestr(zipfile.ZipInfo(n), z.read(n), compress_type=zipfile.ZIP_DEFLATED)
    return path


doc = DesignSpaceDocument()
doc.addAxisDescriptor(name="Weight", tag="wght", minimum=300, maximum=700, default=400)
for weight, stem in [(300, 57), (400, 82), (700, 135)]:
    path = build_master(weight, stem)
    doc.addSourceDescriptor(
        path=str(path),
        name=family + " " + styles[weight],
        familyName=family,
        styleName=styles[weight],
        location={"Weight": weight},
        copyInfo=weight == 400,
        copyFeatures=weight == 400,
    )
for weight, style in styles.items():
    doc.addInstanceDescriptor(
        name=family + " " + style,
        familyName=family,
        styleName=style,
        location={"Weight": weight},
        postScriptFontName="RutheniumSans-" + style,
    )
doc.write(ROOT / "RutheniumSans.designspace")
