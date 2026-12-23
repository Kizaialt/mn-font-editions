"""Settings of the batch 19 editions (2026-12-23): fonts found by searching GitHub for the letter Ж inside font sources.

    python -P tools/make_batch19.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from make_batch5 import U_FROM_V
from make_batch6 import fam
from make_batch7 import comp
from make_batch13 import owner, parts
from make_batch15 import P
from make_batch18 import steps

V = {**U_FROM_V}
S14 = P / "sweep14"
GH = "https://github.com/"


def src(n, name, rfn, repo, path, lic, glyphs, **kw):
    return fam(n, name, rfn, (GH + repo, S14 / path, S14 / "l" / (lic + ".txt")), glyphs, regular=True, **kw)


def box(x0, y0, x1, y1):
    return {"poly": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]}


def dash(x0, y0, x1, y1, r=0, g="@-"):
    return {"glyph": g, "fit": [x0, y0, x1, y1], **({"rotate": r} if r else {})}


def yo(line):
    """Ё ё: the font has the same letters as the Latin Ë ë."""
    def go(f):
        cm = f.getBestCmap()
        for t in f["cmap"].tables:
            if t.isUnicode():
                t.cmap[0x401], t.cmap[0x451] = cm[0xCB], cm[0xEB]
        owner(line)(f)
        return True
    return go


MW = "Copyright (c) 2019 Marijn van der Werf (marijn.vanderwerf@gmail.com)"
CC0 = "CC0 1.0: public domain, no conditions."
FAMS = {
    "pilowlava": src("Pilowlava", "Laav MN", "Pilowlava", "chaostreff-flensburg/digital-signage", "x/Pilowlava.otf", "pilowlava",
                     {**{u: parts("@О", dash(105, 318, 735, 446, g="@–")) for u in ("uni04E8", "uni04E9")},
                      **{u: parts("@V", {"glyph": "@V", "fit": [20, 215, 762, 775]}, {"glyph": "@Т", "clip": [230, -40, 700, 330], "dx": -150}, keep=False) for u in ("uni04AE", "uni04AF")},
                      "uni20AE": parts("@Т", dash(210, 318, 690, 408, 12), dash(210, 150, 690, 240, 12))},
                     glyph_opts={u: {"kern_lookalike": None} for u in ("uni04AE", "uni04AF")},
                     note="By Velvetyne; Cyrillic by Maksym Kobuzan. Its Y and У are the same letter, so Ү is made of its V and the stem of its Т."),
    "normalcy": src("Sans Normalcy", "Sans Normalcy MN", None, "scpwiki/sans-normalcy", "x/Normalcy.otf", "normalcy",
                    {"uni04AE": comp("@Y"), "uni04AF": parts("@v", {"glyph": "@Y", "fit": [15, -300, 515, 426]}, keep=False), "uni20AE": parts("@Т", dash(70, 240, 466, 326, 14), dash(70, 85, 466, 171, 14))}),
    "styxhair": src("STYX Timeless Hairline", "STYX Timeless Hairline MN", None, "styxpilled/STYXTimeless", "x/StyxHair.ttf", "styx", {**V}),
    "styxround": src("STYX Timeless Round Bold", "STYX Timeless Round Bold MN", None, "styxpilled/STYXTimeless", "x/StyxRoundBold.ttf", "styx", {**V}),
    "impactfulbits": src("Impactful Bits", "Impactful Bits MN", None, "SavanDev/SavanXP", "x/Impactful.ttf", "cc0",
                         {"uni04E8": parts("@О", box(300, 472, 487, 630)), "uni04E9": parts("@о", box(300, 315, 487, 472)), "uni04AE": comp("@Y"), "uni04AF": parts("@v", {"glyph": "@Y", "dy": -315}, keep=False)}, license_note=CC0),
    "hibana": src("Hibana", "Hibana MN", None, "pygmalion-y/hibana", "x/Hibana.ttf", "hibana", {**V}),
    "freeride": src("Freeride One", "Tenuulch MN", "Freeride", "jovannylemonad/Freeride-One", "x/Freeride-One_FreerideOne.ttf", "freeride",
                    {"uni04AE": comp("@Y"), "uni04AF": parts("@y", {"glyph": "@Y", "fit": [8, -206, 414, 463]}, keep=False)}, note="Compiled from the UFO source in the maker's repository."),
    "constrbold": src("Construction Bold", "Construction Bold MN", None, "marijnvdwerf/construction", "x/construction_bold.ttf", "constr",
                      {"uni04E8": parts("@О", box(500, 768, 1548, 1280)), "uni04E9": parts("@о", box(500, 768, 780, 1024)), "uni04AE": comp("@Y"), "uni04AF": parts("@v", {"glyph": "@v"}, box(512, -512, 1024, 256), keep=False),
                       "uni20AE": steps("@Т", 256, (4, 5, 2), (0, 4, 2), (4, 3, 2), (0, 2, 2))}, prep=yo(MW), note="The signs of RollerCoaster Tycoon. Compiled from the maker's UFO source; Ё ё are its Latin Ë ë."),
    "constrlight": src("Construction Light", "Construction Light MN", None, "marijnvdwerf/construction", "x/construction_light.ttf", "constr",
                       {"uni04E8": parts("@О", box(250, 1024, 1286, 1280)), "uni04E9": parts("@о", box(250, 768, 774, 1024)), "uni04AE": comp("@Y"), "uni04AF": parts("@v", {"glyph": "@v"}, box(512, -512, 768, 256), keep=False),
                        "uni20AE": steps("@Т", 256, (3, 5, 2), (0, 4, 2), (3, 3, 2), (0, 2, 2))}, prep=yo(MW), note="The signs of RollerCoaster Tycoon. Compiled from the maker's UFO source; Ё ё are its Latin Ë ë."),
    "leutkirch": src("Leutkirch Sans", "Khot MN", "Leutkirch", "probonopd/font-leutkirch", "x/font-leutkirch_LeutkirchSans-Regular.ttf", "leut", {**V},
                     note="Based on Seoul Namsan, the typeface of the city of Seoul. Compiled from the maker's UFO source."),
    "gost2304": src("GOST 2.304-81 type A", "Injener MN", None, "Metrolog/Font.GOST2.304-81", "rel/gost.ttf", "gost",
                    {"uni04AE": comp("@Y"), "uni04AF": {"method": "v_stem_union", "base": "@v", "stem_ref": "@р"}, "uni20AE": {"base": "@Т"}}, glyph_opts={"uni20AE": {"kern_like": None}}, license_note="Apache License 2.0."),
    "qalambadi": src("Qalam Badi", "Qalam Badi MN", None, "LaPingvino/qalam-badi", "x/qalam-badi_QalamBadi-Regular.ttf", "qalam", {}, note="Compiled from the maker's UFO source."),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=19, date="2026-12-23")
