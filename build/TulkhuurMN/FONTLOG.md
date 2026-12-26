# FONTLOG for Tulkhuur MN

Tulkhuur MN is a modified version of **Gewtymol** v1.000 (https://github.com/Bry10022/Gewtymol), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'Gewtymol': released as 'Tulkhuur MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 4 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-26 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `TulkhuurMN-Regular.ttf` (from `Gewtymol.ttf`)

- U+04E8 Ө `uni04E8`: put together from 2 parts on 'uni41E'; kerning from `uni41E`; mark anchors from `uni41E`.
- U+04E9 ө `uni04E9`: put together from 1 parts; kerning from `uni43E`; mark anchors from `uni43E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'Y' (offset 0,-400); kerning from `uni443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: put together from 3 parts on 'uni422'; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/gewtymol.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `TulkhuurMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Gewtymol Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
