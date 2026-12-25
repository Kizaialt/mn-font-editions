# FONTLOG for Motoya Maru MN

Motoya Maru MN is a modified version of **MotoyaLMaru** v4.000 (https://packages.debian.org/sid/fonts-motoya-l-maruberi), released under the Apache License 2.0 (see LICENSE-Apache.txt). It is renamed so that it never clashes with the original.

Apache License 2.0: free to use, change and share; keep the notices.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added « » – —, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 4 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `MotoyaMaruMN-Regular.ttf` (from `MTLmr3m.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 95.0, centre y=389.0, x 90..683 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 80.0, centre y=271.5, x 87..503 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 97, x=256, down to y=-123; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 69.4 (= 0.78 x crossbar 89), angle 20 deg, x 113..399 (62% of the crossbar), centre lines cross the stem axis at y=192.6 and y=438.4; white gaps baseline/between/crossbar = (107.5, 172.0, 150.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/motoyamaru.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `MotoyaMaruMN-Regular.ttf` - static font

## Acknowledgements

Original design: the MotoyaLMaru Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
