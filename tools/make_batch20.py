"""Settings of the batch 20 editions (2026-12-23): seven display fonts of Jovanny Lemonad's Free Typefaces project,
compiled from the makers' UFO sources, and other finds of sweep 15.

    python -P tools/make_batch20.py [family_id ...]        (same machinery as make_batch5.py)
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
S15 = P / "sweep15"
GH = "https://github.com/"
UFO = "Compiled from the UFO source in the maker's repository."


def src(n, name, rfn, repo, path, lic, glyphs, **kw):
    return fam(n, name, rfn, (repo if repo.startswith("http") else GH + repo, S15 / path, S15 / "l" / (lic + ".txt")), glyphs, regular=True, **kw)


def jov(n, name, rfn, glyphs, **kw):
    r = n.replace(" ", "-")
    return src(n, name, rfn, "jovannylemonad/" + r, f"jov/{r}.ttf", rfn.lower().replace(" ", ""), glyphs, note=UFO, **kw)


def box(x0, y0, x1, y1):
    return {"poly": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]}


def dash(x0, y0, x1, y1, r=0, g="@-"):
    return {"glyph": g, "fit": [x0, y0, x1, y1], **({"rotate": r} if r else {})}


def px(base, top, left, rows):
    """A letter drawn on the font's own pixel grid (100 units)."""
    return {"method": "pixel_map", "base": base, "px": 100, "top": top, "left": left, "rows": rows.split()}


Y = {**V, "uni04AE": comp("@Y")}
O_S = "..#####..  .##...##.  .##...##.  ##.....##  ##.....##  #########  ##.....##  ##.....##  .##...##.  .##...##.  ..#####.."
o_9 = "..#####..  .##...##.  ##.....##  ##.....##  #########  ##.....##  ##.....##  .##...##.  ..#####.."
Y_S = "####..####  .##....##.  .##....##.  ..##..##..  ..##..##..  ...####...  ....##....  ....##....  ....##....  ....##....  ..######.."
FAMS = {
    "accuratist": jov("Accuratist One", "Nyagt MN", "Accuratist", {**Y}),
    "ardeco": jov("Ardeco One", "Tansag MN", "Ardeco", {**Y}),
    "ditasweet": jov("Ditasweet One", "Amttan MN", "Ditasweet", {**Y}),
    "frenchpress": jov("Frenchpress One", "Kofe MN", "Frenchpress", {**Y}),
    "hitchhike": jov("Hitchhike One", "Zamch MN", "Hitchhike",
                     # its У and Y are one and the same letter: Ү ү are its V v on the lower stems of its Т and р
                     {"uni04AE": parts("@V", {"glyph": "@V", "fit": [30, 290, 480, 750]}, {"glyph": "@Т", "clip": [150, -145, 420, 345], "dx": -158}, keep=False),
                      "uni04AF": parts("@v", {"glyph": "@v"}, {"glyph": "@р", "clip": [-60, -300, 140, 45], "dx": 18}, keep=False)}),
    "kazmann": jov("Kazmann Sans One", "Undur MN", "Kazmann Sans", {**Y}),
    "matias": jov("Matias One", "Naiz MN", "Matias", {**Y}),
    "magnolia": src("Magnolia Script", "Zambaga MN", None, "http://jovanny.ru/", "jov/magnolia.otf", "magnolia",
                    {**V, "uni04E9": parts("@о", {"poly": [[40, 214], [330, 214], [330, 286], [40, 286]]}), "uni04AE": comp("@Y"),
                     "uni04AF": parts("@у", {"glyph": "@Y", "fit": [-20, -350, 520, 500]}, keep=False)},
                    glyph_opts={"uni04E9": {"alternates": ["afii10080" + x for x in (".alt", ".alt2", ".alt3", ".end")]}, "uni04AF": {"anchor_base": None, "alternates": ["afii10085.end"]}}, trademark="Tanya Cherkiz & Jovanny Lemonad"),
    "bamboogothic": src("Bamboo Gothic", "Bamboo Gothic MN", None, "https://fontforge.org/archive/sfds/", "gw/GothicBamboo.ttf", "williams",
                        {"uni04AE": comp("@Y"), "uni04AF": parts("@y", {"glyph": "@Y", "fit": [16, -196, 510, 563]}, keep=False), "uni20AE": parts("@Т", dash(60, 300, 366, 366, 14), dash(60, 150, 366, 216, 14))},
                        note="Compiled from the maker's FontForge source. It already had Ө ө."),
    "caslonblack": src("Caslon Black", "Khevlel MN", None, "https://fontforge.org/archive/sfds/", "gw/Caslon-Black.ttf", "williams", {**Y}, note="George Williams's Caslon, compiled from his FontForge source."),
    # classic Korean text faces, now under the open licence, and pixel fonts cut from them
    "gungsuh": src("Gungsuh", "Gungsuh MN", None, "googlefonts/batang", "gk/gungsuh.ttf", "gbatang", {**Y, "uni04AF": parts("@у", {"glyph": "@Y", "fit": [31, -142, 625, 536]}, keep=False)}, ccw=True),
    "gulim": src("Gulim", "Gulim MN", None, "googlefonts/gulim", "gk/gulim.ttf", "ggulim", {**Y}, ccw=True),
    "dotum": src("Dotum", "Dotum MN", None, "googlefonts/gulim", "gk/dotum.ttf", "ggulim", {**Y}, ccw=True),
    "suhgung16": src("Suhgung16", "Suhgung MN", None, "MonadABXY/suhgung-font", "px/Suhgung16.ttf", "suhgung", {
        "uni04E8": px("@О", 1200, 100, O_S), "uni04E9": px("@о", 1000, 100, o_9), "uni04AE": px("@Y", 1200, 0, Y_S), "uni04AF": px("@Y", 1000, 0, Y_S),
        "uni20AE": px("@Т", 1200, 100, """##########  ##..##..##  ##..##..##  ##..##..##  ##..##..##  ....####..  ..####....  ....##....  ....####..  ..####....  ..######..""")}),
    "tangba16b": src("Tangba16 Bold", "Tangba MN", None, "MonadABXY/tangba-font", "px/Tangba16-Bold.ttf", "tangba", {
        "uni04E8": px("@О", 1200, 100, """...#####...  ..##...##..  .##.....##.  .##.....##.  ##.......##  ###########  ##.......##  .##.....##.  .##.....##.  ..##...##..  ...#####..."""),
        "uni04E9": px("@о", 900, 100, """..#####..  .##...##.  ##.....##  #########  ##.....##  ##.....##  .##...##.  ..#####.."""),
        "uni04AE": px("@Y", 1200, 0, """#####..#####  ..##....##..  ...##..##...  ...##..##...  ....####....  ....####....  .....##.....  .....##.....  .....##.....  .....##.....  ...######..."""),
        "uni04AF": px("@у", 900, 0, """####..####  .##....##.  ..##..##..  ..##..##..  ...####...  ....##....  ....##....  ....##....  ....##....  ..######.."""),
        "uni20AE": px("@Т", 1200, 100, """.##########.  .##..##..##.  ##...##...##  .....##.....  .....####...  ...####.....  .....##.....  .....####...  ...####.....  .....##.....  ...######...""")}),
    "umdot16b": src("Umdot16 Bold", "Umdot MN", None, "MonadABXY/umdot-font", "px/Umdot16-Bold.ttf", "umdot", {
        "uni04E8": px("@О", 1200, 100, """...######...  ..##....##..  .##......##.  ##........##  ##........##  ############  ##........##  ##........##  .##......##.  ..##....##..  ...######..."""),
        "uni04E9": px("@о", 1000, 100, o_9),
        "uni04AE": px("@Y", 1200, 100, """##......##  ##......##  .##....##.  .##....##.  ..##..##..  ...####...  ....##....  ....##....  ....##....  ....##....  ....##...."""),
        "uni04AF": px("@е", 1000, 100, """##....##  ##....##  ##....##  .##..##.  .##..##.  ..####..  ...##...  ...##...  ...##...  ...##...  ...##..."""),
        "uni20AE": px("@Т", 1200, 0, """##########  ....##....  ....##....  ....##....  ....####..  ..####....  ....##....  ....####..  ..####....  ....##....  ....##....""")}),
    "cafeclassic": src("Cafe24 Classictype", "Songodog MN", None, "https://fonts.cafe24.com/", "c24/classic.ttf", "cafe24", {**Y}, trademark="Cafe24"),
    "changwonasac": src("ChangwonDangamAsac", "Khurma MN", None, "https://github.com/fonts-archive/ChangwonDangamAsac", "c24/cwasac.ttf", "changwon",
                        # its О is a solid disc with one slit; its own Θ is the same disc with two
                        {**Y, "uni04E8": comp("@Θ"), "uni04E9": parts("@о", {"glyph": "@Θ", "fit": [15, -70, 725, 587]}, keep=False)}, trademark="Changwon City"),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=20, date="2026-12-23")
