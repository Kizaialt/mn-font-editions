# FONTLOG for Tomyo MN

Tomyo MN is a modified version of **STIX Two Text** v2.130 (https://fonts.google.com/specimen/STIX+Two+Text), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'TM Math': released as 'Tomyo MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `stixtwotext-400i.ttf`
- Medium: `stixtwotext-500.ttf`
- Medium Italic: `stixtwotext-500i.ttf`
- SemiBold: `stixtwotext-600.ttf`
- SemiBold Italic: `stixtwotext-600i.ttf`
- Bold: `stixtwotext-700.ttf`
- Bold Italic: `stixtwotext-700i.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
Static instances of the two variable fonts on Google Fonts.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `TomyoMN-Regular.ttf` (from `STIXTwoText-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 39.0, centre y=328.5, x 103..634 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 36.0, centre y=237.5, x 81..434 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 83, x=241, down to y=-220; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 38.2 (= 0.78 x crossbar 49), angle 20 deg, x 124..479 (62% of the crossbar), centre lines cross the stem axis at y=184.3 and y=384.0; white gaps baseline/between/crossbar = (99.4, 159.1, 139.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/stixtwotext.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TomyoMN-Regular.ttf` - static font

## Acknowledgements

Original design: the STIX Two Text Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
