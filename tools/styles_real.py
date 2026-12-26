#!/usr/bin/env python3
"""Job R (2026-12-26): MN editions of the further styles the original makers drew.

    python -P tools/styles_real.py build  id[:code,code] ...    builds into font-packs/sweep38/work, checks every file
    python -P tools/styles_real.py family id ...                family checks (names link, holes, stems, metrics)
    python -P tools/styles_real.py ship   id ...                copies a finished family into build/, adds to FONTLOG.md

The official file of a style goes through the same preparation (make_batchN.py) and the same recipe
(tools/families/<id>.json) as our Regular; tools/styles_real.json holds what a single style needs differently:
    {id: {"map": {code: [style name, weight]}, "drop": {code: why}, "signs": {code: {...}},
          "glyphs": {code or "*": {glyph: {...build...}}}, "note": text}}
Codes are the maker's weight + "i" for italic.  The Regular file is never touched.  A big CJK font is first cut down to
Latin, Greek, Cyrillic, punctuation, digits, currency, marks.
"""
for _s in (__import__("sys").stdout, __import__("sys").stderr):
    _s.reconfigure(encoding="utf-8")
import contextlib, copy, importlib, io, json, math, os, pathlib, re, shutil, sys, traceback
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
S38 = pathlib.Path("D:/Claude/font-packs/sweep38")
sys.path[:0] = [str(HERE), str(HERE / "styles_real_src")]
from fontTools.ttLib import TTFont
import build_mn, check_positions, signs, tighten, verify_mn
import make_batch5 as mb
from mnfont.positions import keep
from spec import SPEC
from fetch import path as src_path

DATE = "2026-12-26"
NAMES = {100: "Thin", 200: "ExtraLight", 300: "Light", 350: "Book", 400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold", 800: "ExtraBold", 850: "Heavy", 900: "Black"}
SET = HERE / "styles_real.json"


def tug2(gs, locs, name, spec):
    """The two bars of ₮ fitted between the crossbar (and its hanging serifs) and the foot serifs of T, for bold
    and slab faces where the usual rule leaves no white: the bars get thinner and flatter until the gaps are open.
    thickness (part of the crossbar), span (part of T's width), angle, white (smallest gap as part of the bar), edge (outer gaps as part of the inner one)"""
    from mnfont.construct import build_parts, deslant, measure_t_shape
    from mnfont.outline import ink_intervals
    base, k = spec["base"], spec.get("_slant", 0.0) if spec.get("_italic") else 0.0
    sh = deslant(gs.shape(base, {}), k)
    m = measure_t_shape(sh)
    (sl, sr), (b0, b1) = m["stem"], m["bar"]
    cx, tb = (sl + sr) / 2, b1 - b0
    half = max((sr - sl) * (.5 + spec.get("out", .5)), spec.get("span", .62) * (m["x1"] - m["x0"]) / 2)
    mid, zone = (m["y0"] + b0) / 2, []
    for i in range(1, 25):
        for x in (sl - (cx + half - sr) * i / 24.5, sr + (cx + half - sr) * i / 24.5):
            iv = [(-9e9, m["y0"])] + ink_intervals(sh, x, 0) + [(9e9, 9e9)]
            if any(a < mid < b for a, b in iv[1:-1]):     # still inside a stem that is not quite upright
                continue
            lo = max(b for a, b in iv if a < mid)
            zone.append((x - cx, max(lo, m["y0"]), min([a for a, b in iv if a >= mid])))
    zone = [(x, lo, hi if hi < 8e9 else b0) for x, lo, hi in zone]
    if not zone:
        return True
    if spec.get("ask"):         # is there room for the usual two bars?
        s = math.tan(math.radians(20))
        return min(hi - s * x for x, lo, hi in zone) - max(lo - s * x for x, lo, hi in zone) > 4.4 * .78 * tb
    q, best = spec.get("edge", .7), None
    for tenth in range(int(spec.get("angle", 20) * 2), int(spec.get("angle_min", 11) * 2) - 1, -1):
        s = math.tan(math.radians(tenth / 2))
        top, low = min(hi - s * x for x, lo, hi in zone), max(lo - s * x for x, lo, hi in zone)
        D = top - low
        t = min(spec.get("thickness", .7) * tb, D / (2 + (1 + 2 * q) * spec.get("white", .8)))
        if best is None or t > best[0] * 1.04:
            best = (t, s, top, low)
        if t >= spec.get("thickness", .7) * tb * .999:
            break
    t, s, top, low = best
    g = (top - low - 2 * t) / (1 + 2 * q)
    e = q * g
    gmax = spec.get("gap_max", 1.5) * t
    if g > gmax:
        e, g = e + (g - gmax) / 2, gmax
    cs = [top - e - t / 2, low + e + t / 2]
    y0s = []
    for c in cs:
        pts = [(cx - half, c - s * half - t / 2), (cx + half, c + s * half - t / 2), (cx + half, c + s * half + t / 2), (cx - half, c - s * half + t / 2)]
        y0s.append({"poly": [[x + k * y, y] for x, y in pts]})
    b = build_parts(gs, locs, name, {"base": base, "parts": y0s})
    b.notes = [f"'{base}' + two bars fitted between crossbar and foot: thickness {t:.0f}, angle {math.degrees(math.atan(s)):.1f}, gaps {e:.0f}/{g:.0f}/{e:.0f}"]
    return b


def ylow(gs, locs, name, spec):
    """ү for cursive italics whose v is round and closes at the top (with a stem it reads as р): the font's own Y pressed
    to the small letters, its strokes brought to the weight of н.  base у (width), stem_ref Y, bar_ref н."""
    from mnfont.construct import Built, deslant, reslant, round_shape
    from mnfont.outline import bounds, ink_intervals
    k = spec.get("_slant", 0.0) if spec.get("_italic") else 0.0
    Y, n, u = (signs.union(deslant(gs.shape(spec[q], {}), k)) for q in ("stem_ref", "bar_ref", "base"))
    b, bn, bu = bounds(Y), bounds(n), bounds(u)
    top, low = bn[3], spec.get("desc", bu[1])
    at = lambda s, q, f: (lambda iv: iv[0][1] - iv[0][0])(ink_intervals(s, q[1] + f * (q[3] - q[1]), 1))
    sy = (top - low) / (b[3] - b[1])
    sx = spec.get("wide", .82) * sy
    want, have = at(n, bn, .3), at(Y, b, .2)
    add = max(0, (want * spec.get("weight", 1) - have * sx) / 2)
    s = signs.scale(Y, sx, (top - low - 2 * add) / (b[3] - b[1]))
    s = signs.grow(s, add, spec.get("join", "miter")) if add > .5 else s
    q = bounds(s)
    s = signs.move(s, 0, low - q[1])
    s = [reslant(c, k) for c in s]
    q, adv = bounds(s), gs.advance(spec["base"], {})
    s = signs.move(s, (adv - q[0] - q[2]) / 2 + spec.get("dx", 0))
    out = Built(name, "simple", metrics_base=spec["base"])
    out.shapes[()] = round_shape(signs.tidy(s))
    out.notes.append(f"'{spec['stem_ref']}' pressed to the small letters, strokes {add:.0f} thicker on each side")
    return out


def auto_join(font, spec):
    """v_stem_union: how far the stem may reach up into v without standing in its opening (thin weights)"""
    from mnfont.construct import deslant
    from mnfont.outline import GlyphSets, bounds, ink_intervals, nearest_interval
    cm, gs = font.getBestCmap(), GlyphSets(font)
    k = math.tan(math.radians(-font["post"].italicAngle)) if font["post"].italicAngle else 0.0
    v = deslant(gs.shape(cm[ord(spec["base"][1])], {}), k)
    x0, y0, x1, y1 = bounds(v)
    c = sum(nearest_interval(ink_intervals(v, y0 + spec.get("probe", .04) * (y1 - y0), 1), (x0 + x1) / 2)) / 2 + spec.get("stem_shift", 0)
    iv = ink_intervals(v, c, 0)
    return round(max(.02, min(.2, (iv[0][1] - y0) / (y1 - y0) - .004)), 4) if iv else .2


def pixfine(gs, locs, name, spec):
    """Pixel Code: a weight is made by letting every pixel grow or shrink to the right and up (dx, dy); neighbours stay joined,
    corners of thin weights are bridged by a small square.  k = slant."""
    from mnfont.construct import Built, _path_to_shape, _shape_to_path, rect, round_shape
    import pathops
    px, w, h, k = spec["px"], spec["px"] + spec["dx"], spec["px"] + spec["dy"], spec.get("k", 0)
    on = {(c, r) for r, row in enumerate(spec["rows"]) for c, ch in enumerate(row) if ch == "#"}
    X, Y = (lambda c: spec.get("left", 0) + c * px), (lambda r: spec["top"] - (r + 1) * px)
    box = []
    for c, r in on:
        x, y = X(c), Y(r)
        box.append((x, y, x + w, y + h))
        if (c + 1, r) in on:
            box.append((x, y, x + px + w, y + h))
        if (c, r - 1) in on:
            box.append((x, y, x + w, y + px + h))
        for s in (1, -1):
            if w < px and (c + s, r - 1) in on and (c + s, r) not in on and (c, r - 1) not in on:
                box.append((x + w, y + h, x + px, y + px) if s > 0 else (x - px + w, y + h, x, y + px))
    s = signs.union(*[[rect(*b)] for b in box])
    out = Built(name, "simple", metrics_base=spec["base"])
    out.shapes[()] = round_shape([[(x + k * y, y, o) for x, y, o in c] for c in s])
    out.notes.append(f"pixels {w} x {h} on the grid of {px}")
    return out


def signs_rows(fid):
    return json.loads((HERE / "signs.json").read_text(encoding="utf-8"))[fid]["№"]["rows"]


def smear(rows):
    return ["".join("#" if "#" in (r + ".")[i:i + 1] + ("." + r)[i:i + 1] else "." for i in range(len(r) + 1)) for r in rows]


def lean(rows, low, step):
    """slanted pixel font: a row moves one pixel for every `step` rows; low = row number of the last row above the baseline.
    Returns the rows and the pixels the left edge moves."""
    s = [(low + len(rows) - 1 - n) // step for n in range(len(rows))]
    return ["." * (q - min(s)) + r for q, r in zip(s, rows)], min(s)


from mnfont import construct
construct.BUILDERS["tug2"], construct.BUILDERS["ylow"], construct.BUILDERS["pixfine"] = tug2, ylow, pixfine


def hook_crimson(f, code):
    """Ё carries a caron in the original italic: it gets the shape of the font's own Ë."""
    cm = f.getBestCmap()
    f["glyf"][cm[0x401]], f["hmtx"][cm[0x401]] = copy.deepcopy(f["glyf"][cm[0xCB]]), f["hmtx"][cm[0xCB]]


def hook_bearings(f, code):
    """Side bearings that differ from the outlines: the outlines move to where they are drawn, nothing changes on paper."""
    gl, hm = f["glyf"], f["hmtx"].metrics
    d = {g: hm[g][1] - gl[g].xMin for g in f.getGlyphOrder() if getattr(gl[g], "numberOfContours", 0)}
    for g in f.getGlyphOrder():
        m = gl[g]
        if g not in d:
            continue
        if m.isComposite():
            for c in m.components:
                c.x += d[g] - d.get(c.glyphName, 0)
        elif d[g]:
            m.coordinates.translate((d[g], 0))
    for g in d:
        gl[g].recalcBounds(gl)


def redraw(f, ch, shape, adv=None):
    """another outline for a letter the font has"""
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    g, pen = f.getBestCmap()[ord(ch)], TTGlyphPen(None)
    for ct in construct.round_shape(shape):
        i = next(k for k, p in enumerate(ct) if p[2])
        ct, off = ct[i:] + ct[:i], []
        pen.moveTo(ct[0][:2])
        for x, y, on in ct[1:] + ct[:1]:
            if not on:
                off.append((x, y))
            elif off:
                pen.qCurveTo(*off, (x, y)); off = []
            else:
                pen.lineTo((x, y))
        pen.closePath()
    f["glyf"][g] = pen.glyph()
    f["glyf"][g].recalcBounds(f["glyf"])
    f["hmtx"][g] = (adv or f["hmtx"][g][0], f["glyf"][g].xMin)


def hook_yo(f, code):
    """Involve: ё of two italics is torn in the original: it is е with the dots of that ё again."""
    S, cm, gs = signs, f.getBestCmap(), signs.GlyphSets(f)
    e, yo = gs.shape(cm[0x435], {}), gs.shape(cm[0x451], {})
    top = S.bounds(e)[3]
    redraw(f, "ё", S.union(e) + [c for c in S.union(yo) if S.bounds([c])[1] > top], f["hmtx"][cm[0x435]][0])


def from_capital(ch):
    """a small letter that is torn in the original: its own capital in the size and weight of the small letters"""
    def go(f, code):
        S, cm, gs = signs, f.getBestCmap(), signs.GlyphSets(f)
        C, n, old = (S.union(gs.shape(cm[ord(c)], {})) for c in (ch.upper(), "н", ch))
        H = S.union(gs.shape(cm[ord("Н")], {}))
        b, n0, old = S.bounds(C), S.bounds(n), S.bounds(old)
        w = lambda s: (lambda i: i[0][1] - i[0][0])(construct.ink_intervals(s, S.bounds(s)[3] * .25, 1))
        sx = (old[2] - old[0]) / (b[2] - b[0])
        add = max(0, (w(n) - w(H) * sx) / 2)
        over = (b[3] - S.bounds(H)[3]) * .8         # round letters reach a little over the line
        s = S.scale(C, (old[2] - old[0] - 2 * add) / (b[2] - b[0]), (n0[3] - n0[1] + 2 * over - 2 * add) / (b[3] - b[1]))
        s = S.grow(s, add, "round" if ch == "ч" else "miter")
        q = S.bounds(s)
        redraw(f, ch, S.move(s, old[0] - q[0], n0[1] - over - q[1]))
    return go


def gaps(f, ch, left, right):
    """the same outline with other white at its sides"""
    g, gl = f.getBestCmap()[ord(ch)], f["glyf"]
    m = gl[g]
    m.recalcBounds(gl)
    dx = round(left - m.xMin)
    if m.isComposite():
        for c in m.components:
            c.x += dx
    else:
        m.coordinates.translate((dx, 0))
    m.recalcBounds(gl)
    f["hmtx"][g] = (round(m.xMax + right), m.xMin)


def hook_allo(f, code):
    """AlloRU's obliques: the Cyrillic letters without a Latin twin have the wrong widths; they get those of the upright style."""
    src = pathlib.Path(src_path("allo", code[:-1], SPEC["allo"][code[:-1]]))
    U = TTFont(src)
    cu, cm, gs = U.getBestCmap(), f.getBestCmap(), U.getGlyphSet()
    from fontTools.pens.boundsPen import BoundsPen
    from fontTools.pens.transformPen import TransformPen
    k, H = math.tan(math.radians(-f["post"].italicAngle)), [None, None]
    b = BoundsPen(gs); gs[cu[ord("H")]].draw(b)
    y0 = (b.bounds[0] - f["glyf"][cm[ord("H")]].xMin) / k
    for c, g in cu.items():
        if c in cm and abs(gs[g].width - f["hmtx"][cm[c]][0]) > 2:
            p = BoundsPen(gs)
            gs[g].draw(TransformPen(p, (1, 0, k, 1, -k * y0, 0)))
            if p.bounds and f["glyf"][cm[c]].numberOfContours:
                gaps(f, chr(c), p.bounds[0], gs[g].width - p.bounds[2])
                f["hmtx"][cm[c]] = (gs[g].width, f["glyf"][cm[c]].xMin)


def hook_comic(f, code):
    """Comic Relief Bold: о and ю run into the next letter; they get the white of the Latin o."""
    cm = f.getBestCmap()
    o = f["glyf"][cm[ord("o")]]
    l, r = o.xMin, f["hmtx"][cm[ord("o")]][0] - o.xMax
    gaps(f, "о", l, r)
    gaps(f, "ю", f["glyf"][cm[ord("ю")]].xMin, r)


def hook_seed(f, code):
    """LINE Seed JP ExtraBold: Cyrillic capitals set on one width; they get the white they have in the Bold."""
    B = TTFont(src_path("lineseedjp", "700", SPEC["lineseedjp"]["700"]))
    cb, cm = B.getBestCmap(), f.getBestCmap()
    k = f["glyf"][cm[ord("H")]].xMin / B["glyf"][cb[ord("H")]].xMin
    for ch in "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯЁ":
        m = B["glyf"][cb[ord(ch)]]
        if f["hmtx"][cm[ord(ch)]][0] == 1000:
            gaps(f, ch, m.xMin * k, (B["hmtx"][cb[ord(ch)]][0] - m.xMax) * k)


def hook_caslon(f, code):
    """George Williams's Caslon Roman: Ж Й й stand too far from the next letter"""
    n = f["hmtx"][f.getBestCmap()[ord("н")]][0] - f["glyf"][f.getBestCmap()[ord("н")]].xMax
    for ch, r in (("Ж", 0), ("Й", 20), ("й", 20)):
        gaps(f, ch, f["glyf"][f.getBestCmap()[ord(ch)]].xMin * (.4 if ch == "Ж" else 1), r)


def hook_kobza(f, code):
    """Kobza Mono Bold: Ж ж Ф stayed thin in the original; their strokes get heavier inside the same height and width."""
    S, cm, gs = signs, f.getBestCmap(), signs.GlyphSets(f)
    for ch, d in (("Ж", 24), ("ж", 26), ("Ф", 30)):
        s = S.union(gs.shape(cm[ord(ch)], {}))
        b = S.bounds(s)
        g = S.grow(s, d, "miter")
        q = S.bounds(g)
        g = S.scale(g, 1, (b[3] - b[1]) / (q[3] - q[1]))
        q = S.bounds(g)
        redraw(f, ch, S.move(g, (b[0] + b[2] - q[0] - q[2]) / 2, b[1] - q[1]))


def hook_dots(f, code):
    """5by7 Light: Ц is drawn as Щ in the original; it gets the dots it has in the Regular."""
    cm, gs = f.getBestCmap(), signs.GlyphSets(f)
    O = gs.shape(cm[ord("О")], {})
    dot = min(O, key=lambda c: (signs.bounds([c])[1], signs.bounds([c])[0]))
    b = signs.bounds([dot])
    x, y, P = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2, 105.8
    rows = ["#...#"] * 5 + ["#####", "....#"]
    redraw(f, "Ц", [k for r, row in enumerate(rows) for c, q in enumerate(row) if q == "#" for k in signs.move([dot], 106 + c * P - x, 32 + (6 - r) * P - y)])


def hook_ferrite(f, code):
    """Ferrite Core has п but no П: its own п with longer legs."""
    from make_batch33 import put
    S, cm, gs = signs, f.getBestCmap(), signs.GlyphSets(f)
    p, H = S.union(gs.shape(cm[0x43F], {})), S.bounds(gs.shape(cm[0x41D], {}))
    b = S.bounds(p)
    k = H[3] - b[3]
    put(f, "uni041F", f["hmtx"][cm[0x43F]][0], [[(x, y + k if y > b[3] / 2 else y, o) for x, y, o in c] for c in p])
    for t in f["cmap"].tables:
        if t.isUnicode():
            t.cmap[0x41F] = "uni041F"


def hook_marks(f, code):
    from make_batch10 import no_mark_filter
    no_mark_filter(f)


def hook_mincho(f, code):
    """Zen Old Mincho: small Cyrillic letters get the side gaps they have in the Regular, narrower as those of Н are."""
    R = TTFont(ROOT / "sources/zenoldmincho/ZenOldMincho-Regular.ttf")
    cr, cm = R.getBestCmap(), f.getBestCmap()
    k = f["hmtx"][cm[0x41D]][1] / R["hmtx"][cr[0x41D]][1]
    for c in range(0x430, 0x460):
        if c in cm and c in cr:
            a, b = cr[c], cm[c]
            m, n = R["glyf"][a], f["glyf"][b]
            assert not n.isComposite() or c in (0x439, 0x451, 0x450, 0x45D, 0x45E, 0x453, 0x457, 0x45C), b
            if n.isComposite():
                continue
            left = round(m.xMin * k)
            n.coordinates.translate((left - n.xMin, 0))
            n.recalcBounds(f["glyf"])
            f["hmtx"][b] = (n.xMax + round((R["hmtx"][a][0] - m.xMax) * k), left)


def hook_pixelify(f, code):
    """У is drawn exactly like Y: it gets the shape of the font's own у, raised (as tools/fix_pixelify.py does for the Regular)"""
    keep(f)
    c, g = f.getBestCmap(), f["glyf"]
    for a, b in (("О", "O"), ("П", "Π")):       # drawn, but not reachable in the original
        for t in f["cmap"].tables:
            if t.isUnicode():
                t.cmap.setdefault(ord(a), c[ord(b)])
    big, small, latin = c[ord("У")], c[ord("у")], c[ord("Y")]
    n = copy.deepcopy(g[small])
    n.coordinates.translate((0, g[latin].yMax - g[small].yMax))
    n.recalcBounds(g)
    g[big] = n
    f["hmtx"][big] = (f["hmtx"][small][0], n.xMin)


def hook_leutkirch(f, code):
    """the ExtraBold's а has lost its bowl in the maker's source: it is the font's own Latin a, as in the other weights"""
    cm = f.getBestCmap()
    f["glyf"][cm[0x430]], f["hmtx"][cm[0x430]] = copy.deepcopy(f["glyf"][cm[0x61]]), f["hmtx"][cm[0x61]]


HOOKS = {("leutkirch", "800"): hook_leutkirch, ("leutkirch", "900"): from_capital("з"), ("comicrelief", "700"): hook_comic, ("kobzamono", "700"): hook_kobza,
         ("lineseedjp", "800"): hook_seed, ("caslonblack", "400"): hook_caslon, ("cat5by7", "300"): hook_dots,
         **{("allo", c): hook_allo for c in SPEC["allo"] if c.endswith("i")}, **{("pixelifysans", c): hook_pixelify for c in ("500", "600", "700")},
         **{("zenoldmincho", c): hook_mincho for c in ("500", "600", "700", "900")},
         ("crimson", "400i"): hook_crimson, ("garamontocode", "500i"): hook_bearings, ("photonicocode", "500"): hook_bearings,
         ("involve", "500i"): hook_yo, ("involve", "600i"): hook_yo, ("garamontocode", "700"): from_capital("ч"), ("worksans", "700"): hook_marks,
         **{("ferritecore", c): hook_ferrite for c in ("300", "400", "500")}}


def shear(build, k, y0, dx):
    """fixed coordinates of a recipe made for the upright, moved along for the italic"""
    for q in build["parts"]:
        for key in ("poly", "cut"):
            if key in q:
                q[key] = [[x + k * (y - y0) + dx, y] for x, y in q[key]]
        if "fit" in q:
            c = k * ((q["fit"][1] + q["fit"][3]) / 2 - y0) + dx
            q["fit"] = [q["fit"][0] + c, q["fit"][1], q["fit"][2] + c, q["fit"][3]]
    return build


def settings(fid):
    return json.loads(SET.read_text(encoding="utf-8")).get(fid, {}) if SET.exists() else {}


def styles(fid):
    """{code: (style name, weight, italic)}"""
    s, out = settings(fid), {}
    if s.get("statics"):
        return {n.replace(" ", ""): (n, 0, "Italic" in n) for n in s["statics"]}
    for code in SPEC[fid]:
        if code in s.get("drop", {}):
            continue
        w, it = int(code.rstrip("i")), code.endswith("i")
        name, w = s.get("map", {}).get(code) or [NAMES[w], w]
        out[code] = ((name + " Italic").replace("Regular Italic", "Italic") if it else name, w, it)
    return out


def family(fid):
    return json.loads((HERE / "families" / f"{fid}.json").read_text(encoding="utf-8"))


def ps(cfg, style):
    return cfg["new_family_name"].replace(" ", "") + "-" + style.replace(" ", "")


def batch_entry(fid):
    for n in range(35, 4, -1):
        if (HERE / f"make_batch{n}.py").exists():
            m = importlib.import_module(f"make_batch{n}")
            if fid in getattr(m, "FAMS", {}) and isinstance(m.FAMS[fid], tuple):
                return m.FAMS[fid]
    cfg = family(fid)
    return (cfg["family_name"], cfg["new_family_name"], cfg.get("reserved_font_name"), cfg["upstream"], None, None, {}, {})


KEEP = [(0x20, 0x530), (0x1D00, 0x1DC0), (0x1E00, 0x2190), (0x2190, 0x2194), (0x2212, 0x2213), (0x2C60, 0x2C80), (0xA640, 0xA6A0), (0xA720, 0xA7D0), (0xFB00, 0xFB07)]


def slim(src, dst, forget=""):
    """Leaves the CJK blocks, kana, Hangul, box drawing … out."""
    from fontTools import subset
    o = subset.Options()
    o.layout_features = [t for t in ["kern", "mark", "mkmk", "liga", "calt", "ccmp", "locl", "case", "lnum", "tnum", "onum", "pnum", "frac", "sups", "subs", "zero", "smcp", "c2sc"]]
    o.glyph_names, o.notdef_outline, o.legacy_kern, o.name_IDs, o.name_languages, o.hinting = True, True, True, ["*"], ["*"], True
    o.passthrough_tables, o.recalc_bounds, o.drop_tables = True, False, list(o.drop_tables) + ["vhea", "vmtx", "VORG", "BASE", "DSIG", "EBDT", "EBLC", "EBSC"]
    f = subset.load_font(str(src), o)
    before = len(f.getGlyphOrder())
    s = subset.Subsetter(o)
    s.populate(unicodes=[c for c in f.getBestCmap() if any(a <= c < b for a, b in KEEP) and chr(c) not in forget] + [c for c in [0x25CC] if c in f.getBestCmap()])
    s.subset(f)
    f.save(str(dst))
    return before, len(f.getGlyphOrder())


def big(p):
    f = TTFont(p, lazy=True)
    return "fvar" not in f and (len(f.getBestCmap()) > 2500 and 0x3042 in f.getBestCmap() or f["maxp"].numGlyphs > 4000 and 0x4E00 in f.getBestCmap() or f["maxp"].numGlyphs > 8000)


def prepare(fid, code, W):
    """sources + settings of one style, in its own folder"""
    style, weight, it = styles(fid)[code]
    st, cfg = settings(fid), family(fid)
    src = pathlib.Path(src_path(fid, code, SPEC[fid][code]))
    (W / "tools/families").mkdir(parents=True, exist_ok=True)
    cut = ""
    if big(src) and not st.get("no_slim"):
        q = W / ("slim-" + re.sub(r"[^\w.-]", "_", src.name))
        cut = "%d -> %d glyphs" % slim(src, q, st.get("forget", ""))
        src = q
    if src.suffix.lower() == ".otf":        # CFF letters are drawn where their outline is, whatever the side bearing says
        q = W / ("conv-" + re.sub(r"[^\w.-]", "_", src.stem) + ".ttf")
        mb.otf_to_ttf(src, q)
        f = TTFont(q)
        for g in f.getGlyphOrder():
            f["hmtx"][g] = (f["hmtx"][g][0], getattr(f["glyf"][g], "xMin", 0) or 0)
        f.save(q)
        src = q
    if (fid, code) in HOOKS:
        q = W / ("fixed-" + re.sub(r"[^\w.-]", "_", src.name))
        f = TTFont(src)
        keep(f)
        HOOKS[fid, code](f, code)
        f.save(q)
        src = q
    fam, new, rfn, up, _, lic, builds, opts = batch_entry(fid)
    opts = dict(opts, regular=True)
    opts.pop("file", None)
    if st.get("no_prep"):
        opts.pop("prep", None)
    if st.get("ccw") is not None:
        opts["ccw"] = code in st["ccw"]
    if code in st.get("redo", {}):
        opts["redo"] = st["redo"][code]
    if opts.get("redo"):
        cm = TTFont(src, lazy=True).getBestCmap()
        opts["redo"] = [c for c in opts["redo"] if ord(c) in cm] if not isinstance(opts["redo"], str) else "".join(c for c in opts["redo"] if ord(c) in cm)
    if code in st.get("full_width", []):
        opts["full_width"] = True
    lic = ROOT / cfg["license"]
    for m in (mb, tighten):
        m.ROOT = W
    shutil.copy2(ROOT / "tools/families/jura.json", W / "tools/families/jura.json")
    try:
        mb.main([fid], {fid: (fam, new, rfn, up, src, lic, builds, opts)}, batch=0, date=DATE, version="MN 0.1")
    finally:
        for m in (mb, tighten):
            m.ROOT = ROOT
    p = W / "tools/families" / f"{fid}.json"
    spec = json.loads(p.read_text(encoding="utf-8"))
    font = TTFont(W / spec["fonts"][0]["source"])
    cm = font.getBestCmap()
    for g, v in cfg["glyphs"].items():
        if int(v["unicode"], 16) not in cm:
            spec["glyphs"][g] = copy.deepcopy(v)
    for key in ("*", "i" if it else "u", code):
        for g, b in st.get("glyphs", {}).get(key, {}).items():
            if g in spec["glyphs"]:
                old = spec["glyphs"][g]["build"]
                spec["glyphs"][g]["build"] = {**({} if "method" in b else old), **{k: v for k, v in b.items() if k != "shear"}}
                if "method" in b and "base" not in b:
                    spec["glyphs"][g]["build"]["base"] = old["base"]
                q = spec["glyphs"][g]["build"]
                if "smear" in b:            # bold pixel font: the shape joined with itself moved one pixel to the right
                    q["rows"] = smear(q["rows"])
                if "lean" in b:
                    q["rows"], n = lean(q["rows"], round(q["top"] / q["px"]) - len(q["rows"]), b["lean"])
                    q["left"] = q.get("left", 0) + n * q["px"]
                if "shear" in b:
                    shear(spec["glyphs"][g]["build"], *b["shear"])
    if fid == "pixelcode":
        gs = signs.GlyphSets(font)
        x = signs.bounds(gs.shape(cm[ord("Т")], {}))
        k = .25 if it else 0
        row = construct.ink_intervals(gs.shape(cm[ord("Т")], {}), 200, 1)[0]
        fine = {"px": 112, "dx": round(row[1] - row[0]) - 112, "dy": round(x[3]) - 784, "k": k}
        for g, y in (("uni04E8", 336), ("uni04E9", 224)):       # the font's own О о and one more row of pixels
            box = [(28, y), (560 + fine["dx"] - 20, y), (560 + fine["dx"] - 20, y + 112 + fine["dy"]), (28, y + 112 + fine["dy"])]
            spec["glyphs"][g]["build"] = {"method": "parts", "base": spec["glyphs"][g]["build"]["base"], "parts": [{"poly": [[a + k * b, b] for a, b in box]}]}
        for g in ("uni04AF", "uni20AE"):
            spec["glyphs"][g]["build"] = {**spec["glyphs"][g]["build"], "method": "pixfine", **fine}
        spec["glyphs"]["uni2116"] = {"unicode": "2116", "otl_base": "@Н", "build": {"method": "pixfine", "base": "@Н", **fine, "top": 896, "left": 0,
                                     "rows": signs_rows(fid)}}
    for g, v in spec["glyphs"].items():
        b = v["build"]
        if weight >= 600 and b["method"] == "tugrik" and code not in st.get("plain_tugrik", []):
            gs, a = signs.GlyphSets(font), font["post"].italicAngle
            q = {"method": "tug2", "base": b["base"], **st.get("tug2", {})}
            if not tug2(gs, [{}], g, {**q, "base": cm[ord(b["base"][1])], "ask": 1, "_slant": math.tan(math.radians(-a)), "_italic": bool(a)}):
                v["build"] = q
        if b["method"] == "v_stem_union" and "join_ratio" not in b:
            b["join_ratio"] = auto_join(font, b)
    if st.get("no_lookalike"):              # kerning of the Cyrillic base only
        for v in spec["glyphs"].values():
            v.pop("kern_lookalike", None), v.pop("kern_like", None)
    for k in ("default_locl_lang", "extra_cmap"):
        if k in cfg:
            spec[k] = cfg[k]
    for k in ("license",):
        spec[k] = str(ROOT / cfg[k]).replace("\\", "/")
    if "source_original" in spec:
        spec["source_original"] = str(W / spec["source_original"]).replace("\\", "/")
    spec["out_dir"] = str(W / "out").replace("\\", "/")
    spec["fonts"] = [{"source": str(W / spec["fonts"][0]["source"]).replace("\\", "/"), "out_file": ps(cfg, style) + ".ttf"}]
    p.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    return p, spec, cut


def slope_of(font):
    k = build_mn.measured_slant(font)[1]
    return k or 0


def linked(fam, base):
    """name ID 1 of the weights besides Regular and Bold; Windows and Office read 31 letters of it"""
    n = f"{fam} {base}"
    return n if len(n) <= 31 else f"{fam} " + base.replace("Extra", "Ex").replace("Semi", "Sm")


def finish(path, cfg, regular, style, weight, it):
    """Names so that Windows links the family, weight and slant flags, line height of the Regular."""
    f, R = TTFont(path, recalcTimestamp=False), TTFont(regular, lazy=True)
    fam, nm = cfg["new_family_name"], f["name"]
    ribbi = style in ("Regular", "Bold", "Italic", "Bold Italic")
    base = re.sub(r" ?Italic$", "", style)
    ver = nm.getDebugName(5) or f"Version {f['head'].fontRevision:.3f};MN 0.1"
    vals = {1: fam if ribbi else linked(fam, base), 2: style if ribbi else "Italic" if it else "Regular", 4: f"{fam} {style}", 6: ps(cfg, style)}
    vals[3] = f"{re.sub('^Version ', '', ver.split(';')[0])};MN0.1;{vals[6]}"
    if not ribbi:
        vals[16], vals[17] = fam, style
    mac = any(n.platformID == 1 for n in nm.names)
    for i in (1, 2, 3, 4, 6, 16, 17, 18, 20, 21, 22, 25):
        nm.removeNames(nameID=i)
    for i, v in vals.items():
        nm.setName(v, i, 3, 1, 0x409)
        if mac and i < 7:
            nm.setName(v, i, 1, 0, 0)
    o, h = f["OS/2"], f["head"]
    bold = style in ("Bold", "Bold Italic")
    o.fsSelection = (o.fsSelection & ~0b1100001) | (0b100000 if bold else 0) | (1 if it else 0) | (0b1000000 if not bold and not it else 0)
    o.usWeightClass, h.macStyle, o.fsType = weight, (1 if bold else 0) | (2 if it else 0), 0
    k = f["head"].unitsPerEm / R["head"].unitsPerEm
    for t, keys in (("hhea", ("ascent", "descent", "lineGap")), ("OS/2", ("sTypoAscender", "sTypoDescender", "sTypoLineGap", "usWinAscent", "usWinDescent"))):
        for a in keys:
            setattr(f[t], a, round(getattr(R[t], a) * k))
    if o.version >= 4 and R["OS/2"].version >= 4:
        o.fsSelection = (o.fsSelection & ~0x80) | (R["OS/2"].fsSelection & 0x80)
    if it:
        ang = f["post"].italicAngle
        if abs(ang) < 1 or abs(ang) > 30 or ang > 0:
            f["post"].italicAngle = -round(math.degrees(math.atan(slope_of(f))), 1)
        t = math.tan(math.radians(-f["post"].italicAngle))
        f["hhea"].caretSlopeRise, f["hhea"].caretSlopeRun = 1000, round(1000 * t)
    else:
        f["post"].italicAngle = 0 if abs(f["post"].italicAngle) < 0.01 or not R["post"].italicAngle else f["post"].italicAngle
        f["hhea"].caretSlopeRise, f["hhea"].caretSlopeRun = 1, 0
    f.save(path)


def one(fid, code):
    st, cfg = settings(fid), family(fid)
    style, weight, it = styles(fid)[code]
    W = S38 / "work" / fid / code
    if W.exists():
        shutil.rmtree(W)
    W.mkdir(parents=True)
    log = io.StringIO()
    try:
        with contextlib.redirect_stdout(log):
            p, spec, cut = prepare(fid, code, W)
            out = build_mn.build(str(p))[0]
            f, info = TTFont(out, recalcTimestamp=False), json.loads((W / "out/build-info.json").read_text(encoding="utf-8"))["fonts"][0]
            off = 0
            for g, v in info["glyphs"].items():     # the base letter is drawn beside its outline's place: the new one too
                b, m = v["metrics_base"], f["glyf"][g]
                d = f["hmtx"][b][1] - getattr(f["glyf"][b], "xMin", 0)
                if d and v["kind"] == "simple" and v.get("tracks"):
                    f["hmtx"][g] = (f["hmtx"][g][0], m.xMin + d); off += 1
            if off:
                f.save(out)
            conf = json.loads((HERE / "signs.json").read_text(encoding="utf-8")).get(fid, {})
            conf = {**conf, **st.get("signs", {}).get("*", {}), **st.get("signs", {}).get(code, {})}
            for c, q in st.get("signs", {}).get(code, {}).items():
                q = conf[c] = {**json.loads((HERE / "signs.json").read_text(encoding="utf-8")).get(fid, {}).get(c, {}), **q}
                if "smear" in q:
                    q["rows"] = smear(q["rows"])
                if "lean" in q:
                    q["rows"], n = lean(q["rows"], q.get("bottom", 0), q["lean"])
                    q["left"] = q.get("left", 1) + n
            made = signs.repair(out, out, fid, conf, None)
            finish(out, cfg, ROOT / cfg["out_dir"] / f"{ps(cfg, 'Regular')}.ttf", style, weight, it)
            verify_mn.results.clear()
            info = json.loads((W / "out/build-info.json").read_text(encoding="utf-8"))
            import ots
            fc = next(iter(build_mn.font_configs(spec)))
            verify_mn.verify_font(spec, fc, info["fonts"][0], out, fc["source"], [], ots, None)
            check_positions.ROOT = str(W)
            moved, seen = check_positions.one(fid)
            verify_mn.check(not moved, f"all {seen} original letters are drawn where the source draws them", " ".join(moved)[:300])
        bad = [r for r in verify_mn.results if not r[0]]
        n = len(verify_mn.results)
        (W / "log.txt").write_text(log.getvalue(), encoding="utf-8")
        (W / "ok.json").write_text(json.dumps({"checks": n, "fail": [str(b)[:300] for b in bad], "file": os.path.basename(out), "signs": made[0], "cut": cut, "size": os.path.getsize(out)}, ensure_ascii=False), encoding="utf-8")
        print(f"{fid} {code} {os.path.basename(out)} {n - len(bad)}/{n} fail={len(bad)} {os.path.getsize(out) // 1024}K signs[{made[0]}] {cut}", flush=True)
        for b in bad:
            print("   FAIL", str(b[1:])[:260], flush=True)
        return not bad
    except BaseException as e:
        (W / "log.txt").write_text(log.getvalue() + traceback.format_exc(), encoding="utf-8")
        print(f"{fid} {code} FAILED {type(e).__name__}: {str(e)[:260]}", flush=True)
        return False


def statics(fid):
    """static files of a variable edition that has none: the named weights of the variable font in build/ (read only)"""
    cfg, info = family(fid), json.loads((ROOT / family(fid)["out_dir"] / "build-info.json").read_text(encoding="utf-8"))["fonts"][0]
    var = ROOT / cfg["out_dir"] / f"{ps(cfg, 'Regular')}.ttf"
    W = S38 / "work" / fid
    if W.exists():
        shutil.rmtree(W)
    W.mkdir(parents=True)
    from fontTools.varLib import instancer
    from fontTools.ttLib.removeOverlaps import removeOverlaps
    v = TTFont(var)
    for ins in v["fvar"].instances:
        name = v["name"].getDebugName(ins.subfamilyNameID)
        f = instancer.instantiateVariableFont(TTFont(var, recalcTimestamp=False), dict(ins.coordinates))
        removeOverlaps(f, glyphNames=[g for g, q in info["glyphs"].items() if q["kind"] == "simple"], removeHinting=False)
        w = {"ExtraLight": 200, "Light": 300, "Regular": 400, "Medium": 500, "SemiBold": 600, "Bold": 700, "ExtraBold": 800, "Black": 900, "Italic": 400}[name.split()[0]]
        out = W / name.replace(" ", "") / "out" / f"{ps(cfg, name)}.ttf"
        out.parent.mkdir(parents=True)
        for ch, (l, r) in settings(fid).get("gaps", {}).items():
            if w > 400:
                gaps(f, ch, l, r)
        f.save(out)
        finish(out, cfg, var, name, w, "Italic" in name)
        import ots
        r = ots.sanitize(str(out), os.devnull, capture_output=True, text=True)
        g = TTFont(out)
        bad = [n for n, q in info["glyphs"].items() if g["hmtx"][n][0] != g["hmtx"][q["metrics_base"]][0]]
        fail = ([f"OTS {(r.stdout + r.stderr)[:200]}"] if r.returncode else []) + ([f"advances {bad}"] if bad else []) + [c for c in "ӨөҮү₮№«»" if ord(c) not in g.getBestCmap()]
        (W / name.replace(" ", "") / "ok.json").write_text(json.dumps({"checks": 3, "fail": fail, "file": out.name, "signs": "", "cut": "", "size": os.path.getsize(out)}), encoding="utf-8")
        print(fid, name, out.name, f"fail={len(fail)}", os.path.getsize(out) // 1024, "K", fail or "", flush=True)


if __name__ == "__main__":
    cmd, ids = sys.argv[1], sys.argv[2:]
    if cmd == "build":
        for a in ids:
            fid, _, codes = a.partition(":")
            if settings(fid).get("statics"):
                statics(fid)
                continue
            for code in codes.split(",") if codes else styles(fid):
                one(fid, code)
    else:
        import styles_check
        getattr(styles_check, cmd)(ids)
