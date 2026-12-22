"""Settings of the batch 9 editions (2026-12-22): 16 more - LCD segments, church book, pixels, book and code faces.

    python -P tools/make_batch9.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, pathlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from make_batch5 import FL, LIB, O_UNION, U_FROM_V
from make_batch6 import CC0_NOTE, fam, grid
from make_batch7 import comp
from make_batch8 import APACHE_NOTE, bars, hub, parts, slab

S3, LIC = pathlib.Path("D:/Claude/font-packs/sweep3/gh"), pathlib.Path("D:/Claude/font-packs/sweep5/lic")
BSD_NOTE = "BSD 3-Clause License: free to use, change and share; keep the copyright notice."


def lib(slug, file, lic=None):
    return FL + slug, LIB / slug / file, LIB / slug / lic if lic else LIC / (slug.replace("-", "") + ".txt")


def izh(cap, foot, dx, tail, t="@Т"):
    """church faces: Ү = the cup of Ѵ on the foot of Т, ү = ѵ with a straight tapered tail"""
    return {"uni04AE": parts("@У", {"glyph": "@Ѵ", "clip": [-50, 24, 900, 900], "fit": cap}, {"glyph": t, "clip": foot, "dx": dx}, keep=False), "uni04AF": parts("@ѵ", {"poly": tail})}


def slots(f):
    """Acathist has no place at all for Я я: add empty ones (drawn by `fill`)."""
    from copy import deepcopy
    cm = f.getBestCmap()
    new = [(c, f"uni{ord(c):04X}") for c in "Яя" if ord(c) not in cm]
    glyf, hm = f["glyf"], f["hmtx"].metrics
    f.setGlyphOrder(f.getGlyphOrder() + [n for _, n in new])
    glyf.glyphOrder = f.getGlyphOrder()
    for c, n in new:
        glyf.glyphs[n], hm[n] = deepcopy(glyf[".notdef"]), hm[".notdef"]
        for t in f["cmap"].tables:
            if t.isUnicode():
                t.cmap[ord(c)] = n
    return bool(new)


def latin_names(f):
    """Tanugo: the Japanese name records would still carry the old name."""
    n = f["name"]
    n.names = [r for r in n.names if (r.platformID, r.langID) not in ((1, 11), (3, 1041))]
    return True


LCD_O = parts("@О", {"glyph": "@-"})
FAMS = {
    "lcd": fam("LCD", "LCD 14 MN", None, lib("lcd", "LCD14.otf"),
               {"uni04E8": LCD_O, "uni04E9": {**LCD_O, "base": "@о"}, "uni04AE": comp("@Y", 0), "uni04AF": comp("@Y", 0),
                "uni20AE": parts("@T", {"glyph": "@-", "dy": -110, "knock": True}, {"glyph": "@-", "dy": 90, "knock": True})}, regular=True),
    "acathist": fam("Acathist", "Acathist MN", None, hub("slavonic/Acathist", "Acathist-Regular.ttf"),
                    {**O_UNION, **izh([20, 215, 511, 673], [160, -5, 420, 300], -68, [[151, 30], [251, 30], [240, -120], [214, -420], [178, -430], [166, -120]])},
                    fill={"Я": {"mirror": [["Р", [-50, 358, 600, 900]], ["К", [-50, -50, 600, 362]]], "right": 490, "advance": 505}, "я": {"own": "Я", "scale": [0.8, 0.66], "dx": 0, "advance": 410}}, prep=slots,
                    note="The original has no Я я, so they were put together from its own Р and К, mirrored."),
    # pixels
    "boutique9": fam("BoutiqueBitmap9x9 1.5", "Boutique Bitmap 9x9 MN", None, hub("scott0107000/BoutiqueBitmap9x9", "BoutiqueBitmap9x9_1.5.ttf"),
                     {"uni04E8": grid("@О", 100, 700, ["..###..", ".#...#.", "#.....#", "#######", "#.....#", "#.....#", ".#...#.", "..###.."], 0),
                      "uni04E9": grid("@о", 100, 500, [".####.", "#....#", "######", "#....#", "#....#", ".####."], 0),
                      "uni04AE": grid("@О", 100, 700, ["###.###", ".#...#.", ".#...#.", "..#.#..", "..#.#..", "...#...", "...#...", "..###.."], 0),
                      "uni04AF": grid("@у", 100, 500, ["###.###", ".#...#.", ".#...#.", "..#.#..", "..#.#..", "...#...", "...#...", "..###.."], 0),
                      "uni20AE": grid("@T", 100, 600, ["#####", "..#..", "..###", "###..", "..###", "###..", "..#.."])}, regular=True),
    "boutique7": fam("BoutiqueBitmap7x7", "Boutique Bitmap 7x7 MN", None, hub("scott0107000/BoutiqueBitmap7x7", "BoutiqueBitmap7x7.ttf"),
                     {"uni04E8": grid("@О", 256, 1536, [".####.", "#....#", "#....#", "######", "#....#", "#....#", ".####."], 0),
                      "uni04E9": grid("@о", 256, 1024, [".###.", "#...#", "#####", "#...#", ".###."], 0),
                      "uni04AE": grid("@Т", 256, 1536, ["#.....#", ".#...#.", "..#.#..", "...#...", "...#...", "...#...", "...#..."], 0),
                      "uni04AF": grid("@у", 256, 1024, ["#...#", ".#.#.", "..#..", "..#..", "..#.."], 0),
                      "uni20AE": grid("@T", 256, 1536, ["#####", "..#..", ".###.", "..#..", ".###.", "..#.."])}, regular=True),
    "selyodkamini": fam("Selyodka Mini", "Selyodka Mini MN", None, ("https://github.com/pelmeniboiler/selyodka", S3 / "pelmeniboiler__selyodka/SelyodkaMini.ttf", LIC / "selyodka.txt"),
                        {"uni04E8": grid("@О", 75, 675, ["..##..", ".#..#.", "#....#", "#....#", "######", "#....#", "#....#", ".#..#.", "..##.."]),
                         "uni04E9": grid("@о", 75, 375, [".###.", "#...#", "#####", "#...#", ".###."]),
                         "uni04AF": grid("@у", 75, 375, ["##.##", ".#.#.", ".#.#.", "..#..", "..#..", "..#..", "..#..", ".###."], 75),
                         "uni20AE": grid("@T", 75, 675, ["#######", "#..#..#", "...###.", ".###...", "...###.", ".###...", "...#...", "...#...", "..###.."])}, license_note=CC0_NOTE, regular=True),
    # book and display
    "crimson": fam("Crimson", "Khuren MN", "Crimson", lib("crimson", "Crimson-Roman.otf", "LICENSE.txt"), {**U_FROM_V}, regular=True),
    "mga": fam("Mga", "Manan MN", "Mga", lib("mga", "Mga.ttf"), {**U_FROM_V}, regular=True),
    "clearsans": fam("Clear Sans", "Clear Sans MN", None, lib("clear-sans", "ClearSans-Regular.ttf", "LICENSE-2.0.txt"), {**U_FROM_V}, license_note=APACHE_NOTE),
    "roundo": fam("Roundo Cyr", "Roundo MN", None, ("https://github.com/alexburba/Roundo-Cyrillic", S3 / "alexburba__Roundo-Cyrillic/RoundoCyr-Regular.otf", LIC / "roundo.txt"), {**U_FROM_V}, ccw=True),
    "ezarion": fam("Ezarion", "Ezarion MN", None, lib("ezarion", "Ezarion-Regular.ttf", "SIL Open Font License.txt"), {**U_FROM_V}),
    "tanugo": fam("Tanugo-S-TTF", "Tanugo MN", None, ("https://github.com/tanukifont/Tanugo", S3 / "tanukifont__Tanugo/Tanugo-TTF-Regular.ttf", S3 / "tanukifont__Tanugo/OFL.txt"), {**U_FROM_V}, prep=latin_names),
    "armatahl": fam("Armata", "Utas MN", "Armata", lib("armata", "ArmataHL.otf", "SIL Open Font License.txt"), {}, regular=True),
    "go": fam("Go", "Go MN", None, lib("go", "Go-Regular.ttf"), {**U_FROM_V}, license_note=BSD_NOTE),
    # code
    "gomono": fam("Go Mono", "Go Mono MN", None, (FL + "go-mono", LIB / "go-mono/Go-Mono.ttf", LIC / "go.txt"), {**U_FROM_V}, license_note=BSD_NOTE, regular=True),
    "inconsolatalgc": fam("Inconsolata LGC", "Inconsolata LGC MN", None, lib("inconsolata-lgc", "Inconsolata-LGC.otf"), {**U_FROM_V}, regular=True),
    "ankacoder": fam("Anka/Coder", "Tushaal MN", "Anka/Coder", lib("anka-coder", "AnkaCoder-r.ttf", "OFL.txt"), {**U_FROM_V}, regular=True),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=9)
