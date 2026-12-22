"""Settings of the batch 7 editions (2026-12-22): 19 more - teletext, church initials, carved letters, pixels, book serifs...

    python -P tools/make_batch7.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, pathlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from make_batch5 import CAPS_U_IS_Y, FL, LIB, O_UNION, U_FROM_V
from make_batch6 import CC0_NOTE, S3, bars, fam, goo, grid, hub

MIT_NOTE = "MIT License: free to use, change and share; keep the copyright line."


def izhitsa(cup, foot, neck, tail):
    """Ү ү of the church fonts (their Latin is a light book face): the cup of ѵ on the foot of Т, and ѵ with a tapered straight tail."""
    return {"uni04AE": {"method": "parts", "base": "@У", "keep_base": False, "parts": [{"glyph": "@ѵ", "fit": cup}, {"glyph": "@Т", **foot}, {"poly": neck}]},
            "uni04AF": {"method": "parts", "base": "@ѵ", "parts": [{"poly": tail}]}}


def comp(base, dy=0):
    return {"method": "component", "base": base, "dy": dy}


def fsd(rows):
    return grid("@О", 64, 896, rows)


FSD_O = ["...######...", ".##########.", ".####..####."] + ["####....####"] * 3 + ["############"] * 2 + ["####....####"] * 3 + [".####..####.", ".##########.", "...######..."]
FSD_T = ["############"] * 2 + ["...######...", "....####....", "....####..##", "....########", "..########..", "########....", "##..####..##",
                                "....########", "..########..", "########....", "##..####....", ".....##....."]
BONE_O = grid("@О", 125, 625, [".###.", "##.##", "#####", "##.##", ".###."], left=125)

def ribbon(x0, x1, yl, yr, h=86):
    """A strip laid over the letter the way Indiction does it: thin outline, white gap, black band with a white line."""
    sl = (yr - yl) / (x1 - x0)

    def q(dx, dy, bev):
        a, b = x0 + dx, x1 - dx
        y = lambda x: yl + (x - x0) * sl        # noqa: E731
        return [[a, y(a)], [a + bev, y(a + bev) + dy], [b - bev, y(b - bev) + dy], [b, y(b)], [b - bev, y(b - bev) - dy], [a + bev, y(a + bev) - dy]]
    k = h / 2
    return [{"cut": q(-14, k + 10, 16)}, {"poly": q(0, k, 14)}, {"cut": q(7, k - 6, 13)}, {"poly": q(17, k - 14, 12)}, {"cut": q(44, 4, 3)}]


FAMS = {
    # teletext, pixels, terminal
    "bedstead": fam("Bedstead", "Bedstead MN", None, (FL + "bedstead", LIB / "bedstead/bedstead.otf", LIB / "bedstead/COPYING"),
                    {"uni04E8": comp("@Θ"), "uni04E9": comp("@ɵ"), "uni04AF": comp("@γ")}, license_note=CC0_NOTE),
    "synthax": fam("Synthax", "Synthax MN", None, hub("sevavar/synthax", "Synthax-Regular.ttf", "LICENSE"),
                   {"uni04AF": comp("@Y", -200)}, license_note=CC0_NOTE),       # cap height 700 = x-height 500 + descender 200
    "fsdpixel": fam("FSD Pixel", "FSD Pixel MN", None, hub("Mexanik95/fsd-pixel-font", "FSDPixel-Regular.ttf", "OFL.txt"),
                    {"uni04E8": fsd(FSD_O), "uni04E9": fsd(FSD_O), **CAPS_U_IS_Y, "uni20AE": {**fsd(FSD_T), "base": "@T"}}),
    "bonepixel": fam("Bone Pixel", "Bone Pixel MN", None, hub("ekolga/bone-pixel", "BonePixel-Regular.ttf", "OFL.txt"),
                     {"uni04E8": BONE_O, "uni04E9": BONE_O, **CAPS_U_IS_Y,
                      "uni20AE": grid("@Y", 125, 625, ["######", "..##..", "..####", "####..", "..##.."], left=125)}, shift_x=-250,
                     note="The original draws every letter two pixels to the right of its own width; all of them were moved back by that amount. No letter shape was altered."),
    "mondealy": fam("Mondealy Font", "Mondealy MN", None, hub("uglycoal/mondealy_font", "Mondealy Font.ttf", "LICENSE.md"),
                    {"uni04E8": grid("@О", 32, 320, [".####.", "######", "##..##", "##..##", "######", "######", "##..##", "##..##", "##..##", ".####."]),
                     "uni04E9": grid("@о", 32, 224, [".####.", "##..##", "##..##", "######", "##..##", "##..##", ".####."]), "uni04AF": comp("@y"),
                     "uni20AE": grid("@T", 32, 320, ["######", "######", "..##..", "..##.#", "..####", "####..", "#.##.#", "..####", "####..", "#.##.."])},
                    license_note=MIT_NOTE, copyright="Copyright (c) 2022 uglycoal"),
    # carved, church and old print
    "putnik": fam("Putnik", "Putnik MN", None, hub("la-ninpre/Putnik", "Putnik.ttf", "LICENSE"),
                  {"uni04E8": {"method": "parts", "base": "@О", "parts": [{"glyph": "@-", "contours": [1], "fit": [44, 128, 284, 196]}]},
                   "uni04E9": {"method": "parts", "base": "@о", "parts": [{"glyph": "@-", "contours": [1], "fit": [44, 128, 284, 196]}]},
                   **{u: {"method": "parts", "base": "@" + b, "keep_base": False, "parts": [{"glyph": "@Х", "clip": [0, 246, 400, 600]}, {"glyph": "@Т", "clip": [130, -60, 230, 270], "fit": [138, -40, 192, 275]}]}
                      for u, b in (("uni04AE", "Х"), ("uni04AF", "х"))},
                   "uni20AE": {"method": "parts", "base": "@Т", "parts": [{"glyph": "@-", "fit": [70, 110, 300, 300]}]}}),
    "indiction": fam("Indiction Unicode", "Indiction MN", None, (FL + "indiction-unicode", LIB / "indiction-unicode/IndictionUnicode.ttf", S3 / "indiction-OFL.txt"),
                     {**{u: {"method": "parts", "base": "@" + b, "parts": ribbon(14, 506, 417, 417)} for u, b in (("uni04E8", "О"), ("uni04E9", "о"))},
                      **{u: {"method": "parts", "base": "@" + b, "keep_base": False,       # arms of Х on the lower stem of Т
                             "parts": [{"glyph": "@Х", "clip": [0, 455, 737, 900]}, {"glyph": "@Т", "clip": [205, -40, 450, 462]}]}
                         for u, b in (("uni04AE", "Х"), ("uni04AF", "х"))},
                      "uni20AE": {"method": "parts", "base": "@Т", "parts": ribbon(170, 486, 262, 322, 70) + ribbon(170, 486, 142, 202, 70)}},
                     regular=True, fill={c: {"mirror": [["Р", [-50, 330, 800, 900]], ["К", [-50, -50, 800, 335]]], "right": 720, "advance": 720} for c in "Яя"}, version="MN 0.2",
                     note="The original has no Я я, only a crossed circle in their place: they were put together from its own Р and К, mirrored.",
                     glyph_opts={u: {"anchor_base": "@У", "kern_lookalike": {"latin_twin": "@Х"}} for u in ("uni04AE",)}),
    "triodion": fam("Triodion", "Triodion MN", None, goo("Triodion"),
                    {**O_UNION, **izhitsa([15, 236, 537, 682], {"clip": [190, 0, 430, 300], "fit": [137, 0, 363, 300]}, [[177, 276], [324, 276], [309, 200], [191, 200]],
                                          [[178, 40], [314, 40], [296, -60], [290, -400], [206, -430], [200, -60]])}),
    "pochaevsk": fam("Pochaevsk", "Pochaevsk MN", None, goo("Pochaevsk"),
                     {**O_UNION, **izhitsa([34, 215, 522, 642], {"clip": [180, 0, 430, 280], "fit": [114, 0, 346, 280]}, [[158, 250], [302, 250], [286, 180], [172, 180]],
                                           [[140, 40], [280, 40], [262, -50], [256, -235], [180, -250], [166, -50]])},
                     fill={"Я": {"scale": 628 / 693, "dx": -4, "advance": 570}, "я": {"scale": 451 / 462, "dx": -12, "advance": 480}},
                     fill_from=goo("Monomakh")[1], fill_credit="Letters Я я: Copyright 2025 The Monomakh Project Authors (https://github.com/slavonic/Monomakh/)",
                     note="The original has no Я я, only an empty box in their place: they come from Monomakh, by the same project and under the same license."),
    "monomakh": fam("Monomakh", "Monomakh MN", None, goo("Monomakh"), {**O_UNION, **U_FROM_V}),
    "elisabethische": fam("Elisabethische", "Khatan MN", "Elizabetische", (FL + "elisabethische", LIB / "elisabethische/Elisabethische.ttf", None), {**U_FROM_V}, regular=True),
    # book serifs and clean sans
    "splav": fam("Splav", "Splav MN", None, hub("KidPudel/splav", "Splav-Regular.ttf", "OFL.txt"), {**O_UNION, **U_FROM_V}),
    "ledger": fam("Ledger", "Devter MN", "Ledger", goo("Ledger"), {**U_FROM_V}),
    "kaiseitokumin": fam("Kaisei Tokumin", "Kaisei Tokumin MN", None, goo("Kaisei Tokumin"), {**U_FROM_V}),
    "hinamincho": fam("Hina Mincho", "Hina Mincho MN", None, goo("Hina Mincho"), {**U_FROM_V}),
    "huninn": fam("Huninn", "Huninn MN", None, goo("Huninn"), {"uni04AF": {**U_FROM_V["uni04AF"], "round_end": True}}),
    "lineseedjp": fam("LINE Seed JP", "Ur Sans MN", None, goo("LINE Seed JP"), {**U_FROM_V}),        # LINE is a company trademark: the edition gets its own name
    "emine": fam("Emine", "Emine MN", None, hub("StefanPeev/Emine", "Emine-Regular.ttf", "OFL.txt"), {**U_FROM_V}),
    "allo": fam("AlloRU Variable", "Allo MN", None, hub("0nigiris/AlloRU", "AlloRUVariable.ttf", "OFL.txt"), {}),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=7)
