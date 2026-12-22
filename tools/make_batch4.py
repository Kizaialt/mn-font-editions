"""Batch 4 (2026-12-22): set up sources/ and tools/families/*.json for the 30 avant-garde candidates in
D:/Claude/font-packs/sweep2/TOP30.md. Uses jura.json's glyph specs as the template; OTF (CFF) sources are
converted to TrueType (quadratic) first, because the pipeline edits glyf/gvar fonts.

    python -P tools/make_batch4.py
"""
import copy, json, os, pathlib, shutil, sys, site
sys.path.append(site.getusersitepackages())
from fontTools.ttLib import TTFont
from mnfont.positions import keep
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen

ROOT = pathlib.Path(__file__).resolve().parent.parent
CAND = json.load(open("D:/Claude/font-packs/sweep2/mn-candidates/verify.json", encoding="utf-8"))
TEMPLATE = json.load(open(ROOT / "tools/families/jura.json", encoding="utf-8"))
GG_LICENSE = pathlib.Path("C:/Users/kizai/AppData/Local/Temp/claude/s/626589605392/scratchpad/ggdl/cc0/LICENSE")

# family -> (new name, reserved font name or None, upstream)
FAMS = {
    "Stalinist One": ("Khuree One MN", "Stalinist", "https://fonts.google.com/specimen/Stalinist+One"),
    "Rampart One": ("Rampart One MN", None, "https://fonts.google.com/specimen/Rampart+One"),
    "Train One": ("Train One MN", None, "https://fonts.google.com/specimen/Train+One"),
    "Reggae One": ("Reggae One MN", None, "https://fonts.google.com/specimen/Reggae+One"),
    "Ruslan Display": ("Bogd Display MN", "Ruslan", "https://fonts.google.com/specimen/Ruslan+Display"),
    "Rubik Mono One": ("Rubik Mono One MN", None, "https://fonts.google.com/specimen/Rubik+Mono+One"),
    "Seymour One": ("Seymour One MN", None, "https://fonts.google.com/specimen/Seymour+One"),
    "Days One": ("Udur One MN", "Days One", "https://fonts.google.com/specimen/Days+One"),
    "Pixelify Sans": ("Pixelify Sans MN", None, "https://fonts.google.com/specimen/Pixelify+Sans"),
    "DotGothic16": ("DotGothic16 MN", None, "https://fonts.google.com/specimen/DotGothic16"),
    "Poiret One": ("Poiret One MN", None, "https://fonts.google.com/specimen/Poiret+One"),
    "Stick": ("Stick MN", None, "https://fonts.google.com/specimen/Stick"),
    "Hachi Maru Pop": ("Hachi Maru Pop MN", None, "https://fonts.google.com/specimen/Hachi+Maru+Pop"),
    "Yuji Boku": ("Yuji Boku MN", None, "https://fonts.google.com/specimen/Yuji+Boku"),
    "Comforter Brush": ("Comforter Brush MN", None, "https://fonts.google.com/specimen/Comforter+Brush"),
    "Marck Script": ("Bichig Script MN", "Marck Script", "https://fonts.google.com/specimen/Marck+Script"),
    "Pattaya": ("Pattaya MN", None, "https://fonts.google.com/specimen/Pattaya"),
    "Underdog": ("Dogshin MN", "Underdog", "https://fonts.google.com/specimen/Underdog"),
    "Amatic SC": ("Amatic SC MN", None, "https://fonts.google.com/specimen/Amatic+SC"),
    "Kelly Slab": ("Kherlen Slab MN", "Kelly", "https://fonts.google.com/specimen/Kelly+Slab"),
    "Bellota": ("Bellota MN", None, "https://fonts.google.com/specimen/Bellota"),
    "Kaisei Decol": ("Kaisei Decol MN", None, "https://fonts.google.com/specimen/Kaisei+Decol"),
    "Alumni Sans Collegiate One": ("Alumni Sans Collegiate One MN", None, "https://fonts.google.com/specimen/Alumni+Sans+Collegiate+One"),
    "Semyon Soviet": ("Ulaan One MN", "Semyon Soviet", "https://fontlibrary.org/en/font/semyon-soviet"),
    "Some Time Later": ("Khojim MN", "SOME TIME LATER", "https://fontlibrary.org/en/font/some-time-later"),
    "Through The Black": ("Kharankhui MN", "Through The Black", "https://fontlibrary.org/en/font/through-the-black"),
    "Ouroboros": ("Mogoi MN", "Ouroboros", "https://gitlab.com/velvetyne/ouroboros"),
    "Le Murmure": ("Shivnee MN", "Murmure", "https://gitlab.com/velvetyne/murmure"),
    "Sinistre": ("Sinistre MN", None, "https://collletttivo.it/typefaces/sinistre"),
    "AVA": ("AVA MN", None, "https://github.com/ggbotnet/fonts-cc0"),
}


def otf_to_ttf(src, dst):
    f = TTFont(str(src))
    if "glyf" in f:
        keep(f)
        f.save(str(dst)); return
    gs = f.getGlyphSet()
    glyf = {}
    for name in f.getGlyphOrder():
        pen = TTGlyphPen(gs)
        gs[name].draw(Cu2QuPen(pen, max_err=1.0, reverse_direction=True))
        glyf[name] = pen.glyph()
    from fontTools.ttLib import newTable
    upm = f["head"].unitsPerEm
    for t in ("CFF ", "VORG"):
        if t in f: del f[t]
    f["glyf"] = newTable("glyf"); f["glyf"].glyphOrder = f.getGlyphOrder(); f["glyf"].glyphs = glyf
    f["loca"] = newTable("loca")
    maxp = f["maxp"]; maxp.tableVersion = 0x00010000
    for a in ("maxZones", "maxTwilightPoints", "maxStorage", "maxFunctionDefs", "maxInstructionDefs", "maxStackElements", "maxSizeOfInstructions", "maxComponentElements"):
        setattr(maxp, a, 1 if a == "maxZones" else 0)
    f["head"].glyphDataFormat = 0
    f["post"].formatType = 2.0; f["post"].extraNames = []; f["post"].mapping = {}   # keep glyph names (CFF fonts come with post format 3)
    f.sfntVersion = "\x00\x01\x00\x00"
    f.save(str(dst))
    TTFont(str(dst))["glyf"]  # re-open to be sure it parses


def main():
    made = []
    for fam, (new, rfn, upstream) in FAMS.items():
        c = CAND[fam]
        fid = new.replace(" MN", "").replace(" ", "").lower() + "_mn4"
        fid = fam.replace(" ", "").lower()
        sdir = ROOT / "sources" / fid; sdir.mkdir(parents=True, exist_ok=True)
        src = pathlib.Path(c["file"])
        out_name = new.replace(" ", "") + "-Regular.ttf"
        dst_src = sdir / (src.stem + ".ttf")
        otf_to_ttf(src, dst_src) if src.suffix.lower() == ".otf" else shutil.copy2(src, dst_src)
        lic = None
        for cand in [src.parent / "OFL.txt", *src.parent.glob("*OFL*.txt"), *src.parent.glob("*icen*")]:
            if cand.exists() and cand.is_file():
                lic = cand; break
        if fam == "AVA":
            lic = GG_LICENSE
        if lic:
            shutil.copy2(lic, sdir / ("OFL.txt" if fam != "AVA" else "LICENSE-CC0.txt"))
        spec = copy.deepcopy(TEMPLATE)
        spec["_comment"] = "Batch 4 (2026-12-22): avant-garde fonts. Template = jura.json glyph specs; adjust per family after review."
        spec.update({"family_id": fid, "license": f"sources/{fid}/" + ("OFL.txt" if fam != "AVA" else "LICENSE-CC0.txt"),
                     "upstream": upstream, "out_dir": "build/" + new.replace(" ", ""), "family_name": fam, "new_family_name": new,
                     "statics": False, "fonts": [{"source": f"sources/{fid}/{dst_src.name}", "out_file": out_name}]})
        if rfn:
            spec["reserved_font_name"] = rfn
            spec["license_note"] = f"RESERVED FONT NAME '{rfn}': released as '{new}', with every name record except the copyright notice renamed (OFL requires the copyright line be kept)."
            spec["name_overrides"] = {"7": f"{new} is a modified version of {fam}; it is released under a different name because the original name is reserved."}
        else:
            spec["license_note"] = f"No Reserved Font Name; the edition is still named '{new}' so it never clashes with the original."
        if fam == "AVA":
            spec["license_note"] = "CC0 1.0 (public domain dedication): no conditions. Named 'AVA MN'."; spec["license_kind"] = "CC0"
        if c.get("tug"):
            spec["glyphs"].pop("uni20AE", None)
        if c.get("mn_have"):   # already has Ө ө: build only what is missing
            for u in ("04E8", "04E9"):
                if "0x" + u.lower().lstrip("0") in c["mn_have"] or "0x4e8" in c["mn_have"] and u == "04E8" or "0x4e9" in c["mn_have"] and u == "04E9":
                    spec["glyphs"].pop("uni" + u, None)
        path = ROOT / "tools/families" / f"{fid}.json"
        path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        made.append((fid, new, "lic:" + (lic.name if lic else "MISSING")))
    for m in made:
        print(*m)


if __name__ == "__main__":
    main()
