"""Settings of the batch 32 editions (2026-12-26): runes, stencil, lamp, outlined, angular and handwritten display fonts from GitHub and Google Fonts.

    python -P tools/make_batch32.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from make_batch5 import U_FROM_V
from make_batch6 import fam
from make_batch7 import comp
from make_batch13 import owner, parts
from make_batch15 import P

V = {**U_FROM_V}
SRC = P / "sweep32"


def src(n, name, rfn, url, path, lic, glyphs, **kw):
    """n = name of the original, name = "Xxx MN", rfn = Reserved Font Name written in the licence or None, path in sweep32/, lic = sweep32/l/<lic>.txt"""
    return fam(n, name, rfn, (url, SRC / path, SRC / "l" / (lic + ".txt")), glyphs, regular=True, **kw)


def box(x0, y0, x1, y1):
    return {"poly": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]}


def dash(x0, y0, x1, y1, r=0, g="@-"):
    return {"glyph": g, "fit": [x0, y0, x1, y1], **({"rotate": r} if r else {})}


def px(base, unit, top, left, rows):
    """A letter drawn on the font's own pixel grid."""
    return {"method": "pixel_map", "base": base, "px": unit, "top": top, "left": left, "rows": rows.split()}


Y = {**V, "uni04AE": comp("@Y")}
GH = "https://github.com/"


def led(col, row):
    """One lamp of Teleindicadores: its own eight-sided dot, 80 units apart, 7 rows of 5."""
    x, y = 80 * col, 80 * (6 - row)
    return {"poly": [[x + a, y + b] for a, b in ((10, 28), (10, 52), (28, 70), (52, 70), (70, 52), (70, 28), (52, 10), (28, 10))]}


def lamps(base, top, rows):
    return parts(base, *[led(c, top + r) for r, row in enumerate(rows.split()) for c, x in enumerate(row) if x == "#"], keep=False)


def tug(thick, length, angle, *centres):
    """The two bars of ₮ out of the font's own hyphen, with its own ends."""
    return {"uni20AE": parts("@Т", *[dash(x - length / 2, y - thick / 2, x + length / 2, y + thick / 2, angle) for x, y in centres])}


def rise(x0, x1, dy, t, *ys):
    """Rising bars with upright ends: from (x0, y) to (x1, y + dy), t thick."""
    return {"uni20AE": parts("@Т", *[{"poly": [[x0, y], [x0, y + t], [x1, y + dy + t], [x1, y + dy]]} for y in ys])}


CAPS = {"uni04AE": comp("@Y"), "uni04AF": comp("@y")}
FAMS = {
    "runauni": src("RunaUni", "Khadan MN", "RunaU", GH + "Ariador/RunaU", "f/RunaUni.ttf", "runauni", {**CAPS,
        "uni04E8": parts("@О", box(80, 345, 600, 403)), "uni04E9": parts("@о", box(80, 345, 600, 403)),
        "uni20AE": parts("@Т", dash(135, 295, 465, 425, 45), dash(135, 125, 465, 255, 45))}),
    "chanceryinline": src("Chancery Cursive Inline", "Chancery Cursive Inline MN", None, GH + "vonglurt/chancerycursive", "f/ChanceryCursiveInline-Regular.ttf", "chanceryinline", {
        "uni04E8": comp("@Θ"), "uni04E9": parts("@о", {"glyph": "@Θ", "contours": [4, 5], "fit": [57, 168, 219, 222]}), "uni04AE": comp("@Y"),
        "uni04AF": parts("@у", {"glyph": "@Y", "fit": [-24, -303, 292, 378]}, keep=False),
        "uni20AE": parts("@Т", {**dash(85, 405, 325, 466, 12), "knock": True}, {**dash(85, 262, 325, 323, 12), "knock": True})},
        license_note="MIT License (the author also offers the OFL, without a Reserved Font Name)."),
    "teleindicadores": src("Teleindicadores 1", "Teleindicadores MN", None, GH + "rellikmil/Teleindicadores1", "f/Teleindicadores1.ttf", "tele", {
        "uni04E8": lamps("@О", 0, ".###. #...# #...# ##### #...# #...# .###."), "uni04E9": lamps("@о", 2, ".###. #...# ##### #...# .###."),
        "uni04AE": lamps("@Y", 0, "#...# #...# .#.#. ..#.. ..#.. ..#.. ..#.."), "uni04AF": lamps("@v", 2, "#...# .#.#. ..#.. ..#.. ..#.."),
        "uni20AE": lamps("@Т", 0, "##### ..#.. ..### ###.. ..### ###.. ..#..")}, license_note="Unlicense (public domain).", redo="№",
        note="The original's № is squeezed into five columns and hard to read; it is kept unencoded and a new one, nine lamps wide, takes its place."),
    "blackops": src("Har8 Black Ops One", "Khuyag MN", "Black Ops One", GH + "HarutyunSoghomonyan/Har8-Black-Ops-One", "f/Har8-BlackOpsOne-Regular.ttf", "blackops", {
        "uni04E8": parts("@О", box(500, 550, 960, 777)), "uni04E9": parts("@о", box(520, 428, 860, 616)), "uni04AE": comp("@Y"),
        "uni04AF": parts("@у", {"glyph": "@Y", "fit": [-14, -370, 1235, 1062]}, keep=False), **tug(150, 860, 14, (628, 660), (628, 350))}),
    "linjaenki": src("linjaEnki", "Linja Enki MN", None, GH + "kijeEnki/linjaEnki", "f/linjaEnki.ttf", "linja", {
        "uni04E8": parts("@О", dash(55, 290, 488, 335)), "uni04E9": parts("@о", dash(48, 140, 308, 178)), "uni04AE": comp("@Y"),
        "uni04AF": parts("@у", {"glyph": "@Y", "fit": [38, -305, 308, 325]}, keep=False), **tug(46, 300, 16, (295, 345), (295, 205))}),
    "gewtymol": src("Gewtymol", "Tulkhuur MN", "Gewtymol", GH + "Bry10022/Gewtymol", "f/Gewtymol.ttf", "gewtymol", {
        "uni04E8": parts("@О", box(200, 500, 800, 700)),
        "uni04E9": parts("@о", {"poly": [[100, 200], [100, 600], [300, 800], [700, 800], [900, 600], [900, 200], [700, 0], [300, 0]]},
                         {"cut": [[300, 480], [300, 570], [400, 640], [600, 640], [700, 570], [700, 480]]}, {"cut": [[300, 320], [700, 320], [700, 230], [600, 160], [400, 160], [300, 230]]}, keep=False),
        "uni04AE": comp("@Y"), "uni04AF": comp("@Y", -400), **rise(130, 870, 150, 160, 180, 500)}, prep=owner("Copyright (c) 2021, Bryndan W Meyerholt (Bry10022), with Reserved Font Name Gewtymol.")),
    "strong": src("Strong", "Khuchtei MN", "Strong", "https://fonts.google.com/specimen/Strong", "f/Strong-Regular.ttf", "strong", {**Y}),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=32, date="2026-12-26")
