# FONTLOG for MaruMinya MN

MaruMinya MN is a modified version of **x12y12pxMaruMinya** v1.500 (https://github.com/hicchicc/x12y12pxMaruMinya), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'MaruMinya MN' so it never clashes with the original.

## Changelog

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `MaruMinyaMN-Regular.ttf` (from `x12y12pxMaruMinya.ttf`)

- U+04E8 Ө `uni04E8`: set on the font's pixel grid (100 units), 9 rows from y=1000; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: set on the font's pixel grid (100 units), 7 rows from y=800; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: set on the font's pixel grid (100 units), 9 rows from y=1000; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: set on the font's pixel grid (100 units), 9 rows from y=800; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: set on the font's pixel grid (100 units), 9 rows from y=1000; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/marumiya.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `MaruMinyaMN-Regular.ttf` - static font

## Acknowledgements

Original design: the x12y12pxMaruMinya Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
