"""Settings of the batch 11 editions (2026-12-23).

    python -P tools/make_batch11.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, pathlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from make_batch5 import CAPS_U_FROM_V, O_UNION, U_FROM_V, Y_FROM_V
from make_batch6 import bars, fam, fit, grid
from make_batch7 import comp
from make_batch8 import ROUND, own, parts

S = pathlib.Path("D:/Claude/font-packs/sweep7")


def gh(repo, file, lic):
    return "https://github.com/" + repo, S / "gh" / repo.replace("/", "__") / file, S / "lic" / (lic + ".txt")


S8 = pathlib.Path("D:/Claude/font-packs/sweep8")


def g8(repo, file, static=False):
    """static: one style taken out of the variable font with fontTools instancer"""
    r = repo.replace("/", "__")
    return "https://github.com/" + repo, S8 / "static" / file if static else S8 / "gh" / r / file, S8 / "lic" / (r + ".txt")


V = {**U_FROM_V}


def church(cap, cut, foot, dx, tail):
    """Ү = the cup of Ѵ on the thick foot of Т (У has a thin foot), ү = ѵ with a tapered straight tail."""
    return {**O_UNION, "uni04AE": parts("@У", {"glyph": "@Ѵ", "fit": cap}, *([{"cut": [[-50, cut[0]], [1000, cut[0]], [1000, cut[1]], [-50, cut[1]]]}] if cut else []),
                                        {"glyph": "@Т", "clip": foot, "dx": dx}, keep=False), "uni04AF": parts("@ѵ", {"poly": tail})}


FAMS = {
    "besley": fam("Besley", "Besley MN", None, gh("indestructible-type/Besley", "Besley-Regular.ttf", "besley"), V, regular=True,
                  prep=own("Copyright 2022 The Besley Project Authors (https://github.com/indestructibletype/Besley)")),
    "tt2020d": fam("TT2020 Style D", "Nariin Bichmel MN", "TT2020", gh("ctrlcctrlv/TT2020", "TT2020StyleD-Regular.ttf", "tt2020"),
                   {"uni04E8": bars("@О", (95, 219, 500, 262)), "uni04E9": bars("@о", (106, 146, 488, 186)), "uni04AF": fit("@у", "@Y", (72, -200, 522, 377)),
                    "uni20AE": bars("@T", (108, 120, 488, 158), (108, 262, 488, 300), rotate=20)}, regular=True, redo="Өө",
                   note="The original's own Ө ө (ө is drawn as a tall theta) are kept unencoded as uni04E8.orig, uni04E9.orig; new ones take their place. No other glyph was altered."),
    # Church Slavonic
    "vilnius": fam("Vilnius", "Vilnius MN", None, gh("slavonic/Vilnius", "Vilnius-Regular.ttf", "vilnius"),
                   church([12, -20, 646, 527], (-30, -3), [150, -470, 520, 60], -76, [[181, 12], [272, 22], [246, -470], [214, -482]]), regular=True),
    "voskresensky": fam("Voskresensky", "Voskresensky MN", None, gh("slavonic/Voskresensky", "Voskresensky-Regular.ttf", "voskresensky"),
                        church([60, 150, 560, 642], None, [230, -140, 545, 165], -140, [[222, 12], [296, 12], [268, -540], [240, -552]]), regular=True),
    # pixels
    "shanwei16": fam("ShanWeiZhouHei 16", "ShanWeiZhouHei 16 MN", None, gh("yzdnn/ShanWeiZhouHei-16", "ShanWeiZhouHei-16.ttf", "shanwei"),
                     {"uni04E8": grid("@О", 64, 816, ["...#####...", "..#######..", ".##.....##.", ".#.......#.", "##.......##", "###########", "###########", "#.........#", "##.......##", ".#.......#.", ".##.....##.", "..#######..", "...#####..."], 64),
                      "uni04E9": grid("@о", 64, 560, ["..####..", ".######.", "##....##", "########", "########", "#......#", "##....##", ".######.", "..####.."], 64),
                      "uni04AE": grid("@У", 64, 816, ["#####...#####", "#####...#####", "..#.......#..", "..##.....##..", "...#.....#...", "...##...##...", "....#...#....", "....##.##....", ".....###.....", "......#......", "......#......", "...#######...", "...#######..."], 64),
                      "uni04AF": grid("@у", 64, 560, ["###...###", "###...###", ".#.....#.", ".##...##.", "..#...#..", "..##.##..", "...###...", "....#....", "..#####..", "..#####.."], 64),
                      "uni20AE": grid("@T", 64, 816, ["#######", "#######", "#..#..#", "#..#..#", "...#.##", "..###..", "##.#.##", "..###..", "##.#...", "...#...", "..###..", "..###.."], 0)}, regular=True),
    # second half: found in the search of every open-licence repository on GitHub
    "elastre": fam("Elastre", "Elastre MN", None, g8("hofaschen/elastre", "Elastre-Regular.ttf", True), V, regular=True),
    "shattered": fam("Howl Shattered Grotesque", "Howl Shattered Grotesque MN", None, g8("howlingFounts/ShatteredGrotesque", "HowlShatteredGrotesque-Regular.ttf"),
                     {"uni04E8": bars("@О", (110, 290, 640, 470)), "uni04E9": bars("@о", (100, 190, 515, 335)), "uni04AF": fit("@у", "@Y", (10, -240, 560, 575)),
                      "uni20AE": bars("@Т", (70, 390, 560, 500), (40, 240, 530, 350))}, regular=True),
    "pixelcode": fam("Pixel Code", "Pixel Code MN", None, g8("qwerasd205/PixelCode", "PixelCode.ttf"),
                     {"uni04E8": grid("@О", 112, 784, [".###.", "#...#", "#...#", "#####", "#...#", "#...#", ".###."]),
                      "uni04E9": grid("@о", 112, 560, [".###.", "#...#", "#####", "#...#", ".###."]),
                      "uni04AF": grid("@у", 112, 560, ["#...#", "#...#", ".#.#.", ".#.#.", "..#..", "..#..", "..#.."]),
                      "uni20AE": grid("@T", 112, 784, ["#####", "..##.", ".##..", "..##.", ".##..", "..#..", "..#.."])}, regular=True),
    "fliegemono": fam("Fliege Mono", "Fliege Mono MN", None, g8("PavelLaptev/Fliege-mono", "FliegeMono-Regular.ttf", True), V, regular=True),
    "pelagiad": fam("Pelagiad", "Domog MN", "Pelagiad", g8("Isaskar/Pelagiad", "Pelagiad.ttf"), V, regular=True),
    "epistle": fam("Epistle", "Epistle MN", None, g8("eliheuer/epistle", "Epistle-Regular.ttf"), V, regular=True,
                   prep=own("Copyright 2018 The Wilmette Project Authors")),
    "knmaiyuan": fam("KN Maiyuan", "KN Maiyuan MN", None, g8("maoken-fonts/KNMaiyuan", "KNMaiyuan-Regular.ttf"), ROUND, regular=True),
    "knbobohei": fam("KN Bobohei", "KN Bobohei MN", None, g8("maoken-fonts/KNBobohei", "KNBobohei-Bold.ttf"), V, regular=True),
    "knyuanmo": fam("KN Yuanmo SC", "KN Yuanmo MN", None, g8("maoken-fonts/KNYuanmo", "KNYuanmo-Regular.ttf"), V, regular=True),
    "outward": fam("Outward", "Shakhuu MN", "Outward", g8("raoulaudouin/outward", "outward-block.ttf"), V, regular=True),
    "tdatext": fam("TDAText", "Televiz MN", "TDAText", g8("tinelix/TDAText", "TDAText.ttf"),
                   {"uni04E8": grid("@О", 50, 700, ["..######.."] * 2 + [".##....##."] * 2 + ["##......##"] * 2 + ["##########"] * 2 + ["##......##"] * 2 + [".##....##."] * 2 + ["..######.."] * 2, 50),
                    "uni04E9": grid("@о", 50, 500, [".#######."] * 2 + ["##.....##"] * 2 + ["#########"] * 2 + ["##.....##"] * 2 + [".#######."] * 2, 100),
                    "uni04AF": grid("@у", 50, 500, ["##......##"] * 2 + [".##....##."] * 2 + ["..##..##.."] * 2 + ["...####..."] * 2 + ["....##...."] * 6, 50),
                    "uni20AE": grid("@T", 50, 700, ["##########"] * 2 + ["....##...."] * 2 + ["....####..", "..######..", "..####....", "....##....", "....####..", "..######..", "..####...."] + ["....##...."] * 3, 50)}, regular=True),
    "lanzepike": fam("Lanze Pike", "Lanze Pike MN", None, g8("dimgrenev/lanze", "LanzePike-Regular.ttf", True), V, regular=True),
    "lanzehalberd": fam("Lanze Halberd", "Lanze Halberd MN", None, g8("dimgrenev/lanze", "LanzeHalberd-Regular.ttf", True), V, regular=True),
    "anticva": fam("Anticva", "Anticva MN", None, g8("KonstatinKrastev/Anticva-Font", "Anticva-Regular.otf"), {"uni04AF": comp("@y")}, regular=True),
    "nyanblock": fam("NyanBlockFont", "NyanBlock MN", None, g8("MCNeko-Forum/NyanBlockFont", "NyanBlockFont-Light.ttf"),
                     {"uni04E8": bars("@О", (44, 208, 425, 236)), "uni04E9": bars("@о", (46, 112, 290, 136)), "uni04AF": fit("@у", "@Y", (30, -110, 308, 280)),
                      "uni20AE": bars("@Т", (140, 225, 360, 250), (140, 140, 360, 165), rotate=20)}, regular=True),
    "marginalis": fam("Marginalis", "Temdeg MN", "Marginalis", g8("Bloorgard/marginalis", "Marginalis-Regular.ttf"), {"uni04AF": comp("@y")}, regular=True),
    "sangha": fam("Sangha", "Sangha MN", None, g8("seslanna/sangha", "sangha.ttf"), {"uni04AF": fit("@у", "@Y", (90, -547, 1206, 902))}, regular=True),
    "rishaneo": fam("Risha Neo", "Risha Neo MN", None, g8("isamirivers/Risha-Neo", "RishaNeo.ttf"), {**Y_FROM_V, **CAPS_U_FROM_V}, regular=True, ccw=True,
                    prep=own("Copyright (c) 2023 IsamiRi (https://isamiri.ru)")),
    "peacesans": fam("Peace Sans", "Peace Sans MN", None, g8("ryadovoys/peace-sans", "PeaceSans.otf"), V, regular=True),
    "architun": fam("Architun", "Architun MN", None, g8("Bronnel721/Architun", "ArchitunMedium.ttf"),
                    {"uni04AE": {**Y_FROM_V["uni04AE"], "round_end": True}, **ROUND}, regular=True),
    "loranthus": fam("Loranthus", "Tsetsgen MN", "Loranthus", g8("mklaabs/loranthus-font", "Loranthus.ttf"), ROUND, regular=True,
                     prep=own("Copyright(c) 2024, MKLabs Co., Ltd., with Reserved Font Name _Loranthus_.")),
    "ntsomic": fam("NT Somic", "NT Somic MN", None, g8("nnttttyyppee/NT-Somic", "NTSomic-Regular.ttf", True), V, regular=True, ccw=True),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=11)
