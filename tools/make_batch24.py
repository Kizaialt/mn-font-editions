"""Settings of the batch 24 editions (2026-12-23): display fonts and hands with Denis Ignatov's Cyrillic.

    python -P tools/make_batch24.py [family_id ...]        (same machinery as make_batch5.py)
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
SRC = P / "sweep24"


def src(n, name, rfn, url, path, lic, glyphs, **kw):
    """n = name of the original, name = "Xxx MN", rfn = Reserved Font Name written in the licence or None, path in sweep24/, lic = sweep24/l/<lic>.txt"""
    return fam(n, name, rfn, (url, SRC / path, SRC / "l" / (lic + ".txt")), glyphs, regular=True, **kw)


def box(x0, y0, x1, y1):
    return {"poly": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]}


def dash(x0, y0, x1, y1, r=0, g="@-"):
    return {"glyph": g, "fit": [x0, y0, x1, y1], **({"rotate": r} if r else {})}


def px(base, unit, top, left, rows):
    """A letter drawn on the font's own pixel grid."""
    return {"method": "pixel_map", "base": base, "px": unit, "top": top, "left": left, "rows": rows.split()}


MU = "https://mutno.me/fonts"
CYR = "Built from Denis Ignatov's Cyrillic version of the font (https://mutno.me/fonts)."


def mu(n, name, rfn, file, lic, glyphs, **kw):
    """Cyrillic version by Denis Ignatov; the originals' own licences (Google Fonts) are in sweep24/l/"""
    return src(n, name, rfn, MU, "t/mutno/" + file, lic, glyphs, **{"note": CYR, **kw})


def band(x0, x1, c, h):
    """a rising stripe, height c in the middle of Fascinate's Т (x = 705), h above and below"""
    y = lambda x: c + 0.2 * (x - 705)
    return [[x0, y(x0) - h], [x1, y(x1) - h], [x1, y(x1) + h], [x0, y(x0) + h]]


def sorted_langs(f):
    """Paperfiller's kerning table lists its languages out of order, which browsers refuse."""
    for t in ("GPOS", "GSUB"):
        for r in f[t].table.ScriptList.ScriptRecord if t in f else []:
            r.Script.LangSysRecord.sort(key=lambda x: x.LangSysTag)
    return True


Y = {**V, "uni04AE": comp("@Y")}
YR = {"uni04AE": comp("@Y"), "uni04AF": {**V["uni04AF"], "round_end": True}}
CAPS = {"uni04AE": comp("@Y"), "uni04AF": comp("@y")}
FAMS = {
    # its У and Y are one letter: Ү ү are its V v on the lower stem of its р
    "bwpicture": mu("Black And White Picture", "Black And White Picture MN", None, "black-and-white-picture-cyrillic.otf", "bwpicture", {
        "uni04E9": parts("@о", {"poly": [[60, 190], [180, 198], [300, 188], [430, 196], [430, 268], [310, 262], [190, 272], [60, 264]]}),
        "uni04AE": parts("@Y", {"glyph": "@V", "fit": [-18, 225, 428, 651]}, {"glyph": "@р", "clip": [30, -245, 170, 60], "dx": 96, "dy": 236}, keep=False),
        "uni04AF": parts("@v", {"glyph": "@р", "clip": [30, -245, 170, 60], "dx": 100})}),
    "caesar": mu("Caesar Dressing", "Daichin MN", "Caesar Dressing", "caesar-dressing-cyrillic.otf", "caesar", {**CAPS}),
    "coiny": mu("Coiny", "Coiny MN", None, "coiny-cyrillic.otf", "coiny", {**Y, "uni04AF": parts("@у", {"glyph": "@Y", "fit": [36, -208, 566, 477]}, keep=False)}),
    "creepster": mu("Creepster", "Mangas MN", "Creepster", "creepster-cyrillic.otf", "creepster", {}),
    "eastseadokdo": mu("East Sea Dokdo", "East Sea Dokdo MN", None, "east-sea-dokdo-cyrillic.otf", "eastseadokdo", {
        "uni04E8": parts("@О", dash(85, 150, 262, 214)), "uni04E9": parts("@о", {"glyph": "@О", "fit": [15, 15, 262, 285]}, dash(70, 122, 218, 178), keep=False),
        "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "fit": [10, -240, 335, 300]}, keep=False)}),
    "fascinate": mu("Fascinate", "Gyalbaa MN", "Fascinate", "fascinate-cyrillic.otf", "fascinate", {
        "uni04E8": parts("@О", box(780, 651, 1300, 793)), "uni04E9": parts("@о", box(760, 440, 1200, 582)),
        "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "fit": [0, -414, 1145, 1024]}, keep=False),
        # the stem is so wide that bars of the usual kind disappear: a white slit on both sides of each
        "uni20AE": parts("@Т", *[q for c in (800, 430) for q in ({"cut": band(300, 1110, c, 115)}, {"poly": band(130, 1280, c, 55)})])}),
    # its У and Y are one letter: Ү is its V on the lower part of its I
    "gochihand": mu("Gochi Hand", "Zurvas MN", "Gochi", "gochi-hand-cyrillic.otf", "gochihand", {
        **YR, "uni04AE": parts("@V", {"glyph": "@V", "fit": [-35, 330, 1061, 1032]}, {"glyph": "@I", "clip": [20, -16, 310, 520], "dx": 450}, keep=False)}),
    "gugi": mu("Gugi", "Gugi MN", None, "gugi-cyrillic.otf", "gugi", {**YR, "uni04AF": parts("@у", {"glyph": "@Y", "fit": [23, -140, 543, 609]}, keep=False)}),
    "himelody": mu("Hi Melody", "Hi Melody MN", None, "hi-melody-cyrillic.otf", "himelody", {**YR}),
    "jollylodger": mu("Jolly Lodger", "Shulam MN", "Jolly Lodger", "jolly-lodger-cyrillic.otf", "jollylodger", {}),
    "kumarone": mu("Kumar One", "Targan MN", None, "kumar-one-cyrillic.otf", "kumarone",
                   {**Y, "uni04AF": parts("@у", {"glyph": "@Y", "fit": [0, -250, 740, 600]}, keep=False)}, trademark="the Indian Type Foundry"),
    # its У and Y are one letter: Ү ү are its V v on the stems of its Т т
    "linetoline": mu("Linetoline", "Linetoline MN", None, "linetoline.otf", "linetoline", {
        "uni04E8": parts("@О", box(340, 564, 955, 634)), "uni04E9": parts("@о", box(340, 564, 955, 634)),
        "uni04AE": parts("@V", {"glyph": "@V", "fit": [100, 440, 991, 1198]}, {"glyph": "@Т", "clip": [380, -10, 710, 545]}, keep=False),
        "uni04AF": parts("@v", {"glyph": "@v", "fit": [100, 440, 991, 1198]}, {"glyph": "@т", "clip": [380, -10, 710, 545]}, keep=False)},
        ccw=True, note="Denis Ignatov's own font."),
    "paperfiller": mu("Paperfiller", "Paperfiller MN", None, "paperfiller.otf", "paperfiller", {**CAPS}, prep=sorted_langs, note="Denis Ignatov's font, made from Bahiana (Omnibus-Type)."),
    "rumraisin": mu("Rum Raisin", "Uzem MN", "Rum Raisin", "rum-raisin-cyrillic.otf", "rumraisin", {**Y, "uni04AF": parts("@у", {"glyph": "@Y", "fit": [5, -408, 870, 1116]}, keep=False)}),
    "sriracha": mu("Sriracha", "Sriracha MN", None, "sriracha-cyrillic.otf", "sriracha", {**Y, "uni04AF": parts("@у", {"glyph": "@Y", "fit": [40, -255, 535, 477]}, keep=False)}),
    "swanky": mu("Swanky and Moo Moo", "Swanky and Moo Moo MN", None, "swanky-and-moo-moo-cyrillic.otf", "swanky", {
        **YR, "uni04AE": parts("@V", {"glyph": "@V", "fit": [8, 215, 440, 600]}, {"glyph": "@I", "clip": [0, -10, 115, 285], "dx": 160}, keep=False)}),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=24, date="2026-12-23")
