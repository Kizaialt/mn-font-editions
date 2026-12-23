# FONTLOG for Injener MN

Injener MN is a modified version of **GOST 2.304-81 type A** v0.700 (https://github.com/Metrolog/Font.GOST2.304-81), released under the Apache License 2.0 (see LICENSE-Apache.txt). It is renamed so that it never clashes with the original.

Apache License 2.0.

## Changelog

### 2026-12-23 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `InjenerMN-Regular.ttf` (from `gost.ttf`)

Italic: new outlines constructed upright and re-slanted by 15.0 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 46.0, centre y=326.0, x 157..436 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 47.0, centre y=232.5, x 132..365 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 48, x=188, down to y=-186; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'uni0422' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 36.7 (= 0.78 x crossbar 47), angle 20 deg, x 108..311 (62% of the crossbar), centre lines cross the stem axis at y=169.8 and y=390.0; white gaps baseline/between/crossbar = (113.2, 181.2, 158.5) (default); no kerning.

## Method

tools/build_mn.py with tools/families/gost2304.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `InjenerMN-Regular.ttf` - static font

## Acknowledgements

Original design: the GOST 2.304-81 type A Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
