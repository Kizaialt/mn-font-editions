# FONTLOG for Roundo MN

Roundo MN is a modified version of **Roundo Cyr** v1.001 (https://github.com/alexburba/Roundo-Cyrillic), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Roundo MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `RoundoMN-Regular.ttf` (from `RoundoCyr-Regular.ttf`)

Contour direction: the original's outlines of `uni041E`, `uni043E` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 72.0, centre y=344.0, x 94..709 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 67.0, centre y=265.0, x 87..556 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 73, x=272, down to y=-158; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 56.2 (= 0.78 x crossbar 72), angle 20 deg, x 114..456 (62% of the crossbar), centre lines cross the stem axis at y=185.1 and y=393.7; white gaps baseline/between/crossbar = (93.0, 148.8, 130.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/roundo.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `RoundoMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Roundo Cyr Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
