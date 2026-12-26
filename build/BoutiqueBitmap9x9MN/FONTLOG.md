# FONTLOG for Boutique Bitmap 9x9 MN

Boutique Bitmap 9x9 MN is a modified version of **BoutiqueBitmap9x9 1.5** v1.500 (https://github.com/scott0107000/BoutiqueBitmap9x9), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Boutique Bitmap 9x9 MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Bold: `BoutiqueBitmap9x9_Bold_1.5.ttf`
The Chinese, Japanese and Korean characters are left out of these styles (they are in the Regular); the files would be several megabytes each.
Signs added where the original has none: – (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Added –, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.2 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original sets every Cyrillic letter one em wide, so Mongolian words fell apart. The Cyrillic letters now have proportional widths, with the side gaps of the font's own Latin. Their outlines are unchanged, only moved; all other characters are untouched.


#### `BoutiqueBitmap9x9MN-Regular.ttf` (from `BoutiqueBitmap9x9_1.5.ttf`)

- U+04E8 Ө `uni04E8`: set on the font's pixel grid (100 units), 8 rows from y=700; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: set on the font's pixel grid (100 units), 6 rows from y=500; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: set on the font's pixel grid (100 units), 8 rows from y=700; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: set on the font's pixel grid (100 units), 8 rows from y=500; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: set on the font's pixel grid (100 units), 7 rows from y=600; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/boutique9.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BoutiqueBitmap9x9MN-Regular.ttf` - static font

## Acknowledgements

Original design: the BoutiqueBitmap9x9 1.5 Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
