"""Settings of the batch 6 editions (2026-12-22): 30 more styles - blackletter, pencil, tape, typewriter, dots, pixels...

    python -P tools/make_batch6.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, pathlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from make_batch5 import CAPS_U_IS_Y, CAPS_U_FROM_V, FL, GF, LIB, O_UNION, U_FROM_V, Y_FROM_V

S3 = pathlib.Path("D:/Claude/font-packs/sweep3")
GOO, HUB = S3 / "gf", S3 / "gh"
CC0 = HUB / "pelmeniboiler__selyodka/LICENSE"
CC0_NOTE = "CC0 1.0 (public domain dedication): no conditions."


def hub(repo, file, lic=None):
    d = HUB / repo.replace("/", "__")
    return "https://github.com/" + repo, d / file, d / lic if lic else d


def goo(name):
    d = GOO / name.replace(" ", "")
    return GF + name.replace(" ", "+"), d / (name.replace(" ", "") + "-Regular.ttf"), d / "OFL.txt"


def grid(base, px, top, rows, left=0):
    return {"method": "pixel_map", "base": base, "px": px, "top": top, "left": left, "rows": rows}


def dots(base, top, rows):
    return {"method": "parts", "base": base, "keep_base": False, "note": "set on the font's own dot grid",
            "parts": [{"dots": rows, "px": 100, "top": top, "left": 50, "r": 50}]}


def bars(base, *fits, rotate=0, glyph="@–"):
    """The font's own dash as the bar(s), so the new strokes keep its texture."""
    return {"method": "parts", "base": base, "parts": [{"glyph": glyph, "fit": list(f), "rotate": rotate} for f in fits]}


def fit(base, glyph, box):
    return {"method": "parts", "base": base, "keep_base": False, "parts": [{"glyph": glyph, "fit": list(box)}]}


def fam(name, new, rfn, src3, builds=None, **opts):
    up, src, lic = src3
    return (name, new, rfn, up, src, lic, builds or {}, opts)


PEN = {"stem_slant": 0.5, "round_end": True}          # handwriting: the tail follows the pen, round end
# blackletter Ү ү: two broken strokes that meet in one straight stem with a pointed foot (the font's own У у are closed bowls with a tail)
KJV_U = [[33, 540], [123, 624], [208, 540], [208, 300], [273, 232], [338, 300], [338, 540], [423, 624], [513, 540], [468, 500], [468, 250],
         [338, 110], [338, -130], [273, -190], [208, -130], [208, 110], [78, 250], [78, 500]]
KJV_Y = [[20, 725], [140, 835], [262, 735], [262, 480], [360, 385], [458, 480], [458, 735], [580, 835], [700, 725], [650, 675], [650, 420],
         [455, 230], [455, 85], [520, 45], [420, -30], [360, 0], [300, -30], [200, 45], [265, 85], [265, 230], [70, 420], [70, 675]]
T_PIX = ["....##", "....##.##", "....####", "..####", ".##.##.##", "....####", "..####", ".##.##", "....##"]
FAMS = {
    # hand, brush and texture
    "kjv1611": fam("KJV1611", "KJV1611 MN", None, (FL + "kjv-1611", LIB / "kjv-1611/KJV1611.otf", LIB / "kjv-1611/LICENSE.txt"),
                   {"uni04E8": {"method": "parts", "base": "@О", "parts": [{"poly": [[150, 372], [900, 372], [900, 440], [150, 440]]}]},
                    "uni04E9": O_UNION["uni04E9"], "uni04AE": {"method": "parts", "base": "@У", "keep_base": False, "parts": [{"poly": KJV_Y}],
                                           "holes": [[[512, 440], [512, 700], [540, 700], [540, 468]]]},
                    "uni04AF": {"method": "parts", "base": "@v", "keep_base": False, "parts": [{"poly": KJV_U}]}}),
    "lisalagrande": fam("Lisa la Grande", "Lisa la Grande MN", None, hub("GSemenenkov/lisa-la-grande", "LisalaGrande-Regular.ttf", "OFL.txt"),
                        {"uni04E8": bars("@О", (110, 345, 712, 387)), "uni04E9": bars("@о", (70, 238, 512, 278)),
                         "uni04AF": fit("@у", "@Y", (15, -245, 575, 524)),
                         "uni20AE": bars("@T", (152, 270, 612, 312), (152, 410, 612, 452), rotate=18)}),
    "crosspathhand": fam("Crosspath Hand", "Crosspath Hand MN", None, hub("victorpapou/crosspath-hand", "CrosspathHand-Regular.ttf"), {**O_UNION, **U_FROM_V}),
    "tedeev": fam("Tedeev", "Temdeglel MN", "Tedeev", hub("silentbay/Tedeev", "Tedeev.otf"),
                  {**O_UNION, "uni04AF": {"method": "v_stem_union", "base": "@v", "stem_ref": "@р", "stem_width": 150, "descender": -900, **PEN},
                   "uni04AE": {"method": "parts", "base": "@У", "keep_base": False,
                               "parts": [{"glyph": "@v", "fit": [330, 760, 1800, 2160]}, {"poly": [[375, 760], [450, 960], [615, 960], [150, 0], [-10, 0]]}]},
                   "uni20AE": {"method": "parts", "base": "@О", "keep_base": False,      # its Т ends in a long flourish: made of the pen's own / and dashes
                               "parts": [{"glyph": "@/", "fit": [420, 0, 1330, 1950]}, {"glyph": "@-", "fit": [640, 1840, 2020, 2060]},
                                         {"glyph": "@-", "fit": [330, 560, 1330, 740], "rotate": 8}, {"glyph": "@-", "fit": [480, 930, 1480, 1110], "rotate": 8}]}},
                  regular=True, ccw=True),
    "pirogov": fam("Pirogov", "Zakhia MN", "Pirogov", hub("silentbay/Pirogov", "Pirogov.otf"),
                   {**O_UNION, "uni04AE": {**Y_FROM_V["uni04AE"], "stem_width": 160, **PEN},
                    "uni04AF": {"method": "v_stem_union", "base": "@v", "stem_ref": "@р", "stem_width": 160, "descender": -520, **PEN}, "uni20AE": {"base": "@Т"}}, regular=True),
    "greatvibes": fam("Great Vibes", "Great Vibes MN", None, goo("Great Vibes"),
                      {"uni04E8": {**O_UNION["uni04E8"], "bar_thickness": 30}, "uni04E9": {**O_UNION["uni04E9"], "bar_thickness": 20, "bar_inset": 0.1},
                       "uni04AE": {**Y_FROM_V["uni04AE"], "stem_width": 60, **PEN},
                       "uni04AF": {"method": "v_stem_union", "base": "@v", "stem_ref": "@р", "stem_width": 42, **PEN}},
                      version="MN 0.2", glyph_opts={"uni04E9": {"alternates": ["uni043E.alt2", "uni043E.alt05"]}, "uni04AE": {"kern_lookalike": {"with_alternates": True}}}),
    "comicrelief": fam("Comic Relief", "Comic Relief MN", None, goo("Comic Relief"), {**Y_FROM_V, **U_FROM_V}, ccw=True),
    "iansui": fam("Iansui", "Iansui MN", None, goo("Iansui"), {**U_FROM_V}),
    # typewriter, drafting, dots, pixels
    "tt2020b": fam("TT2020 Style B", "Bichmel MN", "TT2020", (FL + "tt2020-style-b", LIB / "tt2020-style-b/TT2020StyleB-Regular.ttf", LIB / "tt2020-style-b/LICENSE.txt"),
                   {"uni04E8": bars("@О", (60, 230, 508, 320)), "uni04E9": bars("@о", (75, 165, 495, 243)), "uni04AF": fit("@у", "@Y", (24, -190, 552, 449)),
                    "uni20AE": bars("@T", (92, 105, 472, 175), (92, 255, 472, 325), rotate=20)}, regular=True, redo="Өө", note="The original's own Ө ө (ө is drawn as a tall theta) are kept unencoded as uni04E8.orig, uni04E9.orig; new ones take their place. No other glyph was altered."),
    "gostrus": fam("GOSTRUS Type A", "Zurag MN", "GOSTRUS", (FL + "gostrus-type-a", LIB / "gostrus-type-a/GTRS_RtpA.ttf", LIB / "gostrus-type-a/GTRS_License.txt"), {**U_FROM_V}, regular=True, version="MN 0.2"),
    "fivebyseven": fam("5by7", "Tsegen MN", "5by7", (FL + "5by7", LIB / "5by7/5by7.ttf", LIB / "5by7/Open Font License.txt"),
                       {"uni04E8": dots("@О", 700, [".###.", "#...#", "#...#", "#####", "#...#", "#...#", ".###."]),
                        "uni04E9": dots("@о", 500, [".###.", "#...#", "#####", "#...#", ".###."]),
                        "uni04AF": dots("@v", 500, ["#...#", ".#.#.", "..#..", "..#..", "..#.."]),
                        "uni20AE": dots("@T", 700, ["#####", "..#.#", ".###.", "#.#.#", ".###.", "#.#..", "..#.."])}),
    "pixcyrillic": fam("Pix Cyrillic", "Pix Cyrillic MN", None, hub("lotva/pix-cyrillic", "PixCyrillic.ttf"),
                       {"uni04E8": grid("@О", 64, 704, ["..######", ".########", ".##....##", ".##....##", ".########", ".########", ".##....##", ".##....##", ".##....##", ".########", "..######"]),
                        "uni04E9": grid("@о", 64, 512, ["..####", ".######", ".##..##", ".######", ".######", ".##..##", ".######", "..####"]),
                        "uni04AF": grid("@v", 64, 512, [".##..##"] * 4 + [".######", "..####"] + ["...##"] * 5),
                        "uni20AE": grid("@T", 64, 704, [".########"] * 2 + T_PIX)}),
    "selyodka": fam("Selyodka", "Selyodka MN", None, hub("pelmeniboiler/selyodka", "Selyodka-Bold.ttf", "LICENSE"),
                    {"uni04E8": grid("@О", 50, 650, ["..######"] + [".##....##"] * 5 + [".########"] + [".##....##"] * 5 + ["..######"]),
                     "uni04E9": grid("@о", 50, 350, ["...#####", "..##...##", ".##.....##", ".#########", ".##.....##", "..##...##", "...#####"]),
                     "uni04AF": grid("@v", 50, 350, ["####.####", ".##...##", ".##...##", "..##.##", "..##.##", "...###", "...##", "...##", "...##", "...##", "..####"]),
                     "uni20AE": grid("@T", 50, 650, ["##########", "##..##..##", "##..##..##", "....##", "....##..##", "....####", "..####", "##..##..##", "....####", "..####", "##..##", "....##", "..######"])},
                    regular=True, license_note=CC0_NOTE),
    # techno, blocks, rounds
    "hooskai": fam("Hooskai Chamfered Square", "Talst MN", "Hooskai Chamfered Square", hub("SiberiaHusky/Hooskai-Chamfered-Square", "HooskaiChamferedSquare-Regular.ttf"), {**CAPS_U_IS_Y}, ccw=True),
    "gran": fam("Gran", "Gran MN", None, hub("ungurenko/gran-font", "Gran-Regular.ttf"), {**U_FROM_V}),
    "pustopin": fam("Pusto Pin", "Tovch MN", "Pusto Pin", hub("Bloorgard/pusto-pin", "PustoPin-Regular.otf"), {**CAPS_U_IS_Y}),
    "coddyround": fam("Coddy Round", "Coddy Round MN", None, hub("coddytech/coddy-round", "CoddyRound-Regular.ttf", "OFL.txt"),
                      {"uni04AF": {"method": "component", "base": "@Y", "dy": -353}}),       # cap height 1434 = x-height 1081 + descender
    "shalymenovblock": fam("Shalymenov Block", "Shalymenov Block MN", None, hub("alexander-shalymenov/shalymenov-block", "ShalymenovBlock-Regular.ttf", "OFL.txt"),
                           {"uni04AF": {"method": "component", "base": "@Y", "dy": -160}}),
    "bananabrick": fam("Banana Brick", "Banana Brick MN", None, (FL + "banana-brick", LIB / "banana-brick/BBrick.ttf", LIB / "banana-brick/OFL.txt"), {**CAPS_U_IS_Y}),
    "boxfontround": fam("Boxfont Round", "Boxfont Round MN", None, (FL + "boxfont-round", LIB / "boxfont-round/Boxfont Round.ttf", CC0), {**U_FROM_V}, license_note=CC0_NOTE),
    "melotype": fam("MeloType", "MeloType MN", None, hub("ProjectMeloDRAMa/MeloType", "MeloType-Regular.ttf"), {**U_FROM_V}, license_note=CC0_NOTE),
    "nambli": fam("Nambli", "Nambli MN", None, hub("Tor-Production/nambli-font", "Nambli-Regular.ttf"), {**U_FROM_V}),
    "baumans": fam("Baumans", "Barilga MN", "Baumans", hub("cyrealtype/Baumans-Cyrillic", "Baumans-Regular.ttf"), {**U_FROM_V}),
    "zenmarugothic": fam("Zen Maru Gothic", "Zen Maru Gothic MN", None, goo("Zen Maru Gothic"), {**U_FROM_V}),
    "rocknrollone": fam("RocknRoll One", "RocknRoll One MN", None, goo("RocknRoll One"), {**U_FROM_V}),
    # serifs and classics
    "ambidexter": fam("Ambidexter", "Khosgar MN", "Ambidexter", hub("egaindahouse/Ambidexter", "Ambidexter_Regular.otf", "OFL.txt"),
                      {**O_UNION, "uni04AE": {**Y_FROM_V["uni04AE"], "stem_width": 125}, "uni04AF": {**U_FROM_V["uni04AF"], "stem_width": 100}}),
    "shafarik": fam("Shafarik", "Shafarik MN", None, goo("Shafarik"),          # its Latin is a light serif: use the bold izhitsa instead
                    {**O_UNION, "uni04AE": {"method": "y_from_v_stem", "base": "@Ѵ", "stem_ref": "@І", "stem_width": 130},
                     "uni04AF": {"method": "v_stem_union", "base": "@ѵ", "stem_ref": "@р", "stem_width": 92}}),
    "znikomit": fam("Znikomit No25", "Nimgen MN", "Znikomit", (FL + "znikomit-no25", LIB / "znikomit-no25/ZnikomitNo25.otf", LIB / "znikomit-no25/OFL_License.txt"), {**U_FROM_V}, regular=True),
    "constantine": fam("Constantine", "Khaan MN", "Constantine", (FL + "constantine", LIB / "constantine/Constantine.ttf", LIB / "constantine/SIL Open Font License.txt"), {**CAPS_U_FROM_V}),
    "lapidar": fam("Lapidar-Ewallee", "Lapidar Ewallee MN", None, hub("Ewallee/lapidar-ewallee-font", "LapidarEwallee[wght].ttf"),
                   {"uni04AF": {"method": "v_stem_serif", "base": "@v", "stem_ref": "@р"}}, ccw=True),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=6)
