#!/usr/bin/env python3
"""Adds the signs Mongolian text needs (№ « », and – — “ ” where they are easy) to a finished
edition and clears its embedding flag (OS/2 fsType).  Run it after build_mn.py:

    python -P tools/signs.py family_id [...]            the fonts in build/, changed in place
    python -P tools/signs.py --out DIR family_id [...]  writes to DIR/<family_id>/ instead (drafts)
    python -P tools/signs.py --from DIR ...             reads the fonts from DIR/<family_id>/

Only signs the font does not have are added; nothing that exists is changed.  A second run finds
nothing to do and writes nothing.  Works on static fonts and on variable ones (glyf + gvar + HVAR,
"№" only); the static instances in build/<Name>MN/static/ are treated like any other font.

A sign is drawn from the font's own shapes with the rules below; tools/signs.json holds the
corrections made after looking at every font: {family_id: {sign: {setting: value}}}.
"skip" lists signs that are left out, with the reason; "replace" lists signs the original has but that are empty
or broken: the character gets a new glyph, the old one stays in the font, unused.  Lengths are in font units, sizes marked
(cap) are parts of the height of N, (xh) of the height of o.

№   "n" letter for N ("N"; "~И" = mirrored), "nw" its width factor, "o" the raised o ("º", else "о"),
    "size" height of the o (cap), "wide" its width factor, "weight" its stroke as part of the stroke of o,
    "add" extra stroke, "scale" true = plain scaling (textured, outlined fonts), "bar" own | - | box | none,
    "bar_w" width as part of the o's, "bar_t" thickness, "bar_gap" gap (cap), "gap" between N and o,
    "raise" moves o and bar up, "lsb", "rsb", "adv" fixed width.
    Variable fonts: "size", "bar_gap", "kern" and "shift" only; "plain" for their static instances.
« » "line" outline only, "shadow" [dx, dy], "k" lean, "from" "chevron" (drawn as a stroke), "<" or any other sign, "h" height (xh), "w" width as part of
    the height, "t" stroke, "y" centre, "step" distance between the two, "single" true for ‹ ›, "cap" butt | round | flat (cut level)
    | up (cut upright), "join", "side" side bearing, "adv".
– — "from" a dash of the font, "len" length of the sign, "adv".
“ ” "from" the sign that is doubled or turned: "‘’", ",", "'" or '"'; "step", "top", "scale", "adv".
Any sign: "px": [x, y] size of a dot, "rows": ["#.#", ...] from the top, "left", "bottom" (in dots or
    units with "u"), "cell" box | the font's own dot (".0" = outline 0 of its
    full stop) | "=-" (every run is the font's dash, that long), "adv".
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import pathops  # noqa: E402
from fontTools.ttLib import TTFont  # noqa: E402
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates  # noqa: E402
from fontTools.ttLib.tables.TupleVariation import TupleVariation  # noqa: E402
from fontTools.varLib.models import VariationModel  # noqa: E402

from mnfont.construct import _path_to_shape, _shape_to_path  # noqa: E402
from mnfont.outline import GlyphSets, bounds, flatten, ink_intervals, loc_key, master_locations, orientation_problems, reversed_contours  # noqa: E402
from mnfont.varglyph import _phantoms, _simple_glyph, map_unicode  # noqa: E402

NAMES = {"№": "uni2116", "«": "guillemotleft", "»": "guillemotright", "–": "endash", "—": "emdash",
         "“": "quotedblleft", "”": "quotedblright", "‹": "guilsinglleft", "›": "guilsinglright"}
SIGNS = "№«»–—“”"
CAP = pathops.LineCap
JOIN = pathops.LineJoin


# ---- shapes ---------------------------------------------------------------------------------

def tf(shape, a=1, b=0, c=0, d=1, e=0, f=0):
    return [[(a * x + c * y + e, b * x + d * y + f, on) for x, y, on in k] for k in shape]


def move(shape, dx=0, dy=0):
    return tf(shape, e=dx, f=dy)


def scale(shape, sx, sy=None, at=(0, 0)):
    sy = sx if sy is None else sy
    return tf(shape, a=sx, d=sy, e=at[0] * (1 - sx), f=at[1] * (1 - sy))


def area(c):
    return sum(c[i - 1][0] * c[i][1] - c[i][0] * c[i - 1][1] for i in range(len(c))) / 2


def tidy(shape, small=12):
    shape = [c for c in shape if len(c) > 2 and abs(area(c)) >= small]
    if orientation_problems(shape):
        flip = [[c[0]] + c[:0:-1] for c in shape]
        if len(orientation_problems(flip)) < len(orientation_problems(shape)):
            return flip
    return shape


def op(a, b, kind):
    return tidy(_path_to_shape(pathops.op(_shape_to_path(a), _shape_to_path(b), kind, fix_winding=True)))


def union(*shapes):
    out = shapes[0]
    for s in shapes[1:]:
        out = op(out, s, pathops.PathOp.UNION)
    return op(out, out, pathops.PathOp.UNION) if len(shapes) == 1 else out


def cut(a, b):
    return op(a, b, pathops.PathOp.DIFFERENCE)


def both(a, b):
    return op(a, b, pathops.PathOp.INTERSECTION)


def grow(shape, d, join="miter"):
    """Every stroke 2*d thicker (thinner if negative)."""
    if abs(d) < 0.25:
        return shape
    big = 8                                     # skia flattens tiny curves coarsely: work at a larger scale
    p = _shape_to_path(scale(shape, big))
    p.simplify(fix_winding=True)
    s = pathops.Path(p)
    s.stroke(abs(d) * 2 * big, CAP.BUTT_CAP, {"miter": JOIN.MITER_JOIN, "round": JOIN.ROUND_JOIN, "bevel": JOIN.BEVEL_JOIN}[join], 4)
    s.convertConicsToQuads()
    r = pathops.op(p, s, pathops.PathOp.UNION if d > 0 else pathops.PathOp.DIFFERENCE, fix_winding=True)
    return tidy(scale(_path_to_shape(r), 1 / big))


def narrow(shape, k, d, join="miter"):
    """Width times k, every stroke 2*d thicker, the height as before."""
    x0, y0, x1, y1 = bounds(shape)
    out = grow(scale(shape, k, (y1 - y0 - 2 * d) / (y1 - y0) if d > .25 else 1), d, join)
    b = bounds(out)
    return move(out, x0 - b[0], y0 - b[1])


def stroke(points, t, cap="butt", join="miter"):
    p = pathops.Path()
    pen = p.getPen()
    big = 8
    pen.moveTo((points[0][0] * big, points[0][1] * big))
    for x, y in points[1:]:
        pen.lineTo((x * big, y * big))
    pen.endPath()
    p.stroke(t * big, {"butt": CAP.BUTT_CAP, "round": CAP.ROUND_CAP, "square": CAP.SQUARE_CAP}[cap],
             {"miter": JOIN.MITER_JOIN, "round": JOIN.ROUND_JOIN, "bevel": JOIN.BEVEL_JOIN}[join], 8)
    p.convertConicsToQuads()
    return tidy(scale(_path_to_shape(p), 1 / big))


def box(x0, y0, x1, y1, k=0.0):
    return [[(x0 + k * y0, y0, True), (x0 + k * y1, y1, True), (x1 + k * y1, y1, True), (x1 + k * y0, y0, True)]]


def plain_ring(w, h, tv, th, r):
    def rr(x0, y0, x1, y1, r):
        p, k = pathops.Path(), 0.5523
        pen = p.getPen()
        c = r * (1 - k)
        pen.moveTo((x0 + r, y0))
        pen.lineTo((x1 - r, y0)); pen.curveTo((x1 - c, y0), (x1, y0 + c), (x1, y0 + r))  # noqa: E702
        pen.lineTo((x1, y1 - r)); pen.curveTo((x1, y1 - c), (x1 - c, y1), (x1 - r, y1))  # noqa: E702
        pen.lineTo((x0 + r, y1)); pen.curveTo((x0 + c, y1), (x0, y1 - c), (x0, y1 - r))  # noqa: E702
        pen.lineTo((x0, y0 + r)); pen.curveTo((x0, y0 + c), (x0 + c, y0), (x0 + r, y0))  # noqa: E702
        pen.closePath()
        return _path_to_shape(p)
    return cut(rr(0, 0, w, h, r), rr(tv, th, w - tv, h - th, max(r - (tv + th) / 2, 1)))


def hollow(shape, line, shadow=None, join="round"):
    """The outline of a shape, `line` thick, outside it; with a solid shadow thrown by [dx, dy]."""
    out = grow(shape, line, join)
    if shadow:
        dx, dy = shadow
        parts = [out, move(out, dx, dy)]
        for c in flatten(out):
            pts = [(p[0], p[1]) for p in c]
            for a, b in zip(pts, pts[1:] + pts[:1]):
                q = [(a[0], a[1], True), (b[0], b[1], True), (b[0] + dx, b[1] + dy, True), (a[0] + dx, a[1] + dy, True)]
                if abs(area(q)) > 1:
                    parts.append([q if area(q) < 0 else q[::-1]])
        out = union(*parts)
    return cut(out, shape)


def simple_box(shape):
    return len(shape) == 1 and len(shape[0]) == 4 and all(p[2] for p in shape[0])


def longer(shape, w, thick=None):
    """A dash with its own ends: scaled to the thickness, then the right half moved to reach width w."""
    x0, y0, x1, y1 = bounds(shape)
    k = 1 if thick is None else thick / (y1 - y0)
    s = scale(shape, k, at=(x0, y0))
    x1 = x0 + (x1 - x0) * k
    d = w - (x1 - x0)
    mid = (x0 + x1) / 2
    left = max([p[0] for c in s for p in c if p[0] <= mid], default=x0)
    right = min([p[0] for c in s for p in c if p[0] > mid], default=x1)
    if d < 0 and right - left < -d + 1:         # no straight middle to take away
        return scale(s, w / (x1 - x0), 1, at=(x0, 0))
    return [[(x + d if x > mid else x, y, on) for x, y, on in c] for c in s]


def edges(shape, y0, y1, n=28):
    """[(y, leftmost ink, rightmost ink)] of the rows between y0 and y1"""
    polys = flatten(shape)
    out = []
    for i in range(n):
        y = y0 + (y1 - y0) * (i + .5) / n
        iv = ink_intervals(polys, y, 1, flattened=True)
        if iv:
            out.append((y, iv[0][0], iv[-1][1]))
    return out


def beside(a, b, gap):
    """How far b must move so that the smallest level distance between a and b is `gap`."""
    y0, y1 = bounds(b)[1], bounds(b)[3]
    m = (y1 - y0) * 0.08
    ra = edges(a, y0 - m, y1 + m)
    rb = edges(b, y0, y1)
    if not ra or not rb:
        return bounds(a)[2] + gap - bounds(b)[0]
    best = None
    for y, l, _ in rb:
        near = [r for q, _, r in ra if abs(q - y) <= 2 * m + 1]
        if near:
            need = max(near) + gap - l
            best = need if best is None else max(best, need)
    return best if best is not None else bounds(a)[2] + gap - bounds(b)[0]


# ---- one font -------------------------------------------------------------------------------

class Face:
    def __init__(self, font):
        self.f, self.cm = font, font.getBestCmap()
        self.gs = GlyphSets(font)
        self.loc = {}
        self.em = font["head"].unitsPerEm
        ang = font["post"].italicAngle
        self.k = math.tan(math.radians(-ang)) if ang and abs(ang) < 45 else 0.0
        adv = {self.adv(c) for c in "НнОоШ." if ord(c) in self.cm}
        self.mono = adv.pop() if len(adv) == 1 else None

    def has(self, ch):
        return ord(ch) in self.cm and bool(self.s(ch))

    def s(self, ch):
        if ch[0] == "~" and len(ch) > 1:        # mirrored
            q = self.s(ch[1:])
            x0, _, x1, _ = bounds(q)
            return tidy(tf(q, a=-1, e=x0 + x1))
        return self.gs.shape(self.cm[ord(ch)], self.loc)

    def adv(self, ch):
        return self.gs.advance(self.cm[ord(ch[-1])], self.loc)

    def bear(self, ch):
        x0, _, x1, _ = bounds(self.s(ch))
        return x0, self.adv(ch) - x1

    def o(self):
        return "o" if self.has("o") else "о"

    def xh(self):
        return bounds(self.s(self.o()))[3]

    def stem(self, ch=None, shape=None):
        """thickness of the left wall and of the top of a round letter"""
        s = shape or self.s(ch or self.o())
        x0, y0, x1, y1 = bounds(s)
        a, b = ink_intervals(s, (y0 + y1) / 2, 1), ink_intervals(s, (x0 + x1) / 2, 0)
        return (a[0][1] - a[0][0] if a else (x1 - x0) / 4), (b[-1][1] - b[-1][0] if b else (y1 - y0) / 4)

    def dash(self):
        return next((c for c in "-–—―‐_" if self.has(c)), None)


def split_bar(s):
    """The raised o and its own bar, if it has one: (ring, bar or None)"""
    if len(s) < 2:
        return s, None
    x0, y0, x1, y1 = bounds(s)
    bx = [bounds([c]) for c in s]
    for cutoff in sorted({b[3] for b in bx})[:-1]:
        low, high = [i for i, b in enumerate(bx) if b[3] <= cutoff], [i for i, b in enumerate(bx) if b[3] > cutoff]
        if not high or min(bx[i][1] for i in high) < cutoff:
            continue
        lo = bounds([s[i] for i in low])
        hi = bounds([s[i] for i in high])
        if lo[2] - lo[0] > .5 * (hi[2] - hi[0]) and lo[3] - lo[1] < .55 * (hi[3] - hi[1]):
            return [s[i] for i in high], [s[i] for i in low]
    return s, None


def draw_numero(F, q):
    n = q.get("n") or ("N" if F.has("N") else "~И")
    N = F.s(n)
    nb = bounds(N)
    base, top = max(nb[1], 0) if nb[1] > -0.15 * nb[3] else 0, nb[3]
    H = q.get("cap") or top - base
    l, r = F.bear(n.lstrip("~"))
    if n[0] == "~":
        l, r = r, l
    ow = q.get("o") or ("º" if F.has("º") else F.o())
    ring, bar = split_bar(F.s(ow if ow != "round" else "О"))
    if ow == "round":
        bar = None
    if q.get("ring"):                           # these outlines only
        ring = [F.s(ow)[i] for i in q["ring"]]
    fo = F.o() if F.has(F.o()) else "О"
    sv, sh = F.stem(fo)
    rb = bounds(ring)
    if ow == "round":                           # a plain ring: [width, height, wall, top, corner radius]
        ring = tidy(plain_ring(*q["ring_box"]))
    elif q.get("scale"):
        kk = q["size"] * H / (rb[3] - rb[1]) if q.get("size") else 1
        ring = grow(scale(ring, kk * q.get("wide", 1), kk), q.get("add", 0) / 2, q.get("join", "round"))
    else:
        size = q.get("size") or min(max((rb[3] - rb[1]) / H, .42), .56) * (1 if ow != fo else 1)
        if ow in "оoОO0" and not q.get("size"):
            size = .52
        hr = size * H
        cv, ch = F.stem(shape=ring)
        want = q.get("weight", .8) * sv
        want = min(want, .3 * hr) + q.get("add", 0)
        if ow == "º" and "weight" not in q and "add" not in q and abs((rb[3] - rb[1]) - hr) < 2:
            want = cv                           # the designer's own raised o, as it is
        k = (hr - want) / max(rb[3] - rb[1] - cv, 1)
        d = (want - k * cv) / 2
        ring = scale(ring, k * q.get("wide", 1), k)
        ring = grow(ring, d, q.get("join", "round")) if d else ring
    adv = q.get("adv") or F.mono
    if adv and "nw" not in q:                   # fixed width: N and o share it, both keep their strokes
        m = q.get("margin", .03) * adv
        gap = q.get("gap", .07 * adv)
        ow_, rb = q.get("o_w", .37) * (adv - 2 * m), bounds(ring)
        if rb[2] - rb[0] > ow_:
            cv = F.stem(shape=ring)[0]
            k = max((ow_ - cv) / (rb[2] - rb[0] - cv), .1)
            ring = narrow(ring, k, 0 if q.get("scale") else cv * (1 - k) / 2, q.get("join", "round"))
        rb = bounds(ring)
        nw = adv - 2 * m - gap - (rb[2] - rb[0])
        if nb[2] - nb[0] > nw:
            iv = ink_intervals(F.s("Н"), nb[3] * .25, 1)
            st = q.get("n_stem", iv[0][1] - iv[0][0] if len(iv) == 2 else F.stem()[0])
            want = q.get("n_t", st * .88)
            k = (nw - want) / (nb[2] - nb[0] - st)
            N = narrow(N, k, 0 if q.get("scale") else (want - k * st) / 2, q.get("n_join", "miter"))
            nb = bounds(N)
        q = {**q, "gap": gap}
    rb = bounds(ring)
    ring = move(ring, 0, top + q.get("raise", 0) * H - rb[3] + (q.get("over", 0)))
    rb = bounds(ring)
    tv, th = F.stem(shape=ring)
    # the bar
    how = q.get("bar") or ("own" if bar and not q.get("size") else "-")
    w = (rb[2] - rb[0]) * q.get("bar_w", 1.0)
    t = q.get("bar_t") or max(min(th, tv * 1.1), .55 * tv)
    g = q.get("bar_gap", max(.085, min(.12, .8 * t / H))) * H
    parts = [ring]
    if how != "none":
        if how == "own" and bar:
            b = scale(bar, (rb[2] - rb[0]) / max(1, bounds(split_bar(F.s(ow))[0])[2] - bounds(split_bar(F.s(ow))[0])[0]))
            if q.get("bar_t"):
                b = longer(b, w, t)
        else:
            src = how if how in "-–—―‐_=" and how != "box" and F.has(how) else F.dash()
            D = F.s(src) if src else None
            if how == "box" or D is None or simple_box(D):
                b = box(0, 0, w, t, F.k)
                if q.get("bar_line"):           # outlined fonts
                    b = hollow(b, q["bar_line"], join="miter")
            elif q.get("bar_fit") or q.get("scale"):
                x0, y0, x1, y1 = bounds(D)
                kk = q["bar_t"] / (y1 - y0) if q.get("bar_t") else (kk if q.get("scale") else t / (y1 - y0))
                b = scale(D, w / (x1 - x0) if q.get("bar_fit") else kk, kk)
                b = b if q.get("bar_fit") else longer(b, w)
            else:
                b = longer(D, w, t)
        bb = bounds(b)
        y = rb[1] - g - (bb[3] - bb[1]) + q.get("bar_dy", 0)
        cx = (rb[0] + rb[2]) / 2 - F.k * ((rb[1] + rb[3]) / 2 - (y + (bb[3] - bb[1]) / 2)) + q.get("bar_dx", 0)
        parts.append(move(b, cx - (bb[0] + bb[2]) / 2, y - bb[1]))
    small = [c for p in parts for c in p]
    if q.get("nw"):
        st = q.get("nd")
        if st is None:
            st = F.stem(shape=N)[0] * (1 - q["nw"]) / 2 * .85
        N = narrow(N, q["nw"], st)
        l = l * q["nw"]
    gap = q.get("gap")
    if gap is None:
        lo = F.bear(fo)[0]
        gap = min(max(.6 * (max(r, 0) + max(lo, 0)), .5 * tv, .045 * H), .16 * H)
    small = move(small, beside(N, small, gap))
    rsb = q.get("rsb", max(F.bear(fo)[1], .05 * H))
    lsb = q.get("lsb", l)
    N, small = move(N, lsb - bounds(N)[0]), move(small, lsb - bounds(N)[0])
    out = [c for c in N] + [c for c in small]
    x1 = bounds(out)[2]
    if adv:
        x0 = bounds(out)[0]
        out = move(out, (adv - (x1 - x0)) / 2 - x0 + q.get("dx", 0))
    else:
        slant = F.k * H * .75                   # the o hangs over to the right in slanted fonts
        adv = x1 + max(rsb - slant * .6, -.05 * H) if F.k else x1 + rsb
    return out, adv


def chevron(F, q):
    """One ‹ as a stroke, left edge at 0, centre at height 0, before any slant."""
    xh = F.xh()
    H = bounds(F.s("Н"))[3]
    caps = xh > .9 * H
    h = q.get("h", .5 if caps else .66) * xh
    t = q.get("t") or min(.82 * F.stem()[0], .21 * h)
    w = q.get("w", .56) * h
    cap, join = q.get("cap", "butt"), q.get("join", "miter")
    if cap in ("flat", "up"):
        e = 3
        s = stroke([(w * e, h / 2 * e), (0, 0), (w * e, -h / 2 * e)], t, "butt", join)
        far = 10 * h
        s = both(s, box(-far, -h / 2, far, h / 2) if cap == "flat" else box(-far, -far, w, far))
    else:
        s = stroke([(w, h / 2), (0, 0), (w, -h / 2)], t, cap, join)
        b = bounds(s)
        ky = h / (b[3] - b[1])                  # the ends of the stroke stay within the height
        h2, w2 = h / 2 - (b[3] - h / 2), w
        s = stroke([(w2, h2), (0, 0), (w2, -h2)], t, cap, join) if ky < 1 else s
    return move(s, -bounds(s)[0]), t


def draw_guillemet(F, q, right):
    src = q.get("from") or "chevron"
    y = q.get("y")
    xh = F.xh()
    y = xh / 2 if y is None else y
    if src == "chevron":
        one, t = chevron(F, q)
        one = move(one, 0, y)
        if right:
            one = tf(one, a=-1, e=bounds(one)[2])
        one = tidy(one)
        lean = q.get("k", F.k)
        if lean:
            one = tf(one, c=lean, e=-lean * y)
    else:
        ch = src[-1] if right and len(src) > 1 else src[0]
        s = F.s(ch)
        if right and len(src) == 1:
            s = tidy(tf(s, a=-1))
        if q.get("rotate"):
            a = math.radians(q["rotate"] * (-1 if right else 1))
            s = tf(s, math.cos(a), math.sin(a), -math.sin(a), math.cos(a))
        b = bounds(s)
        h = q["h"] * xh if "h" in q else (b[3] - b[1])
        t = q.get("t")
        if t:                                   # scaled to size, stroke kept: t = stroke wanted, "t0" = stroke it has
            k = (h - t) / (b[3] - b[1] - q["t0"])
            wd = q["w"] * h if "w" in q else (b[2] - b[0]) * k
            kx = (wd - t) / (b[2] - b[0] - q["t0"])
            one = scale(s, kx, k)
            one = grow(one, (t - (kx + k) / 2 * q["t0"]) / 2, q.get("join", "round"))
        else:
            k = h / (b[3] - b[1])
            one = scale(s, q["w"] * h / (b[2] - b[0]) if "w" in q else k, k)
            t = F.stem()[0] * .8
        b = bounds(one)
        one = move(one, -b[0], y - (b[1] + b[3]) / 2)
        if q.get("add"):
            one = grow(one, q["add"], q.get("join", "round"))
    b = bounds(one)
    step = q.get("step")
    if step is None:                            # the white between the two is a good half of a stroke
        iv = ink_intervals(one, (b[1] + b[3]) / 2 + (b[3] - b[1]) * .22, 1)
        step = (iv[0][1] - iv[0][0] if iv else 1.5 * t) + max(.7 * t, .1 * (b[3] - b[1]))
    if q.get("line"):                           # only the outline of the shape, with or without a shadow
        one = hollow(one, q["line"], q.get("shadow"), q.get("join", "round"))
        step += (abs(q["shadow"][0]) if q.get("shadow") else 0) + 2 * q["line"]
    two = move(one, step)
    out = one if q.get("single") else union(one, two) if q.get("merge") else [c for c in one] + [c for c in two]
    b = bounds(out)
    side = q.get("side")
    if side is None:
        lo = max(F.bear(F.o())[0], 0)
        side = min(max(lo, .05 * F.xh()), .14 * F.xh())
    adv = q.get("adv") or F.mono
    if adv:
        return move(out, (adv - (b[2] - b[0])) / 2 - b[0] + (q.get("dx", 0) * (-1 if right else 1))), adv
    return move(out, side - b[0]), b[2] - b[0] + 2 * side


def draw_dash(F, q, ch):
    src = q.get("from") or ("–" if ch == "—" and F.has("–") else F.dash())
    s = F.s(src)
    b = bounds(s)
    if "adv" in q:
        adv = q["adv"]
    elif F.mono:
        adv = F.mono
    else:
        adv = None
    l, r = F.bear(src)
    side = q.get("side", min(max((l + r) / 2, 0), .08 * F.em))
    ln = q.get("len") or ((adv - 2 * side) if adv else {"–": .5, "—": .9}[ch] * F.em)
    if ch == "–" and not adv and "len" not in q and F.has("—") and src == "-":       # between - and —
        ln = min(ln, (b[2] - b[0] + bounds(F.s("—"))[2] - bounds(F.s("—"))[0]) / 2)
    s = scale(s, ln / (b[2] - b[0]), 1, at=(b[0], 0)) if q.get("fit") else longer(s, ln)
    s = move(s, 0, q.get("dy", 0))
    b = bounds(s)
    adv = adv or ln + 2 * side
    return move(s, (adv - ln) / 2 - b[0]), adv


def draw_quote(F, q, ch):
    left = ch == "“"
    src = q.get("from") or ("‘’" if F.has("‘") and F.has("’") else ("”" if F.has("”") else "“" if F.has("“") else ","))
    H = q.get("cap") or bounds(F.s("Н"))[3]
    top = q.get("top")
    if src in "“”" or src == '"':               # the other one, turned round
        s = F.s(src)
        s = tidy(tf(s, a=-1, d=-1)) if src in "“”" and src != ch else s
        l, r = F.bear(src)
        if src != ch and src != '"':
            l, r = r, l
        b = bounds(s)
        o = bounds(F.s(src))
        s = move(s, l - b[0], (o[3] if top is None else top) - b[3])
        return s, q.get("adv") or F.adv(src)
    if src == "‘’":
        one = F.s("‘" if left else "’")
        l, r = F.bear("‘" if left else "’")
    else:
        one = F.s(src)
        l, r = F.bear(src)
        if left and src != "'":
            one = tidy(tf(one, a=-1, d=-1))
        if q.get("mirror") and left:
            one = tidy(tf(one, a=-1))
        k = q.get("scale", 1)
        one = scale(one, k)
        b = bounds(one)
        one = move(one, 0, (H if top is None else top) - b[3])
    b = bounds(one)
    w = b[2] - b[0]
    step = q.get("step") or w + max(.35 * F.stem()[0], .3 * w)
    out = move(one, -b[0]) + move(one, step - b[0])
    b = bounds(out)
    adv = q.get("adv") or F.mono
    if adv:
        return move(out, (adv - (b[2] - b[0])) / 2 - b[0]), adv
    side = q.get("side", min(max((l + r) / 2, .02 * F.em), .1 * F.em))
    return move(out, side), b[2] + 2 * side


def draw_rows(F, q, right=False):
    """A sign on the font's own grid, from rows of # and ."""
    ux, uy = q["px"] if isinstance(q["px"], list) else (q["px"], q["px"])
    rows = q["rows"]
    if right:
        w = max(map(len, rows))
        rows = [r.ljust(w, ".")[::-1] for r in rows]
    left, bottom = q.get("left", 0), q.get("bottom", 0)
    if "u" not in q:
        left, bottom = left * ux, bottom * uy
    n = len(rows)
    cell = q.get("cell", "box")
    if cell == "box":
        shape = None
        runs = []
        for j, row in enumerate(rows):
            y = bottom + (n - 1 - j) * uy
            i = 0
            while i < len(row):
                if row[i] == "#":
                    e = i
                    while e < len(row) and row[e] == "#":
                        e += 1
                    runs.append((left + i * ux, y, left + e * ux, y + uy))
                    i = e
                else:
                    i += 1
        p = pathops.Path()
        pen = p.getPen()
        for x0, y0, x1, y1 in runs:
            pen.moveTo((x0, y0)); pen.lineTo((x0, y1)); pen.lineTo((x1, y1)); pen.lineTo((x1, y0)); pen.closePath()  # noqa: E702
        p.simplify(fix_winding=True)
        shape = tidy(_path_to_shape(p), 0)
        if q.get("k"):                          # a grid that leans
            shape = tf(shape, c=q["k"])
    elif cell[0] == "=":                        # every run is a dash of the font, made as long as the run
        shape = []
        for j, row in enumerate(rows):
            i = 0
            while i < len(row):
                e = i
                while e < len(row) and row[e] == "#":
                    e += 1
                if e > i:
                    d = longer(F.s(cell[1]), (e - i) * ux)
                    b = bounds(d)
                    shape += move(d, left + i * ux - b[0], bottom + (n - 1 - j + .5) * uy - (b[1] + b[3]) / 2)
                i = e + 1
    else:
        d = F.s(cell[0])
        if len(cell) > 1:                       # "x0", "x3": only this outline of the glyph
            d = [d[int(cell[1:])]]
        b = bounds(d)
        cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
        shape = [c for j, row in enumerate(rows) for i, v in enumerate(row) if v == "#"
                 for c in move(d, left + (i + .5) * ux - cx, bottom + (n - 1 - j + .5) * uy - cy)]
    adv = q.get("adv") or F.mono
    if right and "left" in q:                   # mirrored inside the same width
        b = bounds(shape)
        want = adv - (b[2] - b[0]) - min(left + (len(r) - len(r.lstrip("."))) * ux for r in q["rows"] if "#" in r)
        shape = move(shape, want - b[0])
    return shape, adv


def draw_parts(F, q, right=False):
    """Free drawing: a list of {"glyph": sign, "at": [x, y] of the lower left corner, "w", "h", "grow", "of": [contours], "drop": [contours], "by": [dx, dy]},
    {"poly": [[x, y], ...]}, {"line": [[x, y], ...], "t", "cap", "join"}, each with "cut": true to take it away."""
    out = []
    for p in q["parts"]:
        if "glyph" in p:
            s = F.s(p["glyph"])
            if "of" in p:
                s = [s[i] for i in p["of"]]
            if "drop" in p:
                s = [c for i, c in enumerate(s) if i not in p["drop"]]
            b = bounds(s)
            kx = p["w"] / (b[2] - b[0]) if "w" in p else None
            ky = p["h"] / (b[3] - b[1]) if "h" in p else None
            kx, ky = kx if kx is not None else (ky or 1), ky if ky is not None else (kx or 1)
            s = scale(s, kx, ky)
            if p.get("turn"):
                s = tidy(tf(s, a=-1, d=-1))
            if p.get("flip"):
                s = tidy(tf(s, a=-1))
            if p.get("rotate"):
                a = math.radians(p["rotate"])
                s = tf(s, math.cos(a), math.sin(a), -math.sin(a), math.cos(a))
            if p.get("grow"):
                s = grow(s, p["grow"], p.get("join", "round"))
            b = bounds(s)
            if "at" in p:
                s = move(s, p["at"][0] - b[0], p["at"][1] - b[1])
            s = move(s, *p.get("by", (0, 0)))
        elif "line" in p:
            s = stroke(p["line"], p["t"], p.get("cap", "butt"), p.get("join", "miter"))
        else:
            c = [(x, y, True) for x, y in p["poly"]]
            s = [c if area(c) < 0 else c[::-1]]
        if p.get("cut"):
            out = cut(union(out), s)
        elif p.get("merge"):
            out = union(out, s)
        else:
            out = out + s
    adv = q.get("adv") or F.mono
    if right and not q.get("own"):
        out = tidy(tf(out, a=-1, e=adv))
    return out, adv


def draw(F, ch, q):
    if "rows" in q:
        return draw_rows(F, q, right=ch == "»" and not q.get("own"))
    if "parts" in q:
        return draw_parts(F, q, right=ch in "»›")
    if ch == "№":
        return draw_numero(F, q)
    if ch in "«»‹›":
        return draw_guillemet(F, q, ch in "»›")
    if ch in "–—":
        return draw_dash(F, q, ch)
    return draw_quote(F, q, ch)


# ---- putting the glyph into the font ---------------------------------------------------------

def overlaps(shape):
    p = _shape_to_path(shape)
    return abs(abs(p.area) - abs(pathops.simplify(p, fix_winding=True).area)) > 1


def insert(font, name, like, shape, adv, var=None):
    """glyf, hmtx, gvar/HVAR (var = (masters, shapes, bases)), vmtx, GDEF class; `like` = the letter it follows"""
    glyf, hmtx = font["glyf"], font["hmtx"]
    order = list(font.getGlyphOrder())
    # some originals run counter-clockwise: the sign gets TrueType direction (textured letters, all pieces of the font: as they are)
    wrong = set(reversed_contours(shape)) if len(shape) * sum(map(len, shape)) < 40000 else set()
    turn = lambda sh: [[c[0]] + c[:0:-1] if i in wrong else c for i, c in enumerate(sh)]  # noqa: E731
    shape = [[(round(x), round(y), on) for x, y, on in c] for c in turn(shape)]
    g = _simple_glyph(shape, overlaps(shape))
    new = order + [name]
    font.setGlyphOrder(new)
    glyf.glyphOrder = new
    glyf.glyphs[name] = g
    g.recalcBounds(glyf)
    hmtx[name] = (round(adv), g.xMin)
    if var:
        masters, shapes, bases, axes = var
        vals = []
        for loc in masters:
            k = loc_key(loc)
            pts = [(x, y) for c in turn(shapes[k][0]) for x, y, _ in c]
            ph = _phantoms(font, like, loc)
            vals.append(GlyphCoordinates(pts + [(0, 0), (shapes[k][1], 0), tuple(ph[2]), tuple(ph[3])]))
        model = VariationModel(masters, axisOrder=axes)
        vals[0] = GlyphCoordinates([(round(x), round(y)) for x, y in vals[0]])
        tvs = []
        for sup, dl in zip(model.supports[1:], model.getDeltas(vals)[1:]):
            co = [(round(x), round(y)) for x, y in dl]
            if any(c != (0, 0) for c in co):
                tvs.append(TupleVariation(dict(sup), co))
        font["gvar"].variations[name] = tvs
        if "HVAR" in font:                      # the width is the sum of the widths of `bases`: so are its deltas
            hv = font["HVAR"].table
            if hv.AdvWidthMap is None:
                vd, rows, outer = hv.VarStore.VarData[0], [font.getGlyphID(b) for b in bases], None
            else:
                ix = [hv.AdvWidthMap.mapping[b] for b in bases]
                ix = [i for i in ix if any(hv.VarStore.VarData[i >> 16].Item[i & 0xFFFF])] or ix[:1]
                if len({i >> 16 for i in ix}) != 1:
                    raise NotImplementedError("HVAR: the parts live in different subtables")
                outer = ix[0] >> 16
                vd, rows = hv.VarStore.VarData[outer], [i & 0xFFFF for i in ix]
            if outer is not None and len(rows) == 1:
                hv.AdvWidthMap.mapping[name] = ix[0]
            else:
                vd.Item.append([sum(v) for v in zip(*(vd.Item[r] for r in rows))])
                vd.ItemCount = len(vd.Item)
                if outer is not None:
                    hv.AdvWidthMap.mapping[name] = outer << 16 | len(vd.Item) - 1
            if hv.LsbMap is not None or hv.RsbMap is not None:
                raise NotImplementedError("HVAR side bearing maps")
    if "vmtx" in font:
        va, tsb = font["vmtx"].metrics[like]
        font["vmtx"].metrics[name] = (va, round(tsb + glyf[like].yMax - g.yMax))
    if "GDEF" in font and font["GDEF"].table.GlyphClassDef is not None:
        font["GDEF"].table.GlyphClassDef.classDefs[name] = 1
    # the few totals that depend on the glyphs
    hd, mx, hh = font["head"], font["maxp"], font["hhea"]
    hd.xMin, hd.yMin, hd.xMax, hd.yMax = min(hd.xMin, g.xMin), min(hd.yMin, g.yMin), max(hd.xMax, g.xMax), max(hd.yMax, g.yMax)
    mx.maxPoints, mx.maxContours = max(mx.maxPoints, len(g.coordinates)), max(mx.maxContours, g.numberOfContours)
    hh.advanceWidthMax = max(hh.advanceWidthMax, round(adv))
    hh.minRightSideBearing = min(hh.minRightSideBearing, round(adv) - g.xMax)
    hh.minLeftSideBearing, hh.xMaxExtent = min(hh.minLeftSideBearing, g.xMin), max(hh.xMaxExtent, g.xMax)


def var_numero(font, F, q):
    """№ of a variable font: N, º (or о) and the bar at every master, the points in the same order."""
    n, o = "N", q.get("o") or ("º" if F.has("º") else F.o())
    names = [F.cm[ord(n)], F.cm[ord(o)]]
    masters = master_locations(font, names) if "gvar" in font else [{}]
    out = {}
    for loc in masters:
        F.loc = loc
        N, ring = F.s(n), F.s(o)
        if split_bar(ring)[1]:
            raise NotImplementedError("º with its own bar in a variable font")
        nb, rb = bounds(N), bounds(ring)
        kk = q.get("size", (rb[3] - rb[1]) / nb[3]) * nb[3] / (rb[3] - rb[1])
        ring = scale(ring, kk)
        ring = move(ring, 0, nb[3] - bounds(ring)[3] + q.get("over", 0))
        rb = bounds(ring)
        tv, th = F.stem(shape=ring)
        g = q.get("bar_gap", .11) * nb[3]
        bar = box(0, 0, rb[2] - rb[0], th, F.k)
        y = rb[1] - g - th
        cx = (rb[0] + rb[2]) / 2 - F.k * ((rb[1] + rb[3]) / 2 - y)
        bar = move(bar, cx - (rb[2] - rb[0]) / 2, y)
        adv = F.adv(n) + F.adv(o) + q.get("kern", 0)
        x = F.adv(n) + q.get("kern", 0) - q.get("shift", 0)
        out[loc_key(loc)] = (N + move(ring, x) + move(bar, x), adv)
    F.loc = {}
    return masters, out, names


def repair(path, out_path, fid, conf, log):
    font = TTFont(path, recalcTimestamp=False, recalcBBoxes=False)
    cm = font.getBestCmap()
    todo = [c for c in SIGNS if ord(c) not in cm and c not in conf.get("skip", {})]
    own = max(font.getGlyphID(cm[ord(c)]) for c in "ӨөҮү₮" if ord(c) in cm)      # signs come after the added letters
    todo += [c for c in conf.get("replace", {}) if ord(c) in cm and font.getGlyphID(cm[ord(c)]) <= own]
    flag = font["OS/2"].fsType
    done = []
    if todo:
        F = Face(font)
        made = []
        for ch in todo:
            twin = {"»": "«", "›": "‹"}.get(ch)
            q = {**conf.get(twin if twin and ch not in conf else ch, {}), **conf.get("files", {}).get(os.path.basename(path), {}).get(ch, {})}
            if "fvar" in font or q.get("plain"):     # "plain": the static instances of a variable font, drawn the same way
                if ch != "№":
                    raise NotImplementedError(f"{ch} in a variable font")
                made.append((ch, var_numero(font, F, q)))
            else:
                made.append((ch, draw(F, ch, q)))
        for ch, m in made:                      # all are drawn from the untouched font first
            name = NAMES[ch]
            if name in font.getGlyphOrder():
                name += ".mn"
            like = cm.get(ord("N")) or cm[ord("Н")]
            if "fvar" in font:
                masters, shapes, bases = m
                insert(font, name, like, shapes[()][0], shapes[()][1], (masters, shapes, bases, [a.axisTag for a in font["fvar"].axes]))
            else:
                insert(font, name, like, *(m[1][()] if len(m) == 3 else m))
            map_unicode(font, name, ord(ch))
            done.append(ch)
        o2 = font["OS/2"]
        o2.setUnicodeRanges(o2.getUnicodeRanges() | intersect({ord(c) for c in done}))
        o2.updateFirstAndLastCharIndex(font)
    if flag:
        font["OS/2"].fsType = 0
    if not done and not flag and path == out_path:
        return "", 0
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    tmp = out_path + ".tmp"
    font.save(tmp)
    font.close()
    os.replace(tmp, out_path)
    return "".join(done), flag


def intersect(cps):
    from fontTools.ttLib.tables.O_S_2f_2 import intersectUnicodeRanges
    return intersectUnicodeRanges(cps)


def fontlog(folder, signs, flag, date, replaced=None):
    """One more entry in FONTLOG.md, the record of changes the font licence asks for (written once)."""
    p = os.path.join(folder, "FONTLOG.md")
    if not os.path.exists(p) or not (signs or flag):
        return
    s = open(p, encoding="utf-8", newline="").read()
    if "tools/signs.py" in s:
        return
    nl = "\r\n" if "\r\n" in s else "\n"
    t = [f"### {date} - signs - Font Shuugch project", ""]
    if signs:
        new = [c for c in signs if c not in (replaced or {})]
        for c, why in (replaced or {}).items():
            t.append(f"Repaired {c} of the original ({why}): the character now shows a new glyph, the old one stays unused.")
        t.append(f"{'Added' if new else 'Redrawn:'} {' '.join(new or signs)}, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).")
    if flag:
        t.append(f"Embedding flag (OS/2 fsType) {flag} -> 0: the licence allows embedding (tools/signs.py).")
    t.append("No existing glyph, width or kerning was changed.")
    t.append("")
    mark = "## Changelog" + nl + nl
    s = s.replace(mark, mark + nl.join(t) + nl, 1) if mark in s else s.rstrip() + nl + nl + nl.join(t)
    open(p, "w", encoding="utf-8", newline="").write(s)


def main(ids, src=None, out=None):
    from mnfont import construct  # noqa: F401
    data = json.load(open(os.path.join(HERE, "signs.json"), encoding="utf-8"))
    bad = 0
    for fid in ids:
        cfg = json.load(open(os.path.join(HERE, "families", fid + ".json"), encoding="utf-8"))
        home = os.path.join(ROOT, cfg["out_dir"])
        a = os.path.join(src, fid) if src else home
        b = os.path.join(out, fid) if out else a
        signs, flags = "", 0
        try:
            for p in sorted(glob.glob(glob.escape(a) + "/*.ttf") + glob.glob(glob.escape(a) + "/static/*.ttf")):
                s, fl = repair(p, os.path.join(b, os.path.relpath(p, a)), fid, data.get(fid, {}), None)
                signs, flags = signs if len(signs) >= len(s) else s, flags or fl
            if b == home:
                fontlog(home, signs, flags, data.get("_date", "2026-12-25"), data.get(fid, {}).get("replace"))
            print(fid, "|", signs or "nothing", "| flag", f"{flags} -> 0" if flags else "ok")
        except Exception as e:                  # one font must not stop the others
            bad += 1
            import traceback
            traceback.print_exc(limit=-3)
            print(fid, "| FAILED |", repr(e)[:200])
    return bad


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="+")
    ap.add_argument("--from", dest="src")
    ap.add_argument("--out")
    a = ap.parse_args()
    sys.exit(bool(main(a.ids, a.src, a.out)))
