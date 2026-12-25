"""Settings of the batch 26 editions (2026-12-25): fonts of Chinese makers. Three Skel Sans, two Chill Tanhei, Howl Shattered Display, NanoKongHinhHei, Hexin Pixel, Z Labs RoundPix 12px.

    python -P tools/make_batch26.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, re, sys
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
SRC = P / "sweep26"


def named(f):
    """The copies without Chinese characters lost their glyph names; with a name table in the file the new letters keep theirs."""
    if "glyf" in f:
        q = f["post"]; q.formatType, q.extraNames, q.mapping = 2.0, [], {}
    return True


def src(n, name, rfn, url, path, lic, glyphs, **kw):
    """n = name of the original, name = "Xxx MN", rfn = Reserved Font Name written in the licence or None, path in sweep26/, lic = sweep26/l/<lic>.txt"""
    kw.setdefault("prep", named)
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


def put(f, name, w, p, *codes):
    """a pathops shape as a new glyph; codes: characters it gets"""
    p.convertConicsToQuads(); p.simplify(fix_winding=True); pen = TTGlyphPen(None); p.draw(Cu2QuPen(pen, 0.5, reverse_direction=True)); new(f, name, w, pen.glyph()); enc(f, name, *codes)


def enc(f, name, *codes):
    named(f)
    for t in f["cmap"].tables:
        if t.isUnicode():
            t.cmap.update({u: name for u in codes})


def hollow(f):
    """NanoKongHinhHei is IBM Plex Sans SC with a line of 20 units along the inside of its edge. The new letters start as full shapes and get the same line."""
    U, D, A = pathops.PathOp.UNION, pathops.PathOp.DIFFERENCE, pathops.PathOp.INTERSECTION; gs, cm = f.getGlyphSet(), f.getBestCmap()
    op = lambda a, b, o: pathops.op(a, b, o, fix_winding=True)      # noqa: E731

    def poly(*pts):
        p = pathops.Path(); q = p.getPen(); q.moveTo(pts[0]); [q.lineTo(x) for x in pts[1:]]; q.closePath(); return p

    def full(ch):                       # the outermost edge of a letter minus its innermost hole
        p = pathops.Path(); gs[cm[ord(ch)]].draw(p.getPen(glyphSet=gs)); C = []
        for c in p.contours:
            q = pathops.Path(); c.draw(q.getPen()); q.simplify(fix_winding=True); C.append(q)
        C.sort(key=lambda q: -abs(q.area)); return C[0] if len(C) == 2 else op(C[0], C[3], D)

    def line(p):
        e = pathops.Path(); p.draw(e.getPen()); e.stroke(40, pathops.LineCap.BUTT_CAP, pathops.LineJoin.MITER_JOIN, 10); e.convertConicsToQuads(); e.simplify(fix_winding=True)
        return op(p, e, A)

    w = lambda ch: f["hmtx"][cm[ord(ch)]][0]      # noqa: E731
    put(f, "mn.O", w("О"), line(op(full("О"), poly((100, 313), (640, 313), (640, 419), (100, 419)), U)))
    put(f, "mn.o", w("о"), line(op(full("о"), poly((90, 217), (500, 217), (500, 323), (90, 323)), U)))
    put(f, "mn.u", w("у"), line(poly((5, 551), (115, 551), (257, 211), (399, 551), (509, 551), (308, 70), (308, -220), (206, -220), (206, 70))))
    T = full("Т")
    for y in (430, 215):
        T = op(T, poly((90, y - 100), (510, y), (510, y + 100), (90, y)), U)
    put(f, "mn.tug", w("Т"), line(T))
    left = lambda x: poly((x, 270), (x + 115, 440), (x + 230, 440), (x + 115, 270), (x + 230, 100), (x + 115, 100))      # noqa: E731
    right = lambda x: poly((x + 230, 270), (x + 115, 440), (x, 440), (x + 115, 270), (x, 100), (x + 115, 100))           # noqa: E731
    two = lambda g: op(line(g(45)), line(g(240)), U)      # noqa: E731
    put(f, "mn.lq", 515, two(left), 0xAB); put(f, "mn.rq", 515, two(right), 0xBB)
    put(f, "mn.lq1", 320, line(left(45)), 0x2039); put(f, "mn.rq1", 320, line(right(45)), 0x203A)
    dash_ = next(m["uni0336"] for l in f["GSUB"].table.LookupList.Lookup for t in l.SubTable for m in [getattr(getattr(t, "ExtSubTable", t), "mapping", {})] if "uni0336" in m)
    enc(f, dash_, 0x2014)               # the dash the font itself uses in Latin and Cyrillic text, not the full-width Chinese one
    return owner('HSS - NANOFONT (NanoKongHinhHei). Based on IBM Plex Sans SC, Copyright © IBM Corp. with Reserved Font Name "Plex".')(f)


def grid(f, name, w, rows, top, *codes):
    """squares of 100 units"""
    pen = TTGlyphPen(None)
    for r, row in enumerate(rows.split()):
        for m in re.finditer("#+", row):
            x0, x1, y1 = m.start() * 100, m.end() * 100, top - r * 100; pen.moveTo((x0, y1)); pen.lineTo((x1, y1)); pen.lineTo((x1, y1 - 100)); pen.lineTo((x0, y1 - 100)); pen.closePath()
    new(f, name, w, pen.glyph()); enc(f, name, *codes)


def wide(f):
    """Hexin Pixel sets every Cyrillic letter one em (1200) wide: they get their own width and one pixel (100) after them, like its Latin. № too."""
    gl, cm = f["glyf"], f.getBestCmap()
    for n in sorted({g for u, g in cm.items() if 0x400 <= u <= 0x45F or u == 0x2116}):
        g = gl[n]; assert not g.isComposite(); g.coordinates.translate((-g.xMin, 0)); g.recalcBounds(gl); f["hmtx"][n] = (g.xMax + 100, 0)
    grid(f, "mn.O", 1000, "..#####.. .#.....#. #.......# ######### #.......# .#.....#. ..#####..", 700)
    grid(f, "mn.o", 800, ".#####. #.....# ####### #.....# .#####.", 500)
    grid(f, "mn.U", 1000, "#.......# .#.....#. ..#...#.. ...#.#... ....#.... ....#.... ....#....", 700)
    grid(f, "mn.u", 800, "#.....# .#...#. ..#.#.. ...#... ...#... ...#...", 500)
    grid(f, "mn.tug", 1000, "######### ....#.... ....####. .####.... ....####. .####.... ....#....", 700)
    grid(f, "mn.lq", 700, "..#..# .#..#. #..#.. .#..#. ..#..#", 500, 0xAB); grid(f, "mn.rq", 700, "#..#.. .#..#. ..#..# .#..#. #..#..", 500, 0xBB)
    return True


def tug(thick, length, angle, *centres):
    """The two bars of ₮ out of the font's own hyphen, with its own ends."""
    return {"uni20AE": parts("@T", *[dash(x - length / 2, y - thick / 2, x + length / 2, y + thick / 2, angle) for x, y in centres])}


G = "https://github.com/"
CJK = "The Chinese, Japanese and Korean characters are left out: with them the file is %s. No letter was altered."
TAN = "Based on Source Han Sans. " + CJK % "8 MB"
SKEL = "The original is a variable font of 115 to 165 MB; this is its weight 700. " + CJK % "that big"
DOTS = lambda top, rows, base: parts(base, {"dots": rows.split(), "px": 100, "top": top, "left": 0, "r": 40}, keep=False)      # noqa: E731


def skel(n, name, id_, glyphs):
    return src(n, name, "Skel", G + "pacpapapa/skel-sans", f"s/{id_}-700.ttf", "skel", glyphs, note=SKEL)


def bar(ch, y0, y1, c0, c1, x0, x1, low):
    """the crossbar of Н or н between its stems, stretched to x0..x1, its lowest point on low"""
    return {"glyph": ch, "clip": [c0, y0, c1, y1], "fit": [x0, low, x1, None]}


FAMS = {
    "skelclaw": skel("Skel Sans Claw", "Shagai MN", "skelclaw", {
        "uni04E8": parts("@О", box(330, 1326, 2530, 1582)), "uni04E9": parts("@о", box(310, 928, 2040, 1184)),
        "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "fit": [-80, -1104, 1952, 2240]}, keep=False),
        **tug(400, 1500, 14, (1148, 1700), (1148, 1000))}),
    "skelwiggle": skel("Skel Sans Wiggle", "Chichree MN", "skelwiggle", {
        "uni04E8": parts("@О", bar("@Н", 1100, 1900, 620, 2250, 380, 2620, 1297)), "uni04E9": parts("@о", bar("@н", 700, 1500, 600, 1900, 340, 2050, 893)),
        "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "fit": [56, -1028, 1888, 2160]}, keep=False),
        **tug(384, 1450, 14, (1176, 1700), (1176, 1000))}),
    "skelzigzag": skel("Skel Sans Zigzag", "Khugarkhai MN", "skelzigzag", {
        "uni04E8": parts("@О", bar("@Н", 1100, 1900, 600, 2200, 300, 2560, 1271)), "uni04E9": parts("@о", bar("@н", 700, 1500, 580, 1850, 300, 2000, 870)),
        "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "fit": [28, -1020, 1856, 2172]}, keep=False),
        **tug(364, 1450, 14, (1148, 1700), (1148, 1000))}),
    "chillorganic": src("Chill Organic (Tanhei)", "Amid MN", "Tanhei", G + "Warren2060/ChillTanHei", "s/organic.otf", "tanhei", {
        "uni04E8": parts("@О", box(150, 337, 520, 394)), "uni04E9": parts("@о", box(130, 240, 410, 297)),
        "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "fit": [12, -238, 504, 537]}, keep=False), **tug(58, 430, 14, (272, 440), (272, 290))}, note=TAN),
    "chillinorganic": src("Chill Inorganic (Tanhei)", "Erdes MN", "Tanhei", G + "Warren2060/ChillTanHei", "s/inorganic.otf", "tanhei", {
        "uni04E8": parts("@О", box(100, 302, 630, 442)), "uni04E9": parts("@о", box(90, 228, 510, 338)),
        "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "fit": [13, -219, 485, 569]}, keep=False), **tug(100, 430, 12, (294, 450), (294, 240))}, note=TAN),
    "shattereddisplay": src("Howl Shattered Display", "Howl Shattered Display MN", None, G + "howlingFounts/ShatteredDisplay", "s/shattered.ttf", "shattereddisplay", {
        # every new stroke is broken in two, like the font's own
        "uni04E8": parts("@О", {"poly": [[215, 300], [520, 322], [468, 455], [215, 438]]}, {"poly": [[552, 324], [790, 300], [790, 436], [498, 458]]}),
        "uni04E9": parts("@о", {"poly": [[180, 210], [352, 222], [326, 314], [180, 304]]}, {"poly": [[380, 224], [560, 206], [560, 302], [352, 317]]}),
        "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "fit": [-10, -255, 740, 600]}, keep=False),
        "uni20AE": parts("@T", {"poly": [[100, 268], [660, 358], [674, 468], [88, 378]]}, {"poly": [[690, 362], [868, 392], [896, 504], [704, 474]]},
                         {"poly": [[52, 78], [262, 112], [278, 222], [68, 184]]}, {"poly": [[292, 117], [846, 196], [832, 308], [306, 227]]})},
        note=CJK % "6 MB"),
    "nanokong": src("NanoKongHinhHei", "Khooson MN", "Plex", G + "Hansha2011/NanoKongHinhHei", "s/nanokong.ttf", "nanokong", {
        "uni04E8": parts("@О", {"glyph": "mn.O"}, keep=False), "uni04E9": parts("@о", {"glyph": "mn.o"}, keep=False), "uni04AE": comp("@Y"),
        "uni04AF": parts("@у", {"glyph": "mn.u"}, keep=False), "uni20AE": parts("@T", {"glyph": "mn.tug"}, keep=False)}, prep=hollow,
        note="« » and ‹ › were missing too and are new. The long dash — is always the one the font uses in Latin and Cyrillic text, not the full-width Chinese one. " + CJK % "18 MB"),
    "hexinpixel": src("Hexin Pixel Font", "Tsum MN", "Hexin Pixel Font", G + "DWNfonts/Hexin-Pixel-Font", "s/hexin.ttf", "hexin", {
        "uni04E8": comp("mn.O"), "uni04E9": comp("mn.o"), "uni04AE": comp("mn.U"), "uni04AF": comp("mn.u"), "uni20AE": comp("mn.tug")}, prep=wide,
        note="The original sets every Cyrillic letter as wide as a Chinese character; here each letter has its own width and one pixel of space after it. The shapes are unchanged. « » were missing too and are new. "
             "The letters go back to k12x8 by Num Kadoma, who allows it: \"Unlimited permission is granted to use, copy, and distribute them, with or without modification, either commercially or noncommercially.\" "
             "(https://littlelimit.net/font.htm). The Chinese characters are left out."),
    "zlabsdots": src("Z Labs RoundPix 12px MD", "Suvd MN", "ZLabs", G + "Astro-2539/ZLabs-RoundPix-12px", "s/zdots.ttf", "zdots", {
        "uni04E8": DOTS(900, ".###. #...# #...# #...# ##### #...# #...# #...# .###.", "@О"), "uni04E9": DOTS(700, ".###. #...# #...# ##### #...# #...# .###.", "@о"),
        "uni04AE": comp("@Y"), "uni04AF": DOTS(700, "#...# #...# .#.#. .#.#. ..#.. ..#.. ..#.. ..#..", "@у"),
        "uni20AE": DOTS(900, "##### ..#.. ..### ###.. ..#.. ..### ###.. ..#.. ..#..", "@Т")}, note=CJK % "20 MB"),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=26, date="2026-12-25")
