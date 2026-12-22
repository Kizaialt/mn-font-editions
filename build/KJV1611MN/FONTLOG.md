# FONTLOG for KJV1611 MN

KJV1611 MN is a modified version of **KJV1611** v3.500 (https://fontlibrary.org/en/font/kjv-1611), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'KJV1611 MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KJV1611MN-Regular.ttf` (from `KJV1611.ttf`)

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'uni041E'; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' merged with a bar (union): thickness 100, centre y=314, x 56..460; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: put together from 1 parts; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 88.1 (= 0.78 x crossbar 113), angle 20 deg, x 234..867 (62% of the crossbar), centre lines cross the stem axis at y=180.8 and y=373.0; white gaps baseline/between/crossbar = (61.5, 98.5, 86.2) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/kjv1611.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KJV1611MN-Regular.ttf` - static font

## Acknowledgements

Original design: the KJV1611 Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
