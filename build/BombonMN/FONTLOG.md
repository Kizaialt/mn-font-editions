# FONTLOG for Bombon MN

Bombon MN is a modified version of **APL386 Unicode** v2.001 (https://github.com/abrudz/APL386), released under the The Unlicense, a public domain dedication (see LICENSE-Unlicense.txt). It is renamed so that it never clashes with the original.

Unlicense: public domain, no conditions.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `BombonMN-Regular.ttf` (from `APL386.ttf`)

Contour direction: the original's outlines of `T`, `Y`, `afii10031`, `afii10032`, `afii10079`, `afii10080`, `v` run counter-clockwise (PostScript order); the new glyphs are built in TrueType order (clockwise outer contours), the original glyphs are left as they are.

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 87.0, centre y=337.0, x 81..516 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 88.0, centre y=236.5, x 118..481 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 67.9 (= 0.78 x crossbar 87), angle 20 deg, x 155..446 (62% of the crossbar), centre lines cross the stem axis at y=168.5 and y=375.8; white gaps baseline/between/crossbar = (84.4, 135.1, 118.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/apl386.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BombonMN-Regular.ttf` - static font

## Acknowledgements

Original design: the APL386 Unicode Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
