"""Settings of the batch 29 editions (2026-12-26): fonts of Chinese makers: snow on the letters, slanted lines, and a round Smiley Sans.

    python -P tools/make_batch29.py [family_id ...]        (same machinery as make_batch5.py)
"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
import pathops
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from make_batch5 import U_FROM_V
from make_batch6 import fam
from make_batch7 import comp
from make_batch13 import owner, parts
from make_batch15 import P

V = {**U_FROM_V}
SRC = P / "sweep29"


def src(n, name, rfn, url, path, lic, glyphs, **kw):
    """n = name of the original, name = "Xxx MN", rfn = Reserved Font Name written in the licence or None, path in sweep29/, lic = sweep29/l/<lic>.txt"""
    return fam(n, name, rfn, (url, SRC / path, SRC / "l" / (lic + ".txt")), glyphs, regular=True, **kw)


def box(x0, y0, x1, y1):
    return {"poly": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]}


def dash(x0, y0, x1, y1, r=0, g="@-"):
    return {"glyph": g, "fit": [x0, y0, x1, y1], **({"rotate": r} if r else {})}


def px(base, unit, top, left, rows):
    """A letter drawn on the font's own pixel grid."""
    return {"method": "pixel_map", "base": base, "px": unit, "top": top, "left": left, "rows": rows.split()}


Y = {**V, "uni04AE": comp("@Y")}


def new(f, name, w, glyph):
    """One more, unencoded glyph; the recipes below take it over."""
    order = f.getGlyphOrder() + [name]; f.setGlyphOrder(order); f["glyf"].glyphOrder = order; f["glyf"].glyphs[name] = glyph
    glyph.recalcBounds(f["glyf"]); f["hmtx"].metrics[name] = (w, glyph.xMin); f["maxp"].numGlyphs = len(order)


def named(f):
    """The copies without Chinese characters lost their glyph names; with a name table in the file the new letters keep theirs."""
    if "glyf" in f:
        q = f["post"]; q.formatType, q.extraNames, q.mapping = 2.0, [], {}
    return True


def enc(f, name, *codes):
    named(f)
    for t in f["cmap"].tables:
        if t.isUnicode():
            t.cmap.update({u: name for u in codes})


def signs(f):
    """… — – · “ ” ‘ ’ are the ones the font itself uses in Latin and Cyrillic text (feature locl), not the full-width Chinese ones."""
    cm = f.getBestCmap(); g = f["GSUB"].table; use = {i for r in g.FeatureList.FeatureRecord if r.FeatureTag == "locl" for i in r.Feature.LookupListIndex}
    for i in sorted(use):
        for t in g.LookupList.Lookup[i].SubTable:
            m = getattr(getattr(t, "ExtSubTable", t), "mapping", None) or {}
            for u in (0x2026, 0x2014, 0x2013, 0xB7, 0x201C, 0x201D, 0x2018, 0x2019):
                if isinstance(m.get(cm.get(u)), str) and (u == 0x2013 or f["hmtx"][m[cm[u]]][0] <= f["hmtx"][cm[u]][0]):
                    enc(f, m[cm[u]], u)
    cm = f.getBestCmap()                # “ ” ‘ ’ · still as wide as a Chinese character: the same shapes with normal room around them
    for u in (0xB7, 0x201C, 0x201D, 0x2018, 0x2019):
        n = cm.get(u)
        if n and f["hmtx"][n][0] == 1000:
            q = copy.deepcopy(f["glyf"][n]); q.coordinates.translate((60 - q.xMin, 0)); q.recalcBounds(f["glyf"]); new(f, f"mn.q{u:04X}", q.xMax + 60, q); enc(f, f"mn.q{u:04X}", u)
    return named(f)


def hatch(f):
    """Nubistria is Source Han Sans Heavy drawn with slanted lines: line k lies on x - y = 40 k, runs from edge to edge of the letter, starts as a point and swells
    to 34 units where the letter is thick. The new letters are full shapes first (same source, from Swei Alias) and are filled with the same lines."""
    import numpy as np
    from fontTools.pens.basePen import BasePen
    from PIL import Image, ImageDraw, ImageFilter
    from fontTools.ttLib import TTFont
    s = TTFont(SRC / "s/sweialias.ttf"); gs, cm = s.getGlyphSet(), s.getBestCmap(); W, H, OX, OY, Q = 1100, 1300, 150, 300, 2

    class Flat(BasePen):
        def __init__(self): super().__init__(gs); self.c = []
        def _moveTo(self, p): self.c.append([p])
        def _lineTo(self, p): self.c[-1].append(p)
        def _qCurveToOne(self, a, b):
            p = self.c[-1][-1]; self.c[-1] += [tuple((1 - t) ** 2 * p[i] + 2 * (1 - t) * t * a[i] + t * t * b[i] for i in (0, 1)) for t in (k / 8 for k in range(1, 9))]

    def solid(ch, fit=None, polys=()):
        p = Flat(); gs[cm[ord(ch)]].draw(p); C = p.c
        if fit:
            xs, ys = [x for c in C for x, y in c], [y for c in C for x, y in c]; k, m = (fit[2] - fit[0]) / (max(xs) - min(xs)), (fit[3] - fit[1]) / (max(ys) - min(ys))
            C = [[(fit[0] + (x - min(xs)) * k, fit[1] + (y - min(ys)) * m) for x, y in c] for c in C]
        a = np.zeros((H * Q, W * Q), bool)
        for c in C:                     # even-odd: the outlines of О о Т Y do not cross
            i = Image.new("1", (W * Q, H * Q)); ImageDraw.Draw(i).polygon([((x + OX) * Q, (y + OY) * Q) for x, y in c], fill=1); a ^= np.asarray(i)
        for c in polys:
            i = Image.new("1", (W * Q, H * Q)); ImageDraw.Draw(i).polygon([((x + OX) * Q, (y + OY) * Q) for x, y in c], fill=1); a |= np.asarray(i)
        return a

    def lines(name, w, a):
        blur = np.asarray(Image.fromarray(a.astype("uint8") * 255).filter(ImageFilter.GaussianBlur(28 * Q)), float) / 255; pen = TTGlyphPen(None)
        for k in range(-25, 30):
            runs, run = [], []
            for y in range(-OY + 1, H - OY - 1):
                x = 40 * k + y; ok = 0 <= x + OX < W and a[(y + OY) * Q, (x + OX) * Q]
                if ok: run.append(y)
                elif run: runs.append((run[0], run[-1])); run = []
            for y0, y1 in runs:
                n = y1 - y0
                if n < 16: continue
                D = sorted({0, 3, 6, *[round(6 + (n - 12) * i / 10) for i in range(1, 10)], n - 6, n - 3, n}); left, right = [], []
                for d in D:
                    y = y0 + d; x = 40 * k + y; e = min(d, n - d); t = float(np.interp(e, (0, 3, 6, 25, 50, 80), (0, 3, 6, 12.3, 15.3, 17)))
                    t = min(t, 8 + 18 * max(0.0, float(blur[(y + OY) * Q, (x + OX) * Q]) - 0.4)) if e > 6 else t; h = t / 2
                    right.append((round(x + h), round(y - h))); left.append((round(x - h), round(y + h)))
                pts = left + right[-2:0:-1]; pen.moveTo(pts[0]); [pen.lineTo(q) for q in pts[1:]]; pen.closePath()
        new(f, name, w, pen.glyph())

    adv = lambda ch: f["hmtx"][f.getBestCmap()[ord(ch)]][0]      # noqa: E731
    bar = lambda cx, cy, l, t, r: [(cx - l / 2, cy - t / 2 - r), (cx + l / 2, cy - t / 2 + r), (cx + l / 2, cy + t / 2 + r), (cx - l / 2, cy + t / 2 - r)]      # noqa: E731
    lines("mn.O", adv("О"), solid("О", polys=[bar(393, 372, 480, 118, 0)])); lines("mn.o", adv("о"), solid("о", polys=[bar(318, 285, 380, 96, 0)]))
    lines("mn.u", adv("у"), solid("Y", fit=(14, -218, 588, 568)))
    lines("mn.tug", adv("Т"), solid("Т", polys=[bar(320, 432, 470, 104, 60), bar(320, 208, 470, 104, 60)]))
    return signs(f)


def tug(thick, length, angle, *centres):
    """The two bars of ₮ out of the font's own hyphen, with its own ends."""
    return {"uni20AE": parts("@T", *[dash(x - length / 2, y - thick / 2, x + length / 2, y + thick / 2, angle) for x, y in centres])}


G = "https://github.com/"
QUOTES = "“ ” ‘ ’ and · get normal room around them; the original sets them as wide as a Chinese character. "
CJK = "The Chinese, Japanese and Korean characters are left out: with them the file is %s. "
SAME = "No letter was altered."
FAMS = {
    "xueluo": src("Xueluo", "Xueluo MN", None, G + "srotn/xueluo-font", "s/xueluo.ttf", "xueluo", {
        # the crossbar of Н and н, with the snow on it, between the walls of О and о
        "uni04E8": parts("@О", {"glyph": "@Н", "clip": [215, 300, 527, 520], "fit": [140, 318, 615, None]}),
        "uni04E9": parts("@о", {"glyph": "@н", "clip": [204, 200, 437, 400], "fit": [135, 212, 480, None]}),
        "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "fit": [-6, -228, 540, 601]}, keep=False),
        # both bars are its own snow-covered top bar
        "uni20AE": parts("@T", *[{"glyph": "@Т", "clip": [0, 660, 640, 860], "fit": [96, y, 516, y + 120], "rotate": 13} for y in (385, 165)])},
        prep=signs, note="Its letters are Noto Sans SC with snow lying on them, made by the author's own program. " + CJK % "13 MB" + QUOTES + SAME),
    "nubistria": src("Nubistria Sans", "Zuraas MN", "Nubistria Sans", G + "takushun-wu/nubistria-sans", "s/nubistria.ttf", "nubistria", {
        "uni04E8": parts("@О", {"glyph": "mn.O"}, keep=False), "uni04E9": parts("@о", {"glyph": "mn.o"}, keep=False), "uni04AE": comp("@Y"),
        "uni04AF": parts("@у", {"glyph": "mn.u"}, keep=False), "uni20AE": parts("@T", {"glyph": "mn.tug"}, keep=False)}, prep=hatch,
        note="Based on WenYuan Sans and Source Han Sans. " + CJK % "40 MB" + SAME),
    "chillreunion": src("Chill Reunion Round", "Chill Reunion Round MN", None, G + "Warren2060/ChillReunion", "s/chillreunion.otf", "chillreunion", {
        "uni04E8": parts("@О", box(120, 325, 545, 425)), "uni04E9": parts("@о", box(115, 227, 455, 321)),
        "uni04AE": comp("@Y"), "uni04AF": parts("@у", {"glyph": "@Y", "fit": [26, -248, 505, 588]}, keep=False), **tug(94, 360, 14, (290, 440), (280, 232))},
        note="Based on Smiley Sans. " + CJK % "2 MB" + SAME),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=29, date="2026-12-26")
