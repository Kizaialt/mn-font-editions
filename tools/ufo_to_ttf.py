"""Compile a one-master UFO inside a repository ZIP to a TrueType font: python -I ufo_to_ttf.py repo.zip out.ttf [master name]"""
import io, os, plistlib, re, site, sys, tempfile, zipfile; sys.path.append(site.getusersitepackages())
from fontTools.ufoLib.glifLib import readGlyphFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.recordingPen import DecomposingRecordingPen, RecordingPen
from fontTools.pens.pointPen import PointToSegmentPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
import pathops
z = zipfile.ZipFile(sys.argv[1]); N = z.namelist(); U = sorted({n.split(".ufo/")[0] + ".ufo/" for n in N if ".ufo/" in n}); print("ufo:", U); u = next(x for x in U if x.endswith((sys.argv[3] if len(sys.argv) > 3 else "") + ".ufo/"))
info = plistlib.loads(z.read(u + "fontinfo.plist")); C = plistlib.loads(z.read(u + "glyphs/contents.plist"))
class G: pass
G_ = {}
for n, f in C.items():
    g = G(); r = RecordingPen(); readGlyphFromString(z.read(u + "glyphs/" + f), g, PointToSegmentPen(r)); g.rec = r.value; G_[n] = g
def draw(n, pen, deep=0):
    for op, a in G_[n].rec:
        if op == "addComponent":
            if a[0] in G_ and deep < 6: draw(a[0], TransformPen(pen, a[1]), deep + 1)
        else: getattr(pen, op)(*a)
order = [".notdef"] + [n for n in C if n != ".notdef"]; gl, mt, cm = {}, {}, {}
for n in order:
    pen = TTGlyphPen(None); w = 500
    if n in G_:
        p = pathops.Path(); q = p.getPen()
        draw(n, q); p.simplify(fix_winding=True); p.draw(Cu2QuPen(pen, 0.5, reverse_direction=True)); w = round(getattr(G_[n], "width", 0) or 0)
        for x in getattr(G_[n], "unicodes", []) or []: cm[x] = n
    gl[n] = pen.glyph(); mt[n] = w
upm = info["unitsPerEm"]; asc = info.get("openTypeHheaAscender") or info["ascender"]; desc = info.get("openTypeHheaDescender") or info["descender"]
fb = FontBuilder(upm, isTTF=True); fb.setupGlyphOrder(order); fb.setupCharacterMap(cm); fb.setupGlyf(gl); fb.setupHorizontalMetrics({n: (mt[n], getattr(gl[n], "xMin", 0) or 0) for n in order}); fb.setupHorizontalHeader(ascent=round(asc), descent=round(desc))
fb.setupNameTable({"familyName": info["familyName"], "styleName": "Regular", "copyright": info.get("copyright", ""), "designer": info.get("openTypeNameDesigner", ""), "version": f"Version {info.get('versionMajor', 1)}.{info.get('versionMinor', 0):03d}"})
fb.setupOS2(sTypoAscender=round(info["ascender"]), sTypoDescender=round(info["descender"]), sTypoLineGap=0, usWinAscent=round(max(asc, max(getattr(g, "yMax", 0) or 0 for g in gl.values()))), usWinDescent=round(max(-desc, -min(getattr(g, "yMin", 0) or 0 for g in gl.values()))), sxHeight=round(info.get("xHeight", 0)), sCapHeight=round(info.get("capHeight", 0)), fsType=0); fb.setupPost()
if u + "kerning.plist" in N:
    from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
    K = plistlib.loads(z.read(u + "kerning.plist")); GR = plistlib.loads(z.read(u + "groups.plist")) if u + "groups.plist" in N else {}; S = set(order); cid = {}; fea = []; rows = [[], [], []]
    for i, (k, v) in enumerate(GR.items()):
        m = [x for x in v if x in S]
        if m and "kern" in k: cid[k] = f"@k{i}"; fea.append(f"@k{i} = [{' '.join(chr(92) + x for x in m)}];")
    t = lambda k: (cid[k], 1) if k in cid else ((chr(92) + k, 0) if k in S else (None, 0))
    for a, r in K.items():
        for b, v in r.items():
            (x, i), (y, j) = t(a), t(b)
            if x and y and round(v): rows[2 if i and j else 1 if i or j else 0].append(("enum " if i != j else "") + f"pos {x} {y} {round(v)};")
    fea.append("languagesystem DFLT dflt; languagesystem cyrl dflt; languagesystem latn dflt; feature kern {\nlookup K0 {\n" + "\n".join(rows[0] + rows[1] + rows[2]) + "\n} K0;\n} kern;")
    addOpenTypeFeaturesFromString(fb.font, "\n".join(fea)); print("kerning:", [len(r) for r in rows], "groups", len(cid))
fb.save(sys.argv[2])
print(info["familyName"], upm, len(order), "Mongolian:", "".join(x for x in "ӨөҮү₮" if ord(x) in cm), "missing:", "".join(x for x in "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя0123456789YyVv–-№«»" if ord(x) not in cm), "| features", (u + "features.fea") in N, "| kern", (u + "kerning.plist") in N, "|", info.get("copyright", "")[:120])
