# FONTLOG for Kharail MN

Kharail MN is a modified version of **OT Chekharda** v1.005 (https://github.com/agasyanc/chekharda-font), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'OT Chekharda': released as 'Kharail MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `KharailMN-Regular.ttf` (from `OTChekharda-BoldItalic.ttf`)

Italic: new outlines constructed upright and re-slanted by 6.0 deg (the font's own slant).

- U+04E8 Ө `uni04E8`: 'uni041E' + bar from uni041D crossbar: thickness 128.0, centre y=352.5, x 170..571 (default); kerning from `uni041E`; mark anchors from `uni041E`.
- U+04E9 ө `uni04E9`: 'uni043E' + bar from uni043D crossbar: thickness 73.0, centre y=250.5, x 127..415 (default); kerning from `uni043E`; mark anchors from `uni043E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: put together from 1 parts; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 131.4 (= 0.61 x crossbar 214), angle 20 deg, x 123..522 (62% of the crossbar), centre lines cross the stem axis at y=152.4 and y=336.9; white gaps baseline/between/crossbar = (28.0, 44.7, 39.1) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/chekharda.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `KharailMN-Regular.ttf` - static font

## Acknowledgements

Original design: the OT Chekharda Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
