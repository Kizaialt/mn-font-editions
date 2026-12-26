# FONTLOG for STYX Timeless Round Bold MN

STYX Timeless Round Bold MN is a modified version of **STYX Timeless Round Bold** v1.000 (https://github.com/styxpilled/STYXTimeless), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'STYX Timeless Round Bold MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `STYXTimelessRound-BoldItalic.ttf`
- Bold: `STYXTimelessRound-Black.ttf`
- Bold Italic: `STYXTimelessRound-BlackItalic.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular of this edition is the maker's Round Bold, the Italic his Round Bold Italic; Bold and Bold Italic are his Black and Black Italic. The maker's other weights are not part of this edition.
The Regular file is unchanged.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `STYXTimelessRoundBoldMN-Regular.ttf` (from `StyxRoundBold.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 152.0, centre y=347.0, x 127..694 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 105.0, centre y=230.5, x 113..477 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 151, x=264, down to y=-220; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 118.6 (= 0.78 x crossbar 152), angle 20 deg, x 109..453 (62% of the crossbar), centre lines cross the stem axis at y=168.3 and y=362.7; white gaps baseline/between/crossbar = (42.7, 68.3, 59.7) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/styxround.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `STYXTimelessRoundBoldMN-Regular.ttf` - static font

## Acknowledgements

Original design: the STYX Timeless Round Bold Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
