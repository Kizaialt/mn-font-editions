# FONTLOG for Khuren MN

Khuren MN is a modified version of **Crimson** v0.800 (https://fontlibrary.org/en/font/crimson), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Crimson': released as 'Khuren MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `Crimson-Italic.otf`
Signs added where the original has none: № (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
In the original italic Ё carries a caron; here it has the shape of the font's own Ë.
Left out: Bold Italic of the original (no Cyrillic in the original); Bold of the original (no Cyrillic in the original); SemiBold Italic of the original (no Cyrillic in the original); SemiBold of the original (no Cyrillic in the original).
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KhurenMN-Regular.ttf` (from `Crimson-Roman.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 47.0, centre y=328.5, x 99..649 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 32.0, centre y=216.0, x 84..425 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from afii10082: width 77, x=236, down to y=-226; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 27.3 (= 0.78 x crossbar 35), angle 20 deg, x 127..500 (62% of the crossbar), centre lines cross the stem axis at y=188.2 and y=391.3; white gaps baseline/between/crossbar = (108.8, 174.1, 152.3) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/crimson.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KhurenMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Crimson Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
