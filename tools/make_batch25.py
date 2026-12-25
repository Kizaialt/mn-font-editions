"""Settings of the batch 25 editions (2026-12-25): Japanese fonts: two chalk hands, two glitched faces, three pixel fonts of Keitarou Hiraki, a handwriting and more.

    python -P tools/make_batch25.py [family_id ...]        (same machinery as make_batch5.py)

The sources are the makers' files without kanji (font-packs/sweep25/slim.py); there the pixel fonts also get one free pixel on each side of a letter.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from fontTools.pens.ttGlyphPen import TTGlyphPen
from make_batch5 import U_FROM_V
from make_batch6 import fam
from make_batch7 import comp
from make_batch13 import owner, parts
from make_batch15 import P

V = {**U_FROM_V}
SRC = P / "sweep25"
CUT = "The kanji are left out: with them the file is 4 to 18 MB. "
ONEPX = ("The original sets every Cyrillic letter one em wide; here each letter has one free pixel on either side, and the Latin letters are the font's own wide ones, "
         "so both scripts match. The pixels are not changed. « » and the middle dot were missing and are drawn on the same grid; № was a small thin sign that read as Na and is drawn again.")


def src(n, name, rfn, url, path, lic, glyphs, **kw):
    """n = name of the original, name = "Xxx MN", rfn = Reserved Font Name written in the licence or None, path in sweep25/slim/, lic = sweep25/l/<lic>.txt"""
    return fam(n, name, rfn, (url, SRC / "slim" / path, SRC / "l" / (lic + ".txt")), glyphs, regular=True, **kw)


def dash(x0, y0, x1, y1, r=0, g="@-"):
    return {"glyph": g, "fit": [x0, y0, x1, y1], **({"rotate": r} if r else {})}


def box(x0, y0, x1, y1):
    return {"poly": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]}


def step(cx, half, thick, rise, *ys):
    """bars of ₮ that climb in three level steps, like the shifted rows of the glitch fonts"""
    w = half * 2 / 3; o = []
    for y in ys:
        for i, dy in enumerate((-rise, 0, rise)):
            o.append(box(cx - half + i * w - (12 if i else 0), y + dy - thick / 2, cx - half + (i + 1) * w, y + dy + thick / 2))
    return o


def px(base, unit, top, left, rows):
    """A letter drawn on the font's own pixel grid."""
    return {"method": "pixel_map", "base": base, "px": unit, "top": top, "left": left, "rows": rows.split()}


def new(f, name, w, glyph, u=None):
    """One more glyph; with u it is encoded."""
    order = f.getGlyphOrder() + [name]; f.setGlyphOrder(order); f["glyf"].glyphOrder = order; f["glyf"].glyphs[name] = glyph
    glyph.recalcBounds(f["glyf"]); f["hmtx"].metrics[name] = (w, glyph.xMin); f["maxp"].numGlyphs = len(order)
    for t in f["cmap"].tables:
        if u and t.isUnicode():
            t.cmap[u] = name


def quotes(line, unit, top, rows, no, no_top):
    """« » (» is the mirror image), № and the middle dot on the pixel grid, after the owner line."""
    def go(f):
        owner(line)(f)
        for u, name, flip, R, top_ in ((0xAB, "guillemotleft", 0, rows.split(), top), (0xBB, "guillemotright", 1, rows.split(), top), (0x2116, "numero.mn", 0, no.split(), no_top)):
            n = len(R[0]); assert len({len(x) for x in R}) == 1, R
            pen = TTGlyphPen(None)
            for r, row in enumerate(R):
                row = row[::-1] if flip else row; i = 0
                while i < n:
                    j = i
                    while j < n and row[j] == "#":
                        j += 1
                    if j > i:
                        x0, x1, y1, y0 = (i + 1) * unit, (j + 1) * unit, top_ - r * unit, top_ - (r + 1) * unit
                        pen.moveTo((x0, y0)); pen.lineTo((x0, y1)); pen.lineTo((x1, y1)); pen.lineTo((x1, y0)); pen.closePath()
                    i = max(j, i + 1)
            new(f, name, (n + 2) * unit, pen.glyph(), u)
        if 0xB7 not in f.getBestCmap():         # middle dot: two pixels square at the height of « »
            pen = TTGlyphPen(None); y1, y0 = top - unit, top - 3 * unit
            pen.moveTo((unit, y0)); pen.lineTo((unit, y1)); pen.lineTo((3 * unit, y1)); pen.lineTo((3 * unit, y0)); pen.closePath(); new(f, "periodcentered", 4 * unit, pen.glyph(), 0xB7)
        return True
    return go


def small_e(f):
    """SetoFont's е is a fifth taller than its other small letters and its ъ too: е becomes the body of the font's own ё, ъ is brought down to ы ь."""
    c, gl = f.getBestCmap(), f["glyf"]; src, dst = gl[c[0x451]], c[0x435]
    xy, ends, on = src.coordinates, list(src.endPtsOfContours), src.flags; pen = TTGlyphPen(None); a = 0; rec = []
    for e in ends:
        pts = [(xy[i], on[i] & 1) for i in range(a, e + 1)]; a = e + 1
        if min(p[1] for p, _ in pts) < 400:
            rec.append(pts)
    assert len(rec) == 2, "ё is not body + two dots"
    from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphCoordinates
    from fontTools.ttLib.tables.ttProgram import Program
    from array import array
    g = Glyph(); g.numberOfContours = len(rec); g.coordinates = GlyphCoordinates([p for r in rec for p, _ in r]); g.flags = array("B", [o for r in rec for _, o in r])
    n = 0; g.endPtsOfContours = [n := n + len(r) if n else len(r) - 1 for r in rec]; g.program = Program(); g.program.fromBytecode(b""); g.recalcBounds(gl); gl.glyphs[dst] = g; f["hmtx"][dst] = (f["hmtx"][dst][0], g.xMin)
    t = gl[c[0x44A]]; t.coordinates.scale((0.95, 0.9)); t.recalcBounds(gl); f["hmtx"][c[0x44A]] = (f["hmtx"][c[0x44A]][0], t.xMin)


def drop(line, *codes_):
    """These signs are drawn again below; Cyrillic codes that point to an empty glyph go too."""
    def go(f):
        codes = codes_ + tuple(u for u, g in f.getBestCmap().items() if 0x400 <= u <= 0x52F and f["glyf"][g].numberOfContours == 0)
        for t in f["cmap"].tables:
            for u in codes:
                t.cmap.pop(u, None)
        small_e(f); f["hmtx"][f.getBestCmap()[0x20]] = (380, 0)       # the space was half an em, too wide between proportional letters
        for u in (0x2116, 0xAB, 0xBB):      # these signs were one em wide
            n = f.getBestCmap()[u]; g = f["glyf"][n]; g.recalcBounds(f["glyf"]); g.coordinates.translate((50 - g.xMin, 0)); g.recalcBounds(f["glyf"]); f["hmtx"][n] = (g.xMax + 50, g.xMin)
        return owner(line)(f)
    return go


def pd(f):
    owner("Public domain. Wapuro Mincho by irori, made from the jiskan24 bitmaps")(f)
    f["name"].removeNames(nameID=13); f["name"].setName("Public domain, as its maker states: https://irori.github.io/wapuro-mincho/", 13, 3, 1, 0x409)
    return True


KH = "http://jikasei.me/font/kh-dotfont/"
KHC = "Copyright (c) Keitarou Hiraki, Font Silo. 1990-2015"
TG = "https://github.com/amazusa/ToronoGlitch"


def yfit(x0, y0, x1, y1):
    """ү = the font's own Y between the descender and the x-height"""
    return parts("@у", {"glyph": "@Y", "fit": [x0, y0, x1, y1]}, keep=False)


def tug(base, cx, length, thick, rise, *ys):
    return parts(base, *[dash(cx - length / 2, y - thick / 2, cx + length / 2, y + thick / 2, rise) for y in ys])


FAMS = {
    "chalkjp": src("Chalk JP", "Chalk JP MN", None, "https://font.cutegirl.jp/chalk-font-free.html", "chalkjp.ttf", "chalkjp", {
        "uni04E8": parts("@О", dash(72, 306, 684, 388, g="@–")), "uni04E9": parts("@о", dash(70, 196, 486, 274, g="@–")), "uni04AE": comp("@Y"), "uni04AF": yfit(12, -178, 505, 497),
        "uni20AE": tug("@T", 292, 440, 80, 14, 435, 240)}, note=CUT + "Klee One with a chalk line."),
    "chalks": src("Chalk-S JP", "Chalk S MN", None, "https://font.cutegirl.jp/chalk-s.html", "chalks.ttf", "chalks", {
        "uni04E8": parts("@О", dash(104, 300, 656, 390, g="@–")), "uni04E9": parts("@о", dash(76, 200, 440, 286, g="@–")), "uni04AE": comp("@Y"), "uni04AF": yfit(29, -122, 518, 517),
        "uni20AE": tug("@T", 335, 450, 96, 14, 450, 235)}, note=CUT + "Stick with a chalk line."),
    "toronosans": src("ToronoGlitchSans H2", "Torono Glitch Sans MN", None, TG, "toronosans.ttf", "toronosans", {
        **V, "uni04AE": comp("@Y"), "uni04AF": yfit(18, -213, 626, 569), "uni20AE": parts("@T", *step(320, 285, 66, 26, 425, 205))}, note=CUT),
    "toronoserif": src("ToronoGlitchSerif H4", "Torono Glitch Serif MN", None, TG, "toronoserif.ttf", "toronoserif", {
        **V, "uni04AE": comp("@Y"), "uni04AF": yfit(-27, -262, 590, 546), "uni20AE": parts("@T", *step(343, 300, 44, 26, 440, 235))}, note=CUT),
    "wapuromincho": src("Wapuro Mincho", "Wapuro Mincho MN", None, "https://irori.github.io/wapuro-mincho/", "wapuro.ttf", "wapuro", {
        "uni04E8": parts("@О", box(95, 380, 703, 418)), "uni04E9": parts("@о", box(95, 266, 551, 304)), "uni04AE": comp("@Y"),
        "uni04AF": parts("@v", box(323, -76, 399, 164), box(247, -76, 475, -38)),
        "uni20AE": parts("@T", box(209, 380, 437, 418), box(437, 418, 665, 456), box(209, 228, 437, 266), box(437, 266, 665, 304))},
        license_note="Public domain: the maker says so on the font's page and in its README; the jiskan24 bitmaps it is made from are in the public domain too.", prep=pd,
        note=CUT + "The original sets every letter one em wide; here the letters stand 114 units apart. No shape was altered."),
    "khakihabara": src("KH Dot Akihabara 16", "KH Dot Akihabara MN", None, KH, "khakiba16.ttf", "khdot", {
        "uni04E8": px("@О", 64, 752, 64, "...#####... ..#.....#.. .#.......#. #.........# #.........# ########### #.........# #.........# #.........# .#.......#. ..#.....#.. ...#####..."),
        "uni04E9": px("@о", 64, 496, 64, "..####.. .#....#. #......# ######## #......# #......# .#....#. ..####.."), "uni04AE": comp("@Y"),
        "uni04AF": px("@у", 64, 496, 64, "#.....# #.....# #.....# #.....# .#...#. ..###.. ...#... ...#... ...#... ...#..."),
        "uni20AE": px("@Т", 64, 752, 64, "########### .....#..... .....#..... .....#..##. .....###... ..####..... .....#..##. .....###... ..####..... .....#..... .....#..... .....#.....")},
        prep=quotes(KHC, 64, 432, "..#..# .#..#. #..#.. .#..#. ..#..#",
                    "#....#...... #....#...... ##...#..###. #.#..#.#...# #.#..#.#...# #..#.#.#...# #..#.#..###. #...##...... #...##.##### #....#...... #....#...... #....#......", 752), note=CUT + ONEPX),
    "khdougenzaka": src("KH Dot Dougenzaka 12", "KH Dot Dougenzaka MN", None, KH, "khdougen12.ttf", "khdot", {
        "uni04E8": px("@О", 100, 900, 100, "..####.. .#....#. ##....## ##....## ######## ##....## ##....## .#....#. ..####.."),
        "uni04E9": px("@о", 100, 600, 100, ".####. ##..## ###### ##..## ##..## .####."), "uni04AE": comp("@Y"),
        "uni04AF": px("@у", 100, 600, 100, "####.### .##...#. ..##.#.. ...##... ...##... ...##... ..####.."),
        "uni20AE": px("@Т", 100, 900, 100, "########## #...##...# #...##...# ....#####. .#####.... ....#####. .#####.... ....##.... ...####...")},
        prep=quotes(KHC, 100, 600, "..##..## .##..##. ##..##.. .##..##. ..##..##",
                    "###..####...... .###...#...###. .#.#...#..##.## .#.##..#..##.## .#..##.#...###. .#...#.#....... .#...###..##### .#....##....... ###....#.......", 900), note=CUT + ONEPX + " The font is scaled from 1024 to 1200 units, so that a pixel is exactly 100 units."),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=25, date="2026-12-25")
    j = mb.ROOT / "tools/families/wapuromincho.json"        # neither OFL nor CC0: the licence field must keep the maker's own statement
    if j.exists() and "license_kind" not in (d := json.loads(j.read_text(encoding="utf-8"))):
        j.write_text(json.dumps({**d, "license_kind": "Public domain"}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
