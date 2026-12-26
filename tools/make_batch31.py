"""Settings of the batch 31 editions (2026-12-26): fonts of game makers and hobbyists, from the makers' own pages.

    python -P tools/make_batch31.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
import pathops
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from make_batch5 import U_FROM_V
from make_batch6 import fam
from make_batch7 import comp
from make_batch13 import owner, parts
from make_batch15 import P

V = {**U_FROM_V}
SRC = P / "sweep31"


def src(n, name, rfn, url, path, lic, glyphs, **kw):
    """n = name of the original, name = "Xxx MN", rfn = Reserved Font Name written in the licence or None, path in sweep31/, lic = sweep31/l/<lic>.txt"""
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


def grid(u, *letters):
    """Letters the original lacks or draws wrongly, on its own grid of u units: (character, advance, top, left in pixels, rows)."""
    def go(f):
        cm = f.getBestCmap()
        for ch, adv, top, left, rows in letters:
            on = {(x, r) for r, row in enumerate(rows.split()) for x, c in enumerate(row) if c == "#"}; p = pathops.Path(); q = p.getPen()
            for x, r in on:
                X, Y1 = [left + x, left + x + 1], [top - r, top - r - 1]
                a = [(round(X[i] * u), round(Y1[j] * u)) for i, j in ((0, 0), (1, 0), (1, 1), (0, 1))]; q.moveTo(a[0]); [q.lineTo(z) for z in a[1:]]; q.closePath()
            p.simplify(fix_winding=True, keep_starting_points=False); pen = TTGlyphPen(None); p.draw(pen); g = pen.glyph(); old = cm.get(ord(ch))
            if old: f["glyf"].glyphs[old] = g; g.recalcBounds(f["glyf"]); f["hmtx"].metrics[old] = (round(adv * u), g.xMin); continue
            n = "uni%04X" % ord(ch); new(f, n, round(adv * u), g)
            for c in f["cmap"].tables:
                if c.isUnicode(): c.cmap[ord(ch)] = n
        return True
    return go


def tug(thick, length, angle, *centres):
    """The two bars of ₮ out of the font's own hyphen, with its own ends."""
    return {"uni20AE": parts("@T", *[dash(x - length / 2, y - thick / 2, x + length / 2, y + thick / 2, angle) for x, y in centres])}


CC0 = "CC0 1.0: public domain, no conditions."
SGU = "https://spicygame.itch.io/fonts"
A, B, C = 2048 / 15, 2048 / 13, 2048 / 14      # the pixel sizes of SpicyGame's fonts
R = 2048 / 12


def sg(name, file, u, O, o, U, uu, prep=None, note=None, low="@у", **more):
    """A pixel font of the SG Font Collection; every letter = (top row, rows from the top)."""
    g = {k: px(b, u, top * u, 0, rows) for k, b, (top, rows) in (("uni04E8", "@О", O), ("uni04E9", "@о", o), ("uni04AE", "@Y", U), ("uni04AF", low, uu)) if rows}
    return src(name, name + " MN", None, SGU, f"src/sg/x/{file}.ttf", "sg", {**g, **more}, license_note=CC0, **({"prep": prep} if prep else {}), **({"note": note} if note else {}))


FAMS = {
    "royaltymono": sg("Royalty Mono", "RoyaltyMono", C, (0, ""), (0, ""), (6, "##.## #...# .#.#. ..#.. ..#.. .###."), (5, "##.## #...# .#.#. ..#.. ..#.. ..#.. .###."),
                      prep=grid(C, ("№", 12, 6, 1, "#..##.### ##..#.#.# #.#.#.#.# #..##.### #...#.... ##.##.###")),
                      note="The original squeezes № into five dots, where it cannot be read; it is redrawn on two cells."),
    "runemono": sg("Rune Mono", "RuneMono", R, (5, ".###. #...# ##### #...# .###."), (5, ".###. #...# ##### #...# .###."), (5, "#...# #...# ##### ..#.. ..#.."), (5, "#...# #...# ##### ..#.. ..#..")),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=31, date="2026-12-26")
