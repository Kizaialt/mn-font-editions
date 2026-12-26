# FONTLOG for Shalymenov Block MN

Shalymenov Block MN is a modified version of **Shalymenov Block** v1.102 (https://github.com/alexander-shalymenov/shalymenov-block), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Shalymenov Block MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Light: `ShalymenovBlock-Light.ttf`
- Bold: `ShalymenovBlock-Bold.ttf`
- ExtraBold: `ShalymenovBlock-ExtraBold.ttf`
Signs added where the original has none: № (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ShalymenovBlockMN-Regular.ttf` (from `ShalymenovBlock-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 120.0, centre y=400.0, x 111..387 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 120.0, centre y=320.0, x 111..387 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'uni0059' (offset 0,0); kerning: Latin `uni0059`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `uni0059`.
- U+04AF ү `uni04AF`: composite of 'uni0059' (offset 0,-160); kerning from `uni0443`; mark anchors from `uni0076`.
- U+20AE ₮ `uni20AE`: 'uni0054' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 93.6 (= 0.78 x crossbar 120), angle 20 deg, x 117..331 (62% of the crossbar), centre lines cross the stem axis at y=189.5 and y=450.2; white gaps baseline/between/crossbar = (100.7, 161.1, 140.9) (default); kerning: `uni0054`'s values against digits and punctuation only (capped: uni0034).

## Method

tools/build_mn.py with tools/families/shalymenovblock.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ShalymenovBlockMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Shalymenov Block Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
