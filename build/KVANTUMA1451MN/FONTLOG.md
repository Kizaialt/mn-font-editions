# FONTLOG for KVANTUMA1451 MN

KVANTUMA1451 MN is a modified version of **KVANTUMA1451** v1.000 (https://github.com/Xast-Games/kvantuma1451), released under the CC0 1.0 public domain dedication (see LICENSE-CC0.txt). It is renamed so that it never clashes with the original.

CC0 1.0: public domain, no conditions.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added № « » – — “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KVANTUMA1451MN-Regular.ttf` (from `KVANTUMA1451.ttf`)

Contour direction: the original's outlines of `T`, `Y`, `uni041D`, `uni041E`, `uni043E`, `uni0440`, `v` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 100.0, centre y=400.0, x 110..610 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 100.0, centre y=260.0, x 90..466 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 100, x=263, down to y=-240; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 78.0 (= 0.78 x crossbar 100), angle 20 deg, x 130..490 (62% of the crossbar), centre lines cross the stem axis at y=207.7 and y=452.0; white gaps baseline/between/crossbar = (100.8, 161.2, 141.1) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/kvantuma.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KVANTUMA1451MN-Regular.ttf` - static font

## Acknowledgements

Original design: the KVANTUMA1451 Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
