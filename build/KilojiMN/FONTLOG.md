# FONTLOG for Kiloji MN

Kiloji MN is a modified version of **kiloji** v3.800 (https://packages.debian.org/sid/fonts-kiloji), released under the BSD 3-Clause License (see LICENSE-BSD.txt). It is renamed so that it never clashes with the original.

BSD 3-Clause License: free to use, change and share; keep the copyright notice.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `KilojiMN-Regular.ttf` (from `kiloji_b.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 82.2, centre y=383.4, x 82..721 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 82.7, centre y=236.9, x 95..582 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 83, x=215, down to y=-131; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 64.6 (= 0.78 x crossbar 83), angle 20 deg, x 133..393 (62% of the crossbar), centre lines cross the stem axis at y=231.6 and y=476.2; white gaps baseline/between/crossbar = (109.9, 175.9, 153.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/kiloji.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KilojiMN-Regular.ttf` - static font

## Acknowledgements

Original design: the kiloji Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
