# FONTLOG for 512x16 Serif MN

512x16 Serif MN is a modified version of **512x16Serif** v1.000 (https://github.com/alexfru/512_8), released under the CC0 1.0 public domain dedication (see LICENSE-CC0.txt). It is renamed so that it never clashes with the original.

CC0 1.0 (public domain dedication): no conditions. The original is in the public domain too (The Unlicense).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `512x16SerifMN-Regular.ttf` (from `512x16Serif.ttf`)

- U+04E8 Ө `uni04E8`: set on the font's pixel grid (64 units), 12 rows from y=768; kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: set on the font's pixel grid (64 units), 8 rows from y=512; kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: set on the font's pixel grid (64 units), 10 rows from y=512; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: set on the font's pixel grid (64 units), 12 rows from y=768; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/px512x16serif.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `512x16SerifMN-Regular.ttf` - static font

## Acknowledgements

Original design: the 512x16Serif Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
