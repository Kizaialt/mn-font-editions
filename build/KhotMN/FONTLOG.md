# FONTLOG for Khot MN

Khot MN is a modified version of **Leutkirch Sans** v1.000 (https://github.com/probonopd/font-leutkirch), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Leutkirch': released as 'Khot MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Light: `LeutkirchSans-Light.ttf`
- Bold: `LeutkirchSans-Bold.ttf`
- ExtraBold: `LeutkirchSans-ExtraBold.ttf`
- Black: `LeutkirchSans-Black.ttf`
Signs added where the original has none: № – — “ ” (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
Two letters are torn in the maker's source: а of the ExtraBold (here the font's own Latin a) and з of the Black (here its own З in the size of the small letters). Compiled from the maker's UFO sources, as the Regular.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Added № – — “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. Based on Seoul Namsan, the typeface of the city of Seoul. Compiled from the maker's UFO source.


#### `KhotMN-Regular.ttf` (from `font-leutkirch_LeutkirchSans-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 66.0, centre y=357.5, x 85..572 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 59.0, centre y=252.5, x 83..427 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 64, x=243, down to y=-160; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 53.8 (= 0.78 x crossbar 69), angle 20 deg, x 117..413 (62% of the crossbar), centre lines cross the stem axis at y=190.9 and y=412.1; white gaps baseline/between/crossbar = (102.5, 164.0, 143.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/leutkirch.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KhotMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Leutkirch Sans Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
