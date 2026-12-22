# FONTLOG for Rubik Mono One MN

Rubik Mono One MN is a modified version of **Rubik Mono One** v1.000 (https://fonts.google.com/specimen/Rubik+Mono+One), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Rubik Mono One MN' so it never clashes with the original.

## Changelog

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `RubikMonoOneMN-Regular.ttf` (from `RubikMonoOne-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'afii10032' + bar from afii10031 crossbar: thickness 150.0, centre y=350.0, x 188..662 (default); kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: 'afii10080' + bar from afii10079 crossbar: thickness 150.0, centre y=350.0, x 188..662 (default); kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'Y' (offset 0,0); kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 124.7 (= 0.58 x crossbar 215), angle 15 deg, x 194..656 (62% of the crossbar), centre lines cross the stem axis at y=152.1 and y=322.5; white gaps baseline/between/crossbar = (25.8, 41.3, 36.1) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/rubikmonoone.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `RubikMonoOneMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Rubik Mono One Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
