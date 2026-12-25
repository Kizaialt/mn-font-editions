# FONTLOG for Permanent Marker MN

Permanent Marker MN is a modified version of **Permanent Marker** v1.000 (https://github.com/maukur/PermanentMarkerCyrillic), released under the Apache License 2.0 (see LICENSE-Apache.txt). It is renamed so that it never clashes with the original.

Apache License 2.0: free to use, change and share; keep the notices.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `PermanentMarkerMN-Regular.ttf` (from `PermanentMarker-Regular.ttf`)

Italic: new outlines constructed upright and re-slanted by 17.2 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' merged with a bar (union): thickness 124, centre y=376, x 139..676; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' merged with a bar (union): thickness 124, centre y=376, x 139..676; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 2 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 120.9 (= 0.69 x crossbar 175), angle 20 deg, x -81..418 (62% of the crossbar), centre lines cross the stem axis at y=159.9 and y=329.8; white gaps baseline/between/crossbar = (25.7, 41.2, 36.0) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/permanentmarker.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `PermanentMarkerMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Permanent Marker Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
