# FONTLOG for Shivnee MN

Shivnee MN is a modified version of **Le Murmure** v1.002 (https://gitlab.com/velvetyne/murmure), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Murmure': released as 'Shivnee MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 4 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-10-13 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ShivneeMN-Regular.ttf` (from `le-murmure.ttf`)

- U+04E8 Ө `uni04E8`: 'uni041E' merged with a bar (union): thickness 20, centre y=365, x 31..253; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' merged with a bar (union): thickness 20, centre y=300, x 36..238; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: 'v' merged with a straight stem (union) from uni0440: width 70, x=121, down to y=-130; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 50.7 (= 0.78 x crossbar 65), angle 20 deg, x 51..200 (62% of the crossbar), centre lines cross the stem axis at y=179.8 and y=434.9; white gaps baseline/between/crossbar = (125.7, 201.1, 175.9) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/lemurmure.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ShivneeMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Le Murmure Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
