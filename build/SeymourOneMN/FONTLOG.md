# FONTLOG for Seymour One MN

Seymour One MN is a modified version of **Seymour One** v1.100 (https://fonts.google.com/specimen/Seymour+One), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Seymour One MN' so it never clashes with the original.

## Changelog

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `SeymourOneMN-Regular.ttf` (from `SeymourOne-Regular.ttf`)

Italic: new outlines constructed upright and re-slanted by 2.0 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 320.4, centre y=718.0, x 539..2031 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 244.1, centre y=516.5, x 399..1411 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 562, x=802, down to y=-353; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 224.2 (= 0.60 x crossbar 376), angle 20 deg, x 389..1510 (62% of the crossbar), centre lines cross the stem axis at y=346.0 and y=660.9; white gaps baseline/between/crossbar = (47.7, 76.3, 66.8) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/seymourone.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `SeymourOneMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Seymour One Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
