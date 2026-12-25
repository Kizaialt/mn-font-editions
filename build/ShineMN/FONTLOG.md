# FONTLOG for Shine MN

Shine MN is a modified version of **Neocyr** v1.000 (https://fontlibrary.org/en/font/neocyr), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Neocyr': released as 'Shine MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № — “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ShineMN-Regular.ttf` (from `Neocyr.ttf`)

Contour direction: the original's outlines of `H`, `O`, `T`, `Y`, `en`, `o`, `p` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'O' merged with a bar (union): thickness 70, centre y=750, x 10..1087; kerning from `O`; mark anchors from `O`.
- U+04E9 ө `uni04E9`: 'o' merged with a bar (union): thickness 70, centre y=500, x 11..889; kerning from `o`; mark anchors from `o`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `U.1`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from p: width 190, x=401, down to y=-435; kerning from `y`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 76.4 (= 0.78 x crossbar 98), angle 20 deg, x 200..850 (62% of the crossbar), centre lines cross the stem axis at y=409.7 and y=892.0; white gaps baseline/between/crossbar = (250.6, 401.0, 350.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/neocyr.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ShineMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Neocyr Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
