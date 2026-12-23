"""Settings of the batch 14 editions (2026-12-23): the fonts of gluk (www.glukfonts.pl) and of Debian's font packages.

    python -P tools/make_batch14.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, pathlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from make_batch5 import U_FROM_V, Y_FROM_V
from make_batch6 import fam, fit, grid
from make_batch7 import comp
from make_batch8 import APACHE_NOTE, ROUND
from make_batch13 import CAPS, parts

S = pathlib.Path("D:/Claude/font-packs/sweep10")
V = {**U_FROM_V}
BSD3 = "BSD 3-Clause License: free to use, change and share; keep the copyright notice."


def gluk(name, file):
    d = next((S / "gluk/f").glob(f"*/{file}"))
    return "https://www.glukfonts.pl/font.php?font=" + name, d, S / "lic" / f"gluk__{name}.txt"


def deb(pkg, file, lic, url=None):
    return url or "https://packages.debian.org/sid/" + pkg, S / "deb" / pkg / file, S / "lic" / f"deb__{lic}.txt"


def add_pe(f):
    """Ferrite Core has п but no П: draw it with the font's own Н legs and Г top."""
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    pen = TTGlyphPen(None); P = [(0, 0), (0, 675), (855, 675), (855, 0), (700, 0), (700, 520), (155, 520), (155, 0)]
    pen.moveTo(P[0]); [pen.lineTo(p) for p in P[1:]]; pen.closePath()
    order = list(f.getGlyphOrder()); f["glyf"]["uni041F"] = pen.glyph(); f.setGlyphOrder(order + ["uni041F"]); f["glyf"].glyphOrder = f.getGlyphOrder()
    f["hmtx"]["uni041F"] = (875, 0)
    for t in f["cmap"].tables:
        if t.isUnicode():
            t.cmap[0x41F] = "uni041F"
    return True


def no_empty(f):
    """Everything after я in kiloji is an empty glyph (Ө ө Ү ү too): free those code points so that Ө ө Ү ү get drawn."""
    for t in f["cmap"].tables:
        for u in [u for u, g in t.cmap.items() if 0x400 <= u < 0x530 and f["glyf"][g].numberOfContours == 0]:
            del t.cmap[u]
    if "gasp" in f:         # its gasp table has stray bytes at the end, which some programs refuse
        del f["gasp"]
    return True


def no_tail_kern(f):
    """Д Ц Щ + у: the font swaps у there, so this value never applies to it; ү would take it over."""
    st = f["GPOS"].table.LookupList.Lookup[1].SubTable[0]; st = getattr(st, "ExtSubTable", st)
    st.Class1Record[5].Class2Record[27].Value1.XAdvance = 0
    return True


def row(ch, y, x0=0, x1=400, dy=0):
    """One scan line of a letter."""
    return {"glyph": "@" + ch, "clip": [x0, y, x1, y + 50], "dy": dy}


def bowl(right, x0, x1, w, inlay=False):
    """okolaks: V is a deep bowl, so Ү is its lower part lifted up and ү its whole v, both on the stem of T (x0-x1); w = thickness of the bowl's floor."""
    q = 700 if inlay else 330       # Metalik has a white inlay in every stem: keep all of it
    up = {"glyph": "@V", "fit": [43, 330, right, 768]} if inlay else {"glyph": "@V", "clip": [0, 0, 682, 438], "dy": 330}
    stem = lambda y0, y1: {"glyph": "@T", "clip": [x0, 0, x1, q], "fit": [x0, y0, x1, y1]}      # noqa: E731
    return {"uni04AE": parts("@V", up, stem(0, 330 + w // 2), keep=False), "uni04AF": parts("@v", stem(-213, w // 2))}


FAMS = {
    # gluk: all of them already have Ө ө
    "okolaks": fam("okolaks", "Shil MN", "okolaks", gluk("okolaks", "okolaksRegular.ttf"), bowl(597, 277, 363, 44), regular=True),
    "okolaksmetalik": fam("okolaksMetalik", "Gan MN", "okolakfun", gluk("okolaksMetalik", "okolaksMetalik.ttf"), bowl(683, 299, 427, 44, inlay=True), regular=True),
    "foglihten6": fam("FoglihtenNo06", "Shuvuu MN", "Foglihten", gluk("FoglihtenNo06", "FoglihtenNo06_076.otf"), CAPS, regular=True),
    "foglihtenblack": fam("FoglihtenBlackPcs", "Khar Shuvuu MN", "Foglihten", gluk("FoglihtenBlackPcs", "FoglihtenBlackPcs.otf"), CAPS, regular=True),
    "gputeks": fam("Gputeks", "Khulan MN", "Gputeks", gluk("Gputeks", "Gputeks-Regular.ttf"), V, regular=True),
    "resagokr": fam("Resagokr", "Namar MN", "Resagokr", gluk("Resagokr", "Resagokr.otf"), V, regular=True),
    "znikomit24": fam("ZnikomitNo24", "Ugalz MN", "Znikomit", gluk("ZnikomitNo24", "ZnikomitNo24.otf"), V, regular=True, prep=no_tail_kern, glyph_opts={"uni04AE": {"kern_lookalike": {"with_alternates": True}}}),
    "znikomit25": fam("ZnikomitNo25", "Khoyor Utas MN", "Znikomit", gluk("ZnikomitNo25", "ZnikomitNo25.otf"), V, regular=True),
    "yokawerad": fam("Yokawerad", "Bukh MN", "Yokawerad", gluk("Yokawerad", "Yokawerad.ttf"), V, regular=True),
    "mikodacs": fam("Mikodacs", "Chuluu MN", "Mikodacs", gluk("Mikodacs", "Mikodacs.ttf"), V, regular=True),
    # Debian (the licence is the one its copyright file names)
    "eurofurence": fam("eurofurence", "Eurofurence MN", None, deb("fonts-eurofurence", "eurof55.ttf", "eurofurence"), ROUND, regular=True),
    "eurofurenceclassic": fam("eurofurence classic", "Eurofurence Classic MN", None, deb("fonts-eurofurence", "eurofc75.ttf", "eurofurence"), ROUND, regular=True),
    "unifur": fam("unifur", "Unifur MN", None, deb("fonts-eurofurence", "unifur.ttf", "eurofurence"), CAPS, regular=True),
    "monofur": fam("monofur", "Monofur MN", None, deb("fonts-monofur", "monof55.ttf", "monofur"), ROUND, regular=True),
    "ferritecore": fam("Ferrite Core DX", "Ferrite Core MN", None, deb("fonts-ferrite-core", "FerriteCoreDX-Bold.otf", "ferrite", "https://github.com/froyotam/ferrite-core"),
                       {"uni04AF": fit("@у", "@Y", (0, -175, 855, 500))}, regular=True, prep=add_pe,
                       note="П was missing in the original; it is drawn here like the font's own п."),
    "cupola": fam("Cupola", "Cupola MN", None, deb("fonts-georgewilliams", "Cupola.ttf", "cupola", "https://fontforge.org/sfds/"), ROUND, regular=True),
    "kiloji": fam("kiloji", "Kiloji MN", None, deb("fonts-kiloji", "kiloji_b.ttf", "kiloji"), ROUND, regular=True, prep=no_empty, license_note=BSD3,
                  note="Ө ө Ү ү of the original are empty glyphs; they are drawn here. No other letter was altered."),
    "spleen": fam("Spleen 16x32", "Spleen MN", None, deb("fonts-spleen", "spleen-16x32.otf", "spleen", "https://github.com/fcambus/spleen"),
                  {**V, "uni04AE": parts("@У", {"glyph": "@У", "clip": [0, 320, 512, 640]}, {"poly": [[224, 0], [288, 0], [288, 352], [224, 352]]}, keep=False)}, regular=True, ccw=True,
                  license_note="BSD 2-Clause License: free to use, change and share; keep the copyright notice."),
    "motoyamaru": fam("MotoyaLMaru", "Motoya Maru MN", None, deb("fonts-motoya-l-maruberi", "MTLmr3m.ttf", "motoya"), ROUND, regular=True, license_note=APACHE_NOTE),
    "glasstty": fam("Glass TTY VT220", "Glass TTY VT220 MN", None, deb("fonts-glasstty", "Glass_TTY_VT220.ttf", "glasstty", "http://sensi.org/~svo/glasstty/"),
                    {"uni04E8": parts("@О", row("-", 350)), "uni04E9": parts("@о", row("е", 250)), "uni04AE": comp("@Y"),
                     "uni04AF": parts("@у", {"glyph": "@Y", "dy": -200}, keep=False), "uni20AE": parts("@T", {"glyph": "@-", "fit": [50, 350, 350, 400]}, {"glyph": "@-", "fit": [50, 150, 350, 200]})}, regular=True,
                    license_note="Unlicense: public domain, no conditions."),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=14)
