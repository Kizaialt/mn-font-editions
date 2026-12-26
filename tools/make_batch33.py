"""Settings of the batch 33 editions (2026-12-26): a serif after Warsaw stone tablets, plotter letters, comic lettering and a chancery hand, each from its maker's own repository.

    python -P tools/make_batch33.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
import signs as S
import pathops
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from make_batch5 import U_FROM_V
from make_batch6 import fam
from make_batch7 import comp
from make_batch13 import owner, parts
from make_batch15 import P

V = {**U_FROM_V}
SRC = P / "sweep33"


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


def low_y(x0, y0, x1, y1, add, join="round", then=None):
    """The small letter ү: the font's own Y pressed into the box, then every stroke 2*add thicker, so it keeps the weight of the small letters."""
    def go(f):
        if then: then(f)
        cm = f.getBestCmap(); s = S.GlyphSets(f).shape(cm[ord("Y")], {}); s = S.union(s); b = S.bounds(s)
        s = S.scale(s, (x1 - x0 - 2 * add) / (b[2] - b[0]), (y1 - y0 - 2 * add) / (b[3] - b[1]))
        s = S.grow(s, add, join); b = S.bounds(s); put(f, "mn.u", f["hmtx"][cm[ord("у")]][0], S.move(s, x0 - b[0], y0 - b[1])); return True
    return go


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


CC0, MIT = "CC0 1.0: public domain, no conditions.", "MIT License: free for any use, keep the licence text."
HUB, U = "https://github.com/", {**V, "uni04AE": comp("@Y"), "uni04AF": comp("mn.u")}


def dots(f):
    """AVHershey has no Ё ё: Е е with the font's own dieresis, put 73 units above the letter as on its small letters."""
    cm, gs = f.getBestCmap(), S.GlyphSets(f); d = S.union(gs.shape(cm[0xA8], {}))
    for ch, base, x, y in (("Ё", "Е", 116, 181), ("ё", "е", 102, 0)):
        n, b = "uni%04X" % ord(ch), cm[ord(base)]; put(f, n, f["hmtx"][b][0], S.union(gs.shape(b, {}), S.move(d, x, y)))
        for t in f["cmap"].tables:
            if t.isUnicode(): t.cmap[ord(ch)] = n
    return True


FAMS = {
    "nocturne": src("Nocturne Serif", "Nocturne Serif MN", None, HUB + "warszawskie-kroje/nocturne", "src/kroje/nocturne.otf", "nocturne", {**U, **tug(95, 400, 8, (340, 350), (340, 210))},
                    prep=low_y(0, -240, 570, 480, 5, "miter", owner("Copyright (c) 2016 Mateusz Machalski, Stowarzyszenie Kulturotworcze Miastodwa")), note="Warsaw Types: the OFL is stated in the README of the maker's repository."),
    "hershey": src("AVHershey Complex", "AVHershey Complex MN", None, HUB + "scruss/AVHershey-OTF", "src/hershey/AVHersheyComplexMedium.otf", "hershey", {**U, "uni04E8": parts("@О", box(90, 262, 480, 338)), "uni04E9": parts("@о", box(95, 173, 425, 247)), **tug(72, 330, 15, (245, 330), (245, 195))},
                   prep=low_y(-3, -181, 467, 419, 5, "round", dots), license_note=CC0, note="The original has no Ё ё: they are its Е е with its own two dots."),
    "gobocaps": src("Gobo Caps", "Zuragt Nom MN", "Gobo Caps", HUB + "ttmakin/gobo-caps", "src/gobo/GoboCaps-Regular.otf", "gobo", {**U, "uni04E8": parts("@О", dash(82, 212, 572, 306)), "uni04E9": parts("@о", dash(50, 203, 485, 287)), **tug(100, 330, 0, (267, 330), (267, 180))}, prep=low_y(8, -125, 399, 496, 4)),
    "phichancery": src("Phi Chancery", "Phi Chancery MN", None, HUB + "AmII609/golden-cyrillic", "src/phi/PhiChancery-Regular.ttf", "phi", {**U, **tug(32, 260, 12, (312, 350), (294, 250))},
                       prep=low_y(48, -232, 368, 350, 4.5, "miter", owner("Copyright (c) 2026 AmII609 (Golden Ratio Calligraphy Lab)")), license_note=MIT),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=33, date="2026-12-26")
