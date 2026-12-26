# FONTLOG for Royalty Mono MN

Royalty Mono MN is a modified version of **Royalty Mono** v1.000 (https://spicygame.itch.io/fonts), released under the CC0 1.0 public domain dedication (see LICENSE-CC0.txt). It is renamed so that it never clashes with the original.

CC0 1.0: public domain, no conditions.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 4 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-26 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original squeezes № into five dots, where it cannot be read; it is redrawn on two cells.


#### `RoyaltyMonoMN-Regular.ttf` (from `RoyaltyMono.ttf`)

- U+04AE Ү `uni04AE`: set on the font's pixel grid (146.28571428571428 units), 6 rows from y=877.7142857142857; kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: set on the font's pixel grid (146.28571428571428 units), 7 rows from y=731.4285714285713; kerning from `uni0443`; mark anchors from `v`.

## Method

tools/build_mn.py with tools/families/royaltymono.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `RoyaltyMonoMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Royalty Mono Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
