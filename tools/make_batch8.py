"""Settings of the batch 8 editions (2026-12-22): 34 more - 3D letters, typewriters, carved initials, poster capitals, pixels, book faces...

    python -P tools/make_batch8.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, pathlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from make_batch5 import CAPS_U_IS_Y, FL, GF, LIB, O_UNION, U_FROM_V
from make_batch6 import fam, grid
from make_batch7 import MIT_NOTE, comp

S4 = pathlib.Path("D:/Claude/font-packs/sweep4")
APACHE_NOTE = "Apache License 2.0: free to use, change and share; keep the notices."
ROUND = {"uni04AF": {**U_FROM_V["uni04AF"], "round_end": True}}


def goo(name, lic="OFL.txt"):
    d = S4 / "gf" / name.lower().replace(" ", "")
    return GF + name.replace(" ", "+"), d / (name.replace(" ", "") + "-Regular.ttf"), d / lic


def hub(repo, file, lic="LIC_OFL.txt"):
    d = S4 / "gh" / repo.replace("/", "__")
    return "https://github.com/" + repo, d / file, d / lic


def mash(n):
    return ("https://github.com/fishkavobla/mashinka-font", *hub("fishkavobla/mashinka-font", f"Mashinka{n}Print.ttf", f"{n}.txt")[1:])


def parts(base, *p, keep=True, **kw):
    return {"method": "parts", "base": base, "keep_base": keep, "parts": list(p), **kw}


def bars(base, *fits, rotate=0, glyph="@–"):
    return parts(base, *[{"glyph": glyph, "fit": list(f), "rotate": rotate} for f in fits])


def fit(base, glyph, box, **kw):
    return parts(base, {"glyph": glyph, "fit": list(box)}, keep=False, **kw)


def slab(x0, y0, x1, y1, h):
    """A straight bar from (x0, y0) to (x1, y1), h thick."""
    return {"poly": [[x0, y0 - h / 2], [x0, y0 + h / 2], [x1, y1 + h / 2], [x1, y1 - h / 2]]}


def strand(x0, x1, y0, y1):
    """Vertograd's own strand: thin line on top, white, heavy shaded line below."""
    q = lambda a, b: [[x0, y0 + a], [x0, y0 + b], [x1, y1 + b], [x1, y1 + a]]       # noqa: E731
    return [{"cut": q(-22, 22)}, {"poly": q(15, 21)}, {"poly": q(-22, -5)}]


def own(line):
    """The copyright line stands only in the licence file: also put it into the font."""
    def go(f):
        if not f["name"].getDebugName(0):
            f["name"].setName(line, 0, 3, 1, 0x409)
            return True
    return go


def yo_caps(f):
    """GNUTypewriter has ё but no Ё: Е with the dots of ё."""
    from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphCoordinates
    from fontTools.ttLib.tables import ttProgram
    import array
    gl, cm = f["glyf"], f.getBestCmap()
    if 0x401 in cm:
        return False
    big, small, plain = gl[cm[0x415]], gl[cm[0x451]], gl[cm[0x435]]
    top = plain.yMax if hasattr(plain, "yMax") else 0
    pts, flags, ends = [], [], []

    def add(g, keep, dx, dy):
        co, en, fl = g.getCoordinates(gl)
        s = 0
        for e in en:
            c = list(co[s:e + 1])
            if keep(c):
                pts.extend((round(x + dx), round(y + dy)) for x, y in c)
                flags.extend(fl[s:e + 1])
                ends.append(len(pts) - 1)
            s = e + 1
    add(big, lambda c: True, 0, 0)
    dots = lambda c: min(y for _, y in c) > top - 15        # noqa: E731
    add(small, dots, 0, big.yMax - top)
    g = Glyph()
    g.numberOfContours, g.coordinates, g.flags, g.endPtsOfContours = len(ends), GlyphCoordinates(pts), array.array("B", flags), ends
    g.program = ttProgram.Program()
    g.program.fromBytecode(b"")
    f.setGlyphOrder(f.getGlyphOrder() + ["uni0401"])
    gl.glyphs["uni0401"] = g
    gl.glyphOrder = f.getGlyphOrder()
    g.recalcBounds(gl)
    f["hmtx"].metrics["uni0401"] = (f["hmtx"][cm[0x415]][0], g.xMin)
    for t in f["cmap"].tables:
        if t.isUnicode():
            t.cmap[0x401] = "uni0401"
    return True


CHURCH_U = lambda cap, foot, dx, lo, tail: {        # noqa: E731    Ү = the cup of Ѵ on the foot of Т, ү = ѵ with a tapered straight tail
    "uni04AE": parts("@У", {"glyph": "@Ѵ", "fit": cap}, {"glyph": "@Т", "clip": foot, "dx": dx}, keep=False), "uni04AF": parts(lo, {"poly": tail})}
WIDE_Y = ["#.......#", ".#.....#.", "..#...#..", "...#.#...", "....#....", "....#....", "....#....", "....#....", "....#...."]
OGLAVIE_O = parts("@О", {"cut": [[20, 362], [340, 362], [340, 438], [20, 438]]}, slab(12, 400, 347, 400, 44))
OGLAVIE_U = parts("@У", {"glyph": "@Ѵ", "fit": [27, 300, 326, 808]}, {"glyph": "@Т", "clip": [200, -5, 320, 420], "dx": -125}, keep=False)
CATH_O = parts("@О", {"poly": [[90, 382], [155, 382], [155, 420], [90, 420]]})
CATH_U = parts("@У", {"glyph": "@Ѵ", "fit": [5, 330, 224, 806]}, {"cut": [[-20, 300], [240, 300], [240, 343], [-20, 343]]},     # without the hairline foot of Ѵ
               {"glyph": "@Т", "clip": [55, -5, 200, 420], "dx": -31}, keep=False)
VERT_O = parts("@О", *strand(178, 504, 480, 480))
VERT_U = parts("@У", {"glyph": "@Х", "clip": [0, 440, 800, 1010]}, {"cut": [[411, 536], [406, 505], [398, 430], [830, 430], [830, 536]]},     # the strand that runs on to the right foot of Х
               {"glyph": "@Т", "clip": [400, -20, 730, 640], "fit": [240, -12, 536, 520], "knock": True}, keep=False)

FAMS = {
    # poster and display
    "rampartone": fam("Rampart One", "Rampart One MN", None, goo("Rampart One"),
                      {"uni04E8": fit("@О", "@Θ", (150, -67, 842, 772), ref_x0=150),
                       "uni04E9": parts("@о", {"cut": [[376, 236], [526, 249], [526, 313], [376, 300]]}, ref_x0=244),
                       "uni04AF": fit("@v", "@Y", (-22, -265, 590, 572)),
                       "uni20AE": parts("@T", {"glyph": "@-", "fit": [90, 121, 522, 331], "knock": True}, {"glyph": "@-", "fit": [90, 301, 522, 511], "knock": True})}),
    "alumnicollegiate": fam("Alumni Sans Collegiate One", "Alumni Collegiate MN", None, goo("Alumni Sans Collegiate One"),
                            {"uni04E8": parts("@О", {"poly": [[164, 250], [211, 250], [211, 340], [164, 340]]}, *[{"cut": [[171, y], [204, y], [204, y + 8], [171, y + 8]]} for y in (250, 332)]),
                             "uni04E9": parts("@о", {"poly": [[152, 205], [199, 205], [199, 285], [152, 285]]}, *[{"cut": [[159, y], [192, y], [192, y + 8], [159, y + 8]]} for y in (205, 277)]),
                             "uni04AF": comp("@Y", -97),
                             "uni20AE": parts("@T", *[{"glyph": "@–", "fit": [25, y, 310, y + 72], "rotate": 10, "knock": True} for y in (190, 300)])}),
    "bebasneue": fam("Bebas Neue", "Bebas Neue MN", None, hub("dharmatype/Bebas-Neue", "BebasNeue-Regular.ttf"), {**CAPS_U_IS_Y}),
    # typewriters, printed letter by letter
    "mashinkabambino": fam("Mashinka Bambino Print", "Mashinka Bambino MN", None, mash("Bambino"),
                           {"uni04E8": bars("@О", (470, 560, 1160, 760)), "uni04E9": bars("@о", (490, 450, 1160, 640)),
                            "uni04AE": parts("@У", {"glyph": "@V", "fit": [160, 540, 1320, 1490]}, {"glyph": "@Т", "clip": [450, -20, 960, 720], "dx": 33}, keep=False),
                            "uni04AF": parts("@у", {"glyph": "@v", "fit": [170, 130, 1330, 1100]}, {"glyph": "@Т", "clip": [450, -20, 960, 720], "dx": 43, "dy": -450}, keep=False),
                            "uni20AE": bars("@Т", (340, 400, 1090, 590), (340, 720, 1090, 910), rotate=14)}),
    "mashinkablick": fam("Mashinka Blick 5 Print", "Mashinka Blick MN", None, mash("Blick5"),
                         {"uni04E8": bars("@О", (420, 735, 1180, 900)), "uni04E9": bars("@о", (360, 490, 1040, 650)), "uni04AF": fit("@у", "@Y", (130, -400, 1400, 1190)),
                          "uni20AE": bars("@T", (330, 560, 1050, 710), (330, 860, 1050, 1010), rotate=14)}),
    "mashinkags": fam("Mashinka GS Print", "Mashinka GS MN", None, mash("GS"),
                      {"uni04E8": bars("@О", (430, 870, 1210, 1040)), "uni04E9": bars("@о", (470, 640, 1120, 800)), "uni04AF": fit("@у", "@Y", (150, -410, 1440, 1452)),
                       "uni20AE": bars("@T", (400, 600, 1140, 755), (400, 910, 1140, 1065), rotate=14)}),
    "mashinkamoskva": fam("Mashinka Moskva 8M Print", "Mashinka Moskva MN", None, mash("Moskva8M"),
                          {"uni04E8": bars("@О", (300, 860, 1150, 1030)), "uni04E9": bars("@о", (400, 600, 1230, 770)), "uni04AF": fit("@у", "@Y", (130, -550, 1520, 1400)),
                           "uni20AE": bars("@T", (350, 600, 1100, 760), (350, 920, 1100, 1080), rotate=14)}),
    "gnutypewriter": fam("GNUTypewriter", "Tamga MN", "GNUTypeWriter", (FL + "gnutypewriter", LIB / "gnutypewriter/gtw.otf", S4 / "lic/gnutypewriter.txt"),
                         {"uni04E8": bars("@О", (150, 305, 470, 395), glyph="@-"), "uni04E9": bars("@о", (160, 215, 460, 300), glyph="@-"), "uni04AF": fit("@у", "@Y", (31, -170, 589, 520)),
                          "uni20AE": bars("@T", (120, 230, 500, 320), (120, 390, 500, 480), rotate=14, glyph="@-")}, prep=yo_caps, ccw=True,
                         note="The original has no Ё: it was put together from its own Е and the dots of ё."),
    # church initials
    "vertograd": fam("Vertograd", "Vertograd MN", None, hub("slavonic/Vertograd", "Vertograd-Regular.ttf"),
                     {"uni04E8": VERT_O, "uni04E9": {**VERT_O, "base": "@о"}, "uni04AE": VERT_U, "uni04AF": {**VERT_U, "base": "@у"},
                      "uni20AE": parts("@Т", *strand(420, 712, 400, 440), *strand(420, 712, 500, 540))}),
    "oglavie": fam("Oglavie", "Oglavie MN", None, hub("slavonic/Oglavie", "Oglavie-Regular.ttf"),
                   {"uni04E8": OGLAVIE_O, "uni04E9": {**OGLAVIE_O, "base": "@о"}, "uni04AE": OGLAVIE_U, "uni04AF": {**OGLAVIE_U, "base": "@у"},
                    "uni20AE": parts("@Т", slab(125, 200, 393, 250, 42), slab(125, 300, 393, 350, 42))}),
    "cathisma": fam("Cathisma", "Cathisma MN", None, hub("slavonic/Cathisma", "Cathisma-Regular.ttf"),
                    {"uni04E8": CATH_O, "uni04E9": {**CATH_O, "base": "@о"}, "uni04AE": CATH_U, "uni04AF": {**CATH_U, "base": "@у"},
                     "uni20AE": parts("@Т", slab(45, 230, 208, 270, 32), slab(45, 320, 208, 360, 32))},
                    fill={c: {"mirror": [["Р", [-50, 330, 300, 900]], ["К", [-50, -50, 300, 335]]], "right": 245, "advance": 245} for c in "Яя"},
                    note="The original has no Я я, only a crossed box in their place: they were put together from its own Р and К, mirrored."),
    "fedorovsk": fam("Fedorovsk", "Fedorovsk MN", None, hub("slavonic/Fedorovsk", "Fedorovsk-Regular.ttf"),
                     {**O_UNION, "uni20AE": parts("@Т", slab(170, 90, 520, 190, 62), slab(170, 260, 520, 360, 62)), **CHURCH_U([10, 130, 690, 655], [180, -160, 480, 230], -45, "@ѵ", [[150, 30], [250, 30], [236, -60], [216, -330], [150, -345], [164, -60]])}),
    "menaion": fam("Menaion", "Menaion MN", None, hub("slavonic/Menaion", "Menaion-Regular.ttf"),
                   {**O_UNION, **CHURCH_U([18, 190, 817, 610], [300, -5, 660, 260], -85, "@ѵ", [[235, 30], [375, 30], [356, -60], [330, -420], [250, -440], [260, -60]])}),
    # Japanese and Chinese families
    "zenoldmincho": fam("Zen Old Mincho", "Zen Old Mincho MN", None, goo("Zen Old Mincho"), {**U_FROM_V}),
    "zenkakugothicnew": fam("Zen Kaku Gothic New", "Zen Kaku Gothic MN", None, goo("Zen Kaku Gothic New"), {**U_FROM_V}),
    "kosugimaru": fam("Kosugi Maru", "Kosugi Maru MN", None, goo("Kosugi Maru", "LICENSE.txt"), ROUND, license_note=APACHE_NOTE),
    "bizudpmincho": fam("BIZ UDPMincho", "BIZ UDPMincho MN", None, goo("BIZ UDPMincho"), {**U_FROM_V}),
    "uoqmunthenkhung": fam("UoqMunThenKhung", "UoqMunThenKhung MN", None, goo("UoqMunThenKhung"), {**U_FROM_V}, ccw=True),
    "sawarabigothic": fam("Sawarabi Gothic", "Sawarabi Gothic MN", None, goo("Sawarabi Gothic"), {**U_FROM_V}, ccw=True),
    "chillround": fam("ChillRoundM", "Zuulun MN", "ChillRoundM", hub("Warren2060/ChillRound", "ChillRoundM.ttf", "LIC_LICENSE"), ROUND, regular=True),
    # pixels
    "marumiya": fam("x12y12pxMaruMinya", "MaruMinya MN", None, hub("hicchicc/x12y12pxMaruMinya", "x12y12pxMaruMinya.ttf"),
                    {"uni04E8": grid("@О", 100, 1000, ["..#####..", ".#.....#.", "#.......#", "#.......#", "#########", "#.......#", "#.......#", ".#.....#.", "..#####.."], 100),
                     "uni04E9": grid("@о", 100, 800, [".#######.", "#.......#", "#.......#", "#########", "#.......#", "#.......#", ".#######."], 100),
                     "uni04AE": grid("@У", 100, 1000, WIDE_Y, 100), "uni04AF": grid("@у", 100, 800, WIDE_Y, 100),
                     "uni20AE": grid("@T", 100, 1000, ["#####", "..#..", "..#.#", ".###.", "#.#.#", ".###.", "#.#..", "..#..", "..#.."])}),
    "cubic11": fam("Cubic 11", "Cubic 11 MN", None, hub("ACh-K/Cubic-11", "Cubic_11.ttf"),
                   {"uni04E8": grid("@О", 100, 900, ["..#####..", ".#.....#.", "#.......#", "#.......#", "#########", "#.......#", "#.......#", "#.......#", ".#.....#.", "..#####.."], 100),
                    "uni04E9": grid("@о", 100, 700, ["..####..", ".#....#.", "#......#", "########", "#......#", "#......#", ".#....#.", "..####.."], 100), "uni04AE": grid("@О", 100, 900, ["###...###", ".#.....#.", ".#.....#.", "..#...#..", "..#...#..", "...#.#...", "....#....", "....#....", "....#....", "...###..."], 100),
                    "uni04AF": grid("@у", 100, 700, ["###.###", ".#...#.", ".#...#.", "..#.#..", "..#.#..", "...#...", "...#...", "...#...", "..###.."], 100),
                    "uni20AE": grid("@T", 100, 800, ["#######", "...#...", "...#.##", "..###..", "##.#.##", "..###..", "##.#...", "...#...", "...#..."])}, full_width=True),
    "catseye": fam("CatseyeClearCode", "Catseye MN", None, hub("Servail/fonts", "CatseyeClearCode.ttf", "LIC_LICENSE"),
                   {"uni04E8": grid("@О", 125, 875, [".###.", "#...#", "#...#", "#####", "#...#", "#...#", ".###."]), "uni04E9": grid("@о", 125, 625, [".###.", "#...#", "#####", "#...#", ".###."]),
                    "uni04AF": comp("@Y", -250), "uni20AE": grid("@T", 125, 875, ["#####", "..#..", "..###", "###..", "..###", "###..", "..#.."])},
                   license_note=MIT_NOTE, copyright="Copyright (c) 2019 Servail", regular=True),
    "probe10px": fam("PROBE_10PX", "Urgun MN", "PROBE_10PX", (FL + "probe-10px-otf-bold", LIB / "probe-10px-otf-bold/PROBE_10PX_OTF Bold.otf", LIB / "probe-10px-otf-bold/OFL.txt"),
                     {**{u: grid("@" + b, 100, 700, [".########.", "##......##", "##......##", "##########", "##......##", "##......##", ".########."]) for u, b in (("uni04E8", "О"), ("uni04E9", "о"))},
                      **CAPS_U_IS_Y, "uni20AE": grid("@T", 100, 700, ["##########", "....##..##", "..######..", "....##..##", "..######..", "....##....", "....##...."])}, regular=True),
    # text faces and code
    "bellotatext": fam("Bellota Text", "Bellota Text MN", None, goo("Bellota Text"), {**U_FROM_V}),
    "liter": fam("Liter", "Liter MN", None, goo("Liter"), {**U_FROM_V}),
    "anonymouspro": fam("Anonymous Pro", "Nerguii MN", "Anonymous Pro", goo("Anonymous Pro"), {**U_FROM_V}),
    "granapadano": fam("GranaPadano", "Grana Padano MN", None, (FL + "grana-padano", LIB / "grana-padano/GranaPadano.ttf", S4 / "lic/granapadano.txt"), {**U_FROM_V}, regular=True),
    "omnibus": fam("Omnibus", "Toirog MN", "Omnibus Sans Serif", (FL + "omnibus-sans-serif", LIB / "omnibus-sans-serif/Omnibus Sans Serif.otf", LIB / "omnibus-sans-serif/OFL.txt"), {**U_FROM_V}, regular=True),
    "neocyr": fam("Neocyr", "Shine MN", "Neocyr", (FL + "neocyr", LIB / "neocyr/Neocyr.ttf", LIB / "neocyr/OFL.txt"), {**O_UNION, **U_FROM_V}, regular=True, ccw=True),
    "theanomodern": fam("Theano ModernC", "Nom MN", "Theano", (FL + "theano-modernc", LIB / "theano-modernc/Theano ModernC.ttf", S4 / "lic/theano.txt"), {**U_FROM_V}, regular=True),
    "luculent": fam("Luculent", "Gerel MN", "Luculent", (FL + "luculent", LIB / "luculent/luculent.ttf", S4 / "lic/luculent.txt"), {**U_FROM_V}, regular=True),
    "mononoki": fam("mononoki", "Oin MN", "mononoki", hub("madmalik/mononoki", "mononoki-Regular.ttf", "LIC_LICENSE"), {**U_FROM_V}, regular=True,
                    prep=own("Copyright (c) 2022, Matthias Tellen matthias.tellen@googlemail.com, with Reserved Font Name mononoki.")),
    "sudo": fam("Sudo Var", "Sudo MN", None, hub("jenskutilek/sudo-font", "SudoVariable.ttf"), {"uni04AF": comp("@γ")}),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=8)
