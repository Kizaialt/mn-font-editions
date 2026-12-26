"""Settings of the batch 34 editions (2026-12-26): three fonts from FontStruct's own OFL repository.

    python -P tools/make_batch34.py [family_id ...]        (same machinery as make_batch5.py)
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
SRC = P / "sweep34"


def src(n, name, rfn, url, path, lic, glyphs, **kw):
    """n = name of the original, name = "Xxx MN", rfn = Reserved Font Name written in the licence or None, path in sweep34/, lic = sweep34/l/<lic>.txt"""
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


def tug(thick, length, angle, *centres):
    """The two bars of ₮ out of the font's own hyphen, with its own ends."""
    return {"uni20AE": parts("@Т", *[dash(x - length / 2, y - thick / 2, x + length / 2, y + thick / 2, angle) for x, y in centres])}


def rise(x0, x1, dy, t, *ys):
    """Rising bars with upright ends: from (x0, y) to (x1, y + dy), t thick."""
    return {"uni20AE": parts("@Т", *[{"poly": [[x0, y], [x0, y + t], [x1, y + dy + t], [x1, y + dy]]} for y in ys])}


def galube(f):
    """Galube is an outline: the stroke is 3 squares of 204.8 wide, its line 1 square. Ө and ₮ are made the same way: the whole letter first, then the line inside its edge."""
    U, D, A, k = pathops.PathOp.UNION, pathops.PathOp.DIFFERENCE, pathops.PathOp.INTERSECTION, 204.8
    gs, cm = f.getGlyphSet(), f.getBestCmap(); op = lambda a, b, o: pathops.op(a, b, o, fix_winding=True)      # noqa: E731

    def edge(ch, i):                    # contour i of a letter, filled
        p = pathops.Path(); gs[cm[ord(ch)]].draw(p.getPen(glyphSet=gs)); q = pathops.Path(); list(p.contours)[i].draw(q.getPen()); q.simplify(fix_winding=True); return q

    def bar(x0, y0, x1, y1):            # a stroke of full width, rising from (x0, y0) to (x1, y1), upright ends
        p = pathops.Path(); q = p.getPen(); q.moveTo((x0, y0)); [q.lineTo(z) for z in ((x0, y0 + 3 * k), (x1, y1 + 3 * k), (x1, y1))]; q.closePath(); return p

    def put(name, w, body):
        e = pathops.Path(); body.draw(e.getPen()); e.stroke(2 * k, pathops.LineCap.BUTT_CAP, pathops.LineJoin.MITER_JOIN, 6); e.convertConicsToQuads(); e.simplify(fix_winding=True)
        ink = op(body, e, A); ink.convertConicsToQuads(); ink.simplify(fix_winding=True); pen = TTGlyphPen(None); ink.draw(Cu2QuPen(pen, 1, reverse_direction=True)); new(f, name, w, pen.glyph())

    f["post"].formatType, f["post"].extraNames, f["post"].mapping = 2.0, [], {}      # the file keeps no glyph names; the recipes need them
    hole, full = edge("О", 0), edge("О", 3)
    put("mn.O", f["hmtx"][cm[0x41E]][0], op(full, op(hole, bar(400, 8.5 * k, 2100, 8.5 * k), D), D))
    put("mn.tug", f["hmtx"][cm[0x422]][0], op(op(edge("Т", 1), bar(205, 560, 2457, 960), U), bar(205, 1690, 2457, 2090), U))
    return True


FS = "https://github.com/FontStruct/google-fonts-contributions"
FAMS = {
    "galube": src("Galube", "Galube MN", None, FS, "f/galube.ttf", "galube", {"uni04E8": comp("mn.O"), "uni04E9": comp("mn.O"), "uni04AE": comp("@Y"), "uni04AF": comp("@y"), "uni20AE": comp("mn.tug")}, prep=galube),
    "cadens": src("Cadens Light", "Cadens Light MN", None, FS, "f/cadens.ttf", "cadens", {
        "uni04E8": parts("@О", box(320, 1216, 1470, 1344)), "uni04E9": parts("@о", box(320, 864, 1340, 992)), "uni04AE": comp("@Y"),
        "uni04AF": parts("@у", {"glyph": "@Y", "fit": [32, -1024, 1760, 1856]}, keep=False), **rise(368, 1360, 260, 128, 760, 1210)}),
    "summer": src("Best Summer Ever", "Best Summer Ever MN", None, FS, "f/summer.ttf", "summer", {
        "uni04E8": parts("@О", dash(110, 1530, 1080, 1760)), "uni04E9": parts("@о", dash(110, 1040, 1080, 1270)), "uni04AE": comp("@Y"),
        "uni04AF": parts("@у", {"glyph": "@Y", "fit": [0, -1042, 1266, 2308]}, keep=False), **tug(230, 900, 12, (521, 1650), (521, 1130))}),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=34, date="2026-12-26")
