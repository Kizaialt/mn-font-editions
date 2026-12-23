"""Settings of the batch 22 editions (2026-12-23): four Korean school fonts of KERIS, a script after the handwriting of Ahn Chang-ho, Hangeuljaemin 6.0 and Puzzle Sans.

    python -P tools/make_batch22.py [family_id ...]        (same machinery as make_batch5.py)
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
SRC = P / "sweep22"


def src(n, name, rfn, url, path, lic, glyphs, **kw):
    """n = name of the original, name = "Xxx MN", rfn = Reserved Font Name written in the licence or None, path in sweep22/, lic = sweep22/l/<lic>.txt"""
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


def kedu_line(f):
    """KEDU Line is a white letter with a line of 21 units around it and a shadow 99 units down. The new letters are drawn the same way."""
    U, D, A = pathops.PathOp.UNION, pathops.PathOp.DIFFERENCE, pathops.PathOp.INTERSECTION
    gs, cm, LINE, DROP = f.getGlyphSet(), f.getBestCmap(), 21, 99; f["name"].removeNames(nameID=13)      # it only says "KERIS"
    op = lambda a, b, o: pathops.op(a, b, o, fix_winding=True)      # noqa: E731

    def outline(ch, i):                 # contour i of a letter, as a filled shape
        p = pathops.Path(); gs[cm[ord(ch)]].draw(p.getPen(glyphSet=gs)); q = pathops.Path(); pen = q.getPen(); list(p.contours)[i].draw(pen); q.simplify(fix_winding=True); return q

    def shape(pts, r):                  # round pen of radius r along the points, filled
        p = pathops.Path(); q = p.getPen(); q.moveTo(pts[0]); [q.lineTo(x) for x in pts[1:]]; q.closePath() if len(pts) > 2 else q.endPath()
        e = pathops.Path(); p.draw(e.getPen()); e.stroke(2 * r, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4); e.convertConicsToQuads(); e.simplify(fix_winding=True)
        return op(e, p, U) if len(pts) > 2 else e

    def put(name, w, p):
        p.convertConicsToQuads(); p.simplify(fix_winding=True); pen = TTGlyphPen(None); p.draw(Cu2QuPen(pen, 0.5, reverse_direction=True)); new(f, name, w, pen.glyph())

    for ch, name, x0, x1, y, r in (("О", "mn.O", 200, 600, 330, 52), ("о", "mn.o", 180, 500, 225, 35)):
        ink, body, hole = outline(ch, 0), outline(ch, 1), outline(ch, 2)
        white = op(body, op(hole, shape([(x0, y), (x1, y)], r), D), D)
        put(name, f["hmtx"][cm[ord(ch)]][0], op(ink, white, D))
    ink, white = outline("Т", 0), outline("Т", 1)
    for y in (292, 92):
        a, b, r = (112, y - 34), (602, y + 34), 42
        ink = op(ink, shape([a, b, (b[0], b[1] - DROP), (a[0], a[1] - DROP)], r + LINE), U); white = op(white, shape([a, b], r), U)
    put("mn.tug", f["hmtx"][cm[ord("Т")]][0], op(ink, white, D))
    return True


def gap(f):
    """Sketchbook: И Й are 805 wide while their ink ends at 631, which leaves a hole after them; they get the right side of Н (47)."""
    for u in (0x418, 0x419):
        n = f.getBestCmap()[u]; assert f["hmtx"][n][0] == 805; f["hmtx"][n] = (678, f["hmtx"][n][1])
    return True


def tiles(f):
    """Puzzle Sans: every letter is laid of separate tiles of 112 units; the new ones too."""
    owner("Copyright (c) 2026 CAPRICO (Puzzle Sans).")(f)
    for name, w, top, rows in (("mn.O", 560, 784, ".##. #..# #..# #### #..# #..# .##."), ("mn.o", 560, 560, ".##. #..# #### #..# .##."),
                               ("mn.U", 672, 784, "#...# #...# .#.#. .#.#. ..#.. ..#.. ..#.."), ("mn.u", 672, 560, "#...# #...# .#.#. ..#.. ..#.. ..#.. ..#.."),
                               ("mn.tug", 672, 784, "##### ..#.. ..### ###.. ..### ###.. ..#..")):
        pen = TTGlyphPen(None)
        for r, row in enumerate(rows.split()):
            for c, x in enumerate(row):
                if x == "#":
                    x0, y1 = c * 112, top - r * 112; pen.moveTo((x0, y1)); pen.lineTo((x0 + 112, y1)); pen.lineTo((x0 + 112, y1 - 112)); pen.lineTo((x0, y1 - 112)); pen.closePath()
        new(f, name, w, pen.glyph())
    return True


def tug(thick, length, angle, *centres):
    """The two bars of ₮ out of the font's own hyphen, with its own ends."""
    return {"uni20AE": parts("@T", *[dash(x - length / 2, y - thick / 2, x + length / 2, y + thick / 2, angle) for x, y in centres])}


K = "https://copyright.keris.or.kr/wft/fntDwnldView?fntGrpId=GFT"
MN = {"uni04E8": comp("mn.O"), "uni04E9": comp("mn.o"), "uni20AE": comp("mn.tug")}
PEN = {"method": "v_stem_union", "stem_ref": "@р", "stem_width": 95, "stem_slant": 0.32, "round_end": True, "descender": -327, "join_ratio": 0.1}
FAMS = {
    "posterb": src("Hakgyoansim Poster", "Medee MN", None, K + "202510270000000000001", "k/Hakgyoansim_PosterB.ttf", "poster", {**Y, "uni20AE": parts("@T", {"poly": [[89, 281], [89, 365], [589, 505], [589, 421]]}, {"poly": [[89, 57], [89, 141], [589, 281], [589, 197]]})}, trademark="KERIS"),
    "sketchbook": src("Hakgyoansim Sketchbook", "Noorog MN", None, K + "202509240000000000005", "k/Hakgyoansim_SketchbookR.ttf", "sketchbook",
                      {**Y, "uni04AF": parts("@v", {"glyph": "@Y", "fit": [21, -195, 520, 352]}, keep=False), **tug(74, 400, 18, (306, 325), (296, 98))}, prep=gap, trademark="KERIS",
                      note="И and Й had a hole after them; they now have the same space on the right as Н. No letter shape was altered."),
    "tteokbokki": src("Hakgyoansim TTeokbokki", "Buuz MN", None, K + "202509240000000000006", "k/Hakgyoansim_TteokbokkiB.ttf", "tteokbokki", {**Y, "uni04AF": comp("@Y", -148), **tug(76, 300, 18, (231, 268), (231, 118))}, trademark="KERIS"),
    "keduline": src("KERIS KEDU Line", "Bagsh Suuder MN", None, K + "202512150000000000002", "k/KERISKEDU_Line.ttf", "keduline", {**MN, "uni04AE": comp("@Y"), "uni04AF": comp("@Y", -210)}, prep=kedu_line, trademark="KERIS",
                    note="The new letters are drawn like the font itself: a white letter, the line around it and the shadow below."),
    "kccahn": src("KCC-Ahnchangho", "Erkh MN", None, "https://gongu.copyright.or.kr/gongu/wrt/wrt/view.do?wrtSn=13366248", "k/KCC-Ahnchangho.ttf", "kcc",
                  {"uni04E8": parts("@О", dash(90, 305, 545, 400)), "uni04E9": parts("@о", dash(75, 172, 365, 255)), "uni04AE": parts("@У", {"glyph": "@V"}, {"poly": [[8, -282], [114, 50], [209, 50], [103, -282]]}, {"dots": ["#"], "px": 90, "left": 10.5, "top": -237, "r": 45}, keep=False), **tug(100, 360, 12, (230, 354), (138, 160)), "uni04AF": {**PEN, "base": "@v"}}, trademark="Korea Copyright Commission",
                  note="After the handwriting of Ahn Chang-ho. У and Y are the same looped letter, so Ү ү are its V v with a straight tail."),
    "jaemin6": src("Hangeuljaemin 6.0", "Gegee MN", None, "https://gongu.copyright.or.kr/gongu/wrt/wrt/view.do?wrtSn=13382163", "k/Hangeuljaemin6_TTF.ttf", "jaemin", {**Y, "uni04AF": comp("@Y", -222), **tug(42, 340, 18, (269, 354), (269, 138))}, trademark="Jae-gahb Park, Min Kim, Yoon Jeong Park and Huang-jia Chen"),
    "puzzlesans": src("Puzzle Sans", "Puzzle Sans MN", None, "https://sites.google.com/view/caprico", "k/PuzzleSans.ttf", "puzzle", {**MN, "uni04AE": comp("mn.U"), "uni04AF": comp("mn.u")}, prep=tiles),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=22, date="2026-12-23")
