# FONTLOG for RocknRoll One MN

RocknRoll One MN is a modified version of **RocknRoll One** v1.100 (https://fonts.google.com/specimen/RocknRoll+One), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'RocknRoll One MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `RocknRollOneMN-Regular.ttf` (from `RocknRollOne-Regular.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 112.5, centre y=390.5, x 121..683 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 101.0, centre y=278.0, x 110..539 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 125, x=293, down to y=-212; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 75.4 (= 0.78 x crossbar 97), angle 20 deg, x 126..503 (62% of the crossbar), centre lines cross the stem axis at y=190.2 and y=421.9; white gaps baseline/between/crossbar = (94.6, 151.4, 132.5) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/rocknrollone.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `RocknRollOneMN-Regular.ttf` - static font

## Acknowledgements

Original design: the RocknRoll One Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
