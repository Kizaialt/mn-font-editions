# FONTLOG for Boutique Bitmap 7x7 MN

Boutique Bitmap 7x7 MN is a modified version of **BoutiqueBitmap7x7** v1.499 (https://github.com/scott0107000/BoutiqueBitmap7x7), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Boutique Bitmap 7x7 MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Repaired № of the original (N and o ran into each other and touched the next digit): the character now shows a new glyph, the old one stays unused.
Added « », drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `BoutiqueBitmap7x7MN-Regular.ttf` (from `BoutiqueBitmap7x7.ttf`)

- U+04E8 Ө `uni04E8`: set on the font's pixel grid (256 units), 7 rows from y=1536; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: set on the font's pixel grid (256 units), 5 rows from y=1024; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: set on the font's pixel grid (256 units), 7 rows from y=1536; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: set on the font's pixel grid (256 units), 5 rows from y=1024; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: set on the font's pixel grid (256 units), 6 rows from y=1536; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/boutique7.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BoutiqueBitmap7x7MN-Regular.ttf` - static font

## Acknowledgements

Original design: the BoutiqueBitmap7x7 Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
