"""Settings of the batch 13 editions (2026-12-23).

    python -P tools/make_batch13.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from make_batch5 import CAPS_U_FROM_V, U_FROM_V, Y_FROM_V
from make_batch6 import bars, fam, fit, grid
from make_batch7 import comp
from make_batch8 import ROUND, parts
from make_batch12 import gh

V = {**U_FROM_V}
CAPS = {"uni04AF": comp("@y")}                                   # capitals only: ү is a second Ү
PEN = {"uni04AE": {**Y_FROM_V["uni04AE"], "round_end": True}, "uni04AF": {**CAPS_U_FROM_V["uni04AF"], "round_end": True}}      # У = Latin Y, round pen


def owner(line):
    """The font's own copyright field is empty or only names the licence: put the line of the licence file there."""
    def go(f):
        for r in [r for r in f["name"].names if r.nameID == 0]:
            f["name"].removeNames(0, r.platformID, r.platEncID, r.langID)
        f["name"].setName(line, 0, 3, 1, 0x409)
        return True
    return go


def flosser(f):
    """Ё of the original is drawn as Й: use the shape of its own ё (capitals only, same size)."""
    import copy
    f["glyf"]["uni0401"] = copy.deepcopy(f["glyf"]["uni0451"])
    f["hmtx"]["uni0401"] = f["hmtx"]["uni0451"]
    return True


def tihana(f):
    """Every letter is swapped for a random variant (rand); only the variants of О о have a kerning class as second letter. Give it to О о too, so Ө ө take it over."""
    st = f["GPOS"].table.LookupList.Lookup[0].SubTable[0].ClassDef2.classDefs
    st["uni041E"], st["uni043E"] = st["O"], st["o"]
    return True


def orbit(f):
    """A few outlines (S s $) do not start at their left side bearing: move them there, where programs draw them."""
    owner('Copyright (c) 2026 SynapseNode, with Reserved Font Name "SynapseNode Orbit".')(f)
    for n in f.getGlyphOrder():
        g, (w, lsb) = f["glyf"][n], f["hmtx"][n]
        if g.numberOfContours > 0 and g.xMin != lsb:
            g.coordinates.translate((lsb - g.xMin, 0))
            g.recalcBounds(f["glyf"])
    return True


def gdef(f):
    """The version field of the GDEF table is empty in the original: browsers would drop the table."""
    f["GDEF"].table.Version = 0x00010000
    return True


def box(x0, y0, x1, y1):
    return {"cut": [[x0, y0], [x0, y1], [x1, y1], [x1, y0]]}


def ribbon3d(*b):
    """Flosser: a bar with its own outline and shadow, laid over the letter"""
    return [q for f in b for q in (box(*f), {"glyph": "@–", "fit": list(f)})]


# the round letter of Flosser with the two holes of its own 8
FLO = parts("@О", box(312, 166, 564, 560), {"glyph": "@8", "clip": [312, 166, 564, 560]})

FAMS = {
    "flosser": fam("Flosser", "Flosser MN", None, gh(9, "vladimirnikolic1/Flosser", "Flosser.ttf"),
                   {"uni04E8": FLO, "uni04E9": {**FLO, "base": "@о"}, "uni04AF": comp("@y"), "uni20AE": parts("@Т", *ribbon3d((110, 275, 625, 395), (110, 115, 625, 235)))}, regular=True, prep=flosser,
                   note="Ё, drawn as Й in the original, now has the shape of the font's own ё. No other glyph was altered."),
    "morana": fam("Morana", "Uvul MN", "Morana", gh(9, "VeskoRadic/morana-font", "morana.otf"), {"uni04AF": fit("@у", "@Y", (30, -200, 528, 498))}, regular=True),
    "tihana": fam("Tihana", "Tihana MN", None, gh(9, "VeskoRadic/tihana-font", "tihana.otf"), PEN, regular=True, prep=tihana),
    "virilica": fam("Virilica", "Virilica MN", None, gh(9, "VeskoRadic/virilica-font", "virilica.otf"), PEN, regular=True,
                    prep=owner("Copyright (c) 2020. Vesko Radic")),
    "ringlink": fam("Ring Link", "Ring Link MN", None, gh(9, "dsochakov/Ring", "RingLink-Regular.otf"), {"uni04AF": fit("@у", "@Y", (35, -482, 481, 984))}, regular=True,
                    prep=owner("Copyright 2024 The Ring Project Authors (https://github.com/dsochakov/Ring)")),
    "zenkakustencil": fam("Zen Kaku Stencil", "Zen Kaku Stencil MN", None, gh(9, "klxuyfk/zen-kaku-stencil", "ZenKakuStencil-Regular.ttf"), V, regular=True),
    "chancerycursive": fam("Chancery Cursive", "Chancery Cursive MN", None, gh(9, "vonglurt/chancerycursive", "ChanceryCursive-Regular.ttf"), V, regular=True,
                           license_note="MIT License (the author also offers the OFL, without a Reserved Font Name)."),
    "propensity": fam("Propensity", "Propensity MN", None, gh(9, "propensive/propensity", "Propensity-Regular.ttf"), V, regular=True),
    "chekharda": fam("OT Chekharda", "Kharail MN", "OT Chekharda", gh(9, "agasyanc/chekharda-font", "OTChekharda-BoldItalic.ttf"), {"uni04AF": fit("@у", "@Y", (34, -267, 640, 518))}, regular=True),
    "septemvri": fam("Septemvri", "Yesdugeer MN", "Septemvri", gh(9, "YasenVN/septemvri", "Septemvri.ttf"), CAPS, regular=True, ccw=True,
                     prep=owner('Copyright (c) 2025, YasenVN, with Reserved Font Name "Septemvri".')),
    "synapseorbit": fam("SynapseNode Orbit", "Sansar MN", "SynapseNode Orbit", gh(9, "SynapseNode/Orbit", "SynapseNode-Orbit.ttf"), {"uni04AF": fit("@у", "@Y", (36, -198, 790, 549))}, regular=True, ccw=True, prep=orbit),
    "vtfviewer": fam("VTF Viewer", "Uzegch MN", "VTF Viewer", gh(9, "Bloorgard/Empty-Fonts-Viewer", "VTFViewer-Regular.otf"), V, regular=True, prep=gdef),
    "eightmile": fam("Eight Mile Sans", "Eight Mile Sans MN", None, gh(9, "IbiliAze/eight-mile-sans", "EightMileSans-Regular.ttf"), V, regular=True),
    # pixels
    "pattyconsole": fam("Patty Console", "Patty Console MN", None, gh(9, "AWikia/PattyConsole", "patty-console.ttf"),
                        {"uni04E8": grid("@О", 512 / 3, 1536, [".####."] + ["##..##"] * 3 + ["######"] + ["##..##"] * 3 + [".####."], 512 / 3),
                         "uni04E9": grid("@о", 512 / 3, 1024, [".####.", "##..##", "######", "##..##", "##..##", ".####."]),
                         "uni04AF": grid("@у", 512 / 3, 1024, ["##..##"] * 4 + [".####."] + ["..##.."] * 3 + [".####."]),
                         "uni20AE": grid("@Т", 512 / 3, 1536, ["######", "#.##.#", "..##.#", "..####", "####..", "..####", "####..", "..##..", ".####."], 512 / 3)}, regular=True),
    "lexis": fam("Lexis", "Lexis MN", None, gh(9, "damianvila/font-lexis", "Lexis-Regular.ttf"),
                 {"uni04E8": grid("@О", 128, 896, [".###.", "#...#", "#...#", "#####", "#...#", "#...#", ".###."]),
                  "uni04E9": grid("@о", 128, 640, [".###.", "#...#", "#####", "#...#", ".###."]),
                  "uni04AF": grid("@у", 128, 640, ["#...#", "#...#", ".#.#.", ".#.#.", "..#..", "..#.."]),
                  "uni20AE": grid("@T", 128, 896, ["#####", "..##.", ".##..", "..##.", ".##..", "..#..", "..#.."])}, regular=True,
                 license_note="CC0 1.0: public domain, no conditions."),
    "eryamincho": fam("Erya Mincho", "Toli Bichig MN", "Erya Mincho", gh(9, "Kaohaaa/EryaMincho", "EryaMincho.ttf"),
                      {"uni04AF": grid("@у", 1000 / 17, 7000 / 17, ["###.###", ".#...#.", ".#...#.", "..#.#..", "..#.#..", "...#...", "...#...", "...#...", "..###.."]),
                       "uni20AE": grid("@Т", 1000 / 17, 10000 / 17, ["#########", "#...#...#", "....#.##.", "....##...", "..###....", "....#.##.", "....##...", "..###....", "....#....", "...###..."])}, regular=True),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=13)
