# FONTLOG for Phi Chancery MN

Phi Chancery MN is a modified version of **Phi Chancery** v1.000 (https://github.com/AmII609/golden-cyrillic), released under the MIT License (see LICENSE-MIT.txt). It is renamed so that it never clashes with the original.

MIT License: free for any use, keep the licence text.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added “ ”, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 4 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-26 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `PhiChanceryMN-Regular.ttf` (from `PhiChancery-Regular.ttf`)

Kerning: this font kerns with its legacy `kern` table (its GPOS has no kern feature), so the kerning listed below is written to the `kern` table.

Italic: new outlines constructed upright and re-slanted by 8.3 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 30.0, centre y=350.0, x 124..555 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 26.0, centre y=170.1, x 82..287 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'mn.u' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'T'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/phichancery.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `PhiChanceryMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Phi Chancery Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
