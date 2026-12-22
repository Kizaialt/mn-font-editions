# FONTLOG for MeloType MN

MeloType MN is a modified version of **MeloType** v0.101 (https://github.com/ProjectMeloDRAMa/MeloType), released under the CC0 1.0 public domain dedication (see LICENSE-CC0.txt). It is renamed so that it never clashes with the original.

CC0 1.0 (public domain dedication): no conditions.

## Changelog

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `MeloTypeMN-Regular.ttf` (from `MeloType-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 140.0, centre y=350.0, x 123..513 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 102.0, centre y=255.0, x 113..423 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 130, x=278, down to y=-180; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 85.8 (= 0.78 x crossbar 110), angle 20 deg, x 145..461 (62% of the crossbar), centre lines cross the stem axis at y=176.3 and y=384.5; white gaps baseline/between/crossbar = (73.1, 116.9, 102.3) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/melotype.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `MeloTypeMN-Regular.ttf` - static font

## Acknowledgements

Original design: the MeloType Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
