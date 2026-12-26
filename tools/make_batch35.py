"""Settings of the batch 35 editions (2026-12-26): three more fonts of Lyons Type (a fat round hand, a school-note hand and a flared bold).

    python -P tools/make_batch35.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, sys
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
SRC = P / "sweep35"


def src(n, name, rfn, url, path, lic, glyphs, **kw):
    """n = name of the original, name = "Xxx MN", rfn = Reserved Font Name written in the licence or None, path in sweep35/, lic = sweep35/l/<lic>.txt"""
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


def low_y(x0, y0, x1, y1, add, join="round"):
    """The small letter ү: the font's own Y pressed into the box, then every stroke 2*add thicker, so it keeps the weight of the small letters."""
    def go(f):
        cm = f.getBestCmap(); s = S.union(S.GlyphSets(f).shape(cm[ord("Y")], {})); b = S.bounds(s)
        s = S.scale(s, (x1 - x0 - 2 * add) / (b[2] - b[0]), (y1 - y0 - 2 * add) / (b[3] - b[1]))
        s = S.grow(s, add, join); b = S.bounds(s); put(f, "mn.u", f["hmtx"][cm[ord("у")]][0], S.move(s, x0 - b[0], y0 - b[1])); return True
    return go


def forks(up, lo, stem="l"):
    """Ү ү of a hand whose Y is drawn like У: its own V (v) pressed into the upper part and the lower end of its own l as a straight stem.
    up, lo = (lowest point of the V, foot of the stem, how much thicker the pressed V gets, advance width, left edge, width of the V, how much more upright the stem stands)"""
    def go(f):
        cm, gs = f.getBestCmap(), S.GlyphSets(f)
        for name, v, (y0, foot, add, w, left, wide, lean) in (("mn.U", "V", up), ("mn.u", "v", lo)):
            s = S.union(gs.shape(cm[ord(v)], {})); b = S.bounds(s); s = S.move(s, 0, -b[3])
            s = S.grow(S.scale(s, wide, (b[3] - y0 - 2 * add) / (b[3] - b[1])), add, "round"); c = S.bounds(s); s = S.move(s, 0, b[3] - c[3]); H = b[3] - y0
            tip = S.bounds(S.both(s, S.box(-999, y0, 2999, y0 + H * .2)))
            k = S.tf(S.union(gs.shape(cm[ord(stem)], {})), 1, 0, -lean, 1); d = S.bounds(k); h = y0 + H * .3 - foot
            k = S.both(k, S.box(-999, d[1] - 9, 2999, d[1] + h)); top = S.bounds(S.both(k, S.box(-999, d[1] + h * .85, 2999, d[1] + h)))
            k = S.move(k, (tip[0] + tip[2]) / 2 - (top[0] + top[2]) / 2 + H * .04, foot - d[1]); s = S.union(s, k); put(f, name, w, S.move(s, left - S.bounds(s)[0], 0))
        return True
    return go


def tug(thick, length, angle, *centres):
    """The two bars of ₮ out of the font's own hyphen, with its own ends."""
    return {"uni20AE": parts("@Т", *[dash(x - length / 2, y - thick / 2, x + length / 2, y + thick / 2, angle) for x, y in centres])}


NEW, OWN = {"uni04AE": comp("mn.U"), "uni04AF": comp("mn.u")}, {"uni04AE": comp("@Y"), "uni04AF": comp("mn.u")}
LT, LTU, HAND = "https://lyonstype.neocities.org/fonts", "The original draws Y like У; Ү ү are made of its own V v and a straight stem.", {**V, **NEW}
FAMS = {
    "ltfuzz": src("LT Fuzz", "Nooluur MN", "LT Fuzz", LT, "src/LTFuzz-Regular.ttf", "ltfuzz", {**OWN, **tug(62, 350, 8, (240, 430), (240, 265))}, prep=low_y(6, -150, 416, 440, 8, "miter")),
    "ltgenericprint": src("LT Generic Print", "Khicheel MN", "LT Generic Print", LT, "src/LTGenericPrint.ttf", "ltgenericprint", {**OWN, **tug(62, 340, 10, (300, 405), (300, 262))}, prep=low_y(12, -290, 446, 480, 3)),
    "ltmuseum": src("LT Museum Bold", "Muzei MN", "LT Museum", LT, "src/LTMuseum-Bold.ttf", "ltmuseum", {**OWN, **tug(64, 430, 10, (310, 400), (310, 250))}, prep=low_y(7, -209, 536, 484, 8, "miter")),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=35, date="2026-12-26")
