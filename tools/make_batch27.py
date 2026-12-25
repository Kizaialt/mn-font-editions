"""Settings of the batch 27 editions (2026-12-25): display fonts and hands from the makers' own pages (Dimka Fonts, Pixelbuddha, Frigg Digital, Ek Type, Cadson Demak).

    python -P tools/make_batch27.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
import signs as S
from fontTools.pens.ttGlyphPen import TTGlyphPen
from make_batch5 import U_FROM_V
from make_batch6 import fam
from make_batch7 import comp
from make_batch13 import owner, parts
from make_batch15 import P

V = {**U_FROM_V}
SRC = P / "sweep27"


def src(n, name, rfn, url, path, lic, glyphs, **kw):
    """n = name of the original, name = "Xxx MN", rfn = Reserved Font Name written in the licence or None, path in sweep27/, lic = sweep27/l/<lic>.txt"""
    return fam(n, name, rfn, (url, SRC / path, SRC / "l" / (lic + ".txt")), glyphs, regular=True, **kw)


def box(x0, y0, x1, y1):
    return {"poly": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]}


def dash(x0, y0, x1, y1, r=0, g="@-"):
    return {"glyph": g, "fit": [x0, y0, x1, y1], **({"rotate": r} if r else {})}


def px(base, unit, top, left, rows):
    """A letter drawn on the font's own pixel grid."""
    return {"method": "pixel_map", "base": base, "px": unit, "top": top, "left": left, "rows": rows.split()}


Y = {**V, "uni04AE": comp("@Y")}


def new(f, name, w, glyph):
    """One more, unencoded glyph; the recipes below take it over."""
    order = f.getGlyphOrder() + [name]; f.setGlyphOrder(order); f["glyf"].glyphOrder = order; f["glyf"].glyphs[name] = glyph
    glyph.recalcBounds(f["glyf"]); f["hmtx"].metrics[name] = (w, glyph.xMin); f["maxp"].numGlyphs = len(order)


def put(f, name, w, shape):
    """shape = contours of (x, y, on-curve) points"""
    pen = TTGlyphPen(None)
    for ct in shape:
        i = next(k for k, p in enumerate(ct) if p[2]); ct = ct[i:] + ct[:i]; pen.moveTo(ct[0][:2]); off = []
        for x, y, on in ct[1:] + ct[:1]:
            if not on: off.append((x, y))
            elif off: pen.qCurveTo(*off, (x, y)); off = []
            else: pen.lineTo((x, y))
        pen.closePath()
    g = pen.glyph(); g.recalcBounds(f["glyf"]); g.coordinates.toInt(); new(f, name, w, g)


def bare(f):
    """Slimamif's GSUB table is empty (no lookup list at all): it goes, nothing is lost."""
    assert f["GSUB"].table.LookupList is None; del f["GSUB"]


def low_y(x0, y0, x1, y1, add, join="round", then=None):
    """The small letter ү: the font's own Y pressed into the box, then every stroke 2*add thicker, so it keeps the weight of the small letters."""
    def go(f):
        if then: then(f)
        cm = f.getBestCmap(); s = S.GlyphSets(f).shape(cm[ord("Y")], {}); s = S.union(s); b = S.bounds(s)
        s = S.scale(s, (x1 - x0 - 2 * add) / (b[2] - b[0]), (y1 - y0 - 2 * add) / (b[3] - b[1]))
        s = S.grow(s, add, join); b = S.bounds(s); put(f, "mn.u", f["hmtx"][cm[ord("у")]][0], S.move(s, x0 - b[0], y0 - b[1])); return True
    return go


# Blocky lies on a grid of 11 x 11 squares; its outer corners are rounded by half a square, its slits and holes are sharp
FULL, SOLID = "########### " * 11, "########### "
BLOCKY = {      # name: (code or 0, [(rows, radius), ...], rows of the holes)
    "mn.O": (0, [(FULL, 93)], "........... " * 4 + "...#####... ........... ...#####..."),
    "mn.U": (0, [("#####.##### " * 3 + SOLID * 3 + "...#####... " * 5, 93)], ""),
    "mn.tug": (0, [(SOLID * 3 + "...#####... " * 8, 93), ("........... " * 5 + "...######## ########... ........... ...######## ########...", 54)], ""),
    "uni2116": (0x2116, [("######.####.##### " * 3 + "###########.##### ###########.##### ########### ###########.##### ###########.##### ####.###### ####.###### ####.######", 93)],
                "................. " + "..............#.. " * 3),
    "guillemotleft": (0xAB, [(".......... " * 3 + "..###..### .###..###. ###..###.. .###..###. ..###..###", 54)], ""),
    "guillemotright": (0xBB, [(".......... " * 3 + "###..###.. .###..###. ..###..### .###..###. ###..###..", 54)], "")}


def squares(rows):
    u, out = 2048 / 11, []
    for r, row in enumerate(rows.split()):
        for m in re.finditer("#+", row):
            x0, x1, y1 = m.start() * u, m.end() * u, 2048 - r * u; y0 = max(0, y1 - u - 1); out.append([[(x0, y0, True), (x0, y1, True), (x1, y1, True), (x1, y0, True)]])
    return S.union(*out)


def blocky(f):
    owner("Copyright Nomaria 2025")(f); f["post"].formatType, f["post"].extraNames, f["post"].mapping = 2.0, [], {}      # its glyphs have no names
    for name, (code, layers, holes) in BLOCKY.items():
        s = S.union(*[S.grow(S.grow(squares(rows), -r + .5), r - .5, "round") for rows, r in layers]); s = S.cut(s, squares(holes)) if holes else s
        put(f, name, round(max(len(q) for q in layers[0][0].split()) * 2048 / 11) + 186, s)
        for t in f["cmap"].tables:
            if code and t.isUnicode(): t.cmap[code] = name
    return True


def tug(thick, length, angle, *centres):
    """The two bars of ₮ out of the font's own hyphen, with its own ends."""
    return {"uni20AE": parts("@Т", *[dash(x - length / 2, y - thick / 2, x + length / 2, y + thick / 2, angle) for x, y in centres])}


DK, U = "https://dimka.com/fonts/", {"uni04AE": comp("@Y"), "uni04AF": comp("mn.u")}
IGN = "Built from Denis Ignatov's Cyrillic version of the font (https://mutno.me/fonts)."
BL = {"uni04E8": comp("mn.O"), "uni04E9": comp("mn.O"), "uni04AE": comp("mn.U"), "uni04AF": comp("mn.U"), "uni20AE": comp("mn.tug")}
FAMS = {
    "slimamif": src("Slimamif Bold", "Khialgana MN", "Slimamif", DK + "slimamif/", "src/SlimamifBold.otf", "slimamif", {**U, **tug(66, 250, 16, (143, 375), (143, 225))},
                    redo="Үү", prep=low_y(14, -262, 360, 520, 8, then=bare), note="Made from Slimamif Bold. The original draws Ү ү like У у; the edition gives them their own shape."),
    "ditulum": src("DiTulum", "DiTulum MN", None, DK + "ditulum/", "src/DiTulum3.otf", "ditulum", {**U}, prep=low_y(0, -235, 520, 525, 14, then=owner("Copyright (c) Dmitri Zdorov / Dimka Fonts (https://dimka.com/fonts)"))),
    "blocky": src("Blocky", "Blocky MN", None, "https://pixelbuddha.net/fonts/8393-blocky-font", "src/Blocky.ttf", "blocky", BL, prep=blocky, note="The original has no № « »: they are drawn on its grid."),
    "friggcafe": src("Frigg Café", "Tsainii Gazar MN", "Frigg Café", "https://friggcafe.com", "src/FriggCafe-Regular.ttf", "friggcafe", {**U, **tug(38, 320, 14, (307, 365), (307, 250))}, prep=low_y(8, -216, 476, 442, 4, "miter")),
    "baloo": src("Baloo", "Baloo MN", None, "https://github.com/EkType/Baloo", "src/baloo-cyrillic.ttf", "baloo", {**U, **tug(84, 430, 14, (274, 335), (274, 180))}, prep=low_y(16, -178, 531, 498, 5), note=IGN, glyph_opts={"uni20AE": {"kern_like": None}}),
    "itim": src("Itim", "Itim MN", None, "https://github.com/google/fonts/tree/main/ofl/itim", "src/itim-cyrillic.otf", "itim", {**U, **tug(80, 360, 14, (278, 350), (278, 200))}, prep=low_y(20, -208, 466, 432, 7.5), note=IGN, glyph_opts={u: {"kern_lookalike": None} for u in ("uni04AE", "uni04AF")}),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=27, date="2026-12-25")
