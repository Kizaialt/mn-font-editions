# FONTLOG for Splav MN

Splav MN is a modified version of **Splav** v0.300 (https://github.com/KidPudel/splav), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Splav MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Light: `Splav-Light.ttf`
- Light Italic: `Splav-LightItalic.ttf`
- Italic: `Splav-Italic.ttf`
- Bold: `Splav-Bold.ttf`
- Bold Italic: `Splav-BoldItalic.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `SplavMN-Regular.ttf` (from `Splav-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' merged with a bar (union): thickness 127, centre y=691, x 114..1409; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' merged with a bar (union): thickness 115, centre y=479, x 95..1021; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 232, x=554, down to y=-452; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 115.6 (= 0.78 x crossbar 148), angle 20 deg, x 278..1035 (62% of the crossbar), centre lines cross the stem axis at y=378.1 and y=788.9; white gaps baseline/between/crossbar = (179.9, 287.8, 251.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/splav.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `SplavMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Splav Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
