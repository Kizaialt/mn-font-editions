"""One line per style: Russian there? stem and slant against our Regular; same outlines?"""
import json, os, sys
sys.path[:0] = ["D:/Claude/font-packs/sweep38", "D:/Claude/mn-font-editions/tools"]
from spec import SPEC
from fetch import path
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.boundsPen import BoundsPen
import pathops
RU = [chr(c) for c in range(0x410, 0x450)] + ["Ё", "ё"]
def rec(gs, g):
    p = DecomposingRecordingPen(gs); gs[g].draw(p); return p.value
def ink(gs, g, y):
    """[(x0,x1)] of the glyph on the level y"""
    P = pathops.Path(); gs[g].draw(P.getPen(glyphSet=gs)); P.simplify()
    S = pathops.Path(); q = S.getPen(); q.moveTo((-9999, y)); q.lineTo((9999, y)); q.lineTo((9999, y + 2)); q.lineTo((-9999, y + 2)); q.closePath()
    r = pathops.op(P, S, pathops.PathOp.INTERSECTION)
    out = []
    for c in r.contours:
        b = c.bounds; out.append((b[0], b[2]))
    return sorted(out)
def measure(f):
    cm, gs, u = f.getBestCmap(), f.getGlyphSet(), f["head"].unitsPerEm
    m = {}
    for ch in "Нно":
        if ord(ch) not in cm: continue
        b = BoundsPen(gs); gs[cm[ord(ch)]].draw(b)
        if not b.bounds: continue
        x0, y0, x1, y1 = b.bounds; h = y1 - y0
        try:
            a, c = ink(gs, cm[ord(ch)], y0 + h * .25), ink(gs, cm[ord(ch)], y0 + h * .75)
        except Exception as e:
            continue
        if a and c:
            m[ch] = ((a[0][1] - a[0][0]) / u, (c[0][0] - a[0][0]) / (h * .5), h / u)
    return m
def main(ids):
    for fid in ids:
        cfg = json.load(open(f"D:/Claude/mn-font-editions/tools/families/{fid}.json", encoding="utf-8"))
        fc = (cfg.get("fonts") or [cfg])[0]
        R = TTFont("D:/Claude/mn-font-editions/" + fc["source"]); mr = measure(R); gr = R.getGlyphSet(); cr = R.getBestCmap()
        print(f"## {fid} {cfg['new_family_name']} upm {R['head'].unitsPerEm} v{R['head'].fontRevision:.3f} n{len(cr)} stem {' '.join(f'{k}{v[0]:.3f}' for k, v in mr.items())} h {mr.get('Н', (0, 0, 0))[2]:.2f} sl {mr.get('Н', (0, 0))[1]:.2f}")
        for code, s in SPEC[fid].items():
            p = path(fid, code, s)
            if not os.path.exists(p): print("  ", code, "no file"); continue
            try:
                f = TTFont(p); cm = f.getBestCmap(); m = measure(f); gs = f.getGlyphSet()
            except Exception as e:
                print("  ", code, "ERR", repr(e)[:90]); continue
            miss = "".join(c for c in RU if ord(c) not in cm)
            have = "".join(c for c in "ӨөҮү₮№«»" if ord(c) in cm)
            empty = "".join(c for c in RU if ord(c) in cm and not rec(gs, cm[ord(c)]))
            same = sum(1 for c in "АБЖбжяфQRg" if ord(c) in cm and ord(c) in cr and [v for v in rec(gs, cm[ord(c)])] == rec(gr, cr[ord(c)]))
            rat = " ".join(f"{k}x{m[k][0] / mr[k][0]:.2f}" for k in m if k in mr and mr[k][0])
            print(f"   {code:5} v{f['head'].fontRevision:.3f} upm{f['head'].unitsPerEm} n{len(cm)} {os.path.getsize(p) // 1024}K {rat} sl {m.get('Н', (0, 0, 0))[1]:.2f} h {m.get('Н', (0, 0, 0))[2]:.2f}/{m.get('н', (0, 0, 0))[2]:.2f} W{f['OS/2'].usWeightClass} have[{have}]" + (f" MISS {len(miss)}:{miss[:12]}" if miss else "") + (f" EMPTY {empty}" if empty else "") + (f" SAME{same}" if same else ""))
if __name__ == "__main__":
    main(sys.argv[1:] or list(SPEC))
