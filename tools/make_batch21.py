"""Settings of the batch 21 editions (2026-12-23): Korean school fonts of KERIS (official page: SIL OFL) and Cafe24 Supermagic.

    python -P tools/make_batch21.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
import pathops
import tighten
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from make_batch5 import U_FROM_V
from make_batch6 import fam
from make_batch7 import comp
from make_batch13 import owner, parts
from make_batch15 import P

V = {**U_FROM_V}
SRC = P / "sweep21"


def src(n, name, rfn, url, path, lic, glyphs, **kw):
    """n = name of the original, name = "Xxx MN", rfn = Reserved Font Name written in the licence or None, path in sweep21/, lic = sweep21/l/<lic>.txt"""
    return fam(n, name, rfn, (url, SRC / path, SRC / "l" / (lic + ".txt")), glyphs, regular=True, **kw)


def box(x0, y0, x1, y1):
    return {"poly": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]}


def dash(x0, y0, x1, y1, r=0, g="@-"):
    return {"glyph": g, "fit": [x0, y0, x1, y1], **({"rotate": r} if r else {})}


def px(base, unit, top, left, rows):
    """A letter drawn on the font's own pixel grid."""
    return {"method": "pixel_map", "base": base, "px": unit, "top": top, "left": left, "rows": rows.split()}


Y = {**V, "uni04AE": comp("@Y")}


def keris(n, name, id_, glyphs, **kw):
    """A font KERIS commissioned for schools; fid of its official page."""
    return src(n, name, None, "https://copyright.keris.or.kr/wft/fntDwnldView?fntGrpId=GFT" + id_, f"f/{kw.pop('file')}.ttf", kw.pop("lic"), glyphs, trademark="KERIS", **kw)


def ze(f):
    """Allimjang: small з is drawn the wrong way round (as the Latin open e): turn it over inside its own width."""
    n = f.getBestCmap()[ord("з")]; g = f["glyf"][n]; a = g.xMin + g.xMax; ends = list(g.endPtsOfContours); co, fl, at = list(g.coordinates), list(g.flags), 0
    for e in ends:
        i = [at] + list(range(e, at, -1)); q, w = [co[k] for k in i], [fl[k] for k in i]
        for j, (x, y) in enumerate(q):
            co[at + j] = (a - x, y); fl[at + j] = w[j]
        at = e + 1
    g.coordinates = type(g.coordinates)(co); g.flags = type(g.flags)(fl); g.recalcBounds(f["glyf"])
    if hasattr(g, "program"):
        g.program.fromBytecode(b"")
    return True


def one13(f):
    """The old Mac copy of the licence field only holds the owner's address: the licence of the official page takes its place."""
    f["name"].removeNames(nameID=13)
    return True


def puzzle(f):
    """Puzzle Outline is the Black style with a line of 30 units around it. The new letters are drawn the same way:
    a solid letter of pieces of the Black style, and the line around it."""
    one13(f); b = TTFont(SRC / "f/puzzleblack.ttf"); gs, cm = b.getGlyphSet(), b.getBestCmap()

    def solid(ch):
        p = pathops.Path(); gs[cm[ord(ch)]].draw(p.getPen(glyphSet=gs)); p.simplify(fix_winding=True); return p

    def bar(x0, y0, x1, y1, up=0):      # a stroke with round ends, slanted by `up`
        p = pathops.Path(); q = p.getPen(); r = (y1 - y0) / 2; q.moveTo((x0 + r, (y0 + y1) / 2 - up)); q.lineTo((x1 - r, (y0 + y1) / 2 + up)); q.endPath()
        p.stroke(2 * r, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4); p.convertConicsToQuads(); p.simplify(fix_winding=True); return p

    def add(name, w, *ps):
        s = ps[0]
        for x in ps[1:]:
            s = pathops.op(s, x, pathops.PathOp.UNION, fix_winding=True)
        e = pathops.Path(); s.draw(e.getPen()); e.stroke(60, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4); e.convertConicsToQuads(); e.simplify(fix_winding=True)
        o = pathops.op(pathops.op(s, e, pathops.PathOp.UNION, fix_winding=True), s, pathops.PathOp.DIFFERENCE, fix_winding=True)
        o.convertConicsToQuads(); o.simplify(fix_winding=True); pen = TTGlyphPen(None); o.draw(Cu2QuPen(pen, 0.5, reverse_direction=True)); g = pen.glyph()
        order = f.getGlyphOrder() + [name]; f.setGlyphOrder(order); f["glyf"].glyphOrder = order; f["glyf"].glyphs[name] = g; g.recalcBounds(f["glyf"]); f["hmtx"].metrics[name] = (w, g.xMin); f["maxp"].numGlyphs = len(order)
        if "vmtx" in f:
            f["vmtx"].metrics[name] = f["vmtx"].metrics[f.getBestCmap()[ord("О")]]
    add("mn.O", 900, solid("О"), bar(200, 280, 700, 380)); add("mn.o", 800, solid("о"), bar(200, 185, 600, 275))
    add("mn.u", 800, solid("v"), PU(bar)); add("mn.tug", 900, solid("Т"), bar(120, 325, 780, 415, 60), bar(120, 95, 780, 185, 60))
    return True


def PU(bar):
    """the stem of ү: as wide as the stem of р, round end like the font's own strokes"""
    p = pathops.Path(); q = p.getPen(); q.moveTo((400, 100)); q.lineTo((400, -185)); q.endPath(); p.stroke(230, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4); p.convertConicsToQuads(); p.simplify(fix_winding=True); return p


R = {**Y, "uni04AF": {**U_FROM_V["uni04AF"], "round_end": True}}      # round pen


def low(x0, y0, x1, y1):
    """ү = the font's own Y pressed down to the lower case, with its own endings."""
    return {"uni04AF": parts("@v", {"glyph": "@Y", "fit": [x0, y0, x1, y1]}, keep=False)}


FAMS = {
    "allimjang": keris("Hakgyoansim Allimjang", "Zarlal MN", "202408200000000000007", {**Y, **low(5, -175, 619, 589), "uni20AE": parts("@Т", dash(110, 370, 452, 455, 14), dash(110, 150, 452, 235, 14))}, file="allimjangb", lic="allimjang", prep=ze, note="Its small з was drawn the wrong way round, like the Latin ɛ: here it is turned over. Nothing else was altered."),
    "ggooreogi": keris("Hakgyoansim Ggooreogi", "Balchir MN", "202301120000000000004", {**R}, file="ggooreogi", lic="ggooreogi", prep=one13, full_width=True),
    "jayeon": keris("Hakgyoansim Jayeon", "Baigali MN", "202508260000000000003", {**Y}, file="jayeon", lic="jayeon"),
    "mindeulle": keris("Hakgyoansim Mindeulleholssi", "Namuun MN", "202509240000000000003", {**R}, file="mindeulle", lic="mindeulle"),
    "ocarina": keris("Hakgyoansim Ocarina", "Limbe MN", "202510270000000000006", {**Y, **low(0, -161, 503, 478)}, file="ocarina", lic="ocarina"),
    "puzzleoutline": keris("Hakgyoansim Puzzle Outline", "Evluuleg Khuree MN", "202408200000000000010", {"uni04E8": comp("mn.O"), "uni04E9": comp("mn.o"), "uni04AE": comp("@Y"), "uni04AF": comp("mn.u"), "uni20AE": comp("mn.tug")}, file="puzzleoutline", lic="puzzleoutline", prep=puzzle, note="The new letters are drawn like the font itself: a solid letter in the Black style with a line of 30 units around it."),
    "sangjang": keris("Hakgyoansim Sangjang", "Shagnal MN", "202509240000000000004", {**Y, **low(6, -130, 536, 466)}, file="sangjang", lic="sangjang"),
    "siganpyo": keris("Hakgyoansim Siganpyo", "Khuvaari MN", "202508260000000000006", {**Y, **low(5, -141, 437, 451)}, file="siganpyo", lic="siganpyo"),
    "susukkang": keris("Hakgyoansim Susukkang", "Khuls MN", "202508260000000000007", {**R}, file="susukkang", lic="susukkang"),
    "yieodalligi": keris("Hakgyoansim Yieodalligi", "Uraldaan MN", "202509240000000000007", {**V, "uni04AE": parts("@Y", {"poly": [[20, 570], [72, 570], [252, 300], [432, 570], [484, 570], [274, 255], [274, -2], [230, -2], [230, 255]]}, keep=False)}, file="yieodalligi", lic="yieodalligi"),
    "jayusigan": keris("Hakgyoansim Jayusigan", "Zavsarlaga MN", "202508260000000000004", {**R, "uni04AF": parts("@у", {"glyph": "@v", "fit": [21, 40, 405, 434]}, {"glyph": "@р", "clip": [30, -170, 131, 85], "dx": 126}, keep=False)}, file="jayusigan", lic="jayusigan"),
    "supermagic": src("Cafe24 Supermagic", "Shidet MN", None, "https://fonts.cafe24.com/", "f/supermagic.ttf", "supermagic", {**Y, **low(4, -250, 487, 440)}, trademark="Cafe24"),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=21, date="2026-12-23")
