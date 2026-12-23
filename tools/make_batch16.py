"""Settings of the batch 16 editions (2026-12-23): the inline, outline and lamp fonts of Peter Wiegel, and seven open fonts from GitHub.

    python -P tools/make_batch16.py [family_id ...]        (same machinery as make_batch5.py)
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from make_batch5 import U_FROM_V
from make_batch6 import fam
from make_batch7 import comp
from make_batch8 import ROUND
from make_batch13 import parts
from make_batch15 import GREEK, P, cat, flip_yu, hole, tile, tug, widths

A = json.load(open(P / "sweep10/all.json", encoding="utf-8"))
V = {**U_FROM_V}


def gh(n, name, rfn, glyphs, **kw):
    """A font of the GitHub search; its licence file was saved from the same repository."""
    r = A[n]
    return fam(n, name, rfn, ("https://github.com/" + r["repo"], P / r["file"], P / "sweep10/lic" / (r["repo"].replace("/", "__") + ".txt")), glyphs, regular=True, **kw)


def box(x0, y0, x1, y1):
    return {"poly": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]}


def weave(base, cy, *steps):
    """A crossbar for letters made of rings: black, white, black ... from the outside in; each (half height, x0, x1) reaches the next ring outwards,
    so the lines of the bar run into the lines of the O, as they do in the font's own Н."""
    return parts(base, *[(box if k % 2 == 0 else hole)(x0, cy - h, x1, cy + h) for k, (h, x0, x1) in enumerate(steps)])


def faced(base, black, white):
    """A crossbar for outlined and shaded letters: the black (outline and shade) first, then the white face, which joins the faces of the O on both sides."""
    return parts(base, box(*black), hole(*white))


def dots(base, px, left, top, r, *rows, **kw):
    return parts(base, {"dots": list(rows), "px": px, "top": top, "left": left, "r": r}, **kw)


def contour_xayax(f):
    """Contour XAYAX: the space is 15 units wide, so words run together; its sister fonts have 525 and 553."""
    for u in (32, 160):
        if u in f.getBestCmap():
            f["hmtx"][f.getBestCmap()[u]] = (540, 0)
    return flip_yu(f)


def yo(f):
    """DSE Typewriter: Ё is М with dots and ё is л with dots; Ë and ë of the same font are the right letters."""
    for t in f["cmap"].tables:
        if t.isUnicode():
            t.cmap[0x401], t.cmap[0x451] = t.cmap[0xCB], t.cmap[0xEB]
    return True


LED = lambda base, top, *rows, **kw: dots(base, 88.35, 76.2, top, 32.4, *rows, **kw)      # noqa: E731
FAMS = {
    "led24": cat(1, "24 LED MN", {"uni04E8": LED("@О", 889, "..#########..", "..#########.."), "uni04E9": LED("@о", 712, "..#####..", "..#####.."),
                                  "uni04AE": comp("@Y"), "uni04AF": LED("@v", 5.1, *["....##"] * 4),
                                  "uni20AE": LED("@T", 1154, ".......##", "...####..", ".##......", "", ".......##", "...####..", ".##......")}),
    "lampen5": cat(4, "5mal6 Lampen MN", {**{u: dots("@О", 368, 182, 2192, 164, "", "", ".###.") for u in ("uni04E8", "uni04E9")}, "uni04AE": comp("@Y"), "uni04AF": comp("@Y"),
                                          "uni20AE": dots("@T", 368, 182, 2192, 164, "", "", "...#.", ".#...", "...#.", ".#...")}),
    "aurachbi": cat(5, "Khos Shugam MN", {**tug((16, 0, 422, 760), 138), "uni04E8": weave("@О", 380, (69, 140, 327), (17, 98, 369)), "uni04E9": weave("@о", 288, (69, 140, 327), (17, 98, 369)),
                                          "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "dy": -183}, keep=False)}, glyph_opts={"uni04AF": {"side_gap": 22}}),
    "aurachtri": cat(7, "Gurvan Shugam MN", {**tug((16, 0, 422, 760), 138), "uni04E8": weave("@О", 380, (69, 150, 317), (35, 124, 343), (17, 98, 369)),
                                             "uni04E9": weave("@о", 288, (69, 150, 317), (35, 124, 343), (17, 98, 369)), "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "dy": -183}, keep=False)}, glyph_opts={"uni04AF": {"side_gap": 22}}),
    "doergonback": cat(46, "Zuzaan Baruun MN", tug((75, -45, 1619, 1620), 397), prep=widths),
    "fundamental3d": cat(54, "Suuri Suuder MN", {**tug((5, -55, 512, 725), 158), "uni04E8": faced("@О", (150, 254, 645, 412), (100, 311, 690, 402)),
                                                 "uni04E9": faced("@о", (150, 134, 387, 272), (95, 187, 420, 262)), "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "fit": [3, -206, 458, 458]}, keep=False)}),
    "ketwurst": cat(67, "Odtoi MN", {**{u: parts("@О", box(100, 320, 213, 414)) for u in ("uni04E8", "uni04E9")}, "uni04AE": comp("@Y"), "uni04AF": comp("@Y"),
                                     "uni20AE": parts("@T", {"glyph": "@-", "fit": [80, 300, 285, 362], "rotate": 14}, {"glyph": "@-", "fit": [80, 190, 285, 252], "rotate": 14})}),
    "luxombre": cat(69, "Guur Suuder MN", {**tug((51, -92, 745, 1318), 242), "uni04E8": faced("@О", (210, 492, 707, 734), (180, 584, 740, 718)), "uni04E9": faced("@о", (210, 388, 530, 630), (180, 480, 560, 614)),
                                           "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "dy": -207}, keep=False)}, glyph_opts={"uni04AF": {"side_gap": 13}}),
    "luxcontur": cat(71, "Guur Khuree MN", {**tug((17, -50, 703, 1352), 234), "uni04E8": faced("@О", (215, 534, 700, 768), (180, 584, 740, 718)), "uni04E9": faced("@о", (215, 430, 525, 664), (180, 480, 560, 614)),
                                            "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "dy": -207}, keep=False)}, glyph_opts={"uni04AF": {"side_gap": 17}}),
    "ruecklicht": cat(90, "Khurd Gerel MN", {**tug((7, 1, 494, 609), 152), "uni04E9": comp("@θ"), "uni04AF": parts("@у", {"glyph": "@Υ", "fit": [7, 2, 400, 484]}, keep=False)}),
    "tafelwerk": cat(95, "Shugaman MN", {"uni04E8": weave("@О", 1531, (242, 566, 1466), (160, 488, 1544), (82, 428, 1604), (45, 365, 1667)),
                                         "uni04E9": weave("@о", 1110, (242, 539, 1186), (160, 461, 1263), (82, 401, 1322), (45, 338, 1385)), "uni04AE": comp("@Y"),
                                         "uni04AF": parts("@у", {"glyph": "@Y", "dy": -855}, keep=False),
                                         "uni20AE": parts("@Z", {"glyph": "@T", "fit": [120, 0, 2254, 3075]}, {"glyph": "@-", "fit": [640, 1290, 1960, 1650], "rotate": 14, "knock": True},
                                                          {"glyph": "@-", "fit": [640, 640, 1960, 1000], "rotate": 14, "knock": True}, keep=False)}, glyph_opts={"uni04AF": {"side_gap": 99}}),
    "lichtexayax": cat(109, "Khashaa Gerel MN", {**GREEK, "uni20AE": parts("@T", {"glyph": "@-", "fit": [75, 400, 495, 800], "knock": True})}, prep=flip_yu, note="Ю was drawn backwards in the original and is mirrored here. No other letter was altered."),
    "contourxayax": cat(110, "Khashaa Khuree MN", {**GREEK, "uni20AE": parts("@T", {"glyph": "@-", "fit": [105, 400, 525, 800], "knock": True})}, prep=contour_xayax, note="Ю was drawn backwards in the original and is mirrored here. The space had almost no width; it now has a normal one. No other letter was altered."),
    "zschusch": cat(113, "Tsagirag MN", {**tug((25, -128, 663, 694), 255), **{u: weave("@О", 284, (71, 268, 460), (43, 240, 488), (14, 212, 516)) for u in ("uni04E8", "uni04E9")}, "uni04AE": comp("@Y"), "uni04AF": comp("@Y")},
                    prep=flip_yu, note="Ю was drawn backwards in the original and is mirrored here. No other letter was altered."),
    "dsetypewriter": gh("DSE Typewriter", "Bichgiin Mashin MN", "DSE Typewriter", V, prep=yo, note="Ё ё were put together with М and л by mistake in the original; they now use Ë ë. No other letter was altered."),
    "oldtimey": gh("Old Timey Mono", "Old Timey Mono MN", None, V),
    "enabbq": gh("ENA BBQ Cyr", "Shorlog MN", "ENA BBQ Cyr", {"uni04E8": parts("@О", box(200, 500, 500, 600)), "uni04E9": parts("@о", box(200, 300, 400, 400)), "uni04AE": comp("@Y"), "uni04AF": parts("@v", box(200, -300, 400, 0)),
                                                              "uni20AE": parts("@T", box(200, 600, 600, 700), box(0, 500, 400, 600), box(200, 300, 600, 400), box(0, 200, 400, 300))}),
    "kvantuma": gh("KVANTUMA1451", "KVANTUMA1451 MN", None, V, license_note="CC0 1.0: public domain, no conditions.", ccw=True),
    "lygon": gh("Lygon", "Lygon MN", "Sansation", V),
    "spacestation": gh("Space Station", "Sansryn Buudal MN", "Space Station", {"uni04E8": parts("@О", tile("Н", 20, 40, 40, 50)), "uni04E9": parts("@о", tile("н", 20, 30, 40, 40)), "uni04AE": comp("@Y"),
                                                                              "uni04AF": parts("@у", {"glyph": "@Y", "clip": [0, 20, 80, 80], "dy": -20}, keep=False),
                                                                              "uni20AE": parts("@T", *[{"glyph": "@Н", "clip": [x, 40, x + 40, 50], "dy": d} for x, d in ((20, 20), (0, 10), (20, 0), (0, -10))])}),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=16, date="2026-12-23")
