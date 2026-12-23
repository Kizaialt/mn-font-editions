"""Settings of the batch 17 editions (2026-12-23): Elektronika 15 and the decorated fonts of max32002 (Source Han Sans with cut, torn or horned strokes).

    python -P tools/make_batch17.py [family_id ...]        (same machinery as make_batch5.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from make_batch6 import fam
from make_batch7 import comp
from make_batch13 import owner, parts
from make_batch15 import P
from make_batch16 import gh

MAX = P / "sweep12/max"


def bounds(f, ch):
    pen = BoundsPen(f.getGlyphSet()); f.getGlyphSet()[f.getBestCmap()[ord(ch)]].draw(pen)
    return pen.bounds


def sw(repo, name, copyright, latin, drop=False, dash=0.8, rise=(400, 230), **over):
    """A font of max32002 without its Chinese, Japanese and Korean characters (font-packs/_slim.py). Every new stroke is one of the font's own strokes,
    so it ends the way the others end: Ү is its Y, ү its Y between the x-height and the descender, the bars of ₮ are its dash."""
    path = MAX / f"slim/{repo}.ttf"; f = TTFont(path); T, D, v, y, Y = (bounds(f, c) for c in "T–vyY")
    k = (v[2] - v[0]) / (Y[2] - Y[0]); w, h, cx = (D[2] - D[0]) * dash / 2, (D[3] - D[1]) * dash / 2, (T[0] + T[2]) / 2
    glyphs = {"uni04AE": comp("@Y"), "uni04AF": parts("@v", {"glyph": "@Y", "fit": [round(v[0]), round(y[1]), round(v[2]), round(v[3])]}, keep=False),
              "uni20AE": parts("@T", *[{"glyph": "@–", "fit": [round(cx - w), round(cy - h), round(cx + w), round(cy + h)], "rotate": 18} for cy in rise]), **over}

    def prep(f):
        if drop:        # Ө ө Ү ү ₮ are there, but in the thin letters of another font: draw them again
            for t in f["cmap"].tables:
                for u in (0x4E8, 0x4E9, 0x4AE, 0x4AF, 0x20AE):
                    t.cmap.pop(u, None)
        return owner(copyright)(f)
    return fam(latin, name, None, ("https://github.com/max32002/" + repo, path, MAX / f"lic/{repo}.txt"), glyphs, regular=True, prep=prep,
               note="The Chinese, Japanese and Korean characters are left out: with them the file is 10 to 30 MB. No letter was altered.")


SANS = "Copyright (c) 2020 Chun yu Yao (max32002). Based on Source Han Sans, Copyright 2014-2019 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'."


def yo15(f):
    """Elektronika 15 has no Ё ё: Е е with two of the font's own pixels (51.2 x 93 units) above."""
    gs, order = f.getGlyphSet(), f.getGlyphOrder()
    for u, base, y, xs in ((0x401, 0x415, 9, (2, 6)), (0x451, 0x435, 8, (3, 5))):
        b = f.getBestCmap()[base]; pen = TTGlyphPen(gs); gs[b].draw(pen)
        for x in xs:
            x0, x1, y0, y1 = round(x * 51.2), round((x + 1) * 51.2), round(y * 93), round((y + 1) * 93)
            pen.moveTo((x0, y0)); pen.lineTo((x0, y1)); pen.lineTo((x1, y1)); pen.lineTo((x1, y0)); pen.closePath()
        n = f"uni{u:04X}"; order = order + [n]; f.setGlyphOrder(order); f["glyf"].glyphOrder = order
        f["glyf"].glyphs[n] = pen.glyph(); f["glyf"][n].recalcBounds(f["glyf"]); f["hmtx"][n] = (f["hmtx"][b][0], f["glyf"][n].xMin)
        for t in f["cmap"].tables:
            if t.isUnicode():
                t.cmap[u] = n
    f["maxp"].numGlyphs = len(order)
    return True


bar = lambda x0, x1, dy: {"glyph": "@Н", "clip": [round(x0 * 51.2), 372, round(x1 * 51.2), 465], "dy": dy * 93}      # noqa: E731
FAMS = {
    "elektronika15": gh("Elektronika15", "Elektron Delgets MN", "Elektronika15", {
        "uni04E8": parts("@О", bar(2, 7, 0)), "uni04E9": parts("@о", bar(3, 6, -1)), "uni04AE": comp("@Y"), "uni04AF": comp("@y"),
        "uni20AE": parts("@T", bar(4, 7, 1), bar(2, 5, 0), bar(4, 7, -1), bar(2, 5, -2))}, prep=yo15,
        note="Ё ё were missing too: they are Е е with two of the font's own pixels above. No letter was altered."),
    "sweidart": sw("swei-dart-sans", "Jad MN", SANS, latin="Swei Dart Sans"),
    "swei3t": sw("swei-3t-sans", "Shud MN", SANS, latin="Swei 3T Sans"),
    "sweibone": sw("swei-bone-sans", "Yas MN", SANS, latin="Swei Bone Sans", dash=0.72, rise=(450, 215)),
    "sweibat": sw("swei-bat-sans", "Bagvaakhai MN", SANS, latin="Swei Bat Sans"),
    "sweishear": sw("swei-shear-sans", "Zusem MN", SANS, latin="Swei Shear Sans"),
    "sweidevil": sw("swei-devil-sans", "Ever MN", SANS, latin="Swei Devil Sans"),
    "sweitoothpaste": sw("swei-toothpaste", "Shudnii Oo MN", SANS, latin="Swei Toothpaste"),
    "sweisugar": sw("swei-sugar", "Chikher MN", SANS.replace("Source Han Sans", "Source Han Serif").replace("2014-2019", "2017-2022"), latin="Swei Sugar"),
    "marukogothic": sw("maruko-gothic", "Bumbulug MN", "Copyright 2021 The Zen Maru Gothic Authors (https://github.com/googlefonts/zen-marugothic). Maruko Gothic: MaxYao (max32002).", latin="Maruko Gothic"),
    "oldmaruko": sw("oldmaruko1", "Elegdsen MN", SANS, latin="Old Maruko 1", uni04E8=parts("@О", {"glyph": "@–", "fit": [62, 310, 690, 401]}), uni04E9=parts("@о", {"glyph": "@–", "fit": [72, 225, 552, 312]})),
    "nanifont": sw("nanifont", "Buduun Gar MN", "Copyright (c) 2016-2020, Nanigashitei, with Reserved Font Name Otsutome_font. NaniFont: max32002.", latin="NaniFont", drop=True, uni04AF=parts("@у", {"glyph": "@Y", "fit": [44, -189, 540, 488]}, keep=False)),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=17, date="2026-12-23")
