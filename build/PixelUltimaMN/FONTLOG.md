# FONTLOG for Pixel Ultima MN

Pixel Ultima MN is a modified version of **Pixel Ultima** v1.000 (https://github.com/DeeJayLSP/pixel-ultima-font), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

No Reserved Font Name; the edition is still named 'Pixel Ultima MN' so it never clashes with the original.

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Bold: `pixel-ultima-bold.ttf`
Signs added where the original has none: № (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 4 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `PixelUltimaMN-Regular.ttf` (from `pixel-ultima-regular.ttf`)

- U+04E8 Ө `uni04E8`: set on the font's pixel grid (4 units), 13 rows from y=52; kerning from `uni041e`; mark anchors from `uni041e`.
- U+04E9 ө `uni04E9`: set on the font's pixel grid (4 units), 10 rows from y=40; kerning from `uni043e`; mark anchors from `uni043e`.
- U+04AE Ү `uni04AE`: composite of 'Y' (offset 0,0); kerning: Latin `Y`'s values via the Latin look-alike of each partner, other partners from `uni0423`; mark anchors from `Y`.
- U+04AF ү `uni04AF`: set on the font's pixel grid (4 units), 13 rows from y=40; kerning from `uni0443`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: set on the font's pixel grid (4 units), 13 rows from y=52; kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/pixelultima.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `PixelUltimaMN-Regular.ttf` - static font

## Acknowledgements

Original design: the Pixel Ultima Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
