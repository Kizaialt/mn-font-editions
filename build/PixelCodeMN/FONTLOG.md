# FONTLOG for Pixel Code MN

Pixel Code MN is a modified version of **Pixel Code** v2.002 (https://github.com/qwerasd205/PixelCode), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Pixel Code MN' so it never clashes with the original.

## Changelog

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 4 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `PixelCodeMN-Regular.ttf` (from `PixelCode.ttf`)

- U+04E8 Ө `uni04E8`: set on the font's pixel grid (112 units), 7 rows from y=784; kerning from `uni41E`; mark anchors from `uni41E`.
- U+04E9 ө `uni04E9`: set on the font's pixel grid (112 units), 5 rows from y=560; kerning from `uni43E`; mark anchors from `uni43E`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: set on the font's pixel grid (112 units), 7 rows from y=560; kerning from `uni443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: set on the font's pixel grid (112 units), 7 rows from y=784; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/pixelcode.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `PixelCodeMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Pixel Code Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
