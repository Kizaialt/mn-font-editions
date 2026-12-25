# FONTLOG for ShanWeiZhouHei 16 MN

ShanWeiZhouHei 16 MN is a modified version of **ShanWeiZhouHei 16** v1.000 (https://github.com/yzdnn/ShanWeiZhouHei-16), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'ShanWeiZhouHei 16 MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `ShanWeiZhouHei16MN-Regular.ttf` (from `ShanWeiZhouHei-16.ttf`)

- U+04E8 Ө `uni04E8`: set on the font's pixel grid (64 units), 13 rows from y=816; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: set on the font's pixel grid (64 units), 9 rows from y=560; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: set on the font's pixel grid (64 units), 13 rows from y=816; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: set on the font's pixel grid (64 units), 10 rows from y=560; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: set on the font's pixel grid (64 units), 12 rows from y=816; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/shanwei16.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ShanWeiZhouHei16MN-Regular.ttf` - static font

## Acknowledgements

Original design: the ShanWeiZhouHei 16 Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
