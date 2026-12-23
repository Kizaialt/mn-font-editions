"""Settings of the batch 18 editions (2026-12-23): open fonts found with new search words, and in the TeX and NixOS collections.

    python -P tools/make_batch18.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
import pathops
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from make_batch5 import U_FROM_V
from make_batch6 import fam
from make_batch7 import comp
from make_batch13 import owner, parts
from make_batch14 import BSD3
from make_batch15 import P

V = {**U_FROM_V}
S13 = P / "sweep13"


def src(n, name, rfn, url, path, lic, glyphs, **kw):
    return fam(n, name, rfn, (url, S13 / path, S13 / lic), glyphs, regular=True, **kw)


def glue(f, u, advance, *pieces, clockwise=False):
    """A letter the font lacks, put together from pieces of its own letters: (letter, transform, clip box or None)."""
    gs, c, whole = f.getGlyphSet(), f.getBestCmap(), pathops.Path()
    for ch, t, clip in pieces:
        p = pathops.Path(); gs[c[ord(ch)]].draw(TransformPen(p.getPen(glyphSet=gs), (1, 0, 0, 1, 0, 0)))
        if clip:
            b = pathops.Path(); q = b.getPen(); x0, y0, x1, y1 = clip; q.moveTo((x0, y0)); q.lineTo((x0, y1)); q.lineTo((x1, y1)); q.lineTo((x1, y0)); q.closePath()
            p = pathops.op(p, b, pathops.PathOp.INTERSECTION, fix_winding=True)
        m = pathops.Path(); p.draw(TransformPen(m.getPen(), t)); whole = pathops.op(whole, m, pathops.PathOp.UNION, fix_winding=True)
    whole.simplify(fix_winding=True); n = f"uni{u[0]:04X}"; pen = TTGlyphPen(None); whole.draw(Cu2QuPen(pen, 0.5, reverse_direction=clockwise)); g = pen.glyph()
    order = f.getGlyphOrder() + [n]; f.setGlyphOrder(order); f["glyf"].glyphOrder = order; f["glyf"].glyphs[n] = g; g.recalcBounds(f["glyf"]); f["hmtx"][n] = (advance, g.xMin); f["maxp"].numGlyphs = len(order)
    for t in f["cmap"].tables:
        if t.isUnicode():
            for x in u:
                t.cmap[x] = n


def manga(f):
    """Y.F.M is Ukrainian only: Ё, Ъ, Ы, Э from its own Е and the dots of Ї, Ь, І and Є."""
    at = lambda dx, dy=0: (1, 0, 0, 1, dx, dy)      # noqa: E731
    glue(f, (0x401, 0x451), 542, ("Е", at(0), None), ("Ї", at(139), (-60, 735, 320, 900)))
    glue(f, (0x42D, 0x44D), 598, ("Є", (-1, 0, 0, 1, 598, 0), None))
    glue(f, (0x42B, 0x44B), 494 + 214, ("Ь", at(0), None), ("І", at(476), None))
    glue(f, (0x42A, 0x44A), 494 + 118, ("Ь", at(118), None), ("Т", (0.62, 0, 0, 1, 0, 0), (0, 560, 330, 720)))
    return True


def brutalita(f):
    """У у are drawn exactly like Y, which is what Ү is: they get the shape of the font's own Latin y."""
    glue(f, (0x443,), 1280, ("y", (1, 0, 0, 1, 0, 0), None), clockwise=True); glue(f, (0x423,), 1280, ("y", (1, 0, 0, 1, 0, 302), None), clockwise=True)
    return owner("Copyright (c) 2021, Javier Bórquez (Brutalita). Cyrillic: q3vub1h (Brutalita Rus).")(f)


def steps(base, px, *cells):
    """The bars of ₮ as single pixels right and left of the stem."""
    return parts(base, *[{"poly": [[x * px, y * px], [(x + w) * px, y * px], [(x + w) * px, (y + 1) * px], [x * px, (y + 1) * px]]} for x, y, w in cells])


FAMS = {
    "apl386": src("APL386 Unicode", "Bombon MN", None, "https://github.com/abrudz/APL386", "x/APL386.ttf", "g/apl386_UNLICENSE", {"uni04AE": comp("@Y"), "uni04AF": parts("@v", {"glyph": "@Y", "fit": [92, -174, 508, 486]}, keep=False)},
                  ccw=True, license_note="Unlicense: public domain, no conditions."),
    "cochineal": src("Cochineal", "Cochineal MN", "Crimson", "https://ctan.org/pkg/cochineal", "coch/Cochineal-Roman.otf", "lic/cochineal.txt", {**V}),
    "yfm": src("Y.F.M", "Zurgan Nom MN", None, "https://github.com/naymert/Y.F.M-Ukrainian-font-for-manga", "y/YFM.ttf", "lic/yfm.txt",
               {**{u: parts("@У", {"glyph": "@V", "fit": [12, 268, 552, 694]}, {"glyph": "@І", "clip": [0, 0, 260, 380], "dx": 158}, keep=False) for u in ("uni04AE", "uni04AF")}}, prep=manga, ccw=True,
               note="The original is Ukrainian only: Ё Ъ Ы Э are put together from its own Е, Ї, Ь, Т, І and Є. Its Y and У look the same, so Ү has a straight stem. No letter was altered."),
    "brutalitarus": src("Brutalita Rus Mono", "Ontsog MN", None, "https://github.com/q3vub1h/Brutalita-Rus", "x/BrutalitaRus.ttf", "lic/Brutalita-Rus.txt",
                        {"uni04AE": comp("@Y"), "uni04AF": parts("@y", {"glyph": "@Y", "dy": -302}, keep=False),
                         "uni20AE": parts("@Т", {"glyph": "@-", "fit": [250, 640, 806, 755], "rotate": 18}, {"glyph": "@-", "fit": [250, 370, 806, 485], "rotate": 18})}, prep=brutalita, license_note=BSD3,
                        note="In the original У у are drawn exactly like Y, so У and Ү could not be told apart. Here У у have the shape of the font's own Latin y; Ү ү are its Y. Nothing else was altered."),
    "swanston": src("Swanston", "Temtsel MN", None, "https://github.com/lwhitelaw/Swanston", "x/Swanston.ttf", "lic/swanston.txt",
                    {"uni04AE": comp("@Y"), "uni04AF": parts("@v", {"glyph": "@Y", "clip": [-8, 8, 64, 88], "dy": -24}, keep=False), "uni20AE": steps("@Т", 8, (4, 6, 2), (0, 5, 2), (4, 3, 2), (0, 2, 2))},
                    note="The bitmap copies of its letters (EBDT) are left out, so that every letter comes from the outlines."),
    "tacticalpixel": src("Tactical Pixel", "Tulaan MN", None, "https://github.com/neoru-droid/zombies-arent-real-ru", "x/TacticalPixel.ttf", "lic/tactical.txt",
                         {"uni04AE": comp("@Y"), "uni04AF": parts("@v", {"glyph": "@Y", "dy": -100}, {"glyph": "@Y", "clip": [0, 0, 500, 100], "dy": -200}, keep=False), "uni20AE": steps("@Т", 100, (3, 3, 1), (1, 2, 1), (3, 1, 1), (1, 0, 1))}),
    # 19th-century Bulgarian penmanship. Compiled from the makers' UFO source: they publish no ready font in the repository.
    "civil": src("Civil Manuscript", "Khurim MN", "Civil Manuscript", "https://github.com/StefanPeev/civilmanuscript", "x/civil.ttf", "lic/civil.txt",
                 {"uni04E8": parts("@О", {"glyph": "@-", "fit": [392, 268, 902, 300]}), "uni04E9": parts("@о", {"glyph": "@-", "fit": [-14, 86, 252, 114]}),
                  "uni04AE": parts("@У", {"glyph": "@V", "fit": [40, 191, 931, 797]}, {"glyph": "@р", "clip": [-600, -500, 40, -98], "dx": 251, "dy": 398}, keep=False),
                  "uni04AF": parts("@о", {"glyph": "@v"}, {"glyph": "@р", "clip": [-600, -500, 90, 16], "dx": 52}, keep=False),
                  "uni20AE": parts("@Т", {"glyph": "@-", "fit": [560, 356, 960, 388], "rotate": 14}, {"glyph": "@-", "fit": [470, 256, 870, 288], "rotate": 14})},
                 prep=owner("Copyright (c) 2025, Tseko Tsekov (https://github.com/tsekov7), with Reserved Font Name \"Civil Manuscript\""),
                 note="Compiled from the UFO source in the makers' repository. ү is the font's own v with the straight tail of its р (у has a looped tail); Ү is its own V on a stem."),
    # Stefan Peev's families: the repositories hold only the UFO source, compiled here (outlines, spacing and kerning unchanged)
    **{i: src(n, f"{n} MN", None, f"https://github.com/StefanPeev/{r}", f"x/{x}.ttf", f"lic/{l}.txt", {}, note="Compiled from the UFO source in the maker's repository, which holds no ready font.")
       for i, n, r, x, l in (("commonsans", "Common Sans", "Common-Sans", "CommonSans-Regular", "csans"), ("commonsansexp", "Common Sans Expanded Black", "Common-Sans", "CommonSans-ExpandedBlack", "csans"),
                             ("commonsanscond", "Common Sans Condensed Black", "Common-Sans", "CommonSans-CondensedBlack", "csans"), ("covallight", "Coval Light", "coval", "Coval-Light", "coval"),
                             ("covalblack", "Coval Black", "coval", "Coval-Black", "coval"), ("ezerovo", "Ezerovo", "Ezerovo", "Ezerovo-Regular", "ezerovo"), ("ezerovobold", "Ezerovo Bold", "Ezerovo", "Ezerovo-Bold", "ezerovo"))},
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=18, date="2026-12-23")
