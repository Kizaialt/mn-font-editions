"""Compares where every original letter is drawn in the edition and in its source font.

Programs draw a TrueType letter at (side bearing in hmtx) - (xMin in the letter's header). Some fonts have stray points
or old headers, so recalculating xMin without also changing the bearing makes the letter jump sideways, while the
outlines still compare as equal. This reads the raw tables, so it is quick even for the big Japanese fonts.

    python -P tools/check_positions.py [family_id ...]        (default: all families)
"""
import glob, json, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def offsets(f):
    """array: side bearing minus header xMin per glyph (0 for empty glyphs)"""
    r = f.reader
    n = f["maxp"].numGlyphs
    loca = np.frombuffer(r["loca"], ">u4" if f["head"].indexToLocFormat else ">u2").astype(np.int64)[:n + 1]
    loca = loca if f["head"].indexToLocFormat else loca * 2
    glyf = np.frombuffer(r["glyf"], np.uint8)
    nh = f["hhea"].numberOfHMetrics
    hm = r["hmtx"]
    lsb = np.concatenate([np.frombuffer(hm[:nh * 4], ">i2")[1::2], np.frombuffer(hm[nh * 4:], ">i2")]).astype(np.int64)[:n]
    has = loca[1:] > loca[:-1]
    at = np.where(has, loca[:-1], 0)
    xmin = ((glyf[at + 2].astype(np.int64) << 8) | glyf[at + 3]).astype(np.uint16).astype(np.int16).astype(np.int64)
    return np.where(has, lsb - xmin, 0)


def one(fid):
    cfg = json.load(open(os.path.join(ROOT, "tools/families", fid + ".json"), encoding="utf-8"))
    out, seen = [], 0
    for c in cfg.get("fonts") or [cfg]:
        new = os.path.join(ROOT, cfg["out_dir"], c["out_file"])
        if not os.path.exists(new):
            out.append(f"not built: {c['out_file']}")
            continue
        a, b = TTFont(os.path.join(ROOT, c.get("source") or cfg.get("source")), lazy=True), TTFont(new, lazy=True)
        if "glyf" not in a or "glyf" not in b:
            out.append(f"not TrueType, not checked: {c['out_file']}")
            continue
        oa, ob = offsets(a), offsets(b)
        ib = {g: i for i, g in enumerate(b.getGlyphOrder())}
        names = a.getGlyphOrder()
        idx = [(i, ib[g]) for i, g in enumerate(names) if g in ib]
        seen += len(idx)
        i, j = np.array(idx).T
        d = ob[j] - oa[i]
        cm = {g: chr(u) for u, g in a.getBestCmap().items()}
        moved = [(cm.get(names[i[k]], names[i[k]]), int(d[k])) for k in np.nonzero(np.abs(d) > 1)[0]]
        if moved:
            out.append(f"MOVED {c['out_file']}: {len(moved)} letters: " + " ".join(f"{ch}{v:+}" for ch, v in moved[:14]))
    return out, seen


if __name__ == "__main__":
    ids = sys.argv[1:] or sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(ROOT, "tools/families/*.json")))
    bad = total = 0
    with ProcessPoolExecutor(4) as ex:
        for out, seen in ex.map(one, ids, chunksize=4):
            total += seen
            for line in out:
                bad += line.startswith("MOVED")
                print(line)
    print(f"{len(ids)} families, {total} letters compared, {bad} fonts with moved letters")
    sys.exit(bool(bad))
