"""Exercise the actual exported fonts with HarfBuzz and OTS."""

import io, unicodedata
from pathlib import Path
from fontTools.ttLib import TTFont
from gflanguages import LoadLanguages
from glyphsets import unicodes_per_glyphset
import ots
import uharfbuzz as hb

core = set(unicodes_per_glyphset("GF_Latin_Core"))
ast = "Ḥablar guaḥe Ḷḷarín ḷḷobu 1.ᵘ 1.ᵃ 1.ᵒˢ 1.ᵉˢ 1.ᵉʳ"
exemplars = LoadLanguages()["ast_Latn"].exemplar_chars
ast_chars = set(ast)
for field in ("base", "auxiliary", "marks", "numerals", "punctuation", "index"):
    ast_chars.update(getattr(exemplars, field))
ast_codes = set(map(ord, ast_chars))
tr = "Iİıi Çığlık, şüphe, öğüt. İSTANBUL, IĞDIR, ŞİŞLİ. ₺12,45"
paths = sorted(Path("fonts").rglob("*.ttf")) + sorted(Path("fonts").rglob("*.woff2"))
assert len(paths) == 7
for path in paths:
    ots.sanitize(str(path), check=True, capture_output=True)
    tt = TTFont(path)
    cmap = tt.getBestCmap()
    assert core <= cmap.keys(), core - cmap.keys()
    assert ast_codes <= cmap.keys(), ast_codes - cmap.keys()
    assert tt["hmtx"][cmap[0x0323]][0] == 0
    # Equivalent ordinal and modifier forms must stay in sync.
    for ordinal, modifier in (("ª", "ᵃ"), ("º", "ᵒ")):
        left, right = (cmap[ord(c)] for c in (ordinal, modifier))
        assert tt["hmtx"][left] == tt["hmtx"][right]
        glyf = tt["glyf"]
        assert glyf[left].getCoordinates(glyf) == glyf[right].getCoordinates(glyf)
    assert tt["name"].getDebugName(0) == Path("OFL.txt").read_text().splitlines()[0]
    assert tt["OS/2"].fsType == 0 and tt["OS/2"].fsSelection & 128
    assert (tt["hhea"].ascent, tt["hhea"].descent) == (980, -260)
    for cp, name in cmap.items():
        if not chr(cp).isspace():
            assert tt["glyf"][name].numberOfContours, hex(cp)
    tt.flavor = None
    raw = io.BytesIO()
    tt.save(raw)
    f = hb.Font(hb.Face(raw.getvalue()))

    def shape(txt, lang="tr", **options):
        b = hb.Buffer()
        b.add_str(txt)
        b.guess_segment_properties()
        b.language = lang
        hb.shape(f, b, options)
        assert all(i.codepoint for i in b.glyph_infos), txt
        return [
            (tt.getGlyphName(i.codepoint), p.x_advance, p.x_offset, p.y_offset)
            for i, p in zip(b.glyph_infos, b.glyph_positions)
        ]

    positions = [tt["OS/2"].usWeightClass]
    if "fvar" in tt:
        assert [i.coordinates["wght"] for i in tt["fvar"].instances] == [
            300,
            400,
            500,
            600,
            700,
        ]
        positions = list(range(300, 701, 25))
    for v in positions:
        if "fvar" in tt:
            f.set_variations({"wght": v})
        assert shape(ast, "ast") == shape(unicodedata.normalize("NFD", ast), "ast")
        for c, base in zip("ḤḥḶḷ", "HhLl"):
            assert shape(c, "ast")[0][1] == shape(base, "ast")[0][1]
        assert shape("ḶV", "ast")[0][1] == shape("LV", "ast")[0][1]
        # B has no precomposed form with dot below. Exercise GPOS directly.
        attached = shape("B\u0323", "ast")
        assert len(attached) == 2 and attached[1][1] == 0
        assert abs(attached[0][1] / 2 + attached[1][2]) <= 1
        assert shape(tr) == shape(unicodedata.normalize("NFD", tr))
        assert len(set(g[0] for g in shape("Iİıi"))) == 4
        assert shape("i")[0][0] == "idotaccent"
        assert shape("i", "en")[0][0] == "i"
        assert shape("j\u0303")[0][0] == "uni0237"
        assert shape("l·l", "ca")[1][0] == "periodcentered.loclCAT"
        assert shape("0", zero=True)[0][0] == "zero.slash"
        assert shape("0", tnum=True, zero=True)[0][0] == "zero.tfslash"
        assert len(set(g[1] for g in shape("0123456789", tnum=True))) == 1
        assert len(set(g[1] for g in shape("0123456789"))) > 1
        assert shape("AV")[0][1] < shape("AV", kern=False)[0][1]
    print(
        path.name,
        len(cmap),
        "characters,",
        len(tt.getGlyphOrder()),
        "glyphs,",
        len(positions),
        "weights OK",
    )
print("GF Latin Core", len(core), "of", len(core))
print("Asturian exemplars and issue #1 samples", len(ast_codes), "of", len(ast_codes))
