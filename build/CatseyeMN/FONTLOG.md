# FONTLOG for Catseye MN

Catseye MN is a modified version of **CatseyeClearCode** v1.000 (https://github.com/Servail/fonts), released under the MIT License (see LICENSE-MIT.txt). It is renamed so that it never clashes with the original.

MIT License: free to use, change and share; keep the copyright line.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added – — “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `CatseyeMN-Regular.ttf` (from `CatseyeClearCode.ttf`)

- U+04E8 Ө `uni04E8`: set on the font's pixel grid (125 units), 7 rows from y=875; kerning from `afii10032`; mark anchors from `afii10032`.
- U+04E9 ө `uni04E9`: set on the font's pixel grid (125 units), 5 rows from y=625; kerning from `afii10080`; mark anchors from `afii10080`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'Y' (offset 0,-250); kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: set on the font's pixel grid (125 units), 7 rows from y=875; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/catseye.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `CatseyeMN-Regular.ttf` - static font

## Acknowledgements

Original design: the CatseyeClearCode Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
