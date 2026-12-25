# FONTLOG for Blocky MN

Blocky MN is a modified version of **Blocky** v1.000 (https://pixelbuddha.net/fonts/8393-blocky-font), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Blocky MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added – —, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 4 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-25 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. The original has no № « »: they are drawn on its grid.


#### `BlockyMN-Regular.ttf` (from `Blocky.ttf`)

- U+04E8 Ө `uni04E8`: composite of 'mn.O' (offset 0,0); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: composite of 'mn.O' (offset 0,0); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'mn.U' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'mn.U' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: composite of 'mn.tug' (offset 0,0); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/blocky.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `BlockyMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Blocky Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
