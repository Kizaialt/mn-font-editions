# FONTLOG for Shil MN

Shil MN is a modified version of **okolaks** v0.600 (https://www.glukfonts.pl/font.php?font=okolaks), released under the SIL Open Font License 1.1 (see OFL.txt). It is renamed so that it never clashes with the original.

RESERVED FONT NAME 'okolaks': released as 'Shil MN', with every name record except the copyright notice renamed (OFL requires the copyright line be kept).

## Changelog

### 2026-12-26 - further styles - Font Shuugch project

Added the further styles the original makers drew, each from its official file, with the same recipe and checks as the Regular (tools/styles_real.py, settings in tools/styles_real.json):
- Italic: `okolaksRegularItalic.ttf`
- Bold: `okolaksBold.ttf`
- Bold Italic: `okolaksBoldItalic.ttf`
Signs added where the original has none: № (tools/signs.py).
Line height is that of the Regular in every style. The embedding flag is 0.
The Regular file is unchanged.

### 2026-12-25 - signs - Font Shuugch project

Added №, drawn from the font's own shapes by tools/signs.py (corrections in tools/signs.json).
Embedding flag (OS/2 fsType) 8 -> 0: the licence allows embedding (tools/signs.py).
No existing glyph, width or kerning was changed.

### 2026-12-22 - MN 0.1 - Font Shuugch project

Added the letters Mongolian Cyrillic needs that the original lacks. No existing glyph was altered.


#### `ShilMN-Regular.ttf` (from `okolaksRegular.ttf`)

- U+04AE Ү `uni04AE`: put together from 2 parts; kerning: Latin `V`'s values via the Latin look-alike of each partner, other partners from `afii10037`; mark anchors from `V`.
- U+04AF ү `uni04AF`: put together from 2 parts on 'v'; kerning from `afii10085`; mark anchors from `v`.
- U+20AE ₮ `uni20AE`: 'T' outline + two parallel strokes (vertical end cuts) centred on the stem: perpendicular thickness 33.5 (= 0.78 x crossbar 43), angle 20 deg, x 148..492 (62% of the crossbar), centre lines cross the stem axis at y=212.5 and y=459.6; white gaps baseline/between/crossbar = (132.1, 211.4, 185.0) (default); kerning: `T`'s values against digits and punctuation only (capped: four).

## Method

tools/build_mn.py with tools/families/okolaks.json (same pipeline and review rules as Unbounded MN): designer's own Ɵ/ɵ (or a full-bar Θ) when present, else О/о + a bar measured from Н/н; Ү = composite of Y; ү = v + the font's own р/p stem and terminal; ₮ = T + two diagonal strokes with the heaviest-master whitespace rule; kerning as listed.

## Files

- `ShilMN-Regular.ttf` - static font

## Acknowledgements

Original design: the okolaks Project Authors. Mongolian additions: Font Shuugch project (kizaialt.github.io/mn-font-finder).
