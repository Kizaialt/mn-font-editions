# FONTLOG for Eight Mile Sans MN

Eight Mile Sans MN is a modified version of **Eight Mile Sans** v1.000 (https://github.com/IbiliAze/eight-mile-sans), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Eight Mile Sans MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Thin: `EightMileSans-Thin.ttf`
- ExtraLight: `EightMileSans-ExtraLight.ttf`
- Light: `EightMileSans-Light.ttf`
- Medium: `EightMileSans-Medium.ttf`
- SemiBold: `EightMileSans-SemiBold.ttf`
- Bold: `EightMileSans-Bold.ttf`
- ExtraBold: `EightMileSans-ExtraBold.ttf`
- Black: `EightMileSans-Black.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `EightMileSansMN-Regular.ttf` (from `EightMileSans-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 86.0, centre y=347.0, x 104..704 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 82.0, centre y=252.5, x 92..510 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 89, x=272, down to y=-199; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 67.1 (= 0.78 x crossbar 86), angle 20 deg, x 145..495 (62% of the crossbar), centre lines cross the stem axis at y=183.9 and y=390.4; white gaps baseline/between/crossbar = (84.4, 135.1, 118.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/eightmile.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `EightMileSansMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Eight Mile Sans Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
