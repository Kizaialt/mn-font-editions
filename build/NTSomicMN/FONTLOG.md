# FONTLOG for NT Somic MN

NT Somic MN is a modified version of **NT Somic** v0.007 (https://github.com/nnttttyyppee/NT-Somic), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'NT Somic MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Medium: `NTSomic-Medium.ttf`
- SemiBold: `NTSomic-Semibold.ttf`
- Bold: `NTSomic-Bold.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 4 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `NTSomicMN-Regular.ttf` (from `NTSomic-Regular.ttf`)

Contour direction: the original's outlines of `T`, `Y`, `uni0440`, `v` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 81, x=254, down to y=-200; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 63.2 (= 0.78 x crossbar 81), angle 20 deg, x 137..458 (62% of the crossbar), centre lines cross the stem axis at y=184.0 and y=398.2; white gaps baseline/between/crossbar = (91.9, 147.0, 128.6) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/ntsomic.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `NTSomicMN-Regular.ttf` - static font

## Acknowledgements

Original design: the NT Somic Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
