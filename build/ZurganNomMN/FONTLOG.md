# FONTLOG for Zurgan Nom MN

Zurgan Nom MN is a modified version of **Y.F.M** v2.200 (https://github.com/naymert/Y.F.M-Ukrainian-font-for-manga), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Zurgan Nom MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № – “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original is Ukrainian only: Ё Ъ Ы Э are put together from its own Е, Ї, Ь, Т, І and Є. Its Y and У look the same, so Ү has a straight stem. No letter was altered.


#### `ZurganNomMN-Regular.ttf` (from `YFM.ttf`)

Contour direction: the original's outlines of `T`, `uni041D`, `uni041E`, `uni0423`, `uni043D`, `uni043E` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 78.8, centre y=344.9, x 65..533 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 78.8, centre y=344.9, x 65..533 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 2 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 69.6 (= 0.78 x crossbar 89), angle 20 deg, x 119..485 (62% of the crossbar), centre lines cross the stem axis at y=175.2 and y=366.6; white gaps baseline/between/crossbar = (73.3, 117.3, 102.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/yfm.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ZurganNomMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Y.F.M Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
