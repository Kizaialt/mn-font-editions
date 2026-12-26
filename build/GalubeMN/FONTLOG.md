# FONTLOG for Galube MN

Galube MN is a modified version of **Galube** v1.000 (https://github.com/FontStruct/google-fonts-contributions), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Galube MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 4 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-26 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `GalubeMN-Regular.ttf` (from `galube.ttf`)

- U+04E8 Ө `uni04E8`: composite of 'mn.O' (offset 0,0); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: composite of 'mn.O' (offset 0,0); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: composite of 'y' (offset 0,0); kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: composite of 'mn.tug' (offset 0,0); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/galube.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `GalubeMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Galube Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
