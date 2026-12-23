"""Settings of the batch 23 editions (2026-12-23).

    python -P tools/make_batch23.py [family_id ...]        (same machinery as make_batch5.py)
"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_batch5 as mb
from make_batch5 import U_FROM_V
from make_batch6 import fam
from make_batch7 import comp
from make_batch13 import owner, parts
from make_batch15 import P

V = {**U_FROM_V}
SRC = P / "sweep23"


def src(n, name, rfn, url, path, lic, glyphs, **kw):
    """n = name of the original, name = "Xxx MN", rfn = Reserved Font Name written in the licence or None, path in sweep23/, lic = sweep23/l/<lic>.txt"""
    return fam(n, name, rfn, (url, SRC / path, SRC / "l" / (lic + ".txt")), glyphs, regular=True, **kw)


def box(x0, y0, x1, y1):
    return {"poly": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]}


def dash(x0, y0, x1, y1, r=0, g="@-"):
    return {"glyph": g, "fit": [x0, y0, x1, y1], **({"rotate": r} if r else {})}


def px(base, unit, top, left, rows):
    """A letter drawn on the font's own pixel grid."""
    return {"method": "pixel_map", "base": base, "px": unit, "top": top, "left": left, "rows": rows.split()}


def redraw(f, dst, src, ymap, sx=1, dx=0, adv=None):
    """Letter dst = the outline of letter src with its heights moved along ymap [(old, new), ...]; the stroke ends keep their shape."""
    cm, g = f.getBestCmap(), f["glyf"]; o = copy.deepcopy(g[cm[ord(src)]]); assert o.numberOfContours > 0; m = sorted(ymap)

    def to(y):
        if y <= m[0][0]: return y + m[0][1] - m[0][0]
        for (a, b), (c, d) in zip(m, m[1:]):
            if y <= c: return b + (y - a) * (d - b) / (c - a)
        return y + m[-1][1] - m[-1][0]
    c = o.coordinates
    for i, (x, y) in enumerate(c):
        c[i] = (round(x * sx + dx), round(to(y)))
    if hasattr(o, "program"): o.program.fromBytecode(b"")
    n = cm[ord(dst)]; o.recalcBounds(g); g[n] = o; f["hmtx"][n] = (adv or f["hmtx"][n][0], o.xMin)


def prep(*jobs):
    def go(f):
        for j in jobs: redraw(f, *j[:3], **(j[3] if len(j) > 3 else {}))
        return True
    return go


CHE = "The stem of its ч, which went below the line, now ends on it. Nothing else was altered."
UU = "Its У was drawn exactly like Y, which is what Ү is: У now has the shape of the font's own у. Nothing else was altered."
K = "https://copyright.keris.or.kr/wft/fntDwnldView?fntGrpId=GFT"


def keris(i, n, name, g, glyphs, **kw):
    return src(n, name, None, K + g, f"f/{i}.ttf", i, glyphs, trademark="KERIS", **kw)


def one13(f):
    """The old Mac copy of the licence field only holds the owner's address: the licence of the official page takes its place."""
    f["name"].removeNames(nameID=13); return True


def low(base, x0, y0, x1, y1):
    """ү = the font's own Y pressed down to the lower case."""
    return {"uni04AF": parts(base, {"glyph": "@Y", "fit": [x0, y0, x1, y1]}, keep=False)}


def cup(v, clip, stem):
    """ү = the font's own v raised to the box v, on the lower stem of its own Y (clip) stretched to the box stem."""
    return {"uni04AF": parts("@v", {"glyph": "@v", "fit": v}, {"glyph": "@Y", "clip": clip, "fit": stem}, keep=False)}


def theta(*o):
    """Ө ө = the font's own θ, for ө fitted to the box of о."""
    return {"uni04E8": comp("@θ"), "uni04E9": parts("@о", {"glyph": "@θ", "fit": list(o)}, keep=False)}


def tug(l, r, foot, top, wide, thick):
    """₮: Т with two rising bars made of the font's own hyphen, so that they end like its strokes. l..r = stem, foot..top = its free length."""
    c, h, n, t = (l + r) / 2, top - foot, (r - l) / 2 + .21 * wide, min(.15 * (top - foot), thick) / 2
    return {"uni20AE": parts("@Т", *[dash(round(c - n), round(foot + k * h - t), round(c + n), round(foot + k * h + t), 14) for k in (.62, .3)])}


Y = {**V, "uni04AE": comp("@Y")}
R = {**Y, "uni04AF": {**V["uni04AF"], "round_end": True}}
FAMS = {
    "puzzle": keris("puzzle", "Hakgyoansim Puzzle Black", "Evluuleg MN", "202408200000000000010", {**Y, **tug(300, 599, -95, 601, 840, 140), **low("@v", 16, -300, 784, 535), "uni04E8": comp("@Θ"), "uni04E9": parts("@о", {"glyph": "@Θ", "fit": [30, -85, 770, 545]}, keep=False)}, prep=one13),
    "eohang": keris("eohang", "Hakgyoansim Eohangkkumigi", "Zagas MN", "202508260000000000002", {**Y, **tug(245, 448, -79, 668, 613, 123), **theta(50, -89, 598, 483), **low("@у", 22, -233, 662, 471)}, note=UU,
                    prep=prep(("У", "у", [(-184, -79), (185, 290), (381, 684), (472, 775)]))),
    "gongryong": keris("gongryong", "Hakgyoansim Gongryongal", "Gurvel MN", "202509240000000000002", {**Y, **tug(196, 319, 102, 548, 487, 108), **theta(40, 111, 401, 514), **cup([20, 215, 400, 549], [140, 0, 310, 290], [116, -110, 262, 273])}),
    "boardmarker": keris("boardmarker", "Hakgyoansim Boardmarker", "Sambar MN", "202510270000000000002", {**Y, **tug(220, 331, -103, 600, 533, 60), **cup([10, 15, 447, 364], [200, -103, 360, 151], [172, -189, 282, 65])}),
    "saekyeonpil": keris("saekyeonpil", "Hakgyoansim Saekyeonpil", "Kharandaa MN", "202510270000000000005", {**Y, **tug(206, 289, 84, 449, 448, 87), "uni04E8": comp("@θ"), "uni04E9": parts("@о", dash(92, 178, 348, 250)), **low("@у", 10, -115, 440, 450)}),
    "mondang": keris("mondang", "Hakgyoansim Mondangbunfil", "Shokhoi MN", "202508260000000000005", {**Y, **tug(200, 289, -134, 473, 411, 98), **low("@у", 30, -250, 450, 405)}, note=CHE,
                     prep=prep(("ч", "ч", [(-251, -122), (-150, -21), (-60, 75), (20, 155), (250, 275), (347, 347)]))),
    "manito": keris("manito", "Hakgyoansim Manito", "Zurkh MN", "202510270000000000004", {**Y, **tug(253, 336, 131, 613, 519, 113), "uni04AF": parts("@у", {"glyph": "@Y", "fit": [12, -30, 439, 504]}, {"glyph": "@Y", "clip": [215, 122, 340, 330], "fit": [180, -30, 266, 197]}, keep=False)}, note=CHE,
                    prep=prep(("ч", "ч", [(-34, 111), (20, 165), (134, 224), (222, 312), (474, 474)]))),
    "kedu": keris("kedu", "KERIS KEDU", "Bagsh MN", "202512150000000000002", {**Y, **tug(256, 346, -69, 663, 571, 84), **cup([15, 60, 522, 516], [230, -70, 400, 260], [213, -298, 334, 100])}, prep=one13),
    "bandal": keris("bandal", "Hakgyoansim Bandal", "Saran MN", "202508260000000000001", {**Y, **cup([25, 165, 286, 404], [170, 90, 235, 300], [135, -20, 174, 190])}, note=CHE,
                    prep=prep(("ч", "ч", [(40, 90), (60, 110), (163, 183), (203, 223), (383, 383)]))),
    "kidari": keris("kidari", "Hakgyoansim Kidaripungseon", "Zegs MN", "202510270000000000007", {**R}, note=CHE,
                    prep=prep(("ч", "ч", [(-134, 78), (-118, 94), (70, 180), (102, 212), (451, 451)]))),
    "nalgae": keris("nalgae", "Hakgyoansim Nalgae", "Dalavch MN", "202510270000000000003", {**Y, **tug(239, 312, -92, 449, 463, 72), **low("@v", 18, -189, 446, 380)}, note=CHE,
                    prep=prep(("ч", "ч", [(-189, -76), (-150, -37), (-51, 75), (23, 149), (340, 345), (428, 428)]))),
    "chaek": keris("chaek", "Hakgyoansim Chaekgalpi", "Khavchuurga MN", "202509240000000000001", {**Y, **tug(303, 412, -7, 698, 661, 101), **cup([44, 110, 576, 630], [270, -6, 420, 260], [257, -181, 361, 165])}, note=UU,
                   prep=prep(("У", "у", [(-180, -6), (632, 806)], dict(sx=1.1)))),
    "barunpen": src("NanumBarunpen", "Zakhidal MN", "Nanum, Naver Nanum, NanumBarunPen", "https://hangeul.naver.com/font", "nv/NanumBarunpenB.ttf", "nanum", {**R}, trademark="NAVER"),
}

if __name__ == "__main__":
    mb.main(sys.argv[1:], FAMS, batch=23, date="2026-12-23")
