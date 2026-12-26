# FONTLOG for Selyodka MN

Selyodka MN is a modified version of **Selyodka** v2.200 (https://github.com/pelmeniboiler/selyodka), released under the CC0 1.0 public domain dedication (see LICENSE-CC0.txt). It is renamed so that it never clashes with the original.

CC0 1.0 (public domain dedication): no conditions.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Light: `Selyodka.ttf`
- Light Italic: `Selyodka-Italic.ttf`
- Italic: `Selyodka-BoldItalic.ttf`
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular of this edition is the maker's Bold: Italic is his Bold Italic, Light and Light Italic are his Regular and Italic.
The Regular file is unchanged.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `SelyodkaMN-Regular.ttf` (from `Selyodka-Bold.ttf`)

- U+04E8 Ө `uni04E8`: set on the font's pixel grid (50 units), 13 rows from y=650; kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: set on the font's pixel grid (50 units), 7 rows from y=350; kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: set on the font's pixel grid (50 units), 11 rows from y=350; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: set on the font's pixel grid (50 units), 13 rows from y=650; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/selyodka.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `SelyodkaMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Selyodka Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
