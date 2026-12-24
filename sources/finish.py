"""Finalize OpenType metadata, then derive web and desktop fonts."""

from fontTools.ttLib import TTFont, newTable
from fontTools.otlLib.builder import buildStatTable
from fontTools.varLib.instancer import instantiateVariableFont, OverlapMode
from pathlib import Path

path = Path("fonts/variable/RutheniumSans[wght].ttf")
font = TTFont(path, recalcTimestamp=False)
names = font["name"]
weights = {
    int(inst.coordinates["wght"]): names.getDebugName(inst.subfamilyNameID)
    for inst in font["fvar"].instances
}
values = [
    dict(name=n, value=w, **({"flags": 2, "linkedValue": 700} if w == 400 else {}))
    for w, n in weights.items()
]
buildStatTable(font, [dict(tag="wght", name="Weight", values=values)], elidedFallbackName=2, macNames=False)
font["gasp"] = newTable("gasp")
font["gasp"].version = 1
font["gasp"].gaspRange = {65535: 15}
font["meta"] = newTable("meta")
font["meta"].data = {"dlng": "Latn", "slng": "Latn"}
# Mark overlapping contours in the variable font. For static exports
# flatten the intersections before setting flags.
from fontTools.ttLib.removeOverlaps import skPathFromGlyph
from fontTools.ttLib.tables import _g_l_y_f as glyf
import pathops


def mark_intersections(font):
    glyphset = font.getGlyphSet()
    for name in font.getGlyphOrder():
        g = font["glyf"][name]
        if not g.numberOfContours:
            continue
        path = skPathFromGlyph(name, glyphset)
        simple = pathops.simplify(path, clockwise=True)
        overlaps = abs(path.area - simple.area) > 1
        if g.isComposite():
            g.components[0].flags &= ~glyf.OVERLAP_COMPOUND
            if overlaps:
                g.components[0].flags |= glyf.OVERLAP_COMPOUND
        else:
            g.flags[0] &= ~glyf.flagOverlapSimple
            if overlaps:
                g.flags[0] |= glyf.flagOverlapSimple


mark_intersections(font)
font.save(path)
for w, n in weights.items():
    f = instantiateVariableFont(font, {"wght": w}, overlap=OverlapMode.REMOVE, updateFontNames=True)
    f.recalcTimestamp = False
    mark_intersections(f)
    buildStatTable(
        f,
        [dict(tag="wght", name="Weight", values=[v for v in values if v["value"] == w])],
        elidedFallbackName=2,
        macNames=False,
    )
    f.save(f"fonts/ttf/rutheniumsans/RutheniumSans-{n}.ttf")
font.flavor = "woff2"
font.save("fonts/webfonts/RutheniumSans.woff2")
