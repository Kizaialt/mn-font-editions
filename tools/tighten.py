"""Proportional Cyrillic for Japanese fonts that set every Cyrillic letter one em wide.

The letters are only moved inside a narrower advance: no outline changes, and nothing but U+0400-052F is
touched. Side gaps come from the font's own Latin (straight sides like H n, round like O o, slanted like A v,
open like T), so Mongolian sits like the Latin text next to it. The result is a new source file,
sources/<id>/<name>-prop.ttf, and the pipeline then adds the Mongolian letters to it as usual.

    python -P tools/tighten.py            # the 8 batch-4 fonts (batch 5 calls apply() from make_batch5.py)
"""
import copy, json, os, pathlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont
from mnfont.positions import keep

ROOT = pathlib.Path(__file__).resolve().parent.parent
BATCH4 = "trainone reggaeone dotgothic16 stick hachimarupop yujiboku kaiseidecol yomogi".split()
YUJI = {"cap": dict(s=64, r=60, d=30, t=40), "low": dict(s=78, r=68, d=40, t=45)}     # its Cyrillic is lighter than its Latin
# fonts whose Latin cannot serve as the model: (cap, low) gaps for straight / round / slanted / open sides
GAPS = {"yujiboku": YUJI, "yujimai": YUJI, "yujisyuku": YUJI,
        "yomogi": {"cap": dict(s=78, r=58, d=28, t=32), "low": dict(s=76, r=52, d=28, t=32)}}      # half-width Latin
PIXEL = {"dotgothic16": 62.5, "shanwei16": 64, "marumiya": 100, "cubic11": 100, "boutique9": 100, "boutique7": 256}       # pixel fonts: one pixel each side
FLUSH = {"boutique9", "boutique7"}      # their Latin starts at the edge and has its one pixel on the right only
# sides of each letter: s straight, r round, d slanted, t open (T), f foot below the line, e open like C E
SIDES = dict(zip("АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ",
                 "dd sr sr st ff se se dd rr ss ss sd ds ss ss rr ss sr re tt dd rr dd sf ss ss sf tr ss sr rr sr rs".split()))
LOW = dict(а="rs", б="rr", е="re", ё="re")
NOTE = ("The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have "
        "proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other "
        "characters are untouched.")


def ink(gs, g):
    b = BoundsPen(gs)
    gs[g].draw(b)
    return b.bounds


def model(font, fid):
    if fid in GAPS:
        return GAPS[fid]
    cm, gs, h = font.getBestCmap(), font.getGlyphSet(), font["hmtx"]

    def side(ch, which="lr"):
        g = cm[ord(ch)]
        b = ink(gs, g)
        v = dict(l=b[0], r=h[g][0] - b[2])
        return max(4, sum(v[w] for w in which) / len(which))
    return {"cap": dict(s=side("H"), r=side("O"), d=side("A"), t=side("T")),
            "low": dict(s=side("n", "l"), r=side("o"), d=side("v"), t=side("v"))}


def tighten(src, dst, fid):
    f = TTFont(src, recalcTimestamp=False)
    keep(f)
    cm, gs, h, gl = f.getBestCmap(), f.getGlyphSet(), f["hmtx"], f["glyf"]
    gaps = model(f, fid)
    cyr = {g: chr(c) for c, g in cm.items() if 0x400 <= c <= 0x52F}
    plan = {}
    for g, ch in cyr.items():
        low = ch != ch.upper()
        up = ch.upper()
        a, b = (LOW.get(ch) if low else None) or SIDES.get(up, "rr")
        q = gaps["low" if low else "cap"]
        q = dict(q, f=(q["t"] + q["s"]) / 2, e=(q["r"] + q["t"]) / 2)
        x0, _, x1, _ = ink(gs, g)
        if fid in PIXEL:
            px = PIXEL[fid]
            left = 0 if fid in FLUSH else 1
            plan[g] = (round(px * (left - round(x0 / px))), round(px * (round((x1 - x0) / px) + left + 1)))
        else:
            plan[g] = (round(q[a] - x0), round(q[a] + (x1 - x0) + q[b]))
    for g, (dx, adv) in plan.items():
        t = gl[g]
        if t.isComposite():     # its parts may have moved themselves
            for c in t.components:
                c.x += dx - plan.get(c.glyphName, (0, 0))[0]
        else:
            t.coordinates.translate((dx, 0))
    for g, (dx, adv) in plan.items():
        gl[g].recalcBounds(gl)
        h[g] = (adv, gl[g].xMin)
    f.save(dst)
    check(src, dst, plan)
    return gaps, plan


def check(src, dst, plan):
    """Only the planned letters differ, and only by a sideways move."""
    a, b = TTFont(src), TTFont(dst)
    assert a.getGlyphOrder() == b.getGlyphOrder()
    for t in a.keys():
        assert t not in ("gvar", "HVAR"), "static fonts only"
        if t == "cmap":         # same contents, fontTools only writes it in another order
            assert [(x.platformID, x.platEncID, x.format, getattr(x, "cmap", None), getattr(x, "uvsDict", None)) for x in a[t].tables] == \
                   [(x.platformID, x.platEncID, x.format, getattr(x, "cmap", None), getattr(x, "uvsDict", None)) for x in b[t].tables], "cmap changed"
        elif t == "vhea":       # fontTools recomputes the extreme side bearings; the metrics themselves stay
            assert all(getattr(a[t], k) == getattr(b[t], k) for k in ("ascent", "descent", "lineGap")), "vhea changed"
        elif t == "vmtx":       # and may store equal heights in fewer entries
            assert a[t].metrics == b[t].metrics, "vmtx changed"
        elif t not in ("GlyphOrder", "glyf", "loca", "hmtx", "head", "hhea", "maxp"):
            assert a.reader[t] == b.reader[t], f"table {t} changed"
    for g in a.getGlyphOrder():
        ca, ea, fa = a["glyf"][g].getCoordinates(a["glyf"])
        cb, eb, fb = b["glyf"][g].getCoordinates(b["glyf"])
        assert list(ea) == list(eb) and list(fa) == list(fb), g
        dx, adv = plan.get(g, (0, a["hmtx"][g][0]))
        assert b["hmtx"][g][0] == adv, g
        assert all(abs(q[0] - p[0] - dx) < 0.01 and p[1] == q[1] for p, q in zip(ca, cb)), g


def apply(spec, fid):
    """Point a family's settings at its proportional source."""
    fc = spec["fonts"][0]
    orig = spec.setdefault("source_original", fc["source"])
    prop = orig[:-4] + "-prop.ttf"
    gaps, plan = tighten(ROOT / orig, ROOT / prop, fid)
    fc["source"] = prop
    spec["version_suffix"], spec["date"] = "MN 0.2", "2026-12-22"
    spec["spacing_note"] = NOTE
    ref = json.load(open(ROOT / "tools/families/jura.json", encoding="utf-8"))["glyphs"]
    for u, case in (("uni04AE", "cap"), ("uni04AF", "low")):
        g = spec["glyphs"].get(u)
        if g:
            g.pop("advance_like", None)
            if fid in PIXEL:
                g["side_gap"] = PIXEL[fid]
            elif fid in GAPS:       # Latin Y v are spaced for another width: use the gaps of the Cyrillic У у
                g["side_gap"] = GAPS[fid][case]["d"]
            if u == "uni04AE":
                g["kern_lookalike"] = copy.deepcopy(ref[u]["kern_lookalike"])
                if g["build"]["base"] == "@V":
                    g["kern_lookalike"]["latin_twin"] = "@V"
    w = [adv for _, adv in plan.values()]
    print(f"{fid}: {len(plan)} letters, 1000 -> {min(w)}..{max(w)} | gaps", {k: {x: round(y) for x, y in v.items()} for k, v in gaps.items()} if fid not in PIXEL else "pixel grid")
    return spec


if __name__ == "__main__":
    for i in sys.argv[1:] or BATCH4:
        p = ROOT / "tools/families" / f"{i}.json"
        spec = apply(json.load(open(p, encoding="utf-8")), i)
        p.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
