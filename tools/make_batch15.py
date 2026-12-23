"""Settings of the batch 15 editions (2026-12-23): CAT-Fonts by Peter Wiegel (www.peter-wiegel.de), all OFL.

    python -P tools/make_batch15.py [family_id ...]        (same machinery as make_batch5.py)
"""
import json, os, pathlib, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from fontTools.pens.ttGlyphPen import TTGlyphPen
from make_batch5 import U_FROM_V, Y_FROM_V
from make_batch6 import fam, fit
from make_batch7 import comp
from make_batch8 import ROUND
from make_batch13 import CAPS, owner, parts

P = pathlib.Path("D:/Claude/font-packs"); S = P / "sweep11"; (S / "lic").mkdir(exist_ok=True)
V = {**U_FROM_V}
W = json.load(open(S / "w2.json", encoding="utf-8"))
BODY = (P / "sweep9/lic/VeskoRadic__tihana-font.txt").read_text("utf-8"); BODY = BODY[BODY.index("This Font Software is licensed"):]


def cat(i, name, glyphs, **kw):
    """Font i of the sweep; its licence file is made of the copyright line and the reserved name that the maker's own licence text gives."""
    r = W[i]; assert r["a"] or r["b"], r["fam"]
    rfn = re.sub(r"^with\s+(the\s+)?Reserved\s+Font\s+Name\s*", "", r["rf"][0]).strip(" .\"'\x84\x93")[:40] if r["rf"] else None
    c = re.sub(r"[<>]", "", r["cr"][0]).split(" (http")[0].split(", www")[0].strip(" ,") if r["cr"] else "Copyright (c) " + re.search(r"20\d\d", r["n0"]).group() + " Peter Wiegel"
    lic = S / "lic" / f"{i}.txt"; lic.write_text(c + (f",\nwith Reserved Font Name {rfn}" if rfn else "") + ".\n\n" + BODY, encoding="utf-8", newline="\n")
    base = " ".join(r["fam"].split())
    return fam(base, name, rfn, (r["zip"].replace("http://", "https://").replace(" ", "%20"), P / r["file"], lic), glyphs, regular=True, **kw)


def lamps(base, *rows):
    """10mal12Lampen: lamps of its 10 x 12 board."""
    return parts(base, {"dots": list(rows), "px": 92.15, "top": 1101.1, "left": 91.9, "r": 41})


def tile(ch, *box):
    return {"glyph": "@" + ch, "clip": list(box)}


def wide_t(*fits):
    """Nathan: T is far wider than its advance (the next letter slides under it), so a price would run into the sign: ₮ gets the width of Y."""
    return parts("@Y", {"glyph": "@T"}, *[{"glyph": "@–", "fit": list(f), "rotate": 20} for f in fits], keep=False)


def hole(x0, y0, x1, y1):
    return {"cut": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]}


def tug(t, h, k=.62):
    """₮ of the shaded and patterned fonts: two bars out of the font's own hyphen, laid over T.  t = box of T, h = height of the hyphen's ink."""
    x0, y0, x1, y1 = t; cx, w, H = (x0 + x1) / 2, (x1 - x0) * k, y1 - y0; b = min(h * .75, H * .15); m = y0 + H * .37
    f = lambda y: {"glyph": "@-", "fit": [round(cx - w / 2), round(y - b / 2), round(cx + w / 2), round(y + b / 2)], "rotate": 14, "knock": True}      # noqa: E731
    return {**GREEK, "uni20AE": parts("@T", f(m + H * .13), f(m - H * .13))}


def specks(f):
    """Baltic Nehrung: Л л Ц ц µ carry a 1-unit speck far to the right, and their widths were measured to it (a hole after every Л)."""
    g = f["glyf"]
    for n in ("uni041B", "uni043B", "uni0426", "uni0446", "mu"):
        q = g[n]; co, ends, fl = q.getCoordinates(g); out, a = [], 0
        for e in ends:
            c = [(co[i][0], co[i][1], fl[i]) for i in range(a, e + 1)]; a = e + 1
            if max(x[1] for x in c) - min(x[1] for x in c) > 3 or max(x[0] for x in c) - min(x[0] for x in c) > 3:
                out.append(c)
        assert 0 < len(out) < len(ends), n
        pen = TTGlyphPen(None)
        for c in out:
            _draw(pen, c)
        g[n] = pen.glyph(); g[n].recalcBounds(g); f["hmtx"][n] = (g[n].xMax + 45, g[n].xMin)      # 45 = the gap after Н П И
    return True


def _draw(pen, c):
    k = next(i for i, x in enumerate(c) if x[2] & 1); c = c[k:] + c[:k]; pen.moveTo(c[0][:2]); off = []
    for x, y, on in c[1:]:
        if on & 1:
            pen.qCurveTo(*off, (x, y)) if off else pen.lineTo((x, y)); off = []
        else:
            off.append((x, y))
    if off:
        pen.qCurveTo(*off, c[0][:2])
    pen.closePath()


def no_joke(f):
    """CAT Kakographie ("bad spelling") respells Latin text as you type (v -> f, sch -> ch ...): that feature is emptied, the letters stay."""
    n = 0
    for r in f["GSUB"].table.FeatureList.FeatureRecord:
        if r.FeatureTag == "calt":
            r.Feature.LookupListIndex, r.Feature.LookupCount = [], 0; n += 1
    assert n
    return True


def widths(f):
    """Some of the originals give a few rare glyphs a width of about 64 000 units (a negative number gone wrong): their ink is put back in its box, with even sides."""
    u, g = f["head"].unitsPerEm, f["glyf"]
    for n, (w, lsb) in list(f["hmtx"].metrics.items()):
        if w > 6 * u:
            x = g[n]
            if x.numberOfContours < 1:
                f["hmtx"][n] = (u // 2, lsb); continue
            x.recalcBounds(g); side = max(min(x.xMin, u // 10), u // 25)
            x.coordinates.translate((side - x.xMin, 0)); x.recalcBounds(g); f["hmtx"][n] = (x.xMax + side, x.xMin)      # some are drawn far outside their own box
    return True


def flip_yu(f):
    """Zschusch and XAYAX: Ю and ю are drawn backwards (the ring on the left): they are mirrored."""
    g = f["glyf"]; N = {f.getBestCmap()[u] for u in (0x42E, 0x44E)}
    for n in N:
        q = g[n]; w = f["hmtx"][n][0]
        if q.isComposite():
            assert all(c.glyphName in N for c in q.components), n; continue
        gc, ends, fl = q.getCoordinates(g); out, a = [], 0
        for e in ends:               # mirrored outlines run the other way round: turn them back
            out.append([(w - gc[k][0], gc[k][1], fl[k]) for k in range(e, a - 1, -1)]); a = e + 1
        pen = TTGlyphPen(None)
        for c in out:
            _draw(pen, c)
        g[n] = pen.glyph(); g[n].recalcBounds(g); f["hmtx"][n] = (w, g[n].xMin)
    return True


def short_y(f):
    """Via-A-Vis: Ы has a broken advance (64316 units); ы is the same drawing with a good one."""
    for t in f["cmap"].tables:
        if t.isUnicode():
            t.cmap[0x42B] = t.cmap[0x44B]
    return widths(f)


GREEK = {"uni04E8": comp("@Θ"), "uni04E9": comp("@Θ"), "uni04AE": comp("@Υ"), "uni04AF": comp("@Υ")}

FAMS = {
    "lampen10": cat(0, "10mal12 Lampen MN", {**{u: lamps("@О", *[""] * 5, "..######..", "..######..") for u in ("uni04E8", "uni04E9")}, **CAPS,
                    "uni20AE": lamps("@T", *[""] * 4, "......##..", "..######..", "..##......", "......##..", "..######..", "..##......")}),
    "cat5by7": cat(2, "5by7 MN", {"uni20AE": parts("@T", {"dots": ["", "", "...#.", ".#...", "...#.", ".#..."], "px": 100, "top": 700, "left": 50, "r": 50}),
                "uni04AF": parts("@у", {"dots": ["#...#", ".#.#.", "..#..", "..#..", "..#.."], "px": 100, "top": 500, "left": 50, "r": 50}, keep=False)}),
    "aurachheavy": cat(6, "Baavgai MN", V),
    "fehmarnbelt": cat(9, "Fehmarn Belt MN", CAPS),
    "bernardomoda": cat(22, "Zagvar MN", V),
    "bernardocontrast": cat(23, "Goyol MN", V, prep=owner("Copyright (c) 2017 Peter Wiegel")),
    "catdyfa": cat(28, "Khavtan MN", {"uni04E8": parts("@О", tile("Н", 215, 285, 352, 404)), "uni04E9": parts("@о", tile("е", 215, 208, 352, 285)), "uni04AE": comp("@Y"),
                    "uni04AF": parts("@у", {"glyph": "@Y", "dy": -165}, keep=False), "uni20AE": parts("@T", tile("Н", 70, 285, 495, 404), tile("Н", 70, 90, 495, 208))}),
    "kakographie": cat(31, "Surguuli MN", {**Y_FROM_V, **ROUND}, prep=no_joke, note="The original respells Latin text for fun as you type (v becomes f); that feature is switched off here. No letter was altered.", glyph_opts={"uni04AE": {"kern_lookalike": None}}),
    "catneuzeit": cat(34, "Shine Tsag MN", V),
    "catrhythmus": cat(38, "Khemnel MN", V),
    "doergon": cat(45, "Lantuu MN", CAPS, prep=widths, note="A few rare signs had a broken width of about 64 000 units in the original; they now have a normal one. No letter was altered."),
    "fundamental": cat(53, "Suuri MN", V),
    "fundamentalschwer": cat(57, "Khund Suuri MN", V),
    "googee": cat(59, "Shoo MN", V),
    "kanalisirung": cat(66, "Gudamj MN", CAPS),
    "kkbahn": cat(68, "Tumur Zam MN", {"uni04AF": parts("@v", {"poly": [[88, -97], [149, -97], [149, 70], [88, 70]]})}),
    "luxembourg1910": cat(70, "Guur MN", V),
    "nathan": cat(74, "Tsever MN", {**Y_FROM_V, **V, "uni20AE": wide_t((330, 600, 865, 655), (330, 360, 865, 415))}),
    "nathanexpandet": cat(76, "Uudam MN", {**Y_FROM_V, **V, "uni20AE": wide_t((560, 600, 1232, 655), (560, 360, 1232, 415))}),
    "omegacat": cat(78, "Subd MN", V),
    "osterbar": cat(79, "Tuulai MN", V),
    "postbus": cat(81, "Shuudan MN", CAPS, prep=owner("Copyright (c) 2018 Peter Wiegel")),
    "rueck": cat(89, "Khurd MN", {"uni04AF": fit("@у", "@Y", (102, 1, 506, 483))}),
    "tyskland45": cat(91, "Nisleg MN", V),
    "sowjetschablone": cat(94, "Zavod MN", CAPS),
    "tokeely": cat(101, "Delgets MN", CAPS, prep=widths, note="A few rare signs had a broken width of about 64 000 units in the original; they now have a normal one. No letter was altered."),
    "tschichold": cat(102, "Zokhiomj MN", V, prep=widths, note="A few rare signs had a broken width of about 64 000 units in the original; they now have a normal one. No letter was altered."),
    "wattauchimma": cat(105, "Taivan MN", V),
    # shaded and patterned: the maker's own Greek Θ and Υ carry the shade or the pattern
    "balticbeach": cat(8, "Elsen MN", tug((21, -1, 479, 701), 120)),
    "balticbubbles": cat(10, "Khuus MN", tug((22, 0, 478, 700), 118)),
    "balticnehrung": cat(12, "Dolgio MN", tug((22, -50, 529, 701), 168), prep=specks, note="Л, Ц and µ had a stray speck that made them far too wide in the original; the speck is gone and they are spaced like the other letters."),
    "balticsky": cat(13, "Tenger MN", tug((72, -50, 528, 650), 118)),
    "balticstorm": cat(14, "Shuurga MN", tug((22, 0, 478, 700), 118)),
    "dyfainvers": cat(27, "Khavtan Urvuu MN", {"uni04E8": parts("@О", hole(215, 285, 352, 404)), "uni04E9": parts("@о", hole(215, 208, 352, 285)), "uni04AE": comp("@Υ"), "uni04AF": comp("@γ"),
                      "uni20AE": parts("@T", hole(70, 285, 495, 404), hole(70, 90, 495, 208))}),
    "neuzeitschatten": cat(33, "Suuder MN", {**tug((0, -60, 520, 730), 175), "uni04E9": fit("@о", "@Θ", (21, -75, 656, 535)), "uni04AF": comp("@γ")}),
    "catstack": cat(39, "Davkhar MN", tug((65, 0, 2376, 3109), 951), prep=widths, note="A few rare signs had a broken width of about 64 000 units in the original; they now have a normal one. No letter was altered."),
    "doergonshift": cat(47, "Zuzaan MN", tug((75, -45, 1619, 1620), 397), prep=widths, note="A few rare signs had a broken width of about 64 000 units in the original; they now have a normal one. No letter was altered."),
    "lichtepostbus": cat(82, "Dugtui MN", tug((6, 0, 383, 720), 183), prep=owner("Copyright (c) 2018 Peter Wiegel")),
    "tokeelyschatten": cat(100, "Khairtsag MN", tug((40, -60, 710, 510), 170), prep=widths, note="A few rare signs had a broken width of about 64 000 units in the original; they now have a normal one. No letter was altered."),
    "viaavis": cat(103, "Zaag MN", GREEK, prep=short_y, note="Ы had a broken width in the original; it now uses the identical ы; _ had one too. No other letter was altered."),
    "xayax": cat(108, "Khashaa MN", GREEK, prep=flip_yu, note="Ю was drawn backwards in the original and is mirrored here. No other letter was altered."),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=15)
