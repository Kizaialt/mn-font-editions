"""Batch 5 (2026-12-22): sources/ and tools/families/*.json for 20 more display, script and Japanese fonts.

Every per-family setting is in FAMS below, so running this again reproduces the same files
(unlike make_batch4.py, whose JSONs were tuned by hand afterwards).

    python -P tools/make_batch5.py [family_id ...]
"""
import copy, json, os, pathlib, shutil, site, sys
sys.path.append(site.getusersitepackages())
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fontTools.ttLib import TTFont
from make_batch4 import otf_to_ttf
from mnfont.positions import keep
import tighten

ROOT = pathlib.Path(__file__).resolve().parent.parent
CAND = pathlib.Path("D:/Claude/font-packs/sweep2/mn-candidates2")
LIB = pathlib.Path("D:/Claude/font-packs/sweep/fontlibrary")
INDIRA = pathlib.Path("D:/Claude/font-packs/sweep/usemodify/indira-k")
TEMPLATE = json.load(open(ROOT / "tools/families/jura.json", encoding="utf-8"))
GF = "https://fonts.google.com/specimen/"
FL = "https://fontlibrary.org/en/font/"

O_UNION = {"uni04E8": {"method": "barred_o_union", "base": "@О", "bar_ref": "@Н"},
           "uni04E9": {"method": "barred_o_union", "base": "@о", "bar_ref": "@н"}}
Y_FROM_V = {"uni04AE": {"method": "y_from_v_stem", "base": "@V", "stem_ref": "@I"}}
U_FROM_V = {"uni04AF": {"method": "v_stem_union", "base": "@v", "stem_ref": "@р"}}
CAPS_U_FROM_V = {"uni04AF": {"method": "y_from_v_stem", "base": "@v", "stem_ref": "@I"}}
# school cursive: the cup with a straight, slanted, round-ended tail (У у have the looped one)
CURSIVE = {"method": "v_stem_union", "stem_ref": "@р", "stem_width": 95, "stem_slant": 0.353, "round_end": True, "join_ratio": 0.03}
YUJI_TAIL = {"stem_width": 66, "descender": -190}     # Yuji's р has almost no descender and a wide foot serif
CAPS_U_IS_Y = {"uni04AF": {"method": "component", "base": "@Y"}}

G11_U = ["#.....#", "#.....#", ".#...#.", ".#...#.", "..#.#..", "..#.#..", "...#...", "...#...", "...#...", "...#..."]
G11_T = ["#######", "...#...", "...#.##", "..###..", "##.#.##", "..###..", "##.#...", "...#...", "...#...", "...#...", "...#..."]
G9_U = ["#...#", "#...#", ".#.#.", ".#.#.", "..#..", "..#..", "..#.."]
G9_T = ["#####", "..#..", "..#.#", ".###.", "#.#.#", ".###.", "#.#..", "..#..", "..#.."]


def pix(base, rows, top):
    return {"method": "pixel_map", "base": base, "px": 100, "top": top, "rows": rows}


# id: family, new name, reserved name, upstream, source file, licence file, builds, opts
FAMS = {
    "sacco": ("Sacco", "Khurts MN", "Sacco", FL + "sacco", LIB / "sacco/Sacco-SemiBoldCondensed.ttf", LIB / "sacco/ofl.txt",
              {**Y_FROM_V, **CAPS_U_FROM_V}, {"regular": True}),
    "fyodor": ("Fyodor", "Baatar MN", "Fyodor", FL + "fyodor", LIB / "fyodor/Fyodor-Bold.ttf", LIB / "fyodor/ofl.txt",
               {**Y_FROM_V, **CAPS_U_FROM_V}, {"regular": True}),
    "triodpostnaja": ("Triod Postnaja", "Triod Postnaja MN", None, FL + "triod-postnaja", LIB / "triod-postnaja", LIB / "triod-postnaja",
                      {**Y_FROM_V, **U_FROM_V}, {"regular": True}),   # its own names say "TriodPostnaja"
    "marapfhont": ("Marapfhont", "Nariin MN", "Marapfhont", FL + "marapfhont", LIB / "marapfhont/Marapfhont.ttf", None,
                   {"uni04AF": {"method": "component", "base": "@Y", "dy": -343}}, {}),     # cap height 1715 = x-height 1372 + descender 343
    "cramaten": ("Cramaten", "Cramaten MN", None, FL + "cramaten", LIB / "cramaten", LIB / "cramaten", {**CAPS_U_IS_Y}, {}),
    "indirak": ("Indira K", "Erdene MN", "Indira K", "http://www.peter-wiegel.de/", INDIRA / "Indira_K.ttf", INDIRA / "OFL.txt",
                {**U_FROM_V}, {}),
    # Helvetia Verbundene (school cursive) was built and dropped: its own н reads as ж, unusable for Mongolian
    "wdxllubrifontjpn": ("WDXL Lubrifont JP N", "WDXL Lubrifont MN", None, GF + "WDXL+Lubrifont+JP+N",
                         CAND / "WDXLLubrifontJPN/WDXLLubrifontJPN-Regular.ttf", CAND / "WDXLLubrifontJPN/OFL.txt", {**U_FROM_V}, {"ccw": True}),
    "certege": ("Certege", "Salkhi MN", "Certege", FL + "certege-italic", LIB / "certege-italic/Certege.ttf", LIB / "certege-italic/OFL.txt",
                {**U_FROM_V}, {}),
    "smileysans": ("Smiley Sans", "Ineemseg Sans MN", "Smiley", "https://github.com/atelier-anchor/smiley-sans",
                   CAND / "SmileySans/x/SmileySans-Oblique.ttf", CAND / "SmileySans/OFL.txt", {}, {"regular": True}),
    "galmuri11": ("Galmuri11", "Galmuri11 MN", None, "https://github.com/quiple/galmuri", CAND / "Galmuri/x", CAND / "Galmuri/x",
                  {"uni04AF": pix("@v", G11_U, 800), "uni20AE": pix("@T", G11_T, 1100)}, {"file": "Galmuri11.ttf"}),
    "galmuri9": ("Galmuri9", "Galmuri9 MN", None, "https://github.com/quiple/galmuri", CAND / "Galmuri/x", CAND / "Galmuri/x",
                 {"uni04AF": pix("@v", G9_U, 600), "uni20AE": pix("@T", G9_T, 900)}, {"file": "Galmuri9.ttf"}),
    "yujimai": ("Yuji Mai", "Yuji Mai MN", None, GF + "Yuji+Mai", CAND / "YujiMai/YujiMai-Regular.ttf", CAND / "YujiMai/OFL.txt",
                {"uni04AE": {"method": "component", "base": "Y.plain"}, "uni04AF": {"method": "v_stem_union", "base": "v.plain", "stem_ref": "@р", **YUJI_TAIL},
                 "uni20AE": {"base": "@Т"}}, {"plain_from": CAND / "YujiSyuku/YujiSyuku-Regular.ttf"}),
    "yujisyuku": ("Yuji Syuku", "Yuji Syuku MN", None, GF + "Yuji+Syuku", CAND / "YujiSyuku/YujiSyuku-Regular.ttf", CAND / "YujiSyuku/OFL.txt",
                  {"uni04AF": {**U_FROM_V["uni04AF"], **YUJI_TAIL}}, {}),
    "zenantique": ("Zen Antique", "Zen Antique MN", None, GF + "Zen+Antique", CAND / "ZenAntique/ZenAntique-Regular.ttf", CAND / "ZenAntique/OFL.txt",
                   {**U_FROM_V}, {}),
    "zenantiquesoft": ("Zen Antique Soft", "Zen Antique Soft MN", None, GF + "Zen+Antique+Soft", CAND / "ZenAntiqueSoft/ZenAntiqueSoft-Regular.ttf",
                       CAND / "ZenAntiqueSoft/OFL.txt", {**U_FROM_V}, {}),
    "zenkurenaido": ("Zen Kurenaido", "Zen Kurenaido MN", None, GF + "Zen+Kurenaido", CAND / "ZenKurenaido/ZenKurenaido-Regular.ttf",
                     CAND / "ZenKurenaido/OFL.txt", {**U_FROM_V}, {}),
    "kleeone": ("Klee One", "Klee One MN", None, GF + "Klee+One", CAND / "KleeOne/KleeOne-Regular.ttf", CAND / "KleeOne/OFL.txt", {**U_FROM_V}, {"ccw": True}),
    "neucha": ("Neucha", "Neucha MN", None, GF + "Neucha", CAND / "Neucha/Neucha-Regular.ttf", CAND / "Neucha/OFL.txt", {**U_FROM_V}, {}),
    "kiwimaru": ("Kiwi Maru", "Kiwi Maru MN", None, GF + "Kiwi+Maru", CAND / "KiwiMaru/KiwiMaru-Regular.ttf", CAND / "KiwiMaru/OFL.txt", {**U_FROM_V}, {}),
    "comforter": ("Comforter", "Comforter MN", None, GF + "Comforter", CAND / "Comforter/Comforter-Regular.ttf", CAND / "Comforter/OFL.txt",
                  {**O_UNION, **Y_FROM_V, **U_FROM_V}, {}),
}


def pick(path, exts, name=None):
    if path is None or path.is_file():
        return path
    c = [p for p in sorted(path.rglob("*")) if p.is_file() and (p.suffix.lower() in exts or ".txt" in exts and p.name in ("LICENSE", "OFL")) and (not name or p.name == name)]
    if ".txt" in exts:
        c = [p for p in c if "faq" not in p.name.lower() and any(k in p.name.lower() for k in ("licen", "ofl"))]
    return c[0]


def is_fullwidth(font):
    """Japanese fonts with every Cyrillic letter one em wide."""
    cm, h, upm = font.getBestCmap(), font["hmtx"], font["head"].unitsPerEm
    w = {h[cm[ord(c)]][0] for c in "АОНУЖШаонужш" if ord(c) in cm}
    return w == {upm} and h[cm[ord("Y")]][0] < upm


def fill_letters(f, letters, sister=None):
    """The original shows its "missing letter" box for these: draw them in place of the box.
    letters: {"Я": {"mirror": [["Р", [x0, y0, x1, y1]], ...], "right": x, "advance": w}}   parts of the font's own letters, mirrored
             {"Я": {"scale": s, "dx": x, "advance": w}}                                    the same letter of the `sister` font"""
    from mnfont.construct import _clip, _path_to_shape, _shape_to_path, _union, GlyphSets, round_shape
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    cm, gs = f.getBestCmap(), GlyphSets(f)
    box = gs.shape(".notdef", {})
    for c, q in letters.items():
        name = cm[ord(c)]
        assert gs.shape(name, {}) == box, f"{c} is already drawn"
        if "mirror" in q:
            sh = _union(*[[[(q["right"] - x, y, on) for x, y, on in ct][::-1] for ct in _clip(gs.shape(cm[ord(g)], {}), clip)] for g, clip in q["mirror"]])
        else:
            src = f if "own" in q else sister        # "own": another letter of this font, "scale": s or [sx, sy]
            sx, sy = q["scale"] if isinstance(q["scale"], list) else (q["scale"], q["scale"])
            sh = [[(q["dx"] + x * sx, y * sy, on) for x, y, on in ct] for ct in GlyphSets(src).shape(src.getBestCmap()[ord(q.get("own", c))], {})]
        pen = TTGlyphPen(None)
        for ct in round_shape(sh):
            i = next(k for k, p in enumerate(ct) if p[2])
            ct = ct[i:] + ct[:i]
            pen.moveTo(ct[0][:2])
            off = []
            for x, y, on in ct[1:] + ct[:1]:
                if not on:
                    off.append((x, y))
                elif off:
                    pen.qCurveTo(*off, (x, y)); off = []
                else:
                    pen.lineTo((x, y))
            pen.closePath()
        f["glyf"][name] = pen.glyph()
        f["glyf"][name].recalcBounds(f["glyf"])
        f["hmtx"][name] = (q["advance"], f["glyf"][name].xMin)


def main(only=(), fams=FAMS, batch=5, date="2026-12-22", version="MN 0.1"):
    taken = {json.loads(q.read_text(encoding="utf-8"))["new_family_name"].lower(): q.stem for q in (ROOT / "tools/families").glob("*.json")}
    for fid, v in fams.items():
        if taken.get(v[1].lower(), fid) != fid:
            raise SystemExit(f"{fid}: the name '{v[1]}' already belongs to {taken[v[1].lower()]}")
    for fid, (fam, new, rfn, upstream, src, lic, builds, opts) in fams.items():
        if only and fid not in only:
            continue
        src, lic = pick(src, (".ttf", ".otf"), opts.get("file")), pick(lic, (".txt",))
        sdir = ROOT / "sources" / fid
        sdir.mkdir(parents=True, exist_ok=True)
        dst = sdir / (src.stem + ".ttf")
        otf_to_ttf(src, dst) if src.suffix.lower() == ".otf" else shutil.copy2(src, dst)
        if lic:
            shutil.copy2(lic, sdir / "OFL.txt")
        else:       # licence text only inside the font: name record 13
            nm = TTFont(dst)["name"]
            (sdir / "OFL.txt").write_text(nm.getDebugName(13).replace("\r\n", "\n").replace("\r", "\n") + "\n", encoding="utf-8", newline="\n")
        f = TTFont(dst)
        keep(f)
        changed = False
        if opts.get("redo"):            # the font's own letters are misdrawn: keep them unencoded, draw new ones
            f["post"], cm = f["post"], f.getBestCmap()
            names = {cm[ord(c)]: cm[ord(c)] + ".orig" for c in opts["redo"]}
            order = [names.get(n, n) for n in f.getGlyphOrder()]
            f = TTFont(dst)
            f.setGlyphOrder(order)
            keep(f)
            f["post"].extraNames, f["post"].mapping = [], {}
            for t in f["cmap"].tables:
                for c in opts["redo"]:
                    getattr(t, "cmap", {}).pop(ord(c), None)
            changed = True
        if opts.get("plain_from"):      # plain Latin Y v from the sister font of the same project (Yuji Mai's own are ornate)
            sis = TTFont(opts["plain_from"])
            for c in "Yv":
                g0, g1 = sis.getBestCmap()[ord(c)], c + ".plain"
                f["glyf"].glyphs[g1] = sis["glyf"][g0]
                f["hmtx"].metrics[g1] = sis["hmtx"][g0]
                if "vmtx" in f:
                    f["vmtx"].metrics[g1] = sis["vmtx"][g0]
                f.setGlyphOrder(f.getGlyphOrder() + [g1])
            f["glyf"].glyphOrder = f.getGlyphOrder()
            changed = True
        if opts.get("prep"):
            changed = opts["prep"](f) or changed
        if opts.get("fill"):
            fill_letters(f, opts["fill"], TTFont(opts["fill_from"]) if opts.get("fill_from") else None)
            if opts.get("fill_credit"):
                f["name"].setName(f["name"].getDebugName(0).rstrip(". ") + ". " + opts["fill_credit"], 0, 3, 1, 0x409)
                p = sdir / "OFL.txt"
                p.write_text(opts["fill_credit"] + "\n" + p.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
            changed = True
        if "Silf" in f:                 # Graphite rules point at glyph numbers and cannot follow added letters; OpenType stays
            for t in ("Silf", "Glat", "Gloc", "Feat", "Sill"):
                if t in f:
                    del f[t]
            changed = True
        if opts.get("shift_x"):         # every letter sits off its own advance width: move them all back by the same amount
            for g in f.getGlyphOrder():
                o = f["glyf"][g]
                if o.numberOfContours > 0:
                    o.coordinates.translate((opts["shift_x"], 0))
                    o.recalcBounds(f["glyf"])
                    f["hmtx"][g] = (f["hmtx"][g][0], o.xMin)
                assert not o.isComposite(), g
            changed = True
        if opts.get("regular"):         # one style per family: apps should list it as Regular
            for n in list(f["name"].names):
                if n.nameID in (16, 17, 21, 22):
                    f["name"].removeNames(nameID=n.nameID)
            for n in f["name"].names:
                if n.nameID in (1, 2, 4):
                    n.string = {1: fam, 2: "Regular", 4: fam}[n.nameID]
                elif n.nameID == 6:
                    n.string = fam.replace(" ", "") + "-Regular"
            f["OS/2"].fsSelection = (f["OS/2"].fsSelection & ~0b100001) | 0b1000000
            f["OS/2"].usWeightClass, f["head"].macStyle = 400, 0
            changed = True
        kind = next((k for k in ("CC0", "MIT", "Apache", "BSD", "Unlicense") if str(opts.get("license_note", "")).startswith(k)), None)
        if kind and not (f["name"].getDebugName(0) and kind in (f["name"].getDebugName(13) or "")):
            who = opts.get("copyright") or f["name"].getDebugName(0)
            for i in (0, 13):
                f["name"].removeNames(nameID=i)
            f["name"].setName(who or f"{fam}, dedicated to the public domain by its author", 0, 3, 1, 0x409)
            f["name"].setName({"CC0": "CC0 1.0 Universal (public domain dedication): https://creativecommons.org/publicdomain/zero/1.0/",
                               "Apache": "Licensed under the Apache License, Version 2.0: https://www.apache.org/licenses/LICENSE-2.0",
                               "BSD": "BSD 2-Clause License: https://opensource.org/license/bsd-2-clause" if "2-Clause" in str(opts.get("license_note", "")) else "BSD 3-Clause License: https://opensource.org/license/bsd-3-clause",
                               "Unlicense": "The Unlicense (public domain dedication): https://unlicense.org/",
                               "MIT": "MIT License: https://opensource.org/license/mit"}[kind], 13, 3, 1, 0x409)
            changed = True
        if "Open Font License" not in (f["name"].getDebugName(13) or "") and not opts.get("license_note"):      # licence was only in the text file next to the font
            f["name"].setName("This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available "
                              "with a FAQ at: https://openfontlicense.org", 13, 3, 1, 0x409)
            changed = True
        if changed:
            f.save(dst)
            f = TTFont(dst)
        spec = copy.deepcopy(TEMPLATE)
        spec["_comment"] = f"Batch {batch} ({date}). Generated by tools/make_batch{batch}.py: change the settings there."
        spec.update({"family_id": fid, "license": f"sources/{fid}/OFL.txt", "upstream": upstream,
                     "out_dir": "build/" + new.replace(" ", ""), "family_name": fam, "new_family_name": new, "statics": False,
                     "date": date, "version_suffix": opts.get("version", version), "fonts": [{"source": f"sources/{fid}/{dst.name}", "out_file": new.replace(" ", "") + "-Regular.ttf"}]})
        if opts.get("ccw"):
            spec["normalize_direction"] = True      # outlines in PostScript order
        if rfn:
            spec["reserved_font_name"] = rfn
            spec["license_note"] = (f"RESERVED FONT NAME '{rfn}': released as '{new}', with every name record except the copyright "
                                    "notice renamed (OFL requires the copyright line be kept).")
            spec["name_overrides"] = {
                "7": f"{new} is a modified version of an SIL Open Font License typeface; it is released under a different name because "
                     "the original name is reserved. The original authors are credited in the copyright notice.",
                "13": "This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ "
                      "at: https://openfontlicense.org"}
        elif opts.get("license_note"):
            spec["license_note"] = opts["license_note"]
            if kind:
                spec["license_kind"] = kind
        else:
            spec["license_note"] = f"No Reserved Font Name; the edition is still named '{new}' so it never clashes with the original."
        if opts.get("trademark"):       # no reserved name in the licence, but the original's name is somebody's trademark
            spec["license_note"] = f"No Reserved Font Name in the licence, but the original's name is a trademark of {opts['trademark']}: released as '{new}'."
        if opts.get("note"):
            spec["spacing_note"] = opts["note"]
        cm = f.getBestCmap()
        for u, g in list(spec["glyphs"].items()):
            if int(g["unicode"], 16) in cm:
                del spec["glyphs"][u]
                continue
            if u in builds:
                g["build"] = {**(g["build"] if "method" not in builds[u] else {}), **builds[u]}
            if g["build"].get("prefer_component") and not fid.startswith("galmuri"):
                del g["build"]["prefer_component"]      # Greek Θ here has a floating bar, Klee's ɵ is a theta
            for k, v in opts.get("glyph_opts", {}).get(u, {}).items():
                g[k] = {**g[k], **v} if isinstance(v, dict) else v
            if ord("Y") not in cm:      # Cyrillic-only font: no Latin twins to follow
                g.pop("kern_lookalike", None)
                if "anchor_base" in g:
                    g["anchor_base"] = g["otl_base"]
                if "kern_like" in g:
                    g["kern_like"] = {"glyph": "@Т"}
            if g["build"]["base"] in ("@V", "@v") and "anchor_base" in g:
                g["anchor_base"] = g["build"]["base"]
            if g["build"]["base"] == "@V" and g.get("kern_lookalike"):
                g["kern_lookalike"]["latin_twin"] = "@V"
        full = is_fullwidth(f) or opts.get("full_width")
        if full:
            tighten.apply(spec, fid)    # proportional Cyrillic, see tools/tighten.py
        path = ROOT / "tools/families" / f"{fid}.json"
        path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        print(fid, "->", new, "| adds", " ".join(chr(int(g["unicode"], 16)) for g in spec["glyphs"].values()), "| was full-width" if full else "")


if __name__ == "__main__":
    main(sys.argv[1:])
