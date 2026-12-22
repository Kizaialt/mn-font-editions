"""Settings of the batch 10 editions (2026-12-22): 16 more - Soviet poster, marker, Caslon and other display, book, Japanese and code faces.

    python -P tools/make_batch10.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, pathlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from make_batch5 import O_UNION, U_FROM_V
from make_batch6 import fam, grid
from make_batch7 import comp
from make_batch8 import APACHE_NOTE, own, parts

S = pathlib.Path("D:/Claude/font-packs/sweep6")
UNLICENSE_NOTE = "CC0 1.0 (public domain dedication): no conditions. The original is in the public domain too (The Unlicense)."


def gh(repo, file, lic, folder=None):
    return "https://github.com/" + repo, S / (folder or "gh/" + repo.replace("/", "__")) / file, S / "lic" / lic


def gf(name, file, lic="OFL.txt", title=None):
    return "https://fonts.google.com/specimen/" + (title or name).replace(" ", "+"), S / "gf" / name.replace(" ", "").lower() / file, S / "gf" / name.replace(" ", "").lower() / lic


def no_gsub(f):
    """Douyin Sans: its GSUB table (vertical forms) is cut off in the original file and cannot be read."""
    del f["GSUB"]
    return True


def no_mark_filter(f):
    """Newsreader Cyr: three mark-to-mark lookups point to a mark filtering set that the file does not have."""
    for lk in f["GPOS"].table.LookupList.Lookup:
        if lk.LookupFlag & 16:
            lk.LookupFlag &= ~16
            lk.MarkFilteringSet = None
    return True


def post(base):
    """Permanent Marker draws У as a slanted Y: Ү is its V on an upright post"""
    return parts(base, {"glyph": "@V", "fit": [36, 235, 640, 757]}, {"poly": [[112, 330], [296, 330], [312, 180], [300, 45], [258, -18], [204, -32], [150, -8], [120, 62], [108, 180]]}, keep=False)


V = {**U_FROM_V}
SOVIET_TUGRIK = parts("@5", {"poly": [[20, 608], [554, 608], [554, 728], [20, 728]]}, {"poly": [[212, 0], [363, 0], [363, 728], [212, 728]]},
                      {"poly": [[105, 120], [470, 222], [470, 302], [105, 200]]}, {"poly": [[105, 285], [470, 387], [470, 467], [105, 365]]}, keep=False)
FAMS = {
    # display
    "neuesoviet": fam("PTF Neue Soviet", "Uildver MN", "PTF Neue Soviet", gh("zhuravlevb/neuesoviet", "PTFNeueSoviet-Regular.ttf", "zhuravlevb__neuesoviet__LICENSE.txt"),
                      {**V, "uni04AE": {"method": "v_stem_union", "base": "@V", "stem_ref": "@р"}, "uni20AE": SOVIET_TUGRIK}, regular=True,
                      prep=own("Copyright (c) 2023 Boris Zhuravlev, Copyright (c) 2016-2020 The Inter Project Authors")),
    "permanentmarker": fam("Permanent Marker", "Permanent Marker MN", None, ("https://github.com/maukur/PermanentMarkerCyrillic", S / "gh/maukur__PermanentMarkerCyrillic/PermanentMarker-Regular.otf", S / "gf/kosugi/LICENSE.txt"),
                           {**O_UNION, "uni04AE": post("@У"), "uni04AF": post("@у")}, license_note=APACHE_NOTE, regular=True),
    "douyinsans": fam("DouyinSans", "Davalgaa MN", "Douyin", gh("bytedance/fonts", "DouyinSansBold.ttf", "douyin.txt", "src"), V, regular=True, prep=no_gsub),
    "poppins": fam("Poppins Cyr", "Poppins MN", None, gh("alexburba/poppins-cyrillic-typeface", "PoppinsCyr-Bold.otf", "_poppins.txt"), V, regular=True),
    "childfunsans": fam("Child Fun Sans", "Child Fun Sans MN", None, gh("Des-Magmeta/ChildFunSans-Code", "ChildFunSans-Regular.ttf", "Des-Magmeta__ChildFunSans-Code__LICENSE.txt"), V, regular=True),
    "librecasloncondensed": fam("Libre Caslon Cyrillic Condensed", "Libre Caslon Condensed MN", None, gh("alexburba/Libre-Caslon-Cyrillic", "LibreCaslonCyrCondensed-Regular.otf", "_librecaslon.txt"), V, regular=True),
    "newsreader72": fam("Newsreader 72pt", "Newsreader Display MN", None, gh("alexburba/Newsreader-Cyrillic-Typeface", "NewsreaderCyr72pt-Regular.otf", "_newsreader.txt", "src"), V, regular=True, prep=no_mark_filter),
    "px512x16serif": fam("512x16Serif", "512x16 Serif MN", None, gh("alexfru/512_8", "512x16Serif.ttf", "../../sweep5/lic/selyodka.txt"),
                         {"uni04E8": grid("@О", 64, 768, [".#####."] * 2 + ["#.....#"] * 3 + ["#######"] * 2 + ["#.....#"] * 3 + [".#####."] * 2, 0),
                          "uni04E9": grid("@о", 64, 512, [".####."] * 2 + ["#....#"] + ["######"] * 2 + ["#....#"] + [".####."] * 2, 0), "uni04AE": comp("@Y", 0),
                          "uni04AF": grid("@у", 64, 512, ["###.###"] * 2 + [".#...#."] * 2 + ["..#.#.."] * 2 + ["...#..."] * 2 + ["..###.."] * 2, 0),
                          "uni20AE": grid("@T", 64, 768, ["#######"] * 2 + ["#..#..#", "...#..."] + [".#####."] * 2 + ["...#..."] + [".#####."] * 2 + ["...#..."] + ["..###.."] * 2, 0)},
                         license_note=UNLICENSE_NOTE, regular=True),
    # text
    "librecaslontext": fam("Libre Caslon Text Cyrillic", "Libre Caslon Text MN", None, gh("alexburba/Libre-Caslon-Cyrillic", "LibreCaslonTextCyrillic-Regular.otf", "_librecaslon.txt"), V, regular=True),
    "stixtwotext": fam("STIX Two Text", "Tomyo MN", "TM Math", ("https://fonts.google.com/specimen/STIX+Two+Text", S / "src/STIXTwoText-Regular.ttf", S / "gf/stixtwotext/OFL.txt"), V),
    "worksans": fam("Work Sans Cyr", "Work Sans MN", None, gh("alexburba/Work-Sans-Cyr-Typeface", "WorkSansCyr-Regular.otf", "_worksans.txt"), V),
    "ficus": fam("Ficus", "Ficus MN", None, gh("apshenichniy/ficus-font", "Ficus-Regular.ttf", "apshenichniy__ficus-font__OFL.txt", "src"), V, regular=True),
    "involve": fam("Involve", "Involve MN", None, gh("StefanPeev/Involve", "Involve-Regular.otf", "_involve.txt", "relx"), V),
    "kobzamono": fam("Kobza Mono", "Kobza Mono MN", None, gh("vitalii4reva/kobza-mono", "KobzaMono-Regular.ttf", "vitalii4reva__kobza-mono__OFL.txt"), V),
    # Japanese
    "bizudpgothic": fam("BIZ UDPGothic", "BIZ UDPGothic MN", None, gf("BIZ UDPGothic", "BIZUDPGothic-Regular.ttf"), V),
    "kosugi": fam("Kosugi", "Kosugi MN", None, gf("Kosugi", "Kosugi-Regular.ttf", "LICENSE.txt"), V, license_note=APACHE_NOTE),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=10)
