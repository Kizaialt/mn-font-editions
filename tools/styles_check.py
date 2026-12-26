"""Family checks, sheets and shipping for styles_real.py."""
import json, os, pathlib, re, shutil
import pathops, uharfbuzz as hb
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
import styles_real as sr
from look import measure

RU = [chr(c) for c in range(0x410, 0x450)] + list("Ёё")
ADDED = "ӨөҮү₮№«»"


def holes(gs, g):
    p = pathops.Path()
    gs[g].draw(p.getPen(glyphSet=gs))
    p.simplify(fix_winding=True, keep_starting_points=False)
    a = [c.area if hasattr(c, "area") else 0 for c in p.contours]
    s = [c.clockwise for c in p.contours]
    big = max(range(len(a)), key=lambda i: abs(a[i])) if a else None
    return sum(1 for i, x in enumerate(s) if x != s[big]) if a else 0


def recs(gs, g):
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    p = DecomposingRecordingPen(gs)
    gs[g].draw(p)
    return p.value


def area(gs, g):
    p = pathops.Path()
    gs[g].draw(p.getPen(glyphSet=gs))
    p.simplify(fix_winding=True)
    return abs(p.area)


def odd(rg, rc, gs, cm, tol=.22):
    """letters whose blackness does not follow the rest of the style (the maker forgot to make them bold …)"""
    import statistics
    r = {}
    for c in RU + list("0123456789ABEHKMOPQRSTYabeghkmnoprstyz"):
        if ord(c) in cm and ord(c) in rc:
            a = area(rg, rc[ord(c)])
            if a:
                r[c] = area(gs, cm[ord(c)]) / a
    m = statistics.median(r.values())
    return "".join(c for c, v in r.items() if abs(v / m - 1) > tol)


def files(fid):
    """[(style, path)] Regular first"""
    cfg = sr.family(fid)
    out = [("Regular", sr.ROOT / cfg["out_dir"] / f"{sr.ps(cfg, 'Regular')}.ttf")]
    for code, (style, w, it) in sr.styles(fid).items():
        out.append((style, sr.S38 / "work" / fid / code / "out" / f"{sr.ps(cfg, style)}.ttf"))
    return cfg, out


def family(ids):
    for fid in ids:
        cfg, fs = files(fid)
        R = TTFont(fs[0][1])
        rc, rg, mr = R.getBestCmap(), R.getGlyphSet(), measure(R)
        want = {c for c in rc if 0x20 < c < 0x530 and c not in (0xA0, 0xAD) or c in (0x20AE, 0x2116, 0x20AC, 0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x201E, 0x2026)}
        lh = lambda f: tuple(round(x / f["head"].unitsPerEm, 3) for x in (f["hhea"].ascent, f["hhea"].descent, f["hhea"].lineGap, f["OS/2"].sTypoAscender, f["OS/2"].sTypoDescender, f["OS/2"].sTypoLineGap, f["OS/2"].usWinAscent, f["OS/2"].usWinDescent))
        warn, line, seen = [], [], {("Regular", R["name"].getDebugName(1))} if fs[1][0] != "Regular" and not sr.settings(fid).get("static") else set()
        for style, p in fs[1:]:
            if not p.exists():
                warn.append(f"{style}: not built"); continue
            f = TTFont(p)
            cm, gs, nm, m = f.getBestCmap(), f.getGlyphSet(), f["name"], measure(f)
            ok = json.loads((p.parent.parent / "ok.json").read_text(encoding="utf-8"))
            if ok["fail"]: warn.append(f"{style}: {len(ok['fail'])} verify failures")
            ribbi = style in ("Regular", "Bold", "Italic", "Bold Italic")
            n1, n2, n16, n17 = (nm.getDebugName(i) for i in (1, 2, 16, 17))
            fam = cfg["new_family_name"]
            if (n1, n2, n16, n17) != ((fam, style, None, None) if ribbi else (sr.linked(fam, re.sub(' ?Italic$', '', style)), "Italic" if "Italic" in style else "Regular", fam, style)) or (n2, n1) in seen:
                warn.append(f"{style}: names {n1}|{n2}|{n16}|{n17}")
            seen.add((n2, n1))
            if lh(f) != lh(R): warn.append(f"{style}: line height {lh(f)} / {lh(R)}")
            if f["OS/2"].fsType: warn.append(f"{style}: fsType")
            bp = {c for c in want if c in cm}
            miss = "".join(chr(c) for c in sorted(want - bp))
            empty = "".join(chr(c) for c in sorted(bp) if not recs(gs, cm[c]) and recs(rg, rc[c]))
            if miss: warn.append(f"{style}: missing {len(miss)} {miss[:24]}")
            if empty: warn.append(f"{style}: empty {empty[:24]}")
            rm = "".join(c for c in RU + list(ADDED) if ord(c) not in cm or not recs(gs, cm[ord(c)]))
            if rm: warn.append(f"{style}: NO {rm}")
            for a, b in ("ӨО", "өо", "ҮУ", "үу", "үv", "ҮV"):
                if ord(a) in cm and ord(b) in cm and recs(gs, cm[ord(a)]) == recs(gs, cm[ord(b)]): warn.append(f"{style}: {a}={b}")
            h = [(c, holes(rg, rc[ord(c)]), holes(gs, cm[ord(c)])) for c in "оөеавябдф80ВӨ" if ord(c) in cm and ord(c) in rc]
            hd = " ".join(f"{c}{a}>{b}" for c, a, b in h if a != b)
            if hd: warn.append(f"{style}: holes {hd}")
            fo = hb.Font(hb.Face(hb.Blob(p.read_bytes()))); bf = hb.Buffer(); bf.add_str("Өглөөний хүүхэд №5 «Үүл» ₮8"); bf.guess_segment_properties(); hb.shape(fo, bf)
            if any(g.codepoint == 0 for g in bf.glyph_infos): warn.append(f"{style}: HarfBuzz .notdef")
            try: ImageFont.truetype(str(p), 40).getmask("Өө")
            except Exception as e: warn.append(f"{style}: FreeType {e!r}"[:90])
            hi, lo = f["OS/2"].usWinAscent, -f["OS/2"].usWinDescent
            tall = ""
            for c in RU + list(ADDED):
                if ord(c) in cm:
                    b = BoundsPen(gs); gs[cm[ord(c)]].draw(b)
                    if b.bounds and (b.bounds[3] > hi + 2 or b.bounds[1] < lo - 2): tall += c
            if tall:
                rt = "".join(c for c in tall if ord(c) in rc and (lambda q: (rg[rc[ord(c)]].draw(q), q.bounds and (q.bounds[3] > R["OS/2"].usWinAscent + 2 or q.bounds[1] < -R["OS/2"].usWinDescent - 2))[1])(BoundsPen(rg)))
                if set(tall) - set(rt): warn.append(f"{style}: over the line height {tall}")
            o = odd(rg, rc, gs, cm)
            if o: warn.append(f"{style}: blackness differs {o}")
            r = m.get("н", (0, 0))[0] / mr["н"][0] if mr.get("н") and mr["н"][0] else 0
            sl = m.get("Н", (0, 0))[1]
            line.append(f"{style.replace(' ', '')} x{r:.2f}" + (f" sl{sl:.2f}" if "Italic" in style else ""))
            if style in ("Bold", "Bold Italic") and r < 1.25: warn.append(f"{style}: stem only x{r:.2f}")
            if "Italic" in style and sl < 0.05: warn.append(f"{style}: slant {sl:.2f}")
        print(f"{fid} | {cfg['new_family_name']} | {'; '.join(line)}" + "".join("\n   ! " + w for w in warn), flush=True)


T1, T2 = "Өглөөний хүүхэд №5 «Үүл» Ёж Щука ₮8", "ОӨоө YҮУ vүу Т₮ №«н»"


def sheet(args):
    """out.png id ...   (all styles below each other)"""
    out, ids = args[0], args[1:]
    lab = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 12)
    rows = [(fid if s == "Regular" else "", s, p) for fid in ids for s, p in files(fid)[1] if p.exists()]
    H = 62
    im = Image.new("L", (1560, H * len(rows) + 6), 255)
    d = ImageDraw.Draw(im)

    def put(p, text, x, y, w, size):
        fo = ImageFont.truetype(str(p), size)
        b = fo.getbbox(text)
        k = min(1, w / max(1, b[2] - b[0]), (H - 4) / max(1, b[3] - b[1]))
        if k < 1:
            fo = ImageFont.truetype(str(p), int(size * k)); b = fo.getbbox(text)
        d.text((x - b[0], y + (H - (b[3] - b[1])) / 2 - b[1]), text, font=fo, fill=0)
    for i, (fid, s, p) in enumerate(rows):
        y = i * H + 3
        if fid: d.line((0, y - 2, 1560, y - 2), fill=120)
        d.text((4, y + 8), fid, font=lab, fill=0)
        d.text((4, y + 28), s, font=lab, fill=90)
        try:
            put(p, T1, 105, y, 815, 46); put(p, T2, 945, y, 605, 60)
        except Exception as e:
            d.text((110, y), repr(e)[:80], font=lab, fill=0)
    im.save(out)
    print(out, len(rows), "rows", im.size)


def zoom(args):
    """out.png [text=…] id:code,code ...   the added letters, big"""
    out, args = args[0], args[1:]
    text = "OӨоө YҮуү Т₮ №«»"
    if args[0].startswith("text="):
        text, args = args[0][5:], args[1:]
    lab = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 13)
    rows = []
    for a in args:
        fid, _, codes = a.partition(":")
        st = {v[0]: k for k, v in sr.styles(fid).items()}
        rows += [(f"{fid} {s}", p) for s, p in files(fid)[1] if p.exists() and (not codes or st.get(s, "R") in codes.split(","))]
    H = 170
    im = Image.new("L", (1560, H * len(rows)), 255)
    d = ImageDraw.Draw(im)
    for i, (s, p) in enumerate(rows):
        fo = ImageFont.truetype(str(p), 150); b = fo.getbbox(text)
        k = min(1, 1540 / (b[2] - b[0]), (H - 24) / (b[3] - b[1]))
        fo = ImageFont.truetype(str(p), int(150 * k)); b = fo.getbbox(text)
        d.text((8 - b[0], i * H + 20 - b[1]), text, font=fo, fill=0)
        d.text((4, i * H + 1), s, font=lab, fill=90)
        d.line((0, i * H, 1560, i * H), fill=170)
    im.save(out); print(out, im.size)


def alphabet(args):
    """prefix id ...   every Russian letter and digit of every style, 46 rows a picture"""
    out, ids = args[0], args[1:]
    lab = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 10)
    A = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя0123456789"
    rows = [(fid, s, p) for fid in ids for s, p in files(fid)[1][1:] if p.exists()]
    H = 36
    for n in range(0, len(rows), 46):
        part = rows[n:n + 46]
        im = Image.new("L", (1560, H * len(part)), 255)
        d = ImageDraw.Draw(im)
        for i, (fid, s, p) in enumerate(part):
            fo = ImageFont.truetype(str(p), 100)
            fo = ImageFont.truetype(str(p), max(8, int(100 * min(1468 / fo.getlength(A), .30))))
            d.text((90, i * H + 29), A, font=fo, fill=0, anchor="ls")
            d.text((2, i * H + 4), fid[:15], font=lab, fill=0)
            d.text((2, i * H + 17), s, font=lab, fill=90)
        im.save(f"{out}{n // 46}.png")
    print(out, len(rows), "rows")


def spacing(ids):
    """letters whose white at the sides does not follow the rest of the style (against the Regular)"""
    import statistics
    def white(f, c):
        cm, gs = f.getBestCmap(), f.getGlyphSet()
        if ord(c) not in cm: return None
        b = BoundsPen(gs); g = gs[cm[ord(c)]]; g.draw(b)
        return (g.width - (b.bounds[2] - b.bounds[0])) / f["head"].unitsPerEm if b.bounds else None
    for fid in ids:
        cfg, fs = files(fid)
        R = TTFont(fs[0][1])
        for s, p in fs[1:]:
            if not p.exists(): continue
            f, bad = TTFont(p), []
            for group in ("АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯӨҮ", "авгежзийклмнопстхцчшщъыьэюяөабдруфү", "0123456789"):
                d = {c: (white(R, c), white(f, c)) for c in group}
                d = {c: b - a for c, (a, b) in d.items() if a is not None and b is not None}
                m = statistics.median(d.values())
                bad += [f"{c}{(v - m) * 1000:+.0f}" for c, v in d.items() if abs(v - m) > .055]
            if bad: print(fid, s, " ".join(bad)[:260])


def ship(ids):
    """copies finished families into build/ (static/ for variable editions), adds their entry to FONTLOG.md and the id to ready-R.txt"""
    ready = pathlib.Path("D:/Claude/font-packs/team/styles/ready-R.txt")
    done = ready.read_text(encoding="utf-8").split() if ready.exists() else []
    total = 0
    for fid in ids:
        cfg, fs = files(fid)
        st, home = sr.settings(fid), sr.ROOT / cfg["out_dir"]
        fs = fs[1:]
        ok = [json.loads((p.parent.parent / "ok.json").read_text(encoding="utf-8")) for s, p in fs]
        if not fs or any(o["fail"] for o in ok) or not all(p.exists() for s, p in fs):
            print(fid, "NOT SHIPPED: not finished"); continue
        dest = home / "static" if st.get("static") else home
        dest.mkdir(exist_ok=True)
        for s, p in fs:
            q = dest / p.name
            assert q.name != f"{sr.ps(cfg, 'Regular')}.ttf" or st.get("static"), q
            shutil.copyfile(p, str(q) + ".new")
            os.replace(str(q) + ".new", q)
            total += q.stat().st_size
        log = home / "FONTLOG.md"
        s = log.read_text(encoding="utf-8")
        if "tools/styles_real.py" not in s:
            t = [f"### {sr.DATE} - further styles - Font Shuugch project", ""]
            if st.get("statics"):
                t.append("Added static files of the named weights of the variable font, for programs that do not read variable fonts: " + ", ".join(s for s, p in fs) + " (tools/styles_real.py).")
            else:
                src = {c: v for c, v in sr.SPEC[fid].items() if c in sr.styles(fid)}
                t.append("Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):")
                t += [f"- {sr.styles(fid)[c][0]}: `{os.path.basename(v.split(':')[-1])}`" for c, v in src.items()]
                if any(o["cut"] for o in ok):
                    t.append("The Chinese, Japanese and Korean characters are left out of these styles (they are in the Regular); the files would be several megabytes each.")
                n = "".join(dict.fromkeys("".join(o["signs"] for o in ok)))
                if n:
                    t.append(f"Signs added where the original has none: {' '.join(n)} (tools/signs.py).")
                t.append("Line height is that of the Regular in every style. The embedding flag is 0.")
            if st.get("note"):
                t.append(st["note"])
            if st.get("drop"):
                t.append("Left out: " + "; ".join(sorted({f"{sr.NAMES.get(int(c.rstrip('i')), c)}{' Italic' if c.endswith('i') else ''} of the original ({w})" for c, w in st["drop"].items()})) + ".")
            t += ["The Regular file is unchanged.", ""]
            mark = "## Changelog\n\n"
            s = s.replace(mark, mark + "\n".join(t) + "\n", 1) if mark in s else s.rstrip() + "\n\n" + "\n".join(t)
            log.write_text(s, encoding="utf-8", newline="\n")
        if fid not in done:
            done.append(fid)
        print(fid, len(fs), "files", sum(o["size"] for o in ok) // 1024, "K")
    ready.write_text("\n".join(done) + "\n", encoding="utf-8", newline="\n")
    print("total", total // 1024, "K")
