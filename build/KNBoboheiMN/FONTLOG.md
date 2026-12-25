# FONTLOG for KN Bobohei MN

KN Bobohei MN is a modified version of **KN Bobohei** v1.071 (https://github.com/maoken-fonts/KNBobohei), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'KN Bobohei MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KNBoboheiMN-Regular.ttf` (from `KNBobohei-Bold.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 166.6, centre y=364.5, x 120..598 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 137.3, centre y=234.0, x 105..491 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 162, x=337, down to y=-262; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 124.1 (= 0.78 x crossbar 159), angle 20 deg, x 169..646 (62% of the crossbar), centre lines cross the stem axis at y=155.6 and y=376.8; white gaps baseline/between/crossbar = (55.7, 89.1, 77.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/knbobohei.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KNBoboheiMN-Regular.ttf` - static font

## Acknowledgements

Original design: the KN Bobohei Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
